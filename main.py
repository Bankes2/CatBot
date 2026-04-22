import time
from operator import truediv

import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import asyncio
import random
import webserver

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
favorite_person = ''
cooldown = False

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print('ready meow')

@bot.event
async def on_member_join(member):
    await member.send(f'Meow Meow {member.name}, you bitch!')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "opens fridge" in message.content.lower():
        await message.channel.send('MEOW MEOW, GIVE ME CHEESE')

    if "i am" in message.content.lower():
        await message.channel.send(f'Hello {message.content.lower().removeprefix('i am ')}, I am a fat fucking cat')

    if bot.user in message.mentions:
        await message.channel.send("https://tenor.com/view/who-pinged-me-ping-discord-up-opening-door-gif-20065356")

    await bot.process_commands(message)

@bot.event
async def on_message_delete(message):
    async for entry in message.guild.audit_logs(limit=1, action=discord.AuditLogAction.message_delete):
        if entry.target.id == message.author.id:
            deleter = entry.user
            await message.channel.send(
                f'I saw what you deleted {deleter.mention}, meow'
            )
            return

@bot.command()
async def poll(ctx, *, question):
    await ctx.channel.send('Meow, I have a question')
    embed = discord.Embed(title='Poll', color=discord.Color.green(), description=question)
    poll_message = await ctx.send(embed=embed)
    await poll_message.add_reaction("👍")
    await poll_message.add_reaction("👎")

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.mention}, I am a {ctx.bot.user.name} named Ember who LOVES cheese!')


@bot.command()
async def givecheese(ctx):
    global favorite_person
    global cooldown
    chance = random.randint(1, 10)
    if not cooldown:
        if chance == 1:
            await ctx.send('<:kreygasm:794746787050160149> I LOVE CHEESE!')
        else:
            await ctx.send(f'Thanks for the cheese {ctx.author.mention}, you\'re now my favorite, meow')
        cooldown = True
        favorite_person = ctx.author.mention
        await asyncio.sleep(30)
        cooldown = False
    else:
        await ctx.send(f'I\'m not hungry yet 😾')

@bot.command()
async def favorite(ctx):
    global favorite_person
    await ctx.send(f'Meow my favorite person is {favorite_person}')

@bot.command()
async def leaderboard(ctx):
    await ctx.send(f'Hello {ctx.author.mention}, I am a {ctx.bot.user.name} named Ember who LOVES cheese!')


webserver.keep_alive()
bot.run(token, log_handler=handler, log_level=logging.DEBUG)