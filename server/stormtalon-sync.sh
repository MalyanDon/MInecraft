#!/usr/bin/env bash
# Stormtalon auto-deploy for the Minecraft server. Runs every minute from cron (as the ubuntu user).
#  - installs a new datapack when Claude pushes one to release/ (sha1 checked, old one backed up, then /reload)
#  - prepares a merged resource pack when it changes (needs a server restart to go live: never restarts by itself)
#  - runs Stormtalon-only test commands from requests/commands.txt (strict allowlist)
#  - writes the results (status, new log lines, command output) to reports/latest.md and pushes them back
# Manual: stormtalon-sync.sh rollback   -> restores the previous datapack and /reloads
set -euo pipefail
CONF="${STORMTALON_CONF:-/opt/minecraft/stormtalon-sync.conf}"
# shellcheck source=/dev/null
source "$CONF"
: "${REPO_DIR:?}" "${WORLD_DIR:?}" "${SERVER_DIR:?}" "${BACKUP_DIR:?}" "${STATE_DIR:?}"
export GIT_SSH_COMMAND="ssh -i ${DEPLOY_KEY:-$HOME/.ssh/stormtalon_deploy} -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
LOG="$SERVER_DIR/logs/latest.log"
mkdir -p "$STATE_DIR" "$BACKUP_DIR"
exec 9>"$STATE_DIR/lock"
if ! flock -n 9; then
  # another run holds the lock: if it has been running for more than 40 minutes it is hung - kill it and take over
  owner=$(cat "$STATE_DIR/lock.pid" 2>/dev/null || true); started=$(cat "$STATE_DIR/lock.since" 2>/dev/null || echo 0)
  if [ -n "$owner" ] && [ $(( $(date +%s) - started )) -gt 2400 ] && kill -0 "$owner" 2>/dev/null; then
    pkill -TERM -g "$(ps -o pgid= -p "$owner" | tr -d ' ')" 2>/dev/null || kill -TERM "$owner" 2>/dev/null || true
    sleep 5; kill -KILL "$owner" 2>/dev/null || true
    echo "$(date -u '+%F %T') killed hung sync run $owner (started $(date -u -d @"$started" '+%T'))" >> "$STATE_DIR/watchdog.log"
    flock -w 30 9 || exit 0
  else
    exit 0
  fi
fi
echo $$ > "$STATE_DIR/lock.pid"; date +%s > "$STATE_DIR/lock.since"

mc() {   # send one console command; prints its output when RCON is used
  if [ "${CMD_METHOD:-rcon}" = rcon ]; then
    mcrcon -H 127.0.0.1 -P "${RCON_PORT:-25575}" -p "$RCON_PASS" "$1" 2>&1 || true
  elif [ "$CMD_METHOD" = tmux ]; then
    tmux send-keys -t "$TMUX_TARGET" "$1" Enter; sleep 1
  elif [ "$CMD_METHOD" = screen ]; then
    screen -S "$SCREEN_NAME" -p 0 -X stuff "$1"$'\r'; sleep 1
  else
    "$CMD_METHOD" "$1"            # custom command/script given in the conf
  fi
}

on_exit() {
  if [ -f "$STATE_DIR/saving_off" ]; then mc "save-on" >/dev/null; rm -f "$STATE_DIR/saving_off"; fi
}
trap on_exit EXIT
trap 'echo "$(date -u "+%F %T") sync run failed at line $LINENO: $BASH_COMMAND" >> "$STATE_DIR/errors.log"' ERR
REPORT="$STATE_DIR/report.md"; : > "$REPORT"
say() { echo "$*" >> "$REPORT"; }
say "# Stormtalon server report"
say "time: $(date -u '+%Y-%m-%d %H:%M:%S UTC')  ($(TZ=Asia/Kolkata date '+%H:%M IST'))"

