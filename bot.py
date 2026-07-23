import os
import random
import discord
from discord import app_commands

class MyClient(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

client = MyClient()

@client.tree.command(name="dice", description="ارمي النرد 🎲")
async def dice(interaction: discord.Interaction):
    number = random.randint(1, 6)
    await interaction.response.send_message(f"🎲 النتيجة: **{number}**")

client.run(os.getenv("DISCORD_TOKEN"))
