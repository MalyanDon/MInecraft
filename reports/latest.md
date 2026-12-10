# Stormtalon server report
time: 2026-12-10 13:37:01 UTC  (19:07 IST)
## Heartbeat (no other changes)
    2026-12-07 04:41:04 sync run failed at line 220: grep -m3 -iE "Loading Minecraft|Fabric Loader|Loading [0-9]+ mods" "$sroot/logs/latest.log" "$LOG" 2> /dev/null >> "$REPORT"
## Status
```
There are 1 of a max of 10 players online: BeastGamerX19
installed datapack: v11
```
## Last stormtalon/error log lines
```
[07:36:06] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:36:06] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Pack declares support for version newer than 81, but is missing mandatory fields min_format and max_format
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:36:06] [Server thread/WARN]: Error reading pack metadata, attempting fallback type
com.google.gson.JsonParseException: Multi-version packs cannot support minimum version of less than 15, since this will leave versions in range unable to load pack.
	at knot//com.mojang.serialization.DataResult$Error.getOrThrow(DataResult.java:287)
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/stairs.mcfunction, ignoring
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/slab.mcfunction, ignoring
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/click_effects.mcfunction, ignoring
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/switch_blocks/both.mcfunction, ignoring
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/global_sitting.mcfunction, ignoring
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/enable/block_sitting.mcfunction, ignoring
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/global_sitting.mcfunction, ignoring
[07:36:08] [Worker-Main-8/ERROR]: Invalid path in mod resource-pack mr_sit_anywhere: sitanywhere:function/settings-DISABLE/disable/block_sitting.mcfunction, ignoring
[08:15:00] [Server thread/INFO]: /198.46.182.214:61169 lost connection: Internal Exception: io.netty.handler.codec.DecoderException: java.io.IOException: Packet login/serverbound/minecraft:hello (ServerboundHelloPacket) was larger than I expected, found 1 bytes extra whilst reading packet serverbound/minecraft:hello
[08:59:25] [Netty Epoll IO #3/ERROR]: Error sending packet clientbound/minecraft:disconnect
io.netty.handler.codec.EncoderException: Sending unknown packet 'clientbound/minecraft:disconnect'
	at knot//net.minecraft.network.Connection.exceptionCaught(Connection.java:142)
	at knot//io.netty.channel.AbstractChannelHandlerContext.invokeExceptionCaught(AbstractChannelHandlerContext.java:290)
	at knot//io.netty.channel.AbstractChannelHandlerContext.fireExceptionCaught(AbstractChannelHandlerContext.java:272)
	at knot//io.netty.channel.DefaultChannelPipeline$HeadContext.exceptionCaught(DefaultChannelPipeline.java:1396)
	at knot//io.netty.channel.DefaultChannelPipeline.fireExceptionCaught(DefaultChannelPipeline.java:890)
	at knot//io.netty.channel.epoll.AbstractEpollStreamChannel$EpollStreamUnsafe.handleReadException(AbstractEpollStreamChannel.java:732)
[10:33:49] [Netty Epoll IO #0/ERROR]: Error sending packet clientbound/minecraft:disconnect
io.netty.handler.codec.EncoderException: Sending unknown packet 'clientbound/minecraft:disconnect'
	at knot//net.minecraft.network.Connection.exceptionCaught(Connection.java:142)
	at knot//io.netty.channel.AbstractChannelHandlerContext.invokeExceptionCaught(AbstractChannelHandlerContext.java:290)
	at knot//io.netty.channel.AbstractChannelHandlerContext.fireExceptionCaught(AbstractChannelHandlerContext.java:272)
	at knot//io.netty.channel.DefaultChannelPipeline$HeadContext.exceptionCaught(DefaultChannelPipeline.java:1396)
	at knot//io.netty.channel.DefaultChannelPipeline.fireExceptionCaught(DefaultChannelPipeline.java:890)
	at knot//io.netty.channel.epoll.AbstractEpollStreamChannel$EpollStreamUnsafe.handleReadException(AbstractEpollStreamChannel.java:732)
[13:12:40] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[13:12:40] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
[13:12:40] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[13:12:40] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:horn_spear] removed now.
[13:12:40] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:croc_boots] removed now.
[13:12:40] [Server thread/ERROR]: Tried to load unrecognized recipe: ResourceKey[minecraft:recipe / wild:shark_tooth_sword] removed now.
```
