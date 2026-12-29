from datetime import datetime

import discord
from discord import ButtonStyle, Interaction, app_commands
from discord.ext import commands
from discord.ui import Button, View, button

from config import config
from database import User, session


class O_Oubo(View):
    def __init__(self, bot: commands.Bot):
        super().__init__(timeout=None)
        self.bot = bot

    @button(label="応募", style=ButtonStyle.success, custom_id="o_oubo_button")
    async def o_oubo_button(self, interaction: Interaction, button: Button):
        userdb = session.query(User).filter_by(userid=interaction.user.id).first()
        if not userdb:
            userdb = User(userid=interaction.user.id, username=interaction.user.name, displayname=interaction.user.display_name)
            session.add(userdb)
            session.commit()
            session.refresh(userdb)
        elif userdb.tyuusennoubo is True:
            await interaction.response.send_message("すでに応募済みです!\n当選発表までお待ちください!", ephemeral=True)
            return
        userdb.tyuusennoubo = True
        session.commit()
        oubosyaitirann_ch = await self.bot.fetch_channel(config.channels.bot_test_oubosyaitirann)
        await oubosyaitirann_ch.send(f"{interaction.guild.name}の{interaction.user.display_name}さんが抽選応募しました!\n```{interaction.guild.name}-<@{interaction.user.id}>```")
        await interaction.response.send_message("抽選応募が完了しました!\n当選発表までお待ちください!", ephemeral=True)

    @button(label="終了", style=ButtonStyle.danger, custom_id="o_oubo_end_button")
    async def o_oubo_end_button(self, interaction: Interaction, button: Button):
        if interaction.user.id != config.syunngiku_id:
            await interaction.response.send_message("このボタンは管理者専用です!", ephemeral=True)
            return
        await interaction.message.edit(view=None)
        await interaction.response.send_message("受付を終了しました!\n当選発表まで今しばらくお待ちください!")


class Otosidama(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener("on_message")
    async def on_message(self, message: discord.Message):
        if message.author.bot:
            return
        elif message.author.id != config.syunngiku_id:
            return
        elif message.content.startswith("!otosidama") and message.channel.id == config.channels.bot_test_otosidama:
            description = message.content.replace("!otosidama", "").strip()
            sendch = self.bot.get_channel(config.channels.ryokuousyoku_osirase)
            sendch2 = self.bot.get_channel(config.channels.syunngikusityousya_osirase)
        elif message.content.startswith("!ryokuousyoku") and message.channel.id == config.channels.bot_test_otosidama:
            description = message.content.replace("!ryokuousyoku", "").strip()
            sendch = self.bot.get_channel(config.channels.ryokuousyoku_osirase)
        elif message.content.startswith("!syunngikusityousya") and message.channel.id == config.channels.bot_test_otosidama:
            description = message.content.replace("!syunngikusityousya", "").strip()
            sendch = self.bot.get_channel(config.channels.syunngikusityousya_osirase)
        else:
            return
        otosidama_embed = discord.Embed(
            description=description.replace("\\n", "\n"),
            color=discord.Color.green(),
            timestamp=datetime.now()
        )
        view = O_Oubo(self.bot)
        await sendch.send(embed=otosidama_embed, view=view)
        if sendch2:
            await sendch2.send(embed=otosidama_embed, view=view)

    @app_commands.command(name="present-db-reset", description="【運営】データベースの抽選応募情報をリセットします。")
    async def present_db_reset(self, interaction: Interaction):
        if interaction.user.id != config.syunngiku_id:
            await interaction.response.send_message("このコマンドは管理者専用です!", ephemeral=True)
            return
        users = session.query(User).filter_by(tyuusennoubo=True).all()
        for user in users:
            user.tyuusennoubo = False
        session.commit()
        await interaction.response.send_message("データベースの抽選応募情報をリセットしました。", ephemeral=True)


async def setup(bot: commands.Bot):
    await bot.add_cog(Otosidama(bot))
    bot.add_view(O_Oubo(bot))
