import discord
from discord.ext import commands
import asyncio
import datetime

TOKEN = "enter_bot_token_here"
USER_ID =  "userid"  # utilisateur ciblé
DELAY = 180   # secondes avant déconnexion

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

disconnect_tasks = {}

@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user}")

@bot.event
async def on_voice_state_update(member, before, after):
    if member.id != USER_ID:
        return

    if not before.self_deaf and after.self_deaf:
        print(f"{member} a activé la sourdine casque")

        task = disconnect_tasks.pop(member.id, None)
        if task:
            task.cancel()

        async def disconnect_later():
            await asyncio.sleep(DELAY)
            if member.voice and member.voice.self_deaf:
                try:
                    await member.move_to(None)
                    print(f"{member} déconnecté (sourdine > {DELAY}s)")
                except discord.Forbidden:
                    print("Permission insuffisante")
                except Exception as e:
                    print(f" Erreur : {e}")

        disconnect_tasks[member.id] = asyncio.create_task(disconnect_later())

    if before.self_deaf and not after.self_deaf:
        print(f"{member} a retiré la sourdine casque")

        task = disconnect_tasks.pop(member.id, None)
        if task:
            task.cancel()

    if before.channel and not after.channel:
        task = disconnect_tasks.pop(member.id, None)
        if task:
            task.cancel()


bot.run(TOKEN)