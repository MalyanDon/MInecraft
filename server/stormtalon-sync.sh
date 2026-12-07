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
exec 9>"$STATE_DIR/lock"; flock -n 9 || exit 0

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
  say '### full backups'; say '```'; ls -lh "$root/backups/full" 2>/dev/null >> "$REPORT" || say "(none)"; say "free disk: $(df -h --output=avail "$root" | tail -1)"; say '```'
  say '### loader'; say '```'; grep -m3 -iE "Loading Minecraft|Fabric Loader|Loading [0-9]+ mods" "$sroot/logs/latest.log" "$LOG" 2>/dev/null >> "$REPORT"; say '```'
  CHANGED=1
fi

# ---------------- full server backup (requested by release/manifest.json "backup": {"id": N}) ----------------
# Saves the world to disk with saving paused, then archives the whole server install (everything under the folder that holds the
# server: world, mods, config, server.properties, datapacks, resource packs) except earlier backups. Checks free space first.
bq=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('backup',{}).get('id',''))")
if [ -n "$bq" ] && [ "$bq" != "$(cat "$STATE_DIR/backup_done_id" 2>/dev/null)" ]; then
  echo "$bq" > "$STATE_DIR/backup_done_id"
  root=$(dirname "$(dirname "$WORLD_DIR")")            # e.g. /opt/minecraft
  fdir="$root/backups/full"; mkdir -p "$fdir"
  need=$(du -sk --exclude="$root/backups" "$root" 2>/dev/null | cut -f1)
  avail=$(df -k --output=avail "$fdir" | tail -1)
  say "## Full backup requested (#$bq)"
  if [ "$avail" -lt "$need" ]; then
    say "NOT done: not enough free disk space (need up to $((need / 1024)) MB, free $((avail / 1024)) MB)."
  else
    mc "save-off" >/dev/null; mc "save-all flush" >/dev/null; sleep 8
    out="$fdir/full-$(date -u +%Y%m%d-%H%M%S).tar.gz"
    if tar -czf "$out" -C "$(dirname "$root")" --exclude="$(basename "$root")/backups" "$(basename "$root")" 2>"$STATE_DIR/backup_err"; then ok=1; else ok=0; fi
    mc "save-on" >/dev/null
    say '```'
    say "archive: $out"
    say "size: $(du -h "$out" | cut -f1)   files: $(tar -tzf "$out" | wc -l)   sha256: $(sha256sum "$out" | cut -c1-16)..."
    say "world level.dat inside: $(tar -tzf "$out" | grep -c 'world/level.dat$')   tar status: $([ $ok = 1 ] && echo OK || echo "warnings: $(tail -3 "$STATE_DIR/backup_err" | tr '\n' ' ')")"
    say "disk free after: $(df -h --output=avail "$fdir" | tail -1)"
    say '```'
  fi
  CHANGED=1
fi

# ---------------- Beast SMP mod (built by GitHub Actions into release/mods/beastsmp.jar, sha1 in manifest "beastsmp_mod") ----
ms=$(python3 -c "import json;print(json.load(open('release/manifest.json')).get('beastsmp_mod',{}).get('sha1',''))")
if [ -n "$ms" ] && [ -f release/mods/beastsmp.jar ] && [ "$ms" != "$(cat "$STATE_DIR/mod_installed_sha" 2>/dev/null)" ]; then
  if [ "$(sha1sum release/mods/beastsmp.jar | cut -c1-40)" = "$ms" ]; then
    mdir="$(dirname "$WORLD_DIR")/mods"
    if [ -f "$mdir/beastsmp.jar" ]; then cp "$mdir/beastsmp.jar" "$BACKUP_DIR/beastsmp-prev.jar"; echo "$BACKUP_DIR/beastsmp-prev.jar" > "$STATE_DIR/restart_rollback_mod"; else echo "none" > "$STATE_DIR/restart_rollback_mod"; fi
    cp release/mods/beastsmp.jar "$mdir/beastsmp.jar"
    echo "$ms" > "$STATE_DIR/mod_installed_sha"
    mv_=$(python3 -c "import json;print(json.load(open('release/manifest.json'))['beastsmp_mod'].get('version','?'))")
    echo "Beast SMP mod $mv_" >> "$STATE_DIR/restart_reasons"
    say "## Beast SMP mod $mv_ copied into mods/ - takes effect at the next safe restart"
    CHANGED=1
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
        if [ "$rbm" = none ]; then rm -f "$(dirname "$WORLD_DIR")/mods/beastsmp.jar"; say "removed the new Beast SMP mod"; elif [ -n "$rbm" ] && [ -f "$rbm" ]; then cp "$rbm" "$(dirname "$WORLD_DIR")/mods/beastsmp.jar"; say "restored the previous Beast SMP mod"; fi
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
