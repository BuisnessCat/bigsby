import discord 
from discord.ext import commands
from discord import app_commands
import listener
import asyncio
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('BOT_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True
intents.members = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f"Bot {bot.user.name} is running..")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    if "привит" in message.content:
        await message.channel.send("привит")
    
    await bot.process_commands(message)

@bot.command()
async def listen(ctx):
    if ctx.author.voice is None:
        await ctx.send("Ты не в голосовом канале!")
        return
    
    channel = ctx.author.voice.channel
    await channel.connect()
    await ctx.reply(f"Слушаю канал {channel.name}")
    asyncio.create_task(listener.listen_and_send(bot, ctx))
 
@bot.command()
async def stop(ctx):
    if ctx.voice_client is None:
        await ctx.send("Я не подключён ни к какому каналу!")
        return
    
    await ctx.voice_client.disconnect()
    await ctx.send(f"Поки канал {ctx.author.voice.channel.name}")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)





















