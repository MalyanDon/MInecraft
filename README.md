# Stormtalon deploy mailbox (private)

A private mailbox between Claude and the Minecraft server.

| Folder | Written by | What it is |
|---|---|---|
| `release/` | Claude | `Stormtalon_Datapack.zip`, `Stormtalon_ResourcePack.zip`, `manifest.json` (version + sha1) |
| `requests/commands.txt` | Claude | Stormtalon-only test commands the server runs once per change |
| `reports/` | the server | `latest.md`: install result, new log lines, command output, players online |
| `server/` | Claude | `stormtalon-sync.sh` (runs every minute from cron) + config example |

Safety: the server only installs a datapack whose sha1 matches the manifest, backs up the previous one first,
never restarts itself, never touches the world or other mods, and refuses any command that isn't on the
Stormtalon allowlist. Roll back with `/opt/minecraft/stormtalon-deploy/server/stormtalon-sync.sh rollback`.
