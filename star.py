import discord
from discord.ext import commands
from discord import app_commands
from func.dc import Bot
from func.log import get_log
from typing import Union
from func.file import File
import asyncio

class StarCog(commands.Cog):
    def __init__(self, bot:Bot):
        self.bot = bot
        self.log = get_log(self.__class__.__name__)
        self.data = File("supiki/star.json")
    @commands.Cog.listener()
    async def on_ready(self):
        self.log.info(f"{self.__class__.__name__}が読み込まれました！")

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, raw:discord.RawReactionActionEvent):
        starred_emoji = [
            "\U0001f974", # 🥴
            "\U0001f914", # 🤔
            "\U0001fae8", # 🫨
            "\U0001f33f", # 🌿
            "onore_greg"
        ]
        if raw.guild_id == 1541248982712328287:
            if raw.emoji.is_unicode_emoji():
                if raw.emoji.name in starred_emoji:
                    message = await self.bot.get_channel(raw.channel_id).get_partial_message(raw.message_id).fetch()
                    for i in message.reactions:
                        if i.emoji == raw.emoji.name:
                            if i.count >= 5:
                                if "data" not in self.data.get_all():
                                    self.data.set("data", [])
                                if message.id not in self.data.get("data"):
                                    channel = message.guild.get_channel(1546342700935159958)
                                    if message.author.id == self.bot.user.id:
                                        if message.is_forwardable():
                                            await channel.send(
                                                embed=discord.Embed(
                                                    title="この迷言はとても迷言なようです",
                                                    description="迷言送りになったのにまた迷言送りにされたようです",
                                                    colour=discord.Colour.random()
                                                )
                                                .set_author(name=message.author.display_name, icon_url=message.author.display_avatar.url)
                                            )
                                            await asyncio.sleep(0.5)
                                            await message.forward(channel)
                                    elif message.channel.id == channel.id:
                                        await channel.send(
                                            embed=discord.Embed(
                                                title="迷言が生えました",
                                                description="地産地消",
                                                colour=discord.Colour.random()
                                            )
                                            .set_author(name=message.author.display_name, icon_url=message.author.display_avatar.url)
                                        )
                                        await asyncio.sleep(0.5)
                                        await message.forward(channel)
                                    else:
                                        await channel.send(
                                            embed=discord.Embed(
                                                title="迷言が生えました",
                                                colour=discord.Colour.random()
                                            )
                                            .set_author(name=message.author.display_name, icon_url=message.author.display_avatar.url)
                                        )
                                        await asyncio.sleep(0.5)
                                        await message.forward(channel)
                                    b: list[int] = self.data.get("data")
                                    b.append(message.id)
                                    self.data.set("data", b)

async def setup(bot):
    await bot.add_cog(StarCog(bot))
