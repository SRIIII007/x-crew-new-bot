import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# Run the bot instance
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("TOKEN")
bot.run("MTUyNDAxNDk0MjU5OTExODg4OA.GJWt3j.JphX67SypPE-7UMr1qN_iU7d8ccMrGjdZkwOIM")
print(repr(TOKEN))
