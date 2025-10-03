import discord
from discord.ext import commands
from Modelo import IA
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def Saludo(ctx):
    await ctx.send(f"hola {ctx.author.mention} bienvenido!!")

@bot.command()
async def sum(ctx, numero1:int, numero2:int):
    await ctx.send(f"La suma es: {numero1 + numero2}")

@bot.command()
async def recibir(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{file_name}")
            await ctx.send(IA (model = "keras_model.h5", labels = "labels.txt", imagen = f"{file_name}"))
    else:
        await ctx.send("¡¡No me mandaste la imagen!!")

