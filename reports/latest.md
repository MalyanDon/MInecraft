# Stormtalon server report
time: 2026-12-08 18:26:01 UTC  (23:56 IST)
## Heartbeat (no other changes)
    2026-12-07 04:41:04 sync run failed at line 220: grep -m3 -iE "Loading Minecraft|Fabric Loader|Loading [0-9]+ mods" "$sroot/logs/latest.log" "$LOG" 2> /dev/null >> "$REPORT"
## Status
```
There are 1 of a max of 10 players online: [AFK] Farmbot
installed datapack: v10
```
## Last stormtalon/error log lines
```
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[16:47:33] [Worker-Main-1/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[16:47:46] [spark-monitoring-2-thread-2/INFO]: [STDERR]: Uncaught exception thrown in thread spark-monitoring-2-thread-2
[16:47:46] [spark-monitoring-2-thread-2/INFO]: [STDERR]: java.lang.NullPointerException: Cannot invoke "net.minecraft.server.players.PlayerList.getPlayers()" because the return value of "net.minecraft.server.MinecraftServer.getPlayerList()" is null
[16:48:10] [Netty Epoll IO #1/ERROR]: Error sending packet clientbound/minecraft:disconnect
io.netty.handler.codec.EncoderException: Sending unknown packet 'clientbound/minecraft:disconnect'
	at knot//net.minecraft.network.Connection.exceptionCaught(Connection.java:142)
	at knot//io.netty.channel.AbstractChannelHandlerContext.invokeExceptionCaught(AbstractChannelHandlerContext.java:290)
	at knot//io.netty.channel.AbstractChannelHandlerContext.fireExceptionCaught(AbstractChannelHandlerContext.java:272)
	at knot//io.netty.channel.DefaultChannelPipeline$HeadContext.exceptionCaught(DefaultChannelPipeline.java:1396)
	at knot//io.netty.channel.DefaultChannelPipeline.fireExceptionCaught(DefaultChannelPipeline.java:890)
	at knot//io.netty.channel.epoll.AbstractEpollStreamChannel$EpollStreamUnsafe.handleReadException(AbstractEpollStreamChannel.java:732)
[16:48:39] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:48:39] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:48:39] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[16:48:39] [Server thread/INFO]: System chat: There are 33 data pack(s) enabled: [vanilla (built-in)], [antixray (Fabric mod)], [beastsmp (Fabric mod)], [collective (Fabric mod)], [essential_commands (Fabric mod)], [fabric-convention-tags-v2 (Fabric mod)], [leavesbegone (Fabric mod)], [mr_fullbright_multiplayer (Fabric mod)], [mr_quick_shulker_boxes (Fabric mod)], [mr_sit_anywhere (Fabric mod)], [rightclickharvest (Fabric mod)], [server_translations_api (Fabric mod)], [serverbackpacks (Fabric mod)], [universal-graves (Fabric mod)], [worldbosses (Fabric mod)], [file/nether-cook (world)], [file/farm-load (world)], [file/no-gold-weapon-drop (world)], [file/no-rotten-flesh (world)], [file/shared-rewards (world)], [file/Wither_Ascension_v6-26.3.zip (world)], [file/glow-ink-armor-26.3.zip (world)], [file/TaTesExtraTrimsV2_2_DP.zip (world)], [file/Nullscape_v2.0.1+26.3.zip (world)], [file/qrafty-end-villages.zip (world)], [file/builderswand (world)], [file/Stormtalon_Datapack.zip (world)], [file/Blueprints_Datapack.zip (world)], [file/Moon_Datapack.zip (world)], [file/Wild_Datapack.zip (world)], [file/persist-named (world)], [file/hovering_inferno (world)], [file/beastkit (world)]
[16:49:01] [Server thread/ERROR]: Some mod tried to create a chunk update packet, without the packet context present! This will cause issues!
[16:49:01] [Server thread/ERROR]: Please report this to mods in the stack-trace below!
java.lang.IllegalStateException
[17:37:05] [Netty Epoll IO #0/ERROR]: Error sending packet clientbound/minecraft:disconnect
io.netty.handler.codec.EncoderException: Sending unknown packet 'clientbound/minecraft:disconnect'
	at knot//net.minecraft.network.Connection.exceptionCaught(Connection.java:142)
	at knot//io.netty.channel.AbstractChannelHandlerContext.invokeExceptionCaught(AbstractChannelHandlerContext.java:290)
	at knot//io.netty.channel.AbstractChannelHandlerContext.fireExceptionCaught(AbstractChannelHandlerContext.java:272)
	at knot//io.netty.channel.DefaultChannelPipeline$HeadContext.exceptionCaught(DefaultChannelPipeline.java:1396)
	at knot//io.netty.channel.DefaultChannelPipeline.fireExceptionCaught(DefaultChannelPipeline.java:890)
	at knot//io.netty.channel.epoll.AbstractEpollStreamChannel$EpollStreamUnsafe.handleReadException(AbstractEpollStreamChannel.java:732)
```
