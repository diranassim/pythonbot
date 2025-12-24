import discord
import random

TARGET_USER_ID =  1234567890 # <-- Mets l'ID ici

MESSAGES = [
    "Salut",
    "Comment tu vas? ",
    " Je comprends je suis juste un automatisme après tout",
    "J’ai vu ton message 👀",
    "T’es chaud aujourd’hui 🔥",
    "Haha bien vu 😁",
    "Monstre",
    "Pas mal ça 👌"
]

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot connecté en tant que {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.author.id == TARGET_USER_ID:
        response = random.choice(MESSAGES)
        await message.channel.send(response)

client.run("enter_bot_token_here")
