import logging
import discord
from discord.ext import commands
import random
import urllib.parse
from googletrans import Translator
import secrets
import string
import asyncio

translator = Translator()

logging.basicConfig(level=logging.WARNING)

intents = discord.Intents.all()
intents.message_content = True
bot = commands.Bot(command_prefix='.', intents=intents)


@bot.event
async def on_ready():
    print("Bot has been initialized!")
    
@bot.command(name='shutdown')
async def shutdown(ctx):
    await ctx.send("Shutting down")
    await bot.close()
    
    
@bot.command()
async def its_me(ctx:commands.Context):
    name = ctx.author.display_name
    await ctx.send(f"Oi {name}, é um prazer falar com você!")
    
    
@bot.command(name='clear')
@commands.has_permissions(manage_messages=True) 
async def clear(ctx: commands.Context):
    
    deleted = await ctx.channel.purge(limit=100) #type: ignore
    await ctx.send(f"Deletei {len(deleted)} mensagem(s)!")

@bot.command()
async def pomodoro(ctx: commands.Context, minutos: int = 2):
    await ctx.send(f"Se concentre por {minutos} minutos.")
    await asyncio.sleep(minutos * 60)
    await ctx.send(f"O tempo acabou {ctx.author.display_name}, descanse")


@bot.command()
async def google(ctx: commands.Context, *, query: str):
    encoded = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded}"
    await ctx.send(f"Pesquisa feita: {url}")
    

@bot.command()
async def translate(ctx: commands.Context, lang: str, *, text: str):
    translation = await translator.translate(text, dest=lang) 
    await ctx.send(f"Tradução ({lang}): {translation.text}")


@bot.command(name='latency', help='bot latency')
async def ping(ctx: commands.Context):
    latency = round(bot.latency * 1000)
    await ctx.send(f"latência = {latency}")
    
    
@bot.command()
async def magic8(ctx):
    responses = ["Sim", "Não", "Talvez", "Definitivamente", "Pergunte de novo depois"]
    await ctx.send(f"{random.choice(responses)}") 


@bot.command()
async def password(ctx: commands.Context, length: int = 10):
    characters = string.ascii_letters + string.digits + string.punctuation
    pwd = ''.join(secrets.choice(characters) for _ in range(length))
    await ctx.author.send(f"Senha gerada: {pwd}")
    

bot.run("")