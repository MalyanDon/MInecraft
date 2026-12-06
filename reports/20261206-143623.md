# Stormtalon server report
time: 2026-12-06 14:35:01 UTC  (20:05 IST)
## Installed Wild v13 (sha1 c640e272e7e934e61eb21599d19cc5556b943cd2)
```
Traceback (most recent call last):
  File "/usr/local/bin/mcrcon", line 86, in <module>
    sys.exit(main(sys.argv))
             ^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 75, in main
    _, out = rcon_packet(sock, 2, 2, cmd)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/bin/mcrcon", line 18, in rcon_packet
    raw_len = sock.recv(4)
              ^^^^^^^^^^^^
TimeoutError: timed out
```
### log after /reload
```
[14:35:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:35:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[14:35:04] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
```
## Commands from requests/commands.txt
(waited 15 s)
> player MoonTester spawn at 3000 150 2990 facing 0 0 in moon:moon in survival
```

```
(waited 5 s)
> function moon:test/qa_croc
```
Running function moon:test/qa_croc
```
(waited 35 s)
> data get storage moon:dbg qa.croc
```
Storage moon:dbg has the following contents: {bot_deaths: 0, hp_start: 50.0f, hitboxes: 1, done: 1b, hits: 31, hitboxes_left: 2, hp_now: 50.0f, killed: 0b}
```
> function wild:test/status
```
Running function wild:test/status
```
> data get storage wild:dbg
```
Storage wild:dbg has the following contents: {later: {parts: 0, animals: 0, config: {rate: 100, spawning: 0b}}, now: {parts: 701, animals: 12, config: {rate: 100, spawning: 0b}}, s: {parts: 0, config: {rate: 100, spawning: 1b}, st: {village: 3, land_ok: 145, farm: 0, player: 0, crowd: 23, den_pops: 1, ground: 8, try: 333}, hb: {attacker: 0, seen: 0, do: 0}, dens_loaded: 0, animals: 0}}
```
> function moon:test/qa_bot_home
```
Running function moon:test/qa_bot_home
```
(waited 2 s)
> player MoonTester kill
```

```
### log lines during these commands
```
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5022.72, y=297.67, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:50] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5022.72, y=297.67, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5022.72, y=296.71, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:51] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5022.72, y=296.71, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5021.95, y=297.04, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5021.95, y=297.04, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5021.21, y=300.13, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:52] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5021.21, y=300.13, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5019.95, y=299.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:53] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5019.95, y=299.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5017.01, y=299.90, z=5025.26]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:54] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5017.01, y=299.90, z=5025.26]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5018.47, y=299.90, z=5025.51]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5018.47, y=299.90, z=5025.51]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5020.28, y=299.90, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5020.28, y=299.90, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5021.98, y=298.84, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5021.98, y=298.84, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5023.50, y=298.40, z=5025.50]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5023.50, y=298.40, z=5025.50]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5026.46, y=298.72, z=5026.52]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5026.46, y=298.72, z=5026.52]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5026.48, y=298.48, z=5026.52]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5026.48, y=298.48, z=5026.52]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:35:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5026.83, y=298.14, z=5026.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:35:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5026.83, y=298.14, z=5026.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5027.39, y=297.96, z=5026.95]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5027.39, y=297.96, z=5026.95]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5027.93, y=297.97, z=5027.17]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5027.93, y=297.97, z=5027.17]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5028.64, y=297.99, z=5027.30]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5028.64, y=297.99, z=5027.30]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.20, y=298.33, z=5027.20]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.20, y=298.33, z=5027.20]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.20, y=298.10, z=5027.22]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.20, y=298.10, z=5027.22]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.21, y=297.99, z=5027.38]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.21, y=297.99, z=5027.38]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.22, y=297.99, z=5027.82]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.22, y=297.99, z=5027.82]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:05] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.22, y=298.01, z=5028.45]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:05] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.22, y=298.01, z=5028.45]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:06] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.16, y=298.29, z=5030.70]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:06] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5030.16, y=298.29, z=5030.70]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.60, y=298.16, z=5030.70]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.60, y=298.16, z=5030.70]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.64, y=298.09, z=5030.69]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.64, y=298.09, z=5030.69]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:08] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.69, y=297.92, z=5030.68]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:08] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.69, y=297.92, z=5030.68]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:09] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.74, y=297.94, z=5030.67]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:09] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.74, y=297.94, z=5030.67]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:10] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.79, y=297.95, z=5030.66]: Failed to decode value '{player:[I;-2062980551,943143027,-2057370103,-816598857]}' from field 'attack': No key timestamp in MapLike[{player:[I;-2062980551,943143027,-2057370103,-816598857]}]
[14:36:10] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
Interaction['Interaction'/44686, l='ServerLevel[world]', x=5029.79, y=297.95, z=5030.66]: Failed to decode value '{timestamp:1L}' from field 'attack': No key player in MapLike[{timestamp:1L}]
[14:36:12] [Server thread/INFO]: System chat: MoonTester has completed the challenge [Great View From Up Here]
[14:36:17] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:36:17] [RCON Client /127.0.0.1 #88/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:36:17] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:36:17] [RCON Client /127.0.0.1 #89/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:36:17] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:36:17] [RCON Client /127.0.0.1 #90/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:36:18] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:36:18] [RCON Client /127.0.0.1 #91/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:36:20] [RCON Listener #1/INFO]: Thread RCON Client /127.0.0.1 started
[14:36:20] [Server thread/INFO]: MoonTester lost connection: Killed
[14:36:20] [RCON Client /127.0.0.1 #92/INFO]: Thread RCON Client /127.0.0.1 shutting down
[14:36:20] [Server thread/INFO]: System chat: MoonTester left the game
```
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v9
```
## Last stormtalon/error log lines
```
[14:35:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:55] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:56] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:57] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:58] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:35:59] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:00] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:01] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:02] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:03] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:04] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:05] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:05] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:06] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:06] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:07] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:08] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:08] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:09] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:09] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:10] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
[14:36:10] [Server thread/WARN]: [net.minecraft.server.commands.data.EntityDataAccessor] Serialization errors:
```