cd "$REPO_DIR"
GITID=(-c user.name="stormtalon-server" -c user.email="server@stormtalon.local")
# a rebase or merge left half-done by an earlier run would block every later push: clear it first
git rebase --abort >/dev/null 2>&1 || true
git merge --abort >/dev/null 2>&1 || true
git fetch -q origin main
git reset -q --hard origin/main
CHANGED=0
mkdir -p "$STATE_DIR/unpushed"
if ls "$STATE_DIR"/unpushed/*.md >/dev/null 2>&1; then
  mv "$STATE_DIR"/unpushed/*.md reports/ && CHANGED=1
  say "(includes reports that could not be pushed earlier)"
fi

# ---------------- rollback (manual) ----------------
if [ "${1:-}" = rollback ]; then
  last=$(ls -1t "$BACKUP_DIR"/Stormtalon_Datapack-*.zip | head -1)
  cp "$last" "$WORLD_DIR/datapacks/Stormtalon_Datapack.zip"; mc "reload"
  echo "rolled back to $last"; exit 0
fi

# ---------------- datapack ----------------
want=$(python3 -c "import json;print(json.load(open('release/manifest.json'))['version'])")
have=$(cat "$STATE_DIR/installed_version" 2>/dev/null || echo none)
if [ "$want" != "$have" ]; then
  exp=$(python3 -c "import json;print(json.load(open('release/manifest.json'))['datapack_sha1'])")
  got=$(sha1sum release/Stormtalon_Datapack.zip | cut -d' ' -f1)
  if [ "$exp" != "$got" ]; then
    say "## Datapack v$want NOT installed: sha1 mismatch (expected $exp, got $got)"
  else
    ts=$(date +%Y%m%d-%H%M%S)
    [ -f "$WORLD_DIR/datapacks/Stormtalon_Datapack.zip" ] && cp "$WORLD_DIR/datapacks/Stormtalon_Datapack.zip" "$BACKUP_DIR/Stormtalon_Datapack-$ts.zip"
    cp release/Stormtalon_Datapack.zip "$WORLD_DIR/datapacks/Stormtalon_Datapack.zip.new"
    mv "$WORLD_DIR/datapacks/Stormtalon_Datapack.zip.new" "$WORLD_DIR/datapacks/Stormtalon_Datapack.zip"
    off=$(stat -c %s "$LOG")
    say "## Installed datapack v$want (sha1 $got), previous one backed up as Stormtalon_Datapack-$ts.zip"
    say '```'; mc "reload" >> "$REPORT"; say '```'
    sleep 8
    say "### log after /reload"; say '```'
    tail -c +"$((off + 1))" "$LOG" | grep -iE "stormtalon|error|exception|failed to load|reload" | tail -n 80 >> "$REPORT" || true
    say '```'
    echo "$want" > "$STATE_DIR/installed_version"; CHANGED=1
  fi
fi

# ---------------- Moon datapack (functions go live on /reload; new terrain/structures need Grok's restart) ----------------
mwant=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('moon',{}).get('version',''))")
mhave=$(cat "$STATE_DIR/moon_installed_version" 2>/dev/null || echo none)
if [ -n "$mwant" ] && [ "$mwant" != "$mhave" ]; then
  mexp=$(python3 -c "import json;print(json.load(open('release/manifest.json'))['moon']['sha1'])")
  mgot=$(sha1sum release/Moon_Datapack.zip | cut -d' ' -f1)
  mrst=$(python3 -c "import json;print(json.load(open('release/manifest.json'))['moon'].get('needs_restart',False))")
  if [ "$mexp" != "$mgot" ]; then
    say "## Moon v$mwant NOT installed: sha1 mismatch (expected $mexp, got $mgot)"
  else
    ts=$(date +%Y%m%d-%H%M%S)
    [ -f "$WORLD_DIR/datapacks/Moon_Datapack.zip" ] && cp "$WORLD_DIR/datapacks/Moon_Datapack.zip" "$BACKUP_DIR/Moon_Datapack-$ts.zip"
    cp release/Moon_Datapack.zip "$WORLD_DIR/datapacks/Moon_Datapack.zip.new"
    mv "$WORLD_DIR/datapacks/Moon_Datapack.zip.new" "$WORLD_DIR/datapacks/Moon_Datapack.zip"
    off=$(stat -c %s "$LOG")
    say "## Installed Moon v$mwant (sha1 $mgot), previous one backed up as Moon_Datapack-$ts.zip"
    if [ "$mrst" = "True" ]; then
      echo "Moon v$mwant" >> "$STATE_DIR/restart_reasons"
      echo "$BACKUP_DIR/Moon_Datapack-$ts.zip" > "$STATE_DIR/restart_rollback_moon"
      say "**Moon v$mwant changes the dimension/terrain: a safe restart is queued (runs when no real players are online).**"
    fi
    say '```'; mc "reload" >> "$REPORT"; say '```'
    sleep 8
    say "### log after /reload"; say '```'
    tail -c +"$((off + 1))" "$LOG" | grep -iE "moon|error|exception|failed to load" | grep -v "mr_sit_anywhere" | tail -n 60 >> "$REPORT" || true
    say '```'
    echo "$mwant" > "$STATE_DIR/moon_installed_version"; CHANGED=1
  fi
fi

# ---------------- Wild Earth datapack (overworld animals; /reload is enough) ----------------
wwant=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('wild',{}).get('version',''))")
if [ -n "$wwant" ] && [ "$wwant" != "$(cat "$STATE_DIR/wild_installed_version" 2>/dev/null || echo none)" ]; then
  wexp=$(python3 -c "import json;print(json.load(open('release/manifest.json'))['wild']['sha1'])")
  wgot=$(sha1sum release/Wild_Datapack.zip | cut -d' ' -f1)
  if [ "$wexp" != "$wgot" ]; then
    say "## Wild v$wwant NOT installed: sha1 mismatch (expected $wexp, got $wgot)"
  else
    ts=$(date +%Y%m%d-%H%M%S)
    [ -f "$WORLD_DIR/datapacks/Wild_Datapack.zip" ] && cp "$WORLD_DIR/datapacks/Wild_Datapack.zip" "$BACKUP_DIR/Wild_Datapack-$ts.zip"
    cp release/Wild_Datapack.zip "$WORLD_DIR/datapacks/Wild_Datapack.zip.new" && mv "$WORLD_DIR/datapacks/Wild_Datapack.zip.new" "$WORLD_DIR/datapacks/Wild_Datapack.zip"
    off=$(stat -c %s "$LOG")
    say "## Installed Wild v$wwant (sha1 $wgot)"
    say '```'; mc "reload" >> "$REPORT"; say '```'
    sleep 8
    say "### log after /reload"; say '```'
    tail -c +"$((off + 1))" "$LOG" | grep -iE "wild|error|exception|failed to load" | grep -v "mr_sit_anywhere" | tail -n 40 >> "$REPORT" || true
    say '```'
    echo "$wwant" > "$STATE_DIR/wild_installed_version"; CHANGED=1
  fi
fi

# ---------------- Blueprints: designs/ -> Blueprints_Datapack.zip (projection only) ----------------
bph=$(cat blueprints/convert.py blueprints/mcdata_26.3.json $(find designs -type f | sort) 2>/dev/null | sha1sum | cut -d' ' -f1)
if [ "$bph" != "$(cat "$STATE_DIR/blueprints_sha1" 2>/dev/null)" ]; then
  tmp=$(mktemp -d)
  if python3 blueprints/convert.py designs "$tmp/dp" --report "$tmp/report.txt" > /dev/null 2>"$tmp/err.txt"; then
    (cd "$tmp/dp" && zip -qr "$tmp/Blueprints_Datapack.zip" .)
    ts=$(date +%Y%m%d-%H%M%S)
    [ -f "$WORLD_DIR/datapacks/Blueprints_Datapack.zip" ] && cp "$WORLD_DIR/datapacks/Blueprints_Datapack.zip" "$BACKUP_DIR/Blueprints_Datapack-$ts.zip"
    cp "$tmp/Blueprints_Datapack.zip" "$WORLD_DIR/datapacks/Blueprints_Datapack.zip.new"
    mv "$WORLD_DIR/datapacks/Blueprints_Datapack.zip.new" "$WORLD_DIR/datapacks/Blueprints_Datapack.zip"
    off=$(stat -c %s "$LOG")
    say "## Blueprints rebuilt from designs/"; say '```'; cat "$tmp/report.txt" >> "$REPORT"; say '```'
    mc "reload" >> "$REPORT"; sleep 8
    say "### log after /reload"; say '```'
    tail -c +"$((off + 1))" "$LOG" | grep -iE "bp:|blueprint|error|exception|failed to load" | tail -n 60 >> "$REPORT" || true
    say '```'
    echo "$bph" > "$STATE_DIR/blueprints_sha1"
  else
    say "## Blueprints converter FAILED (nothing installed)"; say '```'; tail -n 30 "$tmp/err.txt" >> "$REPORT"; say '```'
    echo "$bph" > "$STATE_DIR/blueprints_sha1"
  fi
  rm -rf "$tmp"; CHANGED=1
fi

# ---------------- resource pack (prepared only; going live needs a restart) ----------------
rp=$(sha1sum release/Stormtalon_ResourcePack.zip | cut -d' ' -f1)
if [ "$rp" != "$(cat "$STATE_DIR/rp_source_sha1" 2>/dev/null)" ] && [ -n "${GLOWINK_BASE_DIR:-}" ]; then
  tmp=$(mktemp -d); cp -r "$GLOWINK_BASE_DIR"/. "$tmp/"; rm -rf "$tmp/assets/stormtalon"
  unzip -q -o release/Stormtalon_ResourcePack.zip 'assets/stormtalon/*' -d "$tmp"
  n=$(ls -1 "$RP_WEB_DIR" | sed -n 's/^glowink-armor-rp-v\([0-9][0-9]*\)\.zip$/\1/p' | sort -n | tail -1)
  out="$RP_WEB_DIR/glowink-armor-rp-v$(( ${n:-5} + 1 )).zip"   # next glowink-armor-rp-vN.zip, the name serve.py already serves
  (cd "$tmp" && zip -qr "$out" .); rm -rf "$tmp"
  echo "$rp" > "$STATE_DIR/rp_source_sha1"
  say "## New merged resource pack ready (NOT live yet): $(basename "$out"), sha1 $(sha1sum "$out" | cut -d' ' -f1)"
  say "To go live: put that file name + sha1 in server.properties (resource-pack / resource-pack-sha1) and restart when nobody is online."
  CHANGED=1
fi

# ---------------- test commands (Stormtalon only) ----------------
req=$(sha1sum requests/commands.txt | cut -d' ' -f1)
if [ "$req" != "$(cat "$STATE_DIR/requests_sha1" 2>/dev/null)" ]; then
  echo "$req" > "$STATE_DIR/requests_sha1"
  ALLOW='^(function stormtalon:[a-z0-9_/]+( \{[^;]*\})?|data get storage stormtalon:[a-z0-9_.]+( []a-z0-9_.[]+)?|execute in minecraft:the_end (positioned -?[0-9.]+ -?[0-9.]+ -?[0-9.]+ )?run function stormtalon:[a-z0-9_/]+( \{[^;]*\})?|execute in minecraft:the_end run forceload (add|remove) 1848 -2312 2008 -2152|function bp:load|function bp:dbg/[a-z]+|data get storage bp:dbg( [a-z0-9_.]+)?|function moon:([a-z0-9_]+/)*test/[a-z0-9_]+|function wild:(test|config)/[a-z0-9_]+|player MoonTester (spawn at -?[0-9]+ [0-9]+ -?[0-9]+ facing 0 0 in moon:moon in survival|kill)|data get storage wild:dbg|data get storage moon:dbg( [a-z0-9_.]+)?|function moon:load|list|reload|datapack list enabled)$'
  off=$(stat -c %s "$LOG")
  say "## Commands from requests/commands.txt"
  while IFS= read -r line || [ -n "$line" ]; do
    line="${line%$'\r'}"; [ -z "$line" ] && continue; [[ "$line" == \#* ]] && continue
    if [[ "$line" == sleep\ [0-9]* ]]; then sleep "${line#sleep }"; say "(waited ${line#sleep } s)"; continue; fi
    if [[ "$line" =~ $ALLOW ]]; then
      say "> $line"; say '```'; mc "$line" >> "$REPORT"; say '```'
    else
      say "> REFUSED (not on the Stormtalon allowlist): $line"
    fi
  done < requests/commands.txt
  sleep 3
  say "### log lines during these commands"; say '```'
  tail -c +"$((off + 1))" "$LOG" | grep -vE "Can't keep up" | tail -n 120 >> "$REPORT" || true
  say '```'
  CHANGED=1
fi

# ---------------- inventory report (requested by release/manifest.json "inventory": {"id": N}): mods, datapacks, backups
iq=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('inventory',{}).get('id',''))")
if [ -n "$iq" ] && [ "$iq" != "$(cat "$STATE_DIR/inventory_done_id" 2>/dev/null)" ]; then
  echo "$iq" > "$STATE_DIR/inventory_done_id"
  sroot=$(dirname "$WORLD_DIR"); root=$(dirname "$sroot")
  say "## Server inventory (#$iq)"
  say '### mods/'; say '```'; ls -1 "$sroot/mods" 2>/dev/null >> "$REPORT" || say "(no mods folder at $sroot/mods)"; say '```'
  say '### world datapacks/'; say '```'; ls -1 "$WORLD_DIR/datapacks" >> "$REPORT"; say '```'
  say '### full backups'; say '```'; ls -lh "$BACKUP_DIR/full" 2>/dev/null >> "$REPORT" || say "(none)"; say "free disk: $(df -h --output=avail "$SERVER_DIR" | tail -1)"; say '```'
  say '### loader'; say '```'; grep -m3 -iE "Loading Minecraft|Fabric Loader|Loading [0-9]+ mods" "$sroot/logs/latest.log" "$LOG" 2>/dev/null >> "$REPORT"; say '```'
  CHANGED=1
fi

# ---------------- full server backup (requested by release/manifest.json "backup": {"id": N}) ----------------
# Started as a separate background job so a long or stuck archive can never block the sync. Saving is paused only while the
# world folder is archived, and always switched back on (trap). Its result is reported by the next sync run.
bq=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('backup',{}).get('id',''))")
if [ -n "$bq" ] && [ "$bq" != "$(cat "$STATE_DIR/backup_done_id" 2>/dev/null)" ] && [ ! -f "$STATE_DIR/backup_running" ]; then
  echo "$bq" > "$STATE_DIR/backup_done_id"
  root="$SERVER_DIR"; fdir="$BACKUP_DIR/full"; mkdir -p "$fdir"
  cat > "$STATE_DIR/backup_job.sh" <<JOB
#!/usr/bin/env bash
source "$CONF"
mc() { mcrcon -H 127.0.0.1 -P "\${RCON_PORT:-25575}" -p "\$RCON_PASS" "\$1" 2>&1 || true; }
out="$fdir/full-\$(date -u +%Y%m%d-%H%M%S).tar.gz"
trap 'mc "save-on" >/dev/null; rm -f "$STATE_DIR/backup_running"' EXIT
echo "started \$(date -u '+%F %T')" > "$STATE_DIR/backup_result"
avail=\$(df -k --output=avail "$fdir" | tail -1); need=\$(du -sk --exclude="$root/backups" --exclude="$BACKUP_DIR" "$root" 2>/dev/null | cut -f1 || echo 0)
if [ "\$avail" -lt "\${need:-0}" ]; then echo "NOT done: not enough disk (need \$((need/1024)) MB, free \$((avail/1024)) MB)" > "$STATE_DIR/backup_result"; exit 0; fi
mc "save-off" >/dev/null; mc "save-all flush" >/dev/null; sleep 10
timeout 3h nice -n 10 tar -czf "\$out" -C "$(dirname "$root")" --exclude="$(basename "$root")/backups" --exclude="\${BACKUP_DIR#/}" --exclude="$(basename "$root")/\${BACKUP_DIR#$root/}" --warning=no-file-changed "$(basename "$root")" 2>"$STATE_DIR/backup_err"; rc=\$?
mc "save-on" >/dev/null
{ echo "finished \$(date -u '+%F %T')  exit=\$rc  (0 = ok, 1 = files changed while reading, 124 = timed out)"
  echo "archive: \$out"; echo "size: \$(du -h "\$out" | cut -f1)   files: \$(tar -tzf "\$out" | wc -l)"
  echo "world level.dat inside: \$(tar -tzf "\$out" | grep -c 'world/level.dat\$')"
  echo "disk free after: \$(df -h --output=avail "$fdir" | tail -1)"; } > "$STATE_DIR/backup_result"
JOB
  chmod +x "$STATE_DIR/backup_job.sh"; touch "$STATE_DIR/backup_running"
  setsid nohup bash "$STATE_DIR/backup_job.sh" > /dev/null 2>&1 < /dev/null &
  say "## Full backup #$bq started in the background (result in a later report)"; CHANGED=1
fi
if [ -f "$STATE_DIR/backup_result" ] && [ ! -f "$STATE_DIR/backup_running" ] && grep -q "^finished\|^NOT" "$STATE_DIR/backup_result" && [ "$(cat "$STATE_DIR/backup_reported" 2>/dev/null)" != "$(md5sum < "$STATE_DIR/backup_result")" ]; then
  say "## Full backup result"; say '```'; cat "$STATE_DIR/backup_result" >> "$REPORT"; tail -3 "$STATE_DIR/backup_err" 2>/dev/null >> "$REPORT" || true; say '```'
  md5sum < "$STATE_DIR/backup_result" > "$STATE_DIR/backup_reported"; CHANGED=1
fi
# a heartbeat every 6 hours so a silent server is noticed
if [ $(( $(date +%s) - $(stat -c %Y reports/latest.md 2>/dev/null || echo 0) )) -gt 21600 ]; then
  say "## Heartbeat (no other changes)"; tail -5 "$STATE_DIR/errors.log" 2>/dev/null | sed 's/^/    /' >> "$REPORT" || true; tail -3 "$STATE_DIR/watchdog.log" 2>/dev/null | sed 's/^/    /' >> "$REPORT" || true; CHANGED=1
fi

# ---------------- Beast SMP mod (built by GitHub Actions into release/mods/beastsmp.jar, sha1 in manifest "beastsmp_mod") ----
ms=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('beastsmp_mod',{}).get('sha1',''))")
if [ -n "$ms" ] && [ -f release/mods/beastsmp.jar ] && [ "$ms" != "$(cat "$STATE_DIR/mod_installed_sha" 2>/dev/null)" ]; then
  if [ "$(sha1sum release/mods/beastsmp.jar | cut -c1-40)" = "$ms" ]; then
    mdir="$(dirname "$WORLD_DIR")/mods"
    # mods/ belongs to the minecraft user: try a normal copy, then sudo -n (never blocks), else report once
    put_mod() { cp "$1" "$mdir/beastsmp.jar" 2>/dev/null || sudo -n install -m 644 -o "$(stat -c %U "$mdir")" -g "$(stat -c %G "$mdir")" "$1" "$mdir/beastsmp.jar" 2>/dev/null; }
    if [ -f "$mdir/beastsmp.jar" ]; then cp "$mdir/beastsmp.jar" "$BACKUP_DIR/beastsmp-prev.jar" 2>/dev/null || true; prev="$BACKUP_DIR/beastsmp-prev.jar"; else prev=none; fi
    mv_=$(python3 -c "import json;print(json.load(open('release/manifest.json'))['beastsmp_mod'].get('version','?'))")
    if put_mod release/mods/beastsmp.jar; then
      echo "$prev" > "$STATE_DIR/restart_rollback_mod"
      echo "$ms" > "$STATE_DIR/mod_installed_sha"
      echo "Beast SMP mod $mv_" >> "$STATE_DIR/restart_reasons"
      say "## Beast SMP mod $mv_ copied into mods/ - takes effect at the next safe restart"; CHANGED=1
    elif [ "$(cat "$STATE_DIR/mod_perm_nag" 2>/dev/null)" != "$ms" ]; then
      echo "$ms" > "$STATE_DIR/mod_perm_nag"
      say "## Beast SMP mod NOT installed: $mdir is not writable by $(whoami) and sudo -n is not allowed for it."
      say "One-time fix on the server: sudo setfacl -m u:$(whoami):rwx $mdir   (or: sudo chgrp $(whoami) $mdir && sudo chmod g+w $mdir)"
      CHANGED=1
    fi
  else
    say "## Beast SMP mod jar sha1 does not match the manifest - not installed"; CHANGED=1
  fi
fi

# ---------------- safe restart (queued by installs or by release/manifest.json "restart") ----------------
# Only when RESTART_ENABLED=1 in the conf. Never with real players online (BOT_NAMES are ignored).
# If the server is not answering RCON within 6 minutes, the Moon pack is rolled back and the server restarted again.
rq=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('restart',{}).get('id',''))")
if [ -n "$rq" ] && [ "$rq" != "$(cat "$STATE_DIR/restart_done_id" 2>/dev/null)" ]; then
  python3 -c "import json;print('manifest restart: '+json.load(open('release/manifest.json'))['restart'].get('reason',''))" >> "$STATE_DIR/restart_reasons"
  echo "$rq" > "$STATE_DIR/restart_done_id"
fi
if [ -s "$STATE_DIR/restart_reasons" ]; then
  if [ "${RESTART_ENABLED:-0}" != 1 ]; then
    if [ ! -f "$STATE_DIR/restart_nag" ]; then say "## Restart needed but RESTART_ENABLED is not 1 in the conf: $(tr '\n' ';' < "$STATE_DIR/restart_reasons")"; touch "$STATE_DIR/restart_nag"; CHANGED=1; fi
  else
    lst=$(mc "list")
    if [ "${CMD_METHOD:-rcon}" != rcon ] || ! echo "$lst" | grep -q "players online"; then
      [ -f "$STATE_DIR/restart_nag" ] || { say "## Restart queued but player count can't be read (needs CMD_METHOD=rcon and a running server) - not restarting."; touch "$STATE_DIR/restart_nag"; CHANGED=1; }
      lst="BLOCK"
    fi
    online=$(echo "$lst" | sed -n 's/.*online: *//p' | tr ',' '\n' | sed 's/^ *//; s/^\[AFK\] *//; s/ *$//' | grep -v '^$' || true)
    real=$(echo "$online" | grep -vixF -f <(echo "${BOT_NAMES:-Farmbot}" | tr ' ,' '\n\n' | grep -v '^$') || true)
    if [ "$lst" = "BLOCK" ]; then :
    elif [ -n "$real" ]; then
      if [ "$(cat "$STATE_DIR/restart_waitmsg" 2>/dev/null)" != "$real" ]; then
        say "## Restart queued ($(tr '\n' ';' < "$STATE_DIR/restart_reasons")) - waiting until these players are offline: $(echo $real)"
        echo "$real" > "$STATE_DIR/restart_waitmsg"; CHANGED=1
      fi
    else
      say "## Safe restart: $(tr '\n' ';' < "$STATE_DIR/restart_reasons")"
      tar -C "$WORLD_DIR" -czf "$BACKUP_DIR/datapacks-pre-restart-$(date +%Y%m%d-%H%M%S).tgz" datapacks
      off=$(stat -c %s "$LOG" 2>/dev/null || echo 0)
      bash -c "$RESTART_CMD" >> "$REPORT" 2>&1 || say "restart command returned an error"
      up=0
      for i in $(seq 1 36); do sleep 10; if mc "list" | grep -q "players online"; then up=1; break; fi; done
      if [ "$up" = 1 ]; then
        sleep 20
        say "Server is back up after $((i * 10)) s."
        say "### startup lines (moon / errors)"; say '```'
        # a restart starts a new latest.log, so read it from the beginning
        grep -iE "moon|stormtalon|bp:|beastsmp|beast smp|geckolib|failed to load|exception|Done \(" "$SERVER_DIR/logs/latest.log" | grep -v "mr_sit_anywhere" | tail -n 60 >> "$REPORT" || true
        say '```'
        IFS=';' read -ra bc <<< "${BOT_RESPAWN:-}"; for c in "${bc[@]}"; do [ -n "$c" ] && mc "$c" >/dev/null; done
        sleep 10   # let the bots finish joining before listing players
        say '```'; mc "time of moon:lunar query time" >> "$REPORT"; mc "list" >> "$REPORT"; say '```'
        rm -f "$STATE_DIR/restart_reasons" "$STATE_DIR/restart_waitmsg" "$STATE_DIR/restart_rollback_moon" "$STATE_DIR/restart_rollback_mod" "$STATE_DIR/restart_nag"
      else
        say "**Server did not come back within 6 minutes - rolling back the Moon pack and restarting again.**"
        rb=$(cat "$STATE_DIR/restart_rollback_moon" 2>/dev/null || true)
        if [ -n "$rb" ] && [ -f "$rb" ]; then cp "$rb" "$WORLD_DIR/datapacks/Moon_Datapack.zip"; echo "rolledback" > "$STATE_DIR/moon_installed_version"; say "restored $rb"; fi
        rbm=$(cat "$STATE_DIR/restart_rollback_mod" 2>/dev/null || true)
        if [ "$rbm" = none ]; then { rm -f "$(dirname "$WORLD_DIR")/mods/beastsmp.jar" 2>/dev/null || sudo -n rm -f "$(dirname "$WORLD_DIR")/mods/beastsmp.jar"; } && say "removed the new Beast SMP mod" || say "could NOT remove mods/beastsmp.jar"; elif [ -n "$rbm" ] && [ -f "$rbm" ]; then { cp "$rbm" "$(dirname "$WORLD_DIR")/mods/beastsmp.jar" 2>/dev/null || sudo -n cp "$rbm" "$(dirname "$WORLD_DIR")/mods/beastsmp.jar"; } && say "restored the previous Beast SMP mod" || say "could NOT restore the previous mod"; fi
        [ -n "$rbm" ] && echo "rolledback" > "$STATE_DIR/mod_installed_sha"
        bash -c "$RESTART_CMD" >> "$REPORT" 2>&1 || true
        for i in $(seq 1 36); do sleep 10; if mc "list" | grep -q "players online"; then say "Server back up after rollback."; break; fi; done
        IFS=';' read -ra bc <<< "${BOT_RESPAWN:-}"; for c in "${bc[@]}"; do [ -n "$c" ] && mc "$c" >/dev/null; done
        say '### last 80 log lines'; say '```'; tail -n 80 "$SERVER_DIR/logs/latest.log" | grep -v "^	at " >> "$REPORT" || true; say '```'
        rm -f "$STATE_DIR/restart_reasons" "$STATE_DIR/restart_waitmsg" "$STATE_DIR/restart_rollback_moon" "$STATE_DIR/restart_rollback_mod"
      fi
      CHANGED=1
    fi
  fi
