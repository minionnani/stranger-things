import discord , os , random, requests
from discord.ext import commands

# Configuración de intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
# Prefijo de comandos
bot = commands.Bot(command_prefix="!", intents=intents)
# Evento cuando el bot se conecta
@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")

@bot.command()
async def serie(ctx):
    await ctx.send("Stranger Things trata sobre un grupo de amigos en el pueblo de Hawkins que descubren experimentos secretos y una dimensión paralela llamada Upside Down.")
@bot.command()
async def demogorgon(ctx):
    await ctx.send("El Demogorgon es una criatura del Upside Down que puede viajar entre dimensiones.")

@bot.command()
async def vecna(ctx):
    await ctx.send("Vecna es uno de los villanos más poderosos del Upside Down y aparece principalmente en la temporada 4.")

@bot.command()
async def mindflayer(ctx):
    await ctx.send("El Mind Flayer es una entidad gigantesca que controla criaturas del Upside Down.")

@bot.command()
async def eleven(ctx):
    await ctx.send("Eleven es una niña con poderes telequinéticos que escapó de un laboratorio secreto y ayuda a sus amigos a luchar contra las criaturas del Upside Down.")
@bot.command()
async def mike(ctx):
    await ctx.send("Mike Wheeler es uno de los líderes del grupo de amigos y es muy valiente. Siempre intenta proteger a sus amigos y ayudar a Eleven.")

@bot.command()
async def dustin(ctx):
    await ctx.send("Dustin Henderson es uno de los amigos más inteligentes y divertidos del grupo. Le encanta la ciencia y resolver problemas.")

@bot.command()
async def lucas(ctx):
    await ctx.send("Lucas Sinclair es un amigo muy valiente y siempre está listo para defender a su grupo cuando aparece un peligro.")

@bot.command()
async def max(ctx):
    await ctx.send("Max Mayfield es una chica muy valiente que se une al grupo en temporadas posteriores y se convierte en una gran amiga.")

@bot.command()
async def hopper(ctx):
    await ctx.send("Jim Hopper es el jefe de policía de Hawkins y protege al pueblo de los peligros del Upside Down.")

@bot.command()
async def hawkins(ctx):
    await ctx.send("Hawkins es el pequeño pueblo donde ocurre la historia y donde empiezan los misteriosos sucesos.")

@bot.command()
async def laboratorio(ctx):
    await ctx.send("El Hawkins National Laboratory es un laboratorio secreto donde realizan experimentos con poderes y dimensiones.")

@bot.command()
async def upsidedown(ctx):
    await ctx.send("El Upside Down es una dimensión paralela oscura llena de criaturas peligrosas.")

@bot.command()
async def starcourt(ctx):
    await ctx.send("Starcourt Mall es un centro comercial importante donde ocurren eventos clave en la temporada 3.")


bot.run("")
