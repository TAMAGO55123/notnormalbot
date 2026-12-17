import discord
from discord.ext import commands
from discord import app_commands
from func.dc import Bot
from func.log import get_log
import asyncio

class ThreadCog(commands.Cog):
    def __init__(self, bot:Bot):
        self.bot = bot
        self.log = get_log(self.__class__.__name__)
    @commands.Cog.listener()
    async def on_ready(self):
        self.log.info(f"{self.__class__.__name__}が読み込まれました！")

    @commands.Cog.listener()
    async def on_thread_create(self, thread: discord.Thread):
        disable_id = [
            1543991411911692328,
            1551148529219543131
        ]
        if thread.id in disable_id:
            return
        elif thread.parent:
            if thread.parent.category.id if thread.parent.category else 0 in disable_id:
                return
            elif thread.parent.id in disable_id:
                return
        elif thread.category.id if thread.category else 0 in disable_id:
            return
        # NotNormal
        if thread.guild.id == 1541248982712328287:
            roles = [
                1541426163682119700
            ]
            mes = await thread.send("ﾎﾊﾞｷﾞ")
            await asyncio.sleep(1)
            await mes.edit(content=" ".join([f"<@&{i}>" for i in roles]))
            await asyncio.sleep(0.5)
            await mes.edit(content="ﾁｮﾜﾖ!")
        # VRC
        if thread.guild.id == 1550101681730232320:
            roles = [
                1550527372736987237
            ]
            mes = await thread.send("ﾎﾊﾞｷﾞ")
            await asyncio.sleep(1)
            await mes.edit(content=" ".join([f"<@&{i}>" for i in roles]))
            await asyncio.sleep(0.5)
            await mes.edit(content="ﾁｮﾜﾖ!")

    @app_commands.command(name="再招待", description="新しいユーザーをスレッドに参加させます。")
    @app_commands.guilds(1541248982712328287, 1550101681730232320)
    async def re_invite(self, interaction:discord.Interaction):
        if isinstance(interaction.channel, discord.Thread):
            if interaction.channel.owner.id == interaction.user.id or interaction.user.guild_permissions.pin_messages:
                await interaction.response.defer(ephemeral=True)
                # NotNormal
                if interaction.guild.id == 1541248982712328287:
                    roles = [
                        1541426163682119700
                    ]
                    mes = await interaction.channel.send("ﾎﾊﾞｷﾞ")
                    await asyncio.sleep(1)
                    await mes.edit(content=" ".join([f"<@&{i}>" for i in roles]))
                    await asyncio.sleep(0.5)
                    await mes.edit(content="ﾁｮﾜﾖ!")
                    await interaction.followup.send(
                        content="招待しました。",
                        ephemeral=True
                    )
                # VRC
                if interaction.guild.id == 1550101681730232320:
                    roles = [
                        1550527372736987237
                    ]
                    mes = await interaction.channel.send("ﾎﾊﾞｷﾞ")
                    await asyncio.sleep(1)
                    await mes.edit(content=" ".join([f"<@&{i}>" for i in roles]))
                    await asyncio.sleep(0.5)
                    await mes.edit(content="ﾁｮﾜﾖ!")
                    await interaction.followup.send(
                        content="招待しました。",
                        ephemeral=True
                    )
            else:
                await interaction.response.send_message(content="スレ主または権限が無いので使用できません。", ephemeral=True)
        else:
            await interaction.response.send_message(content="ここはスレじゃないです。", ephemeral=True)

async def setup(bot):
    await bot.add_cog(ThreadCog(bot))
