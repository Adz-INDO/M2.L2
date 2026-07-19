import discord
from discord.ext import commands
import random
import os
import requests


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')

@bot.command()
async def meme(ctx):
    image_name = random.choice(os.listdir('images')) # mengambil nama file secara random pada list folder : images ()

    with open(f'images/{image_name}', 'rb') as f:
        # Mari simpan file perpustakaan/library Discord yang dikonversi dalam variabel ini!
        picture = discord.File(f)
   # Kita kemudian dapat mengirim file ini sebagai tolok ukur!
    await ctx.send(file=picture)

@bot.command()
async def catMeme(ctx):
    image_name = random.choice(os.listdir('imagesCat')) # mengambil nama file secara random pada list folder : catMeme ()

    with open(f'imagesCat/{image_name}', 'rb') as f:

        picture = discord.File(f)

    await ctx.send(file=picture)

@bot.command()
async def halo(ctx):

    await ctx.send("""
                    Halooo !
                   Selamat datang di bot~INFO

                   jalankan ' /jenis_sampah ' >>> untuk mempelajari jenis-jenis sampah
                   """)




@bot.command()
async def jenis_sampah(ctx):
    
    with open('jenisSampah.txt', 'r', encoding = 'utf-8') as f :

        await ctx.send(f.read())


@bot.command()
async def contoh_random(ctx) :

    gambar = random.choice(os.listdir('images')) 
 
    with open(f'images/{gambar}', 'rb') as f:

        picture = discord.File(f)

    await ctx.send(file=picture)




bot.run('token'))