fi

# ---------------- push the report back ----------------
if [ "$CHANGED" = 1 ]; then
  say "## Status"; say '```'; mc "list" >> "$REPORT"; say "installed datapack: v$(cat "$STATE_DIR/installed_version" 2>/dev/null)"; say '```'
  say "## Last stormtalon/error log lines"; say '```'
  grep -iE "stormtalon|error|exception" "$LOG" | tail -n 40 >> "$REPORT" || true
  say '```'
  cp "$REPORT" reports/latest.md
  cp "$REPORT" "reports/$(date -u +%Y%m%d-%H%M%S).md"
  ls -1t reports/2*.md 2>/dev/null | tail -n +31 | xargs -r git rm -q --ignore-unmatch
  git add reports
  git -c user.name="stormtalon-server" -c user.email="server@stormtalon.local" commit -qm "server report $(date -u +%H:%M)" || true
  pushed=0
  for i in 1 2 3; do
    if git "${GITID[@]}" pull -q --rebase origin main && git push -q origin HEAD:main; then pushed=1; break; fi
    git rebase --abort >/dev/null 2>&1 || true
    sleep 3
  done
  if [ "$pushed" != 1 ]; then
    cp "$REPORT" "$STATE_DIR/unpushed/$(date -u +%Y%m%d-%H%M%S).md"
    echo "push failed; report kept in $STATE_DIR/unpushed" >&2; exit 1
  fi
fi
