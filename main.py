import discord
from discord.ext import commands
import os
from model import get_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)
IMAGE_DIR = "images"
os.makedirs(IMAGE_DIR,exist_ok=True)#klasör yoksa oluştur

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
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_path = os.path.join(IMAGE_DIR ,file_name)
            await attachment.save(file_path)
            await ctx.send(f'{file_name} Görseliniz Başarılı bir şekilde kaydolmuştur')
            class_name , Skor = get_class(image=file_path)
            await ctx.send(f'görselinizin Sınıfı {class_name}, Tahmin Skoru: {Skor}')

    else:
        await ctx.send(f'Görsel Yüklenemedi')

bot.run("MTQzODk1NDMyMjE1ODI4ODk2Ng.GqN_0s.AQ-AyeBU0dBIBRUS_q7EnNFDaXjPgzRGSv9N4Y")