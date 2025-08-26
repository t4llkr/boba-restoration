# -*- coding: utf-8 -*-

# встроенные модули
import asyncio
import base64
import binascii
from datetime import datetime
import glob
import json
import os
import random
import re
import sqlite3
from sqlite3 import Error
import string
import time
import zipfile

# устанавливаемые модули
import aiohttp
from bs4 import BeautifulSoup as bs
import discord
from discord.ext import commands, tasks
from discord.utils import get
from fake_useragent import UserAgent
from mutagen.mp3 import MP3
from PIL import Image, ImageDraw, ImageFont 
import requests
import yt_dlp

global db
db = sqlite3.connect('dbimport/descs.sqlite', check_same_thread=False)
global sql
sql = db.cursor()

intents = discord.Intents.all()
intents.message_content = True
bot = commands.Bot(command_prefix='xx', help_command=None, intents=intents)

def multiple_replace(target_str, replace_values):
    for i, j in replace_values.items():
        target_str = target_str.replace(i, j)
    return target_str

def log(author, info):
    with open('log.txt', 'a', encoding='utf-8') as file:
        file.write(str(datetime.now()) + ' ' + str(author) + ' ' + info + '\n')

objectscount = 0
statusquotes = ['я боба из бреда', 'година поноса', 'xxscotland']
objects = ["VIBRATORS", "DILDOS", "PENS", "PENCILS", "COINS", "PEBBLES", "BROOMSTICK HANDLE", "FISHING ROD HANDLE", "UMBRELLA HANDLE", "TOOTHBRUSH HANDLE", "HOCKEY STICK HANDLE", "FINGERS", "SMALL GLASS JAR", "TESTTUBE", "SCREWDRIVER HANDLE", "STIFF COCKS", "CIGAR", "BANANA"]
@tasks.loop(seconds=5.0)
async def objectsloop():
    global objectscount, objects
    await bot.change_presence(activity=discord.Game(f"{objects[objectscount]} | cutt.ly/feedmejohn"))
    objectscount += 1
    objectscount = objectscount % len(objects)

@bot.event
async def on_ready():
    #DiscordComponents(bot)
    print("Booba is online again!")
    #await bot.change_presence(activity=discord.Game('xxhelp | cutt.ly/feedmejohn'))
    await bot.wait_until_ready()
    objectsloop.start()

# -- ХЕЛП --
randomcommands =     '''**help** - отображение этой шняги
                        
                        **bash** - рандомная цитата из башорга. есть поиск по шаблону "xxbash [номерцитаты]"
                        **day** - какой сегодня праздник
                        **dice [грани]** - бросание кубика. по шаблону "xxdice [кубики]d[грани]" можно кинуть несколько
                        **fag** - гадает на числах, пидор ли ты. нечёт - пидор, чёт - ~~хуесос~~натурал
                        **oldg** - рандомная игра из сайта old-games
                        **roll** - старая двачерская забава
                        **wordle** - собсна вордл. привязки к дням и таблиц рекордов нет, сиди кайфуй'''
randomcommandscont = '''**bible** - рандомная строчка из очень стильного аниме. есть поиск
                        **lolsport** - рандомная карта из трекмании от чела, запилившего больше 13 тысяч мап. есть поиск
                        **ploh** - гифки когда насрал
                        **sad** - гифки когда на раёне иде дожжь
                        **scotland** - форевер'''
topcommands =        '''**bop** - танчуем танчуем танчуем танчуем танчуем танчуем
                        **s [звук]** - саундпад местного разлива с сотней звуков. их список в "xxs list"
                        **stop** - выбросить бобу из войса ибо заебал орать
                        **p** - актуальная ссылка на доступ к файлопомойке'''
musiccommands =      '''*для контекста: под "радио" подразумевается локальная радиостанция "ZaaparkWave". другие радиостанции боба (пока) не поддерживает.*
                        *послушать радио вне бота можно здесь: https://zaaparkwave.radio12345.com/*
                        **rc** - транслировать радио в войсе
                        **rh** - список 10 отыгранных ранее в радио треков
                        **rnp** - инфа о том, что сейчас играет в радио
                        **rskip** - голосование за скип трека, если выпало говно
                        **stop** - выбросить бобу из войса
                        ещё тут скоро будут команды для прослушивания музыки из ютаба, но оно пока в разработке. стей тьюнд.'''
helpcategories = ["рандом", "рандом 2", "самое используемое", "музыка/радио"]
helplist = [randomcommands, randomcommandscont, topcommands, musiccommands]

@bot.command()
async def help(ctx):
    page = 0
    class HelpNavButtons(discord.ui.View):
        @discord.ui.button(label="<<", row=0, style=discord.ButtonStyle.primary)
        async def first_button_callback(self, interaction, button):
            nonlocal page
            page -= 1
            page = page % len(helplist)
            embed = discord.Embed(title=f"ХЕЛПА ({helpcategories[page]})", description=helplist[page], color=discord.Color.random())
            await interaction.response.edit_message(embed=embed)
        @discord.ui.button(label=">>", row=0, style=discord.ButtonStyle.primary)
        async def second_button_callback(self, interaction, button):
            nonlocal page
            page +=1 
            page = page % len(helplist)
            embed = discord.Embed(title=f"ХЕЛПА ({helpcategories[page]})", description=helplist[page], color=discord.Color.random())
            await interaction.response.edit_message(embed=embed)
    helpquotes = ["нуууу этаааа", "а сичас ты узнаеш чёта новае", "внимание\n\nпенис", "ёкарный бабай жми", "разраб еблан, зачем эта надпись?", "хелпа ща буит, только тыкни", "PRESS START"]
    startembed = discord.Embed(description=random.choice(helpquotes), color=discord.Color.random())
    await ctx.send(embed=startembed, view=HelpNavButtons())

# -- 
@bot.command(aliases=['p', 'link'])
async def pomoika(ctx):
    with open('zrok_out.txt') as f:
        file = f.read()
        link = re.search("https:(.*).io", file).group(0)
        await ctx.send(link)

# -- РАНДОМ --
@bot.command(pass_context=True, aliases=['fag'])
async def faggot(ctx):
    author = str(ctx.message.author)
    a = random.randint(1, 1000000)
    #a = 111111
    gets = ["", " двойной", " тройной", " четверной", " пятерной"]
    equalcounter = 0
    for i in range(len(str(a))-2, -1, -1):
        if str(a)[i] == str(a)[i + 1]:
            equalcounter += 1
        else:
            break
    if equalcounter in range (0, 5) and a%2 == 1:
        await ctx.send(f"{a}\nты{gets[equalcounter]} пидор")
        log(author, f'fag {a} pdr')
    elif equalcounter == 5 and a%2 == 1:
        await ctx.send(f"{a}\nты самый гейский гей бля динахуй")
        log(author, f'fag {a} abs_pdr')
    elif a%2 == 0:
        await ctx.send(f"{a}\nты натурал, поздравляю")
        log(author, f'fag {a} gtr')
    elif a == 69420:
        await ctx.send(f"{a}\n**n i c e**")
        log(author, f'fag {a} NICE')

@bot.command(aliases=['joke', 'nuzh'])
async def rzhu(ctx):
    author = str(ctx.message.author)
    fch = sql.execute(f"SELECT * FROM rzhu ORDER BY RANDOM() LIMIT 1").fetchone()[0]
    filename = random.choice(glob.glob("rzhu//" + str(random.randint(0, 18)) + '.mp3'))
    f = discord.File(filename, filename=None, spoiler=False)
    await ctx.reply(fch, file=f, mention_author=False)
    log(author, 'rzhu')

@bot.command(pass_context=True, aliases=['bashorg', 'quote'])
async def bash(ctx, *args):
    author = str(ctx.message.author)
    quote = ' '.join(args)
    quote_text = '#{}'.format(quote)
    if len(quote_text) > 1:
        cursor = sql.execute(f"SELECT * FROM bashquotes WHERE num = '{quote_text}'").fetchone()
        if not cursor:
            await ctx.reply('Цитаты с таким номером не существует. Попробуй ещё раз.')
        else:
            embed = discord.Embed(title=cursor[0], color=0x859900)
            embed.add_field(name=cursor[1], value=cursor[2], inline=False)
            await ctx.reply(embed=embed, mention_author=True)
            log(author, 'bash searched ' + cursor[0])
    elif len(quote_text) == 1:
        cursor = sql.execute(f"SELECT * FROM bashquotes ORDER BY RANDOM() LIMIT 1").fetchone()
        embed = discord.Embed(title=cursor[0], color=0x859900)
        embed.add_field(name=cursor[1], value=cursor[2], inline=False)
        await ctx.reply(embed=embed, mention_author=True)
        log(author, 'bash random ' + cursor[0])

@bot.command()
async def roll(ctx):
    author = str(ctx.message.author)
    message_id = ctx.message.id
    await ctx.reply(message_id, mention_author=False)
    log(author, 'roll ' + str(message_id))

@bot.command(aliases=['d'])
async def dice(ctx, message):
    author = str(ctx.message.author)
    mult = 0
    multisalpha = False
    if 'd' in message:
        divide = message.split('d')
        if divide[0] != '':
            mult = int(divide[0])
            if mult > 100:
                await ctx.reply('Самый умный тут чтоле?')
                log(author, 'dice toomanydices')
            elif mult == 0:
                await ctx.reply('Опа\nа нету ничего')
                log(author, 'dice zerodices')
            else:
                dicesum = 0
                multstr = ''
                for i in range(0, mult):
                    r = random.randint(1, int(divide[1]))
                    multstr = multstr + str(r) + '  '
                    dicesum += r
                await ctx.reply('Выпавшее число на ' + str(mult)+' костях из '+str(divide[1])+' граней:\n🎲\t**'+ multstr + '**\nСумма: '+str(dicesum))
                log(author, f'dice ({str(mult)}) to {str(divide[1])}, result: {multstr.replace("  ", " ")}; (sum: {dicesum})')
        else:
            diap = random.randint(1, int(divide[1]))
            await ctx.reply('Выпавшее число на кости из ' + str(divide[1]) + ' граней:\n' + '🎲 **' + str(diap) + '**')
            log(author, f'dice to {str(divide[1])}, result: {diap}')
    elif len(message) > 10:
        await ctx.reply('MemoryError: stack overflow (status code: 0x00p0sh3ln4hu1)')
        log(author, 'dice overflow')
    elif message.startswith("-"):
        await ctx.reply('ты алису в зазеркалье тут не устраивай, ок?')
        log(author, 'dice minus_error')
    elif message == '0':
        await ctx.reply('ты как кость без граней себе представляешь, умник?')
        log(author, 'dice 0')
    elif message == '1':
        await ctx.reply('Выпавшее число на кости из 1 грани:\n🎲 **1**\nА чего ты ещё ожидал?')
        log(author, 'dice 1')
    else:
        diap = random.randint(1, int(message))
        await ctx.reply('Выпавшее число на кости из ' + str(message) + ' граней:\n' + '🎲 **' + str(diap) + '**')
        log(author, f'dice to {message}, result: {diap}')

@bot.command(aliases=['good', 'goode'])
async def harosh(ctx):
    message = ctx.message
    #await message.delete()
    gifs = ['https://tenor.com/btTGS.gif',
            'https://tenor.com/bChYx.gif',
            'https://tenor.com/bFKuf.gif',
            'https://tenor.com/bxDqx.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875734953000841246/myod.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875735512558751775/kharosh1.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/876514921825837096/ezgif-4-4401540c0e.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/878348872274051112/Shirayo-kharosh.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/878576395930972160/woods_kharosh.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/879775724653936710/ezgif_com-gif-maker-3.gif',
            'https://tenor.com/view/useless-mouth-disappear-%D1%8E%D0%B7%D1%8F-gif-21282558',
            'https://cdn.discordapp.com/attachments/806477880305254413/880027396835799050/12313.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880029632085250068/ochen_ponravilos.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880029652981252116/tenor_4.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880056640886427718/kharosh_gif.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880056654895382578/neplokh.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880056669210542090/Kharosh_Shorakh.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880056670036828160/Kharosh2.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/878357269664907315/kharosh_nifedov.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/948284084294135828/okhuennaya_tema.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/948284086567444560/kharosh3.gif',
            'https://cdn.discordapp.com/attachments/692430796031655988/951088091861512252/ezgif.com-gif-maker.gif']
    strs = ['{}'.format(message.author.mention) + ' одобряет', '{}'.format(ctx.message.author.mention) + ' выражает респект', 'пиздато. по крайней мере, для ' + '{}'.format(ctx.message.author.mention) + ' точно', '{}'.format(message.author.mention) + ' лайк зис']
    embed = discord.Embed(description=random.choice(strs))
    embed.set_image(url=random.choice(gifs))
    await ctx.send(random.choice(gifs))

@bot.command(aliases=['bad', 'nasral'])
async def ploh(ctx):
    #await message.delete()
    gifs = ['https://tenor.com/bzw51.gif',
            'https://tenor.com/bGVhT.gif',
            'https://tenor.com/bxEAU.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875735518460125224/you_just_posted_cringe.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875734913431785493/20210102_120156.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/876514848224194630/b694d7741b22ef41346051552194d1ac.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/877643677240029224/Nopers.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/878348887365124106/grustnytomasshelbi.gif', 
            'https://cdn.discordapp.com/attachments/875721175643340860/879775742802677850/woods_plokh.gif',
            'https://tenor.com/view/uselessmouth-%D1%8E%D0%B7%D1%8F-gif-21091770',
            'https://cdn.discordapp.com/attachments/806477880305254413/880027693029142578/cringe.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880029651299340308/poshyol_nakhuy.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/889247201149214780/eto_pizdets_blya.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/948284083467866122/1643614983241.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/948284085099458640/nadristal-yakuza.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/948284087230165102/kotenok_yyaauauauae.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/976957339980660747/nas_rano.gif',
            'https://cdn.discordapp.com/attachments/692430796031655988/1022979044893011988/z0r-de_4401.gif']
    await ctx.send(random.choice(gifs))

@bot.command(aliases=['dance'])
async def bop(ctx):
    #await message.delete()
    gifs = ['https://tenor.com/view/morgenshtern-slava-marlow-%D0%BC%D0%BE%D1%80%D0%B3%D0%B5%D0%BD%D1%88%D1%82%D0%B5%D1%80%D0%BD-%D1%81%D0%BB%D0%B0%D0%B2%D0%B0-%D1%81%D0%BB%D0%B0%D0%B2%D0%B0%D0%BC%D0%B5%D1%80%D0%BB%D0%BE%D1%83-gif-19407396',
            'https://tenor.com/view/flex-dance-dancing-dances-party-gif-14012855',
            'https://tenor.com/view/frog-dance-dancing-frog-gif-15428202',
            'https://tenor.com/view/h%C3%A2m-frog-toad-frog-l%E1%BA%AFc-wiggle-gif-14557565',
            'https://tenor.com/view/dancing-dance-moves-grooves-lizard-gif-17757353',
            'https://media.discordapp.net/attachments/743186929926930585/802309090008498176/bkj.gif',
            'https://tenor.com/view/earthbound-gif-9657779',
            'https://tenor.com/view/katana-zero-dance-game-gif-14777010',
            'https://tenor.com/view/fat-guy-dance-gif-8760651',
            'https://tenor.com/view/w2d-widdly2diddly-party-hardy-lisa-the-painful-rpg-gif-19962510',
            'https://tenor.com/view/gachi-gachimuchi-karate-gif-13510787',
            'https://media.discordapp.net/attachments/868073702779129856/868156216889720882/gamaz-loop.gif',
            'https://media.discordapp.net/attachments/692430796031655988/810585432886083614/Improve_b176e9_5521872.gif',
            'https://tenor.com/view/turn-up-the-volume-turn-up-the-music-gif-20340548',
            'https://tenor.com/view/cat-meme-caramella-fight-dance-gif-18767519',
            'https://tenor.com/view/hot-line-miami-dance-dance-craze-crazy-wiggle-gif-8299617',
            'https://tenor.com/view/spiritus-shrimp-shrimp-rave-beer-seafood-gif-21993919',
            'https://cdn.discordapp.com/attachments/875721175643340860/875734928413851728/e322dc5.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875734940313088030/el-sonidito-miami.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875735133892771900/Fresko_dancing_1.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875735154914652210/retardbot_319959431_1593497902.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/875735376218718248/1589732957222.gif',
            'https://tenor.com/view/ozon-ozondance-ozonflex-ozon671-ozon671games-gif-24312830',
            'https://cdn.discordapp.com/attachments/875721175643340860/876515101044273162/sanya_shpigun_bass.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/876515065556238396/prorok_sanboy.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/876514905191223346/ezgif_com-video-to-gif_1.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/876514873637498981/dobro_ebashit_diko.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/876519187961491486/Untitled_8.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/876519116536688680/aaa2.gif',
            'https://tenor.com/view/%D0%BF%D0%B0%D0%BF%D0%B8%D1%87-gif-22047696',
            'https://cdn.discordapp.com/attachments/806477880305254413/878576982764441640/Na_igle.gif',
            'https://cdn.discordapp.com/attachments/875721175643340860/879775613236437022/khach-skin_fhNlkG5F_Fd1S.gif',
            'https://tenor.com/view/%D1%8E%D0%B7%D1%8F-%D1%8E%D0%B7%D1%8Fuselessmouth-uselessmouth-fapah-gif-22249422',
            'https://tenor.com/view/uselessmouth-%D1%8E%D0%BB%D1%8F-%D1%8E%D0%B7%D1%8F-gif-20438542',
            'https://tenor.com/view/e3-crazy-crazy-dance-crazy-person-%D1%8E%D0%B7%D1%8F-gif-14307212',
            'https://tenor.com/view/forsen-discosnake-forsen-bttv-dance-meme-gif-15992409',
            'https://cdn.discordapp.com/attachments/806477880305254413/880027423624822824/20200826_221934.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880027814429093898/Cucaracha.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880027981140082688/giphy.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880028002954670090/ebashit_2.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880028335181287434/Ian_Kevin_Curtis.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880056673551675432/PUDGE_DANCE.gif',
            'https://tenor.com/bqWmI.gif',
            'https://c.tenor.com/9xx5jJaHPpIAAAAd/fat-guy.gif',
            'https://cdn.discordapp.com/attachments/743186929926930585/942039139895881789/Untitled.gif',
            'https://cdn.discordapp.com/attachments/743186929926930585/942039998604140554/13ad74d1182df9d4.gif',
            'https://cdn.discordapp.com/attachments/743186929926930585/942039139895881789/Untitled.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/948284086210936853/tidzhoy.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/948284088123531284/file1.gif',
            'https://tenor.com/view/neonomi-gif-24971898',
            'https://tenor.com/view/christian-bale-american-psycho-walk-jam-gif-16732505',
            'https://tenor.com/view/parrot-party-gif-22113017',
            'https://tenor.com/view/mosh-pit-audience-going-wild-music-festival-gif-17442458',
            'https://tenor.com/view/disko-ebalo-disco-disco-ebalo-ebalo-%D0%B4%D0%B8%D1%81%D0%BA%D0%BE-gif-25079652',
            'https://tenor.com/view/maulgamer-celebration-dance-celebration-celebrating-celebrate-gif-22506461',
            'https://tenor.com/view/cat-breakdancing-cat-breakdance-girl-breakdance-cat-and-girl-breakdance-fast-gif-26174754',
            'https://media.discordapp.net/attachments/594817131015831572/623577450630348830/image0.gif',
            'https://media.discordapp.net/attachments/880060699487899681/952974430810816592/gif-speed-1.gif',
            'https://tenor.com/view/dance-russia-hard-bass-break-dance-windmill-gif-16269815',
            'https://tenor.com/view/genadiy-gorin-dance%D0%B3%D0%B5%D0%BD%D0%B0%D0%B4%D0%B8%D0%B9%D0%B3%D0%BE%D1%80%D0%B8%D0%BD%D1%82%D0%B0%D0%BD%D0%B5%D1%86-gif-15782483',
            'https://cdn.discordapp.com/attachments/806477880305254413/1014641240442142761/tol_dance.gif',
            'https://tenor.com/view/bomj-phonk-dance-flex-zxc-gif-23680999',
            'https://media.discordapp.net/attachments/806477880305254413/1049010335664853042/Serega_Pirat_shakal.gif',
            'https://media.discordapp.net/attachments/837071694379221043/1054000622447362079/image0.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/1077311419357347950/Vanomas_tantsuet.gif',
            'https://media.discordapp.net/attachments/743186929926930585/1077682725839978496/8mb.video-nsz-S8pp53eQ.gif',
            'https://tenor.com/view/worldbox-crab-rave-worldbox-crab-rave-worldbox-crab-gif-20670605',
            'https://cdn.discordapp.com/attachments/692430796031655988/969232291035496498/Rabochaya_2.gif',
            'https://media.discordapp.net/attachments/1014194450253221959/1087814556425928754/99db4eb96a1e0537.gif',
            'https://images-ext-2.discordapp.net/external/wJL7hxLCMD4RSZL3LrS09RcP4nq4LdPqtODPa5U67dU/https/media.tenor.com/3OoIthx4gxUAAAPo/fluke-fluke-husky.mp4',
            'https://images-ext-2.discordapp.net/external/7b280t9EmcPBk6ge3LQ2Wr2eT258gHkXabi3gQ5CUJc/https/media.tenor.com/PHMgPRO8D48AAAPo/5opka-%25D0%25BF%25D1%258F%25D1%2582%25D0%25B5%25D1%2580%25D0%25BA%25D0%25B0.mp4']
    await ctx.send(random.choice(gifs))

@bot.command()
async def sad(ctx):
    #await message.delete()
    gifs = ['https://tenor.com/view/sad-cat-lonely-upset-crying-gif-12536795',
            'https://tenor.com/view/crying-black-guy-meme-sad-gif-11746329',
            'https://tenor.com/view/%D1%8E%D0%B7%D1%8F-uselessmouth-smoke-cigar-omg-gif-17229012',
            'https://tenor.com/view/useless-mouth-%D1%8E%D0%B7%D1%8F-%D1%80%D0%B8%D1%87%D0%B0%D1%80%D0%B4%D1%87%D0%B8%D1%80%D0%BA%D0%B8%D0%BD-yuzya-richard-chirkin-gif-16784157',
            'https://cdn.discordapp.com/attachments/806477880305254413/880028013616582717/ezgif-1-312eed3779b1.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880028328763981854/Kiryu.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880029652335341599/Tobi_Maguayr_plachet.gif',
            'https://cdn.discordapp.com/attachments/806477880305254413/880058822918537236/1557656886_giphy1.gif']
    await ctx.send(random.choice(gifs))

@bot.command(aliases=['s'])
async def sound(ctx, *, arg):
    def snd_rnd(input, chance):
        return "sounds/"+input+str(random.randint(1,chance))+".mp3"
    author = str(ctx.message.author)
    input = str('{}'.format(arg))
    path = "sounds/"+input+".mp3"
    snd_chances = {'pig':4, 'boba':5, 'orehpasta':2, 'harosh':3, 'wolves':2}
    if input in snd_chances:
        path = snd_rnd(input, snd_chances[input])
    if input == "idinahui":
        ran = random.randint(0,100)
        if ran < 10:
            path = "sounds/"+input+"2.mp3"
        elif ran < 33:
            path = "sounds/"+input+"_rare.mp3"
    if input == "wolves":
        ranw = random.randint(0,10)
        nameend = "_rare" if ranw < 2 else ""
        print(str(ranw)+nameend)
        path = f"sounds/{input}{nameend}.mp3"
    if input == 'yobamda':
        await ctx.send('https://cdn.discordapp.com/attachments/692103061623013429/980940619683889232/yobamda.gif')
    if input == 'nasrano':
        input = 'nahezano'
        path = "sounds/"+input+".mp3"
    if os.path.isfile(path):
        #voice = get(self.bot.voice_clients, guild=ctx.guild)
        channel = ctx.author.voice.channel
        vc = await channel.connect()
        # vc.play(discord.FFmpegPCMAudio(executable="/usr/bin/ffmpeg", source=path))
        # параметр executable для линукса не нужен, если ffmpeg уже установлен в path
        source = await discord.FFmpegOpusAudio.from_probe(source=path, method='fallback')
        vc.play(source)
        soundlength = MP3(path).info.length
        await asyncio.sleep(soundlength)
        await vc.disconnect()
        log(author, 'sound ' + input)
    else:
        if input == "list":
            files = ""
            for file in sorted(os.listdir("sounds/")):
                head, tail = os.path.split("sounds/"+str(file))
                soundname = tail.split('.')[0]
                if soundname.endswith('_rare'):
                    continue
                if not soundname[-1].isdigit():
                    files=files+soundname+', '
                if soundname.endswith('1'):
                    files=files+soundname[:-1]+', '
            #[:-4] в строке ниже используется для очищения последнего файла с пустым именем
            await ctx.reply('Для воспроизведения юзай шаблон "xxs имязвука".\n**Список всех звуков:** \n' + files.strip()[:-4], mention_author=False)
        else:
            await ctx.reply('Долбоеб, такого звука нет', mention_author = True)

@bot.command()
async def stop(ctx):
    if (ctx.voice_client):
        await ctx.voice_client.disconnect()

@bot.command()
async def wordle(ctx):
    import random
    words = ["слива", "хамон","умора","донат","оммаж","аббат","аргон","боран","клоны","кегля","камео","аниме","дания","кегли","рокер","хуйня","крупа","карго","абвер","абзац","аборт","абрек","абрис","абхаз","абцуг","абшид","аваль","аванс","авгит","авгур","авеню","аверс","авизо","авлос","авось","аврал","авран","автол","автор","агава","агама","агент","агнат","агнец","агнцы","агора","аграф","агути","адепт","адити","адрес","адрон","адряс","ажгон","азарт","азиат","айван","аймак","айран","айрол","айсор","акажу","акант","аканф","акрил","аксис","аксон","актер","актив","актин","акула","акциз","акция","аларм","алгол","алеут","алиби","алкаш","алкил","аллах","аллея","аллод","аллюр","алмаз","алонж","алтей","алтын","алчба","алыча","альва","альфа","амбал","амбар","амбра","амбре","амвон","амеба","аминь","ампер","ампир","анаша","ангар","ангел","ангоб","анион","анкер","анонс","антей","антик","антре","анчар","аншеф","аорта","апекс","аплит","апноэ","апорт","апрош","арбуз","аргал","аргус","арден","ареал","арека","арена","ариец","аркан","армия","армюр","армяк","арсин","артос","архар","архей","архив","аршин","асана","аскер","аскет","аспид","астат","астма","астра","асцит","атака","атлас","атлет","атолл","атрий","аттик","аулос","афера","афина","афиша","ахеец","ахилл","ацтек","ашрам","аэроб","аэрон","бабай","бабка","бабье","багаж","багги","багер","багет","багор","багры","бадан","бадья","базар","базис","байга","байда","бакан","бакен","бакун","бакши","балда","балет","балка","балок","балык","бальи","банан","банда","банту","барак","баран","бареж","баржа","барий","барит","барич","бармы","барон","барыш","басма","баснь","басок","басон","бастр","батан","батат","батек","батог","батон","батуд","батут","батыр","бахта","бахус","бахча","бахши","бачки","бачок","башка","башли","башня","бегун","бедка","бедро","безик","бейка","бекар","бекас","бекон","белек","белец","белка","белое","белок","белый","белая","белье","беляк","беляш","бенди","бердо","берег","берет","берма","берце","бетон","биакс","бивак","бивни","бигус","бидон","бизон","билет","билль","билон","бином","бионт","биота","биржа","бирка","бирюк","бирюч","бисер","бистр","битва","битка","биток","битум","битый","битье","битюг","благо","блажь","бланк","блато","блеск","близь","блинт","блоха","блуза","блюдо","блюмс","блядь","бляха","бобер","бобик","бобок","богач","бодун","бодяк","бойцы","божба","божок","бозон","боинг","бойня","болид","болюс","бомба","бонза","бонмо","бонна","бонус","борат","бордо","борей","борец","борцы","борид","боров","борок","борть","босяк","ботва","ботик","бочаг","бочар","бочка","бочок","бояре","браво","брага","брада","брама","брань","брасс","бреве","брейк","бремя","брешь","бридж","брика","бриль","бритт","бровь","бронх","бронь","брошь","брыжи","брыла","брюки","брюхо","бубен","бубны","бубна","бубон","бугай","бугор","бугры","будка","будни","будра","будяк","бузун","букан","буква","букет","букле","букля","букол","булат","булга","булка","булла","бурак","буран","бурат","бурда","бурка","бурре","бурса","бурун","бурят","бутан","бутен","бутил","бутон","бутса","бутуз","буфер","буфет","бухло","бухта","быдло","былка","былое","былье","бытие","бытье","бычок","бьюик","бэнди","бювар","бювет","бюкса","вабик","вагон","вазон","вакат","вакса","вакуф","валах","валеж","валек","валер","валет","валец","валик","валка","валок","валуй","валух","вальс","ванна","ванта","вапор","варан","варна","варок","варяг","ватин","ватка","вафля","вахня","вахта","вдова","вебер","ведро","ведун","вежда","везир","вейка","векша","велик","велит","вельс","велюр","венгр","венед","венет","венец","венцы","венец","венцы","веник","вента","вепрь","верба","вервь","веред","верес","верея","верже","верфь","верша","весло","весна","весок","весть","ветвь","ветер","ветры","ветка","ветла","вечер","вешка","вещее","вещун","взбег","взвар","взвод","взвоз","вздор","вздох","взлет","взлом","взмах","взмет","взмыв","взнос","взрез","взрыв","взрыд","взыск","вивер","видео","видик","видок","визаж","визир","визит","вилка","вилла","вилок","винцо","виола","вираж","вирус","вирша","виски","висок","вития","виток","витье","вихор","вихры","вихрь","вишну","вклад","влага","вобла","вогул","водка","вожак","вождь","вожжа","возик","возка","возня","возок","война","вокал","волан","волга","волна","волок","волос","волох","волхв","вольт","вопль","ворог","ворон","ворот","ворох","ворье","вотум","вотяк","вошка","вояка","впуск","враки","враль","врата","время","вруша","вспых","всход","втора","вуаль","вчера","въезд","выбег","выбой","выбор","вывал","вывес","вывих","вывод","вывоз","выгар","выгиб","выгон","выгул","выдел","выдох","выдра","выдув","выезд","выжиг","выжим","вызов","вызол","выкат","выкол","выкос","выкуп","выкус","вылаз","вылет","вылов","вылом","вымах","вымол","вымор","вынос","выпад","выпал","выпар","выпас","выпек","выпор","выпот","вырез","выруб","высев","вытье","выход","вычет","вышаг","вышка","вьюга","вязка","вязок","вятич","вятка","гавот","гагат","гадес","газок","газон","гайка","галит","галка","галоп","галун","гамак","гамба","гамма","гамон","ганаш","ганец","ганцы","ганза","ганка","гараж","гарда","гарем","гарус","гаусс","гаучо","гачек","гашиш","гвалт","гевея","гейша","гелий","гемин","гемма","гений","геном","генри","геоид","герлс","герма","герой","гетит","гетра","гетто","гжель","гиады","гибка","гидра","гиена","гилея","гиляк","гинея","гипюр","гирло","гитан","гитов","гичка","глава","главк","гладь","глень","глина","глинт","глипт","глист","глубь","глушь","глыба","глясе","гмина","гнейс","гнида","гниль","гнусь","гобой","говно","говор","гогот","годик","годок","голем","голец","голик","голод","голос","голый","голая","голые","голыш","гольд","голье","гольф","голяк","гомон","гонец","гонцы","гонит","гонка","гонор","гопак","горал","горец","горцы","горец","горцы","горжа","горка","горло","горно","город","горох","горст","горюн","гость","граве","грамм","гранд","грант","грань","гребь","грежа","греза","грена","греча","грива","гридь","гриль","грипп","гроза","гросс","груда","грудь","грунт","груша","грыжа","гряда","грязь","гуава","гуано","гуашь","губан","губка","гугня","гудок","гужик","гузка","гузно","гулаг","гуляш","гумма","гумно","гумус","гуран","гурда","гурия","гусак","гусар","гусек","гусит","гусли","гуцул","гэпэу","гюрза","давка","дадан","дайна","дайра","далия","дамба","дамка","датив","дацан","дачка","дверь","дебай","дебет","дебил","дебит","дебош","дебрь","дебют","девиз","девка","девон","дегти","дедка","дедок","дежка","деизм","деист","декан","декор","дележ","делец","демон","демос","денди","денек","денье","дерба","дерби","дерен","дерма","дерть","десна","десть","детва","детка","дефис","джига","джинн","дзета","дзюдо","диана","диван","диета","дикий","дикая","дикие","дилен","дилер","дильс","динар","динас","динги","динод","диско","дихта","дичок","длань","длина","днище","донья","добор","добро","довод","догма","дождь","дожим","дозор","дойка","дойна","дойра","докер","домек","домен","домер","домик","домна","домок","домра","донец","донцы","донка","донна","донор","донос","донце","донья","дорка","досев","доска","досол","досуг","досыл","досье","дофин","доход","дочка","дошка","драга","драже","драйв","драка","драма","дрань","древо","дрейф","дрель","дрема","дробь","дрова","дрога","дрожь","дрозд","дрофа","друид","дрязг","дрянь","дубец","дубцы","дубка","дубль","дубок","дубье","дувал","дуван","дудак","дудка","дудук","дужка","дукат","дулеб","думец","думцы","думка","дунец","дунцы","дунит","дунст","дупло","дурак","дурни","дурка","дурра","дутар","дутик","дутыш","дутье","духан","душка","душок","дуэль","дщерь","дылда","дымка","дымок","дырка","дышло","дюбек","дюкер","дюшес","дядек","дядья","дятел","дятлы","евнух","еврей","егерь","егоза","ежиха","ежата","ездка","ездок","елина","емеля","емшан","ересь","ерник","есаул","ессей","ехида","жабка","жабра","жажда","жакан","жакет","жамка","жарка","жарок","жатва","жатка","жвало","жевок","желна","желоб","желть","желчь","жених","женка","жеода","жердь","жерех","жерло","жесть","жетон","живец","живцы","живое","живые","живот","живье","жиган","жидок","жизнь","жилет","жилец","жилка","жилое","жилье","жинка","жираф","жирок","жиряк","жисть","житие","житье","жменя","жмудь","жнива","жница","жокей","жопка","жрица","жулан","жулик","жулье","жупан","жупел","журка","жучка","жучок","забег","забой","забор","завал","завет","завод","завоз","завуч","загар","загиб","загон","загул","задел","задик","задок","задор","заеда","заезд","займы","зажим","зажин","зажор","зазор","зазыв","заика","зайка","заказ","закал","закат","закол","закон","закуп","закут","залет","залец","залив","зализ","залог","залом","замах","замер","замес","замет","замок","замок","замор","замша","зандр","занос","запад","запал","запас","запах","запах","запев","запой","запон","запор","зарез","зарин","зарод","зарок","заруб","заряд","засев","засов","засол","засор","засос","засыл","затек","затес","затея","заток","затон","затор","затяг","заумь","заход","зацеп","зачес","зачет","зачин","защип","зайцы","звено","звень","зверь","зебра","зевок","зелье","зельц","земец","земцы","земля","зенит","зенки","зерно","зернь","зефир","зипун","злато","злоба","злюка","знамя","знать","зобик","золка","зоман","зомби","зраза","зубья","зубец","зубцы","зубик","зубок","зудни","зумпф","зурна","зыбка","зыбун","зятек","зятик","иблис","иваси","ивина","ивняк","иврит","игрек","игрец","игрок","игрун","идеал","идиом","идиот","иерей","ижица","ижора","избач","извет","извив","извод","извоз","изгиб","изгой","изида","излет","излом","измол","измор","износ","изъян","изыск","изюбр","икона","икота","иксия","иктус","илеус","илька","имаго","имидж","имена","инвар","ингуш","индий","индол","индра","индус","индюк","инжир","интим","инула","иодид","иомен","иомуд","иомут","ионит","иония","иприт","ирбис","ирида","ирмос","исида","искра","искус","ислам","испод","испуг","иссоп","истец","истцы","истод","исток","исход","итээр","иудей","ифрит","ишиас","йодид","йодль","йомен","кааба","кабак","кабан","кабил","кабул","кавун","кагал","каган","кагат","кагор","кадет","кадиш","кадка","кадык","казак","казан","казах","казна","казнь","казус","кайен","кайла","кайма","кайра","какао","калам","калан","калач","калба","калий","калиф","калла","калым","камас","камни","камея","камин","камка","камса","камус","камча","камыш","канал","канат","канва","канна","канон","каноэ","канун","канюк","капер","капля","капор","капот","каппа","капут","карат","карга","карда","кариб","кария","карма","карст","карта","касик","каска","каско","касса","каста","катар","катер","катет","катод","каток","катыш","кацап","кацик","качка","качок","кашли","кашка","кашне","кашпо","кашуб","кащей","каюта","квадр","квант","кварк","кварц","квача","квота","кегль","кекур","кельт","келья","кенар","кенаф","кепка","кетен","кетон","кефир","кечуа","кешью","кивер","кивок","кивот","кидас","кизил","кизяк","килим","кимвр","кинза","киник","киоск","кипер","кипка","кирза","кирка","кирха","кисет","кисея","киска","киста","кисть","кифоз","кичка","кишка","клава","кладь","клака","класс","клект","клерк","клест","клеть","клефт","клещи","клинч","клипс","клише","клоун","клуня","клупп","клуша","клюка","клюфт","кляча","кнель","кнехт","книга","кникс","кница","князь","коала","коата","кобел","коблы","кобза","кобра","кобыз","ковач","ковер","ковры","ковка","когти","кодак","кодла","кодон","кожан","кожух","кожье","козел","козлы","козлы","кознь","козон","козны","койка","койне","койот","кокет","кокни","кокон","кокор","кокос","колья","колба","колер","колет","колея","колик","колит","колка","колли","колок","колон","колос","колун","колча","колье","кольт","колюр","комья","комар","комли","комик","комма","комми","комод","комок","конек","конец","концы","коник","конка","конто","конус","конюх","копал","копач","копер","копры","копие","копир","копия","копка","копна","копра","копун","копыл","копье","коран","корни","корец","корцы","кореш","корка","короб","корча","корчь","корье","коряк","косач","косая","косые","косец","косцы","косма","косой","косые","косок","кость","косье","косяк","котел","котлы","котик","коток","кофей","кофий","кофта","кохия","коцит","кочан","кочни","кочет","кочка","кошер","кошка","кошма","кощей","крага","кража","краля","крапп","краса","кредо","креол","крепь","кресс","крест","криль","крица","кроат","кровь","кроль","кросс","кроха","кроше","круиз","круть","круча","кручь","крыло","крыша","кубик","кубло","кубок","кувез","кудла","кудлы","кудри","кузен","кузня","кузов","кукан","кукиш","кукла","кукша","кулаж","кулак","кулан","кулек","кулеш","кулик","кулич","кулон","культ","кумач","кумжа","кумир","кумол","кумык","кумыс","кунак","куньи","купаж","купец","купцы","купля","купол","купон","кураж","курай","курва","курец","курцы","курия","курка","курок","куруш","курья","кусок","кутас","кутеж","кутис","куток","кутум","кутья","кутюм","кухва","кухня","кухта","кучер","кучка","кушак","кхмер","кэтти","кювет","кюлот","кяриз","лабаз","лабет","лаваш","лавис","лавка","лагун","ладан","ладья","лазер","лазея","лазка","лазок","лайба","лайда","лайка","лакей","лакец","лакцы","лампа","ламут","ланда","ландо","ланка","лапка","лапти","лапта","лапша","ларва","ларго","ларек","ларец","ларцы","ласка","лассо","латин","латка","латук","латыш","лафет","лафит","лацци","лачка","лачок","лбина","лбище","левак","левит","левша","левый","легат","легаш","легуа","ледок","лежак","лежни","лежка","лейка","лекаж","лемех","лемеш","лемма","лемур","ленок","лента","ленца","лепет","лепка","лепра","лепта","лерка","леска","лесок","лесть","летка","леток","летун","лешак","леший","лещик","лиана","либра","ливан","ливни","ливер","ливка","лидер","лизат","лизин","лизис","лизол","лизун","ликер","лилея","лилия","лиман","лимит","лимон","лимфа","линек","линек","линза","линия","липец","липцы","липид","липка","липси","лирик","лиска","литва","литер","литий","литка","литье","лихач","лихва","лицей","лишай","лишек","лобан","лобби","лобик","лобио","лобок","ловец","ловцы","ловля","логик","логос","лодка","ложка","ложок","локва","локон","локти","ломик","ломка","ломок","ломти","лонжа","лопух","лоток","лотос","лохмы","лоция","лошак","лубья","лубок","лужок","лузга","лукно","лунит","лунка","лупин","лупка","лучик","лучок","лыжня","лысун","лысый","лытка","лычка","льяло","любка","любви","любое","любой","любая","любые","люгер","люмен","люнет","люпин","люпус","люрик","лютик","лютич","лютня","люффа","лючок","лягва","ляжка","лямка","ляпис","лярва","ляссе","ляшка","магик","магия","магма","магот","мадам","мадия","маета","мажор","мазар","мазер","мазик","мазка","мазло","мазня","мазок","мазур","мазут","майер","майка","майна","майор","макао","макет","макса","макси","малек","малец","малик","малка","малое","малый","малье","маляр","мамай","маман","мамба","мамка","мамон","манас","манго","манда","манеж","манер","мание","мания","манка","манко","манна","манок","манор","манси","манто","манту","манул","маори","марал","маран","марго","маржа","марка","марля","масаи","маска","масло","масон","масса","масть","матка","маток","матюг","матюк","мафия","махан","махра","мачок","мачта","мегом","медея","медик","медок","медяк","мезга","мезон","мейоз","мекка","мелис","мелок","мелос","менка","мерея","мерин","мерка","месса","место","месть","месье","месяц","метан","метек","метил","метис","метка","метла","метод","метол","метоп","метро","меццо","мечта","мешок","мигач","мизер","микоз","микст","милка","милое","милый","милая","милые","мильт","мимик","минер","минея","минор","минос","минус","миома","мираб","мираж","мирза","мирок","мирон","миска","митоз","митра","мишка","мишук","млеко","могар","могол","модем","модий","модус","мойва","мойка","мойра","мокко","мокой","мокша","молва","молка","молот","молох","молян","моляр","момме","монах","моном","мопед","морда","мороз","морок","морцо","моряк","мосол","мослы","мосье","мотет","мотив","мотка","мотня","моток","мотор","мотто","мохер","мохна","мочка","мошка","мошна","муаре","мудак","мужья","мужик","музга","музей","мулат","мулек","мулла","муляж","мумие","мумия","мунгу","мураш","мурда","мурза","мурин","мурка","мурло","мурья","мусор","мутон","мутул","муфта","муцин","мучка","мушар","мушка","мымра","мысик","мысль","мысок","мытье","мычка","мышей","мышка","мышца","мэрия","мюзет","мюрид","мякиш","мялка","мямля","мянда","мясцо","мятеж","мятье","набат","набег","набла","набоб","набор","навал","навар","навес","навет","навис","навоз","навой","навык","наган","нагар","нагиб","нагон","нагул","надел","надир","надой","надув","наезд","наймы","нажиг","нажим","нажин","назем","наказ","накал","накат","накол","накос","накра","налеп","налет","налив","налим","налог","налой","намаз","намек","намет","намин","намол","намыв","нанай","нанду","нанка","нанос","напев","напой","напор","нарез","народ","нарта","наруч","наряд","насад","насос","насып","натек","натес","натяг","наука","нафта","нахал","наход","нация","начес","начет","начин","наяда","невер","невма","невод","негус","недра","недуг","немец","немцы","немка","немой","немая","немые","ненец","ненцы","нения","ненка","непер","нерка","нерол","нерпа","несун","нетяг","нефть","нечет","нивка","нивоз","нивух","низка","низок","никса","никто","нилот","нимфа","нисан","нитка","нитон","ничто","ничья","нищий","нищая","нищие","новик","новое","ногай","ногти","ножик","ножка","ножны","нойон","нолик","номад","номер","нонет","нория","норка","норма","норов","носач","носик","носка","носок","нотис","нотка","ночва","ночка","нудга","нужда","нукер","нулик","нутро","нырец","нырцы","нырок","нытик","нытье","нычка","нюанс","оазис","обвал","обвес","обвод","обвоз","обгон","обдел","обдир","обдув","обжиг","обжим","обжин","обжог","обзор","обида","обкат","обком","обкос","облет","облик","облов","облог","облой","обман","обмен","обмер","обмет","обмин","обмол","обмыв","обнос","ободь","обора","образ","обрат","обрез","оброк","обруб","обруч","обрыв","обряд","обсев","обувь","обуза","обход","обчет","общак","общее","объем","обыск","овист","овощь","овраг","овсец","овсюг","овчар","огонь","огрех","одежа","одеон","одурь","ожина","озеро","озимь","озноб","оидий","ойрот","окапи","океан","окись","окиян","оклад","оклик","оковы","окоем","окорм","окрас","окрик","окрол","округ","оксид","октан","октет","окунь","олеин","олень","олеум","олива","олимп","олифа","олово","ольха","омела","омлет","омуль","онагр","оникс","онуча","оолит","ооцит","опара","опека","опята","опера","опись","опиум","оплот","оплыв","опоек","опока","опрос","оптик","орава","орала","орарь","орган","оргия","орден","ордер","ореол","оржад","орион","оркан","орлан","орлец","орлик","орляк","ортит","орфей","орхит","оршад","осада","осень","осетр","осина","оскал","ослик","ослоп","осляк","осман","осмий","осмол","осмос","особа","особь","осоед","осока","осташ","остит","остов","остол","остюк","остяк","осыпь","отава","отара","отбив","отбой","отбор","отвал","отвар","отвес","ответ","отвод","отвоз","отгиб","отгон","отгул","отдел","отдух","отдых","отель","отжиг","отжим","отзол","отзыв","отказ","откат","откол","откос","откуп","откус","отлет","отлив","отлов","отлог","отлуп","отмах","отмер","отмол","относ","отпад","отпал","отпор","отрез","отрог","отрок","отруб","отрыв","отряд","отсев","отсек","отсос","оттек","отток","отход","отцеп","отчал","отчет","отчим","отшиб","отъем","офеня","офорт","офсет","оффис","охват","охота","очерк","очкур","очник","ошеек","ошкуй","ощупь","пагон","падеж","падеж","падла","падог","падуб","падун","пазок","пайва","пайза","пайка","пайол","пакет","пакля","палас","палац","палач","палаш","палех","палец","палея","палия","палка","палуб","пампа","панаш","панда","панер","панна","паныч","панье","папах","папеж","папка","парад","параф","парез","парни","парик","пария","парня","парод","парок","паром","парта","парун","парус","парча","парша","пасма","паста","пасть","пасха","пасюк","патан","патер","патио","патлы","патуа","пауза","пафос","пахви","пахит","пахта","пацан","пачка","пашня","паяло","певни","певец","певцы","певун","пегас","пейот","пекан","пекло","пелит","пемза","пенал","пенге","пенек","пение","пенка","пенни","пенье","пепел","пеплы","пепси","перга","перед","перец","перцы","перка","перло","перья","перси","перст","перун","перье","песец","песцы","песик","песнь","петел","петит","петля","петух","печка","пешец","пешцы","пеший","пешая","пешие","пешка","пешня","пещер","пещур","пиала","пиано","пивко","пивцо","пигус","пижма","пижон","пизда","пикан","пикап","пикет","пикон","пикша","пилав","пилат","пилка","пилон","пилот","пимок","пиния","пинка","пинна","пинок","пинта","пипка","пират","пирит","пирке","пирог","пирок","пирон","пироп","писец","писцы","писун","питие","питок","питон","питух","питье","пифия","пифос","пихта","пицца","пищик","плавь","плаке","пламя","пласт","плато","плаун","плаха","плебс","плева","плеер","племя","плеск","плесо","плеть","плечо","плешь","плинт","плита","плица","плоть","плохо","плюха","пнище","побег","побои","побор","повал","повар","повет","повод","повод","повой","погиб","погон","подий","подог","подой","подол","поедь","поезд","пожар","пожня","пожог","позем","позер","позор","позыв","позык","поиск","пойка","пойло","пойма","показ","покат","покер","покой","покос","покус","полба","полет","полив","полип","полир","полис","полог","полоз","полой","полом","полон","полть","полюс","поляк","поляш","помет","помин","помои","помол","помор","помпа","понос","пончо","понюх","попас","попик","попка","попса","порез","порей","порка","порог","пороз","порок","порос","порох","порск","порто","порты","поруб","порча","порыв","посад","посев","посол","посол","послы","посох","посул","посыл","поташ","потек","потир","поток","потоп","потяг","поход","похул","почва","почет","почин","почка","почта","пошиб","пошив","поэма","право","прана","прель","пресс","приап","прием","прима","принц","приор","приуз","причт","приют","проба","проем","проза","пропс","просо","проух","профи","прусс","прыск","прыть","прядь","пряжа","пряха","псарь","псина","псица","псише","птаха","птица","пуант","пугач","пудик","пудра","пузан","пузач","пукля","пульс","пульт","пунец","пунцы","пункт","пупок","пурга","пурин","пурка","пусто","путец","путцы","путик","путло","пуфик","пучка","пучок","пушка","пушок","пушта","пчела","пшено","пырей","пытка","пышка","пьеза","пьеро","пьеса","пьянь","пэтэу","пялка","пясть","пятак","пятка","пятно","пяток","пятый","пятая","пятые","рабат","раджа","радий","радио","радон","разик","разок","разор","разум","раина","район","ракия","ракля","ракун","ракша","ралли","рамка","рампа","ранет","ранец","ранцы","ранка","ранчо","рапид","растр","ратай","ратин","раунд","рафид","рафик","рафия","рахис","рахит","рацея","рация","рачок","рвань","рвота","рдест","ребаб","ребро","ребус","ревун","регби","регия","редан","редис","редут","режим","резак","резец","резцы","резит","резка","резня","резол","резон","резус","рейка","релиз","релит","рельс","ремез","ремни","ремиз","ренет","рений","рента","репей","репьи","репер","репка","репье","ретро","речка","решка","ржавь","ржица","ржище","риель","ризка","рикша","ринит","рипус","ритор","рифей","рифля","рифма","рицин","ришта","робот","ровер","ровик","ровня","рогач","рогоз","родео","родий","родич","родня","рожак","рожок","рожон","рожны","розан","розга","рознь","ройба","ройка","рокот","ролик","роман","ромец","ромок","ромша","рондо","ронжа","ропак","ропот","ростр","ротик","роток","ротон","ротор","рохля","рояль","ртище","ртуть","рубеж","рубец","рубцы","рубин","рубка","рубль","ругня","рудяк","ружье","руина","рукав","рулет","рулон","румын","рунец","рунцы","рупия","рупор","русак","русин","русло","рутил","ручей","ручьи","ручка","рыбак","рыбец","рыбцы","рыбка","рывок","рыжак","рыжей","рыжий","рында","рынок","рысак","рысца","рытье","рычаг","рэкет","рэлей","рюмка","рюшка","рябец","рябцы","рябик","рябой","рябая","рябые","рябок","рядно","рядок","ряска","рясна","ряшка","сабан","сабей","сабза","сабин","сабля","сабур","саван","савар","савка","саган","сагиб","саджа","садик","садка","садно","садок","сазан","сайга","сайда","сайка","сайра","саква","сакля","салар","салат","салеп","салка","салма","салол","салон","салоп","салют","саман","самба","самбо","самец","самцы","самка","самум","санки","сапер","сапка","сапог","сапун","сарай","саржа","сарос","сарыч","сатин","сатир","сауна","сафра","сахар","сахиб","сачок","сброд","сброс","сбруя","свара","сваха","свеча","свиль","свинг","свист","свита","свора","свояк","связа","связь","сглаз","сдача","сдвиг","сдоба","сеанс","севак","севба","север","севец","севцы","севок","седан","седло","седок","сеево","сезам","сезни","сезон","сейба","сейид","сейша","секач","секта","селен","селин","семга","семик","семит","семья","сенаж","сенат","сенки","сенцо","сепия","серир","серия","серка","серна","серое","серсо","серум","серый","серая","серые","сетка","сеунч","сечка","сиаль","сивер","сивка","сивко","сивуч","сивый","сивая","сивые","сигма","сидни","сидка","сидор","сиена","сижок","сизиф","сизяк","сикоз","силач","силен","силка","силок","силон","силос","силур","сильф","симка","синап","синец","синцы","синод","синто","синус","синяк","синяя","синие","сипай","сирен","сирин","сироп","сирый","сирая","сирые","систр","ситар","ситец","ситцы","ситро","ситце","сифон","скала","скало","скань","скарб","скарн","скаут","скачь","сквер","сквош","скейт","скена","скепт","скетч","скирд","склад","склеп","склиз","склон","скоба","скора","скорм","скотч","скрап","скреп","скрип","скрэб","скуди","скудо","скука","скула","скунс","слава","слайд","слань","слега","слеза","сленг","слизь","слово","слуга","слуда","слука","слюда","слюна","смазь","смена","смерд","смерч","смесь","смета","смола","смоль","смотр","смрад","смута","смуть","смысл","снедь","сноха","сныть","собес","собор","совет","совик","совка","совок","согра","содом","созыв","сойка","сойма","сойот","сокол","солея","солка","солод","соляр","сомик","сомье","сонет","сопка","сопло","сопля","сопор","сопун","сорго","сорит","сорок","сором","сорус","сосед","сосец","сосцы","соска","сосна","сосок","сосуд","сосун","сотка","сотня","сотый","сотая","софит","сохач","сочни","сочок","сошка","спаги","спазм","спайк","спесь","спирт","спица","сплав","сплав","сплин","спорт","спрей","спрос","спрут","спурт","спуск","среда","срост","ссора","ссуда","стадо","сталь","станс","старт","старь","стать","ствол","створ","стега","стезя","стела","стель","стенд","стень","степс","степь","стерх","стикс","стило","стиль","стоик","стокс","столп","стопа","стояк","страж","страз","страх","стриж","стрик","стрит","строй","строп","струг","струп","струя","стужа","ступа","ступь","стыдь","стынь","суаре","сувой","судак","судия","судно","судно","судок","судья","суета","суинг","сучья","сукно","сукре","сулея","сулой","сумах","сумет","сумка","сумма","сунна","супер","супец","супцы","супин","суржа","сурик","сурна","сурок","сусак","сусек","сусло","сутаж","сутки","сутра","суфле","сучка","сучок","сучок","сучье","сушка","сущее","сущик","сфера","схема","схима","сцена","сцинк","съезд","сынок","сыпец","сыпцы","сырец","сырцы","сырок","сырца","сырье","сытый","сытая","сытые","сычуг","сыщик","сэшэа","сюжет","сюита","сябер","сяжок","табак","табес","табло","табор","табун","тавот","тавро","таган","тайцы","тазик","тайга","таймс","тайна","такое","такса","такси","такыр","талан","талер","талес","талиб","талик","талия","талон","талыш","тальк","талья","тамга","тамил","танго","танец","танцы","танин","танок","тапер","тапир","тапка","таран","тараф","тариф","тарын","таска","татка","тауэр","тафта","тафья","тахта","тацет","тачка","ташка","таэль","тварь","твист","театр","тезей","тезис","тезка","теизм","теист","текст","телек","телец","телик","телка","телок","тембр","темка","тенге","тенек","тенор","тепло","терем","терец","терцы","терка","терма","терно","тесак","тесей","теска","тесло","тесто","тесть","тетка","теург","течка","тешка","тиара","тигли","тимол","тимус","тинка","типаж","типец","типцы","типик","типун","тираж","тиран","тиски","титан","титла","титул","тифон","тифус","ткань","тлень","товар","тодес","тойон","токай","толай","толос","толпа","толща","толщь","томан","томат","томик","томми","тондо","тоник","тонна","тонус","топаз","топик","топка","топор","топот","торба","торец","торцы","торий","торос","тоска","тотем","тоуэр","тохар","точка","трава","трамп","транс","транш","трапп","трата","траур","треба","трель","трема","треск","трест","треть","треух","триас","триба","триер","тризм","трико","трипс","тромб","тромп","трояк","труба","трусы","труха","трюмо","тсуга","туаль","тубус","тугай","тугун","тузик","тукан","тулес","тулий","тулуз","тулук","тулун","тулуп","тулья","туляк","тумак","туман","тумба","тумор","тунец","тунцы","тупей","тупец","тупцы","тупик","тупыш","турач","турка","турне","турок","тутор","тутти","туфля","туфта","тучка","тушка","тщета","тыква","тынок","тырло","тырса","тычок","тюбик","тюник","тюрбе","тюрик","тюрок","тютюн","тюфяк","тючок","тябло","тягач","тягло","тяжба","тяпка","уазик","уброд","убрус","убыль","увраж","углич","угода","уголь","угорь","угрев","удаль","удача","удерж","удило","удэге","удэхе","ужата","узанс","узбек","уздца","узина","узник","уйгур","уклад","уклея","уклон","укроп","укрут","укрюк","уксус","улика","улица","улыба","ульта","умбра","умище","умник","умный","умная","умные","умолк","униат","унион","унтер","унция","упрек","упырь","ураза","урарт","урема","урина","урман","усина","усище","ускок","успех","устой","уступ","устье","утеря","утеха","утиль","утица","ухарь","ухват","ухожь","ухряб","учеба","учхоз","ушица","ушкуй","ушник","ущерб","фабра","фавор","фавус","фагот","фадом","фазан","фазис","факел","факир","фалда","фальц","фанат","фанза","фарад","фарси","фасад","фасет","фаска","фасон","фатом","фатум","фатюй","фауна","фацет","фация","фаянс","фелло","фелон","фений","фенил","фенол","ферзь","ферма","ферми","феска","фетва","фетиш","фетюк","фефер","фиакр","фибра","фигли","фигня","фидер","фижма","физик","физия","фикус","филер","филин","филон","филум","фильм","фильц","фимоз","финал","финик","финиш","финка","фиорд","фирма","фитин","фишка","фланг","фланк","флейт","флейц","флинт","флирт","флокс","флора","флюид","фляга","фляер","фобия","фокус","фолио","фолия","фомка","фонон","форма","форум","фоска","фотон","фофан","фраер","фраза","франк","франт","фрахт","фреза","френч","фреон","фронт","фрукт","фрунт","фугас","фужер","фузея","фузия","фукус","фуляр","фураж","фуран","фурия","фурма","фурор","футер","футор","фуфло","фуэте","фырок","фьорд","фюрер","хабар","хадис","хазар","хайло","хакас","хакер","халал","халат","халва","халда","халиф","хамит","хамка","хамло","хамса","хамье","ханжа","ханты","ханша","хапун","харон","харчо","хасид","хатка","хашиш","хвала","хворь","хвост","хедер","хедив","херем","херик","хиазм","хилус","хилый","хилая","хилые","хиляк","химик","химия","химус","хинди","хинин","хинон","хиппи","хирот","хитин","хитон","хлест","хлыст","хлюст","хлябь","хмара","хмель","хмурь","хмырь","хоана","хобби","хобот","ходни","ходжа","ходик","ходка","ходок","ходок","ходун","холин","холка","холод","холоп","холст","холуй","хольд","хомут","хомяк","хорал","хорда","хорей","хорея","хохма","хохол","хохлы","хохот","хошун","хруст","хряпа","хряск","хряст","худое","хунну","хунта","хурал","хурда","хурма","хутор","цадик","цанга","цапка","цапля","цапун","цапфа","царек","цацка","цвель","цветы","цевка","цевье","цедра","цезий","целик","целла","целое","центр","ценур","цепни","цепка","цепня","церий","цефей","цибик","цикля","цинаш","цинга","циник","цирик","циста","цитра","цифра","цокот","цукат","цуцик","цыбик","цыган","цыпка","цэрэу","чабан","чабер","чабры","чадра","чайка","чакан","чакра","чалка","чалма","чалый","чалая","чалые","чарка","часик","часок","часть","чашка","чебак","чебот","челка","чемер","чепан","чепцы","черва","черви","червь","черед","через","черен","череп","чернь","ческа","честь","четка","чехол","чехлы","чечен","чечет","чешка","чешуя","чибис","чилим","чинка","чипсы","чирей","чирьи","чирик","чирок","чирус","чиряк","число","читка","чомга","чомпи","чрево","чреда","чтиво","чтица","чубик","чубук","чувак","чувал","чуваш","чувяк","чугун","чудак","чудик","чужак","чужое","чужая","чужие","чуйка","чукча","чулан","чулок","чумак","чурек","чурка","чутье","чухна","чушка","шабат","шабаш","шабер","шабер","шабры","шабли","шабля","шабот","шабур","шавка","шадуф","шажок","шайба","шайка","шакал","шалаш","шалон","шалун","шаман","шамот","шанец","шанцы","шанкр","шапка","шарап","шарик","шасла","шассе","шатен","шатер","шатры","шатия","шатун","шафер","шахта","шашни","шашка","шашни","шваль","шванк","швара","шварт","шверт","шевер","шевро","шеища","шелеп","шелом","шельф","шемая","шепот","шериф","шибер","шизик","шиизм","шилья","шимми","шинок","шинто","шипок","шипун","ширма","шитво","шитик","шитье","шифер","шифон","шихан","шихта","шишак","шишка","шкала","шкант","шквал","шкерт","шкода","школа","шкура","шланг","шлейф","шлюха","шляпа","шмель","шмоль","шнапс","шнява","шняка","шобла","шорец","шорцы","шорка","шорня","шорох","шорты","шоссе","шофер","шпага","шпала","шпана","шпень","шпиль","шпинь","шпион","шприц","шпрот","шпуля","шпунт","шпынь","шримс","шрифт","штамб","штамм","штамп","штаны","штейн","штиль","штифт","штора","шторм","штраб","штраф","штрек","штрих","штука","штурм","штыка","штырь","шубка","шугай","шудра","шуйца","шулер","шумер","шумок","шурин","шурпа","шуруп","шуряк","шутка","шухер","шушун","шхера","шхуна","шютте","щебни","щебет","щегол","щеглы","щекот","щелок","щенок","щепка","щепье","щерба","щетка","щечка","щипец","щипцы","щипка","щипок","щипцы","щитни","щитик","щиток","щишки","щупик","щупка","щурка","щурок","щучка","эгида","эгрет","эдикт","эйдос","экзот","эклер","экран","эксод","элеат","элита","эллин","эмаль","эммер","энзим","эозин","эолит","эоцен","эпарх","эпонж","эпоха","эрата","эрбий","эрзац","эркер","эсдек","эскер","эскиз","эспри","эссен","эстет","этвеш","этика","этнос","эфиоп","эшарп","югрич","югурт","юдоль","южане","юзист","юкола","юмизм","юниор","юница","юнкер","юнкор","юннат","юнона","юноша","юрага","юрист","юферс","ябеда","ягель","ягода","ягуар","яичко","яишня","якорь","ямина","ямища","ямщик","ярица","ярлык","яруга","ярыга","ясень","яспис","яство","ястык","ясырь","ятвяг","ятовь","яхонт","ферзь","феска","радон","пенис","ласты","аорта","минор","мажор","дартс","нерпа","орава","блядь","блять","хохма","слова","решала","решка","сойка","балда","ягель","парео","греча","ботва","чабан","невод","опала","байка","права","порно","песня","стена","радар","арест","спора","тверк","тогда","через","здесь","более","конец","перед","между","пойти","часть","город","также","никто","взять","вдруг","почти","земля","общий","сразу","выйти","много","право","дверь","образ","закон","война","голос","найти","книга","любой","число","народ","ждать","нужно","форма","связь","кроме","опять","белый","улица","вечер","снова","мысль","месяц","школа","среди","театр","рубль","смысл","рядом","назад","орган","живой","рынок","вести","семья","давно","центр","ответ","автор","часто","смочь","долго","зачем","совет","затем","глава","наука","плечо","точка","далее","около","брать","целый","спать","может","палец","пусть","войти","номер","ехать","метод","фильм","менее","гость","кровь","район","армия","класс","герой","спина","сцена","сесть","будто","уметь","всего","домой","скоро","разве","объем","берег","фирма","завод","точно","снять","песня","чужой","легко","роман","стихи","видно","повод","малый","успех","выход","текст","вовсе","убить","пункт","столь","линия","среда","волос","никак","ветер","огонь","грудь","когда","страх","звать","сумма","вновь","прямо","сфера","иначе","вчера","плохо","расти","мужик","немец","некий","выбор","масса","шесть","нести","слава","кухня","такой","время","знать","стать","чтобы","жизнь","очень","новый","можно","какой","после","самый","потом","слово","место","иметь","ничто","вроде","левый","отдел","товар","актёр","слеза","вывод","норма","возле","рамка","лучше","ладно","приём","тихий","режим","целое","вирус","поиск","налог","доход","карта","давай","божий","сорок","акция","сосед","фраза","толпа","серый","схема","волна","птица","запах","водка","яркий","поезд","адрес","лидер","резко","умный","стиль","весна","ясный","милый","эпоха","запад","тайна","трава","дойти","узкий","лично","фронт","музей","князь","сутки","зайти","судья","крыша","нечто","поток","честь","еврей","сотня","дождь","сухой","синий","труба","осень","пьеса","черта","вверх","молча","кусок","учить","билет","масло","экран","канал","вагон","пятый","дурак","сезон","запас","длина","крыло","округ","доска","вдоль","полёт","ранее","пакет","важно","живот","голый","смена","редко","таков","порог","буква","лодка","серия","шутка","кулак","южный","нефть","цифра","сапог","дикий","жильё","мешок","отказ","замок","диван","добро","покой","вслед","кость","спорт","особо","майор","отдых","ручка","мечта","сюжет","рубеж","крест","взрыв","почва","чисто","заказ","штука","сумка","сойти","хвост","песок","озеро","строй","жалко","дочка","танец","сдать","набор","горло","плата","съезд","путём","кошка","верно","пятно","лезть","ткань","визит","каков","океан","пауза","ствол","тепло","радио","зверь","нация","банка","чётко","метро","везде","отчёт","обмен","тоска","забор","мороз","марка","грязь","спрос","мотор","везти","север","склад","мотив","арест","отряд","нужда","собор","сзади","внизу","салон","капля","пожар","холод","тётка","якобы","обида","рыжий","вклад","гонка","рукав","туман","шофёр","врать","атака","игрок","плыть","тонна","вождь","орден","юноша","бабка","вызов","полка","ровно","бровь","удача","бытие","орать","шапка","ложка","белок","голод","нигде","охота","домик","замуж","ветка","башня","тариф","агент","гений","сахар","благо","жилой","смесь","разум","плита","брюки","мышца","вечно","явный","посол","пачка","шоссе","икона","халат","идеал","лента","бомба","штамм","сиять","ущерб","архив","вслух","мягко","сырьё","штаны","поход","худой","морда","проза","маска","опера","шляпа","бельё","ведро","седой","лампа","малыш","одеть","облик","слева","копия","гнать","уголь","устав","нынче","судно","чашка","элита","ветвь","почта","палка","актив","столб","ангел","штраф","отель","мышка","ножка","свеча","снизу","блюдо","грань","скала","такси","зерно","сосна","форум","блеск","папка","сбить","степь","ковёр","пламя","треть","слабо","певец","ружьё","речка","сырой","финал","недра","девка","знамя","рюмка","исход","общее","звено","грипп","печка","шёпот","пилот","плоть","самец","череп","бочка","гараж","сосуд","поэма","склон","лавка","бокал","кисть","идиот","койка","тесно","якорь","дрова","ворот","опора","сметь","учёба","топор","физик","барон","барак","кукла","жених","носок","всюду","обувь","намёк","котёл","принц","ловко","пушка","бедро","свыше","порыв","сетка","сарай","опрос","прочь","старт","шкура","драка","проба","казак","мусор","влечь","моряк","самка","туфля","химия","мадам","племя","тупой","кубок","полно","ягода","битва","монах","грамм","дырка","побег","базар","драма","отбор","рвать","спирт","кузов","ванна","канон","рыбак","ребро","мамин","сжечь","фрукт","вдова","грубо","балет","весть","казнь","навык","пение","ручей","взвод","спеть","касса","щенок","вздох","юрист","шахта","букет","тираж","шпион","жилец","тезис","залог","струя","остро","очерк","буфет","жажда","сдача","сжать","смело","овощи","пасть","жарко","нитка","разом","рояль","пацан","суета","козёл","наряд","тайга","петля","сбоку","темно","пласт","обман","шарик","рычаг","злоба","песнь","нежно","стадо","вдвое","глина","выезд","закат","вдали","висок","обзор","завет","искра","погон","взнос","слуга","крыса","культ","сынок","былой","довод","спуск","чайка","гордо","грунт","обыск","заряд","купол","отзыв","позор","вопль","катер","люсин","цыган","алмаз","лысый","минус","обряд","поляк","тупик","сколь","тропа","рельс","дилер","ферма","горка","пирог","сталь","табак","почка","тварь","залив","испуг","аллея","вилка","петух","фокус","показ","жадно","овраг","гроза","полюс","русло","будка","олень","рубка","рыбка","трусы","босой","салат","банда","борец","обрыв","хохот","ввиду","комар","майка","парус","перец","пират","стенд","ислам","глупо","ежели","мирно","упрёк","хутор","биржа","исток","налёт","сытый","фасад","истец","пытка","турок","низко","этика","виски","жрать","обком","влага","густо","новое","сеанс","мэрия","палач","шумно","клоун","треск","башка","сплав","ссора","медик","насос","скука","шкала","арена","имидж","ласка","титул","даром","киоск","круто","парта","повар","затея","парад","пучок","газон","пятка","сшить","крона","ожить","равно","синяк","рывок","умело","взлёт","пепел","порок","робко","седло","штурм","проём","чуять","бодро","глухо","негде","немой","влево","дрожь","каюта","кишка","купец","сдвиг","штора","бремя","пусто","тощий","фюрер","вовсю","нищий","пафос","кепка","косой","миска","багаж","конёк","манеж","месть","тайно","чулок","дрянь","кумир","садик","свист","тугой","азарт","геном","гудок","квота","таять","лимон","стопа","белка","вялый","обход","ролик","слюна","щедро","жутко","мелко","оклад","бегом","бетон","камин","пульт","гамма","мерка","афиша","вахта","груда","лгать","папин","родня","тонко","донос","особа","таить","шорох","штамп","греть","некто","бланк","брюхо","груша","демон","магия","скрип","сущий","талия","тесто","хмуро","бабий","вышка","ларёк","сквер","вилла","лапка","уютно","кучка","лихой","пчела","скула","абзац","пасха","франк","бугор","напор","казна","копьё","балка","весло","зачёт","кубик","сеять","червь","щётка","досуг","вихрь","сверх","чутьё","венец","косяк","нюанс","шашка","чудак","въезд","вылет","глубь","корма","пульс","шишка","акула","отсек","приют","свита","кража","лилия","факел","шланг","арбуз","венок","диета","корка","назло","дуэль","ихний","канат","рубин","баран","холст","колея","мафия","рация","будни","бурый","износ","комок","робот","грант","аллах","бурно","глыба","изгиб","рифма","фланг","эскиз","бухта","манер","нутро","тачка","финиш","химик","чудом","аборт","извне","битый","вальс","сокол","черёд","чукча","броня","возня","каска","мятый","салют","баржа","говно","дебют","девиз","макет","опека","подол","почёт","толща","вывоз","рента","церка","каток","лютый","отрыв","уклон","шприц","веник","жулик","кофта","недуг","особь","отбой","тесть","богач","вдаль","мячик","навоз","ощупь","сироп","трест","тяжко","хитро","будда","видео","вишня","донор","дымок","капот","набок","нагло","смола","сыщик","барин","выкуп","заход","долма","мюсли"]
    answers = ["конец","никто","земля","право","дверь","образ","закон","война","стиль","книга","число","народ","форма","связь","улица","мысль","месяц","школа","театр","рубль","смысл","орган","рынок","семья","центр","ответ","автор","стена","совет","глава","наука","плечо","точка","палец","номер","метод","фильм","гость","кровь","район","класс","герой","спина","сцена","объем","берег","фирма","завод","песня","роман","стихи","повод","успех","выход","текст","пункт","линия","среда","волос","ветер","огонь","грудь","когда","страх","сумма","сфера","вчера","мужик","немец","выбор","масса","шесть","слава","кухня","время","жизнь","слово","место","отдел","товар","актер","слеза","вывод","норма","рамка","прием","режим","целое","поиск","налог","доход","карта","акция","сосед","фраза","толпа","серый","волна","птица","запах","водка","поезд","адрес","лидер","весна","эпоха","запад","тайна","трава","музей","князь","сутки","судья","крыша","поток","честь","еврей","сотня","дождь","труба","осень","пьеса","черта","кусок","билет","масло","экран","канал","вагон","дурак","сезон","запас","длина","крыло","округ","доска","полет","пакет","живот","смена","порог","буква","лодка","серия","шутка","кулак","нефть","цифра","сапог","жилье","мешок","отказ","замок","диван","добро","покой","вслед","кость","спорт","майор","отдых","ручка","мечта","сюжет","рубеж","крест","взрыв","почва","заказ","штука","сумка","хвост","песок","озеро","строй","дочка","танец","набор","горло","плата","съезд","кошка","пятно","ткань","визит","океан","пауза","ствол","тепло","радио","зверь","нация","банка","метро","отчет","обмен","тоска","забор","мороз","марка","грязь","спрос","мотор","север","склад","мотив","арест","отряд","нужда","собор","салон","капля","пожар","холод","тетка","обида","вклад","гонка","рукав","туман","шофер","атака","игрок","тонна","вождь","орден","юноша","бабка","вызов","полка","бровь","удача","бытие","шапка","ложка","белок","голод","охота","домик","замуж","ветка","башня","тариф","агент","гений","сахар","благо","смесь","разум","плита","брюки","мышца","посол","пачка","шоссе","икона","халат","идеал","лента","бомба","штамм","ущерб","архив","вслух","сырье","штаны","поход","морда","проза","маска","опера","шляпа","белье","ведро","лампа","малыш","облик","копия","уголь","устав","судно","чашка","элита","ветвь","почта","палка","актив","столб","ангел","штраф","отель","мышка","ножка","свеча","блюдо","грань","скала","такси","зерно","сосна","форум","блеск","папка","степь","ковер","пламя","треть","певец","ружье","речка","сырой","финал","недра","девка","знамя","рюмка","исход","звено","грипп","печка","шепот","пилот","плоть","самец","череп","бочка","гараж","сосуд","поэма","склон","лавка","бокал","кисть","идиот","койка","тесно","якорь","дрова","ворот","опора","учеба","топор","физик","барон","барак","кукла","жених","носок","обувь","намек","котел","принц","пушка","бедро","порыв","сетка","сарай","опрос","старт","шкура","драка","проба","казак","мусор","моряк","самка","туфля","химия","мадам","племя","кубок","ягода","битва","монах","грамм","дырка","побег","базар","драма","отбор","спирт","кузов","ванна","канон","рыбак","ребро","фрукт","вдова","грубо","балет","весть","казнь","навык","пение","ручей","взвод","касса","щенок","вздох","юрист","шахта","букет","тираж","шпион","жилец","тезис","залог","струя","очерк","буфет","жажда","сдача","овощи","пасть","нитка","рояль","пацан","суета","козел","наряд","тайга","петля","темно","пласт","обман","шарик","рычаг","злоба","песнь","стадо","глина","выезд","закат","висок","обзор","завет","искра","погон","взнос","слуга","крыса","культ","сынок","довод","спуск","чайка","грунт","обыск","заряд","купол","отзыв","позор","вопль","катер","цыган","алмаз","минус","обряд","поляк","тупик","тропа","рельс","дилер","ферма","горка","пирог","сталь","табак","почка","тварь","залив","испуг","аллея","вилка","петух","фокус","показ","овраг","гроза","полюс","русло","будка","олень","рубка","рыбка","трусы","босой","салат","банда","борец","обрыв","хохот","ввиду","комар","майка","парус","перец","пират","стенд","ислам","упрек","хутор","биржа","исток","налет","фасад","истец","пытка","турок","этика","виски","обком","влага","сеанс","мэрия","палач","клоун","треск","башка","сплав","ссора","медик","насос","скука","шкала","арена","имидж","ласка","титул","даром","киоск","круто","парта","повар","затея","парад","пучок","газон","пятка","крона","синяк","рывок","взлет","пепел","порок","седло","штурм","проем","бодро","дрожь","каюта","кишка","купец","сдвиг","штора","бремя","пафос","кепка","миска","багаж","конек","манеж","месть","чулок","дрянь","кумир","садик","свист","азарт","геном","гудок","квота","лимон","стопа","белка","обход","ролик","слюна","мелко","оклад","бегом","бетон","камин","пульт","гамма","мерка","афиша","вахта","груда","родня","донос","особа","шорох","штамп","бланк","брюхо","груша","демон","магия","скрип","талия","тесто","вышка","ларек","сквер","вилла","лапка","кучка","пчела","скула","абзац","пасха","франк","бугор","напор","казна","копье","балка","весло","зачет","кубик","червь","щетка","досуг","вихрь","чутье","венец","косяк","нюанс","шашка","чудак","въезд","вылет","глубь","корма","пульс","шишка","акула","отсек","приют","свита","кража","лилия","факел","шланг","арбуз","венок","диета","корка","дуэль","канат","рубин","баран","холст","колея","мафия","рация","будни","износ","комок","робот","грант","аллах","бурно","глыба","изгиб","рифма","фланг","эскиз","бухта","манер","нутро","тачка","финиш","химик","чудом","аборт","вальс","сокол","чукча","броня","возня","каска","салют","баржа","дебют","девиз","макет","опека","подол","почет","толща","вывоз","рента","церка","каток","отрыв","уклон","шприц","веник","жулик","кофта","недуг","особь","отбой","тесть","богач","вдаль","мячик","навоз","ощупь","сироп","трест","будда","видео","вишня","донор","дымок","капот","смола","сыщик","барин","выкуп","заход","питон"]
    #ТУДУ: ПРЕДУСМОТРЕТЬ СЛУЧАЙ, В КОТОРОМ НЕСКОЛЬКО БУКВ ИЗ ВВОДИМОГО СЛОВА ССЫЛАЮТСЯ К ОДНОЙ БУКВЕ ИЗ ЗАГАДАННОГО СЛОВА (НЕ ДОЛЖНО БЫТЬ ЛИШНИХ ЖЁЛТЫХ)
    chars = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    toguess = random.choice(answers)
    green = ":green_square:  "
    yellow = ":yellow_square:  "
    red = ":white_large_square:  "
    grem = ["<:letter01:944586970334654464>", "<:letter02:944586970405961789>", "<:letter03:944586970401742868>", "<:letter04:944586969927807057>", "<:letter05:944586970405949520>", "<:letter06:944586970078801993>", "<:letter07:944586969961357343>", "<:letter08:944586970238164993>", "<:letter09:944586970003275797>", "<:letter10:944586970343047198>", "<:letter11:944586969994887179>", "<:letter12:944586970439508019>", "<:letter13:944586970447884369>", "<:letter14:944586970540158986>", "<:letter15:944586970393378846>", "<:letter16:944586970410156042>", "<:letter17:944586970439491594>", "<:letter18:944586970263347212>", "<:letter19:944586970565345361>", "<:letter20:944586970561151006>", "<:letter21:944586970540154911>", "<:letter22:944586970540171384>", "<:letter23:944586970745671730>", "<:letter24:944586970116534313>", "<:letter25:944586970749886504>", "<:letter26:944586970569519155>", "<:letter27:944586970649223209>", "<:letter28:944586970749870100>", "<:letter29:944586970829561916>", "<:letter30:944586970598871050>", "<:letter31:944586970607259679>", "<:letter32:944586970242379777>", "<:letter33:944587007387127848>"]
    yeem = ["<:letter01:944587074349183036>", "<:letter02:944587074139455529>", "<:letter03:944587074336591963>","<:letter04:944587073946517526>", "<:letter05:944587074303057960>", "<:letter06:944587074525351976>", "<:letter07:944587074315624549>", "<:letter08:944587074336591932>", "<:letter09:944587074311422044>", "<:letter10:944587074462437406>", "<:letter11:944587074286268426>", "<:letter12:944587073967489046>", "<:letter13:944587074638610572>", "<:letter14:944587074571477052>", "<:letter15:944587074386939914>", "<:letter16:944587074349182986>", "<:letter17:944587074315628584>", "<:letter18:944587074026217493>", "<:letter19:944587074454036520>", "<:letter20:944587074315616327>", "<:letter21:944587073971716218>", "<:letter22:944587074068156437>", "<:letter23:944587074022023239>", "<:letter24:944587074189811794>", "<:letter25:944587074512756747>", "<:letter26:944587074672164915>", "<:letter27:944587074487607307>", "<:letter28:944587074428878858>", "<:letter29:944587074563096636>", "<:letter30:944587074441453599>", "<:letter31:944587074613444609>", "<:letter32:944587074248507564>", "<:letter33:944587074114310205>"]
    reem = ["<:letter01:946057459573858345>", "<:letter02:946057459703881728>", "<:letter03:946057459779371068>","<:letter04:946057459984916530>", "<:letter05:946057459607437384>", "<:letter06:946057459599020032>", "<:letter07:946057459829727323>", "<:letter08:946057459750027316>", "<:letter09:946057460454662214>", "<:letter10:946057459640971304>", "<:letter11:946057459703885834>", "<:letter12:946057471850606592>", "<:letter13:946057459401887766>", "<:letter14:946057459888431154>", "<:letter15:946057459963920504>", "<:letter16:946057459691315272>", "<:letter17:946057459594842182>", "<:letter18:946057460773437452>", "<:letter19:946057459661951006>", "<:letter20:946057472022560799>", "<:letter21:946057459376730113>", "<:letter22:946057472102269048>", "<:letter23:946057460119126036>", "<:letter24:946057460152664095>", "<:letter25:946057459603218433>", "<:letter26:946057460068810834>", "<:letter27:946057459850686464>", "<:letter28:946057460010061915>", "<:letter29:946057459632594965>", "<:letter30:946057460173656064>", "<:letter31:946057459594846209>", "<:letter32:946057459821338675>", "<:letter33:946057459536105493>"]
    progress = ""
    currentstep = ""
    channel = ctx.message.channel
    def check(m):
        return m.author == ctx.author and m.channel == channel
    for i in range (0,6):
        pas = False
        if i > 0:
            if 6-i == 5:
                await ctx.reply(progress + "\nОсталось 5 попыток.", mention_author=True)
            elif 6-i >= 2:
                await ctx.reply(progress + "\nОсталось " + str(6-i) + " попытки.", mention_author=True)
            else:
                await ctx.reply(progress + "\nПоследняя попытка.", mention_author=True)
        else:
            await ctx.reply("Погнали. Напиши любое слово, состоящее из 5 букв.", mention_author=True)
        while pas == False:
            #wait = await bot.wait_for('message', check=lambda message: message.author == ctx.author)
            wait = await bot.wait_for('message', check=check)
            async for msg in ctx.channel.history(limit = 1):
                inp = msg.content.lower()
            if inp == 'стоп':
                await ctx.reply("Понял. Гамовер.", mention_author=True)
                break
            elif len(inp) != 5:
                await ctx.reply("Длина слова должна быть равна 5!", mention_author=True)
            elif inp not in words:
                await ctx.reply("Такого слова нет в словаре.", mention_author=True)
            else:
                pas = True
        guesses = ""
        currentstep = ""
        for index in range(0,5):
            if inp[index] == toguess[index]:
                for charindex in range(0,33):
                    if inp[index] == chars[charindex]:
                        currentstep += grem[charindex]
            elif inp[index] in toguess:
                for charindex in range(0,33):
                    if inp[index] == chars[charindex]:
                        currentstep += yeem[charindex]
            else:
                for charindex in range(0,33):
                    if inp[index] == chars[charindex]:
                        currentstep += reem[charindex]
        scheck = 0
        for emoji in currentstep.split('><'):
            for element in grem:
                if emoji in element:
                    scheck += 1
                    break
        if scheck == 5:
            if i+1 <= 3:
                achfile = open('achievements/wordle.txt', encoding='utf-8').read().splitlines()
                hasach = False
                for id in achfile:
                    if ctx.message.author.id not in id:
                        hasach = True
                        break
                if hasach:
                    await ctx.reply("\U0001F3C6 **Открыто достижение!**\nМОЗГИ - угадать слово в вордле за три или менее ходов.", mention_author=True)
                    achfile.write(ctx.message.author.id + '\n')
            await ctx.reply("ХАРОШ!\n" + str(i+1) + "/6", mention_author=True)
            break
        progress += currentstep + '\n'
        if 6-i == 1:
            await ctx.reply('Плох. Загаданное слово: ' + toguess, mention_author=True)

@bot.command(aliases=['og', 'oldgames'])
async def oldg(ctx):
    author = str(ctx.message.author)
    host = 'https://old-games.ru/game/'
    for i in range(0, 20):
        rng = str(random.randint(0, 13378))
        # url = 'https://www.old-games.ru/game/10538.html'
        url = host + rng + '.html'
        l = requests.get(url)
        if l.status_code == 200:
            break
        elif l.status_code == 404:
            pass
    soup = bs(l.content.decode('utf-8'), 'html.parser')
    title = soup.find('title').text[:-66]
    download = url.replace('game/', 'game/download/')
    info = soup.find('td', style="vertical-align: top;").find_all('tr')
    genre = info[0].find('a').text
    publisher = info[2].find('a').text
    devsf = ''
    devs = info[1].find_all('a')
    for item in devs:
        devsf = devsf + item.text + ', '
    screenlink = url.replace('game/', 'game/screenshots/')
    lang = soup.find('ul', class_='game-groups')
    lilang = lang.find_all('li')
    aes = lilang[len(lilang)-1].find_all('a')
    trans = ''
    for a in aes:
        trans = trans + a.text + ', '
    langlist =  {'Bahasa Indonesia':'индонезийский', 'Bahasa Melayu':'малайский',
                 'Català':'каталанский', 'Čeština':'чешский', 'Dansk':'датский',
                 'Deutsch':'немецкий', 'Dolnoserbski':'нижнелужицкий', 'Eesti':'эстонский',
                 'English':'английский', 'Español':'испанский', 'Français':'французский',
                 'Gaeilge':'ирландский гэльский', 'Hornjoserbsce':'верхнелужицкий',
                 'Hrvatski':'хорватский', 'Italiano':'итальянский', 'Latviešu':'латышский',
                 'Lietùvių':'литовский', 'Magyar':'венгерский', 'Nederlands':'нидерландский',
                 'Norsk':'норвежский', 'Oʻzbekcha':'Узбекский', 'Polski':'польский',
                 'Português':'португальский', 'Română':'румынский', 'Slovenčina':'словацкий',
                 'Slovenščina':'словенский', 'Suomi':'финский', 'Svenska':'шведский',
                 'Türkçe':'турецкий', 'Ελληνικά':'греческий', 'Български':'болгарский',
                 'Русский':'русский', 'Саха тыла':'якутский', 'Српски':'сербский',
                 'Українська':'украинский', 'עברית':'иврит', 'العربية':'арабский',
                 'فارسی':'фарси', 'ไทย':'тайский', '中文':'китайский', '日本語':'японский',
                 '한국어':'корейский'}
    for key in langlist.keys():
        trans = trans.replace(key, langlist[key])
    transf = trans[:-2].capitalize()
    rating = soup.find_all('td', style='vertical-align: bottom;')
    recen = rating[0].find_all('img')
    rec = recen[0].get('alt').split(' - ')
    users = recen[1].get('alt').split(' - ')
    screens = soup.find_all('a', class_='gamescreens')
    screenlist = []
    for screen in screens:
        screenlist.append(host[:-6] + screen.get('href'))

    genres_tr = {'Action':'Экшен', 'Adventure':'Приключения', 'Arcade':'Аркада',
                 'Educational':'Образовательная', 'Fighting':'Файтинг',
                 'Interactive Fiction':'Интерактивная история', 'Other':'Прочее',
                 'Puzzle':'Головоломка', 'Quest':'Квест', 'Racing':'Гонки',
                 'RPG':'Ролевая', 'Simulation':'Симулятор', 'Sports':'Спорт',
                 'Strategy':'Стратегия', 'Tabletop':'Настольная'}
    for key in genres_tr.keys():
        genre = genre.replace(key, genres_tr[key])
    embed = discord.Embed(title=title, url=url, color=0x2d58cb)
    embed.add_field(name='Жанр', value=genre, inline=True)
    embed.add_field(name='\u200b', value='\u200b', inline=True)
    embed.add_field(name='Язык', value=transf, inline=True)
    embed.add_field(name='Разработчик', value=devsf[:-2], inline=True)
    embed.add_field(name='\u200b', value='\u200b', inline=True)
    embed.add_field(name='Издатель', value=publisher, inline=True)
    embed.add_field(name=rec[0], value=rec[1], inline=True)
    embed.add_field(name='\u200b', value='\u200b', inline=True)
    embed.add_field(name=users[0], value=users[1], inline=True)
    embed.add_field(name='\u200b', value=f'[Скачать игру]({download})', inline=True)
    embed.add_field(name='\u200b', value='\u200b', inline=True)
    embed.add_field(name='\u200b', value=f'[Все скриншоты]({screenlink})', inline=True)
    if screenlist:
        embed.set_image(url=random.choice(screenlist))
    else:
        embed.set_image(url='https://cdn.discordapp.com/attachments/883101706756436008/897900086284156980/nocover-rus-0000_down2.jpg')
    await ctx.reply(embed=embed)
    log(author, 'oldg ' + title)

@bot.command(aliases=['scr'])
async def screen(ctx):
    if not ctx.message.channel.is_nsfw():
        await ctx.reply('из этических соображений я решил, что команду будет лучше применять в nsfw-каналах. вот.', mention_author=True)
    else:
        a = [a for a in "0123456789abcdefghijklmnopqrstuvwxyz"]
        b = "https://prnt.sc/"
        for i in "123456":
            b = b + str(random.choice(a))
        await ctx.reply(b, mention_author=False)

@bot.command(aliases=['lol'])
async def lolsport(ctx, *args):
    author = str(ctx.message.author)
    input = ' '.join(args)
    def embedgen(cursor):
        id_ = cursor[0]
        trackname = f"lolsport {cursor[1]}{cursor[2]}"
        tracklink = f"https://tmnf.exchange/trackshow/{id_}"
        img = tracklink + '/image/0'
        authortime = cursor[3]
        goldtime = cursor[4]
        download = f"https://tmnf.exchange/trackgbx/{id_}"
        def formattime(mode, tuple, key):
            raw = json.loads(tuple).get(key) if mode == 0 else tuple[key]
            miliseconds = str(raw)[-3:-1]
            seconds = str(raw)[:-3]
            if len(seconds) == 1:
                seconds = '0' + seconds
            minutes = str(int(seconds)//60)
            return minutes + ':' + seconds + '.' + miliseconds
        # код для парсинга данных с сайта (сейчас перенесено в бд для более шустрой работы)
        '''url = 'https://tmnf.exchange/trackrandom?author=lolsport'
        soup = bs(requests.get(url).content.decode('utf-8'), 'html.parser')
        trackname = soup.find('div', {'class': 'col text-break'}).text.strip()
        id_ = soup.find('div', {'class': 'col-auto flexinfo'}).text.replace('ID', '').strip()
        tracklink = 'https://tmnf.exchange/trackshow/' + id_
        img = tracklink + '/image/0'
        download = 'https://tmnf.exchange' + soup.find('div', {'class': 'col text-right'}).find('a')['href']
        medals = soup.find('td', {'template': 'trackmedals'})['template-data']'''
        '''authortime = formattime(0, medals, 'AuthorTime')
        goldtime = formattime(0, medals, 'GoldTarget')
        silvertime = formattime(0, medals, 'SilverTarget')
        bronzetime = formattime(0, medals, 'BronzeTarget')'''
        def cleaner(txt):
            inp = txt
            singles = 'oiwnmtslgz$'
            for i in singles:
                single = f"${i}"
                if single in inp.lower():
                    inp = inp.replace(single, '')
            while '$' in inp:
                index = inp.index('$')
                inp = inp[:index] + inp[index+4:]
            return inp
        def getwr(mode, apilink):
            wrinfo = requests.get(apilink).json()['Results'][0]
            if mode == 0:
                name = wrinfo['User']['Name']
                time = formattime(1, wrinfo, "ReplayTime")
                date = wrinfo['ReplayAt']
                dateformatted = f"{date[8:10]}.{date[5:7]}.{date[0:4]}"
                return f"{name} ({time}) - {dateformatted}"
            else:
                name = cleaner(wrinfo['Login'])
                time = formattime(1, wrinfo, "Time")
                server = cleaner(wrinfo['Server'])
                return f"{name} ({time}) на сервере {server}"
        offlinerec = getwr(0, f"https://tmnf.exchange/api/replays?trackId={id_}&best=1&count=10&fields=User.Name,ReplayTime,Score,ReplayAt")
        onlinerec = getwr(1, f"https://tmnf.exchange/api/tracks/dedimania?trackId={id_}&count=10&fields=Time,Mode,Login,Server")
        embed = discord.Embed(title=trackname, url=tracklink, color=0x494949)
        embed.add_field(name='Авторское время', value=authortime, inline=True)
        embed.add_field(name='Время на золото', value=goldtime, inline=True)
        if offlinerec is not None:
            embed.add_field(name='Оффлайн-рекорд', value=offlinerec, inline=False)
        if onlinerec is not None:
            embed.add_field(name='Онлайн-рекорд', value=onlinerec, inline=True)
        embed.add_field(name='_ _', value=f'[Скачать карту]({download})', inline=False)
        embed.set_thumbnail(url = img)
        return embed
    if len(input) > 1:
        if re.fullmatch("[A-Za-z][0-5]?[0-9]?[0-9]-[0-5]?[0-9]?[0-9]", input):
            pack = re.search("[A-Za-z]", input).group(0).upper()
            firstnum = int(re.search("[A-Za-z]([0-9]+)-", input).group(1))
            lastnum = int(re.search("-([0-9]+)", input).group(1))
            rawlist = glob.glob("lolmaps/*")
            tozip = []
            curnum = firstnum
            while curnum < lastnum+1:
                for i in rawlist:
                    if pack in i and '{0:03}'.format(curnum) in i:
                        tozip.append(i)
                        break
                curnum += 1
            zipname = f"lolmaps/lolsport {input}.zip"
            with zipfile.ZipFile(zipname, 'w') as zipMe:        
                for file in tozip:
                    zipMe.write(file, compress_type=zipfile.ZIP_DEFLATED)
            f = discord.File(zipname, filename=None, spoiler=False)
            await ctx.reply(file=f)
            os.remove(zipname)
            log(author, f"lolsport range:{input}, zip generated")
        elif re.fullmatch("[A-Za-z][0-5]?[0-9]?[0-9]", input):
            try:
                cursor = sql.execute('SELECT * FROM lolsport WHERE pack="' + input[0].upper() + '" AND num="' + '{0:03}'.format(int(input[1:])) + '"').fetchone()
                embed = embedgen(cursor)
                await ctx.reply(embed=embed)
                log(author, f"lolsport searching for {input}: success!")
            except sqlite3.OperationalError:
                await ctx.reply("Такой мапы нету ты ошибся номером друг")
                log(author, f"lolsport searching for {input}: error not found")
        else:
            await ctx.reply('Ты чёт не так делаешь.\nЕсли тебе нужно найти определённую мапу, юзай шаблон "xxlol [*буква пака*][*номер карты*]". Например, "xxlol k234".\nЕсли же нужно скачать целый пак карт, для этого есть шаблон "xxlol [*буква пака*][*номер первой карты в диапазоне*]-[*номер последней карты*]". Например, "xxlol a3-200".\nА, ну и ещё на каждую букву существует не больше 500 мап. Вооот.')
            log(author, f"lolsport {input} error")
    else:
        embed = embedgen(sql.execute(f"SELECT * FROM lolsport ORDER BY RANDOM() LIMIT 1").fetchone())
        await ctx.reply(embed=embed)
        log(author, f"lolsport random")

@bot.command(aliases=['praz', 'day'])
async def party(ctx):
    url = 'https://kakoysegodnyaprazdnik.ru/'
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
    req = requests.get(url, headers=headers)
    soup = bs(req.content.decode('utf-8'), 'html.parser')
    currentday = soup.find('h2', class_="mainpage").text
    praz = soup.find_all('span', itemprop='text')
    items = []
    for item in praz:
        items.append(item.text)
    final = '\n'.join(random.sample(items,10))
    await ctx.send(embed=discord.Embed(title=currentday, description=final, color=0xf50392))

@bot.command()
async def scotland(ctx):
    author = ctx.message.author
    scurl = "https://www.youtube.com/watch?v=ktJpZbNB-OY"
    kr = await ctx.send(scurl)
    await kr.add_reaction("\U000026BD")
    await kr.add_reaction("\U0001F1F8")
    await kr.add_reaction("\U0001F1E8")
    await kr.add_reaction("\U0001F1F4")
    await kr.add_reaction("\U0001F1F9")
    await kr.add_reaction("<:scotland:825323954662539344>")
    await kr.add_reaction("\U0001F1F1")
    await kr.add_reaction("\U0001F1E6")
    await kr.add_reaction("\U0001F1F3")
    await kr.add_reaction("\U0001F1E9")
    await kr.add_reaction("\U0001F984")
    log(author, 'scotland')

@bot.command()
async def bible(ctx, *args):
    inp = ' '.join(args)
    notf = ['Ничего не найдено. Вернись, когда преисполнишься.', 'Небогоугодная хуйня. Сходи в церковь и попробуй ещё раз.', 'Ты точно читал библию, сын мой?']
    found = False
    with open('bible.txt', encoding = 'utf8') as f:
        s = f.read().splitlines()
        if len(inp) <= 1:  
            d = random.choice(s).split('|')
            embed = discord.Embed(title=d[2], description=d[3], color=0x7fc7ff)
            found = True
            await ctx.send(embed=embed)
        elif len(inp) > 1:
            for verse in s:
                if inp[1:] in verse or inp[1:] in verse.lower():
                    entries = verse.split('|')
                    embed = discord.Embed(title=entries[2], description=entries[3], color=0x7fc7ff)
                    found = True
                    await ctx.send(embed=embed)
                    break
        if found == False:
            await ctx.reply(random.choice(notf))

# НЕ РАБОТАЕТ
@bot.command(aliases=['avatar', 'pfp'])
async def ava(ctx, user : discord.Member=None):
    if user == None:
        await ctx.reply('Ты либо пытаешься добыть аву у пустоты, либо не юзаешь пинг. Либо страдаешь хернёй. Не надо так.')
    elif user:
        embed = discord.Embed(description='Аватарка юзера '+str(user)+':', color=0xb33700)
        embed.set_image(url=str(user.avatar_url))
        await ctx.send(embed=embed)

def searcher(data, embedfunc):
    print(data[0])
    embedfunc()

@bot.command(aliases=['howlong', 'beat'])
async def hltb(ctx, *args):
    def embedgen(data):
        print(data['game_name'])
    url = 'https://howlongtobeat.com/api/search'
    ua = UserAgent()
    headers = {
        'content-type': 'application/json',
        'accept': '*/*',
        'User-Agent': ua.random.strip(),
        'referer': 'https://howlongtobeat.com/'
    }
    jpay = {
        'searchType': "games",
        'searchTerms': args,
        'searchPage': 1,
        'size': 100,
        'searchOptions': {
            'games': {
                'userId': 0,
                'platform': "",
                'sortCategory': "popular",
                'rangeCategory': "main",
                'rangeTime': {
                    'min': 0,
                    'max': 0
                },
                'gameplay': {
                    'perspective': "",
                    'flow': "",
                    'genre': ""
                },
                'modifier': "",
            },
            'users': {
                'sortCategory': "postcount"
            },
            'filter': "",
            'sort': 0,
            'randomizer': 0
        }
    }
    payload = json.dumps(jpay)
    resp = requests.post(url, headers=headers, data=payload)
    resp = resp.json()
    data = resp['data'][0]
    if not data:
        await ctx.reply('Игр по твоему запросу не было найдено. Давай ещё разок.')
    elif len(data) == 1:
        print(1)
        embedgen(data)
    else:
        print(2)
        searcher(data, embedgen(data))


# ОТВЕСТИ ФУНКЦИОНАЛ ПОИСКА НА ОСНОВЕ МАССИВА И ОТОБРАЖЕНИЯ РЕЗУЛЬТАТОВ В ОТДЕЛЬНУЮ ФУНКЦИЮ? CTX.CHANNEL.HISTORY - В АРГУМЕНТЫ?
@bot.command()
async def mult(ctx):
    firstdisplayeditem = 0
    possible = []
    sovp = ''
    pas = False
    exiting = False
    class SearchNavButtons(discord.ui.View):
        @discord.ui.button(label="<<", row=0, style=discord.ButtonStyle.primary)
        async def first_button_callback(self, interaction, button):
            nonlocal firstdisplayeditem, possible, sovp
            firstdisplayeditem -= 20
            if firstdisplayeditem < 0:
                newfirst = 0
                while newfirst+20 < len(possible):
                    newfirst += 20
                firstdisplayeditem = newfirst
            sovp = ''
            for i in range(firstdisplayeditem, firstdisplayeditem+20):
                try:
                    sovp += possible[i] + '\n'
                except IndexError:
                    break
            embed = discord.Embed(title='Результатов поиска: '+str(len(possible)), description=sovp, color=0x763514)
            await interaction.response.edit_message(embed=embed)
        @discord.ui.button(label=">>", row=0, style=discord.ButtonStyle.primary)
        async def second_button_callback(self, interaction, button):
            nonlocal firstdisplayeditem, possible, sovp
            firstdisplayeditem += 20
            if firstdisplayeditem > len(possible):
                firstdisplayeditem = 0
            sovp = ''
            for i in range(firstdisplayeditem, firstdisplayeditem+20):
                try:
                    sovp += possible[i] + '\n'
                except IndexError:
                    break
            embed = discord.Embed(title='Результатов поиска: '+str(len(possible)), description=sovp, color=0x763514)
            await interaction.response.edit_message(embed=embed)
        @discord.ui.button(label="Отмена", row=0, style=discord.ButtonStyle.primary)
        async def third_button_callback(self, interaction, button):
            nonlocal exiting
            exiting = True
            await interaction.response.edit_message(content='ок понел принел галя у нас отмена', embed=None, view=None)
    url = 'https://delicious-fruit.com/ratings/full.php?s=boshy'
    req = requests.get(url)
    soup = bs(req.content.decode('utf-8'), 'html.parser')
    dump = soup.find('tbody')
    if not dump:
        await ctx.reply('По твоему запросу ничего не найдено. Подумой и повтори.')
    else:
        names = dump.find_all('a')
        if len(names) > 100:
            await ctx.reply('Слишком много результатов. Давай поконкретнее.')
        else:
            for name in names:
                possible.append(f"{names.index(name)+1}. {name.text}")
            if len(possible) > 20:
                for i in range(firstdisplayeditem, firstdisplayeditem+20):
                    try:
                        sovp += possible[i] + '\n'
                    except IndexError:
                        break
            else:
                for item in possible:
                    sovp = sovp + item + '\n'
            embed = discord.Embed(title='Результатов поиска: '+str(len(possible)), description=+sovp, color=0x763514)
            await ctx.reply(embed=embed, view=SearchNavButtons()) if len(possible) > 20 else await ctx.reply(embed=embed)
            def check(m):
                return m.author == ctx.author and m.channel == ctx.message.channel
            while pas == False:
                wait = await bot.wait_for('message', check=check)
                async for msg in ctx.channel.history(limit = 1):
                    inp = msg.content.lower()
                if not inp.isdigit() or not int(inp) in range(1, len(sovp.split('\n'))):
                    f = discord.File("sounds/wrong.mp3", filename=None, spoiler=False)
                    await ctx.reply(file=f)
                if exiting:
                    return
                else:
                    pas = True
            if pas:
                await ctx.reply(f"{inp} {possible[int(inp)-1].split('.')[1].lstrip()}")
            # ОТПРАВКА ЗАПРОСА

@bot.command()
async def torus(ctx, *, arg):
    layout = dict(zip(map(ord, "qwertyuiop[]asdfghjkl;'zxcvbnm,./`"
                               'QWERTYUIOP{}ASDFGHJKL:"ZXCVBNM<>?~'),
                               "йцукенгшщзхъфывапролджэячсмитьбю.ё"
                               'ЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ,Ё'))
    await ctx.reply('```' + ('{}'.format(arg).translate(layout)) + '```', mention_author=False)

# -- МЬЮЗИК-БОТ --
'''queue = []

yt_dlp.utils.bug_reports_message = lambda: ''

ytdl_format_options = {
    'format': 'bestaudio/best',
    'outtmpl': '%(extractor)s-%(id)s-%(title)s.%(ext)s',
    'restrictfilenames': True,
    'noplaylist': True,
    'nocheckcertificate': True,
    'ignoreerrors': False,
    'logtostderr': False,
    'quiet': True,
    'no_warnings': True,
    'default_search': 'auto',
    'source_address': '0.0.0.0'
}

ffmpeg_options = {
    'options': '-vn'
}

ytdl = yt_dlp.YoutubeDL(ytdl_format_options)

class YTDLSource(discord.PCMVolumeTransformer):
    def __init__(self, source, *, data, volume=0.5):
        super().__init__(source, volume)
        self.data = data
        self.title = data.get('title')
        self.url = data.get('url')

    @classmethod
    async def from_url(cls, url, *, loop=None, stream=False, play=False):
        loop = loop or asyncio.get_event_loop()
        data = await loop.run_in_executor(None, lambda: ytdl.extract_info(url, download=not stream or play))
        if 'entries' in data:
            data = data['entries'][0]
        filename = data['url'] if stream else ytdl.prepare_filename(data)
        return cls(discord.FFmpegPCMAudio(filename, **ffmpeg_options), data=data)

@bot.command(aliases=['p'])
async def play(ctx, message):
    try:
        async with ctx.typing():
            player = await YTDLSource.from_url(message, loop=bot.loop, stream=True)
            channel = ctx.author.voice.channel
            if len(queue) == 0:
                queue[0] = player
                i = 0
                while i < len(queue):
                    try:
                        vc = channel.connect()
                        vc.play(queue[i], after=lambda e: print('Player error: %s' % e) if e else None)
                    except:
                        pass
                    i += 1
                await ctx.send(f':mag_right: **Searching for** ``' + message + '``\n<:youtube:763374159567781890> **Now Playing:** ``{}'.format(player.title) + "``")
            else:
                queue[len(queue)] = player
                await ctx.send(f':mag_right: **Searching for** ``' + message + '``\n<:youtube:763374159567781890> **Added to queue:** ``{}'.format(player.title) + "``")
    except:
        await ctx.send("Something went wrong - please try again later!")

@bot.command()
async def pause(ctx):
    voice = get(bot.voice_clients, guild=ctx.guild)
    voice.pause()
    user = ctx.message.author.mention
    await ctx.send(f"Bot was paused by {user}")

@bot.command()
async def resume(ctx):
    voice = get(bot.voice_clients, guild=ctx.guild)
    voice.resume()
    user = ctx.message.author.mention
    await ctx.send(f"Bot was resumed by {user}")'''

# -- РАДИО --
@bot.command(aliases=['rnp'])
async def radio(ctx):
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'}
    reqs = requests.get('http://88.150.230.110:34522', headers=headers)
    reqs.encoding='windows-1251'
    soup = bs(reqs.text, 'html.parser')
    items = soup.find_all('td')
    songname = ''
    radio_is_online = False
    for i in items:
        if ']' in i.text:
            songname = i.text
            radio_is_online = True
            break
    if radio_is_online:
        uploader, song = songname.split(']')
        await ctx.reply(f':minidisc: **Сейчас играет:**\n{song.lstrip()}\n**Добавил:** {uploader}')
    else:
        await ctx.reply('Радио выключено по причинческим технинам или хост лёг спать, попробуй ещё раз позднее')

@bot.command(aliases=['rh'])
async def radiohistory(ctx):
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'}
    reqs = requests.get('http://88.150.230.110:34522/played.html', headers=headers)
    reqs.encoding='windows-1251'
    soup = bs(reqs.text, 'html.parser')
    items = soup.find_all('tr')
    trackscount = 0
    historylist = ''
    for i in range(len(items)-4, 0, -1):
        songraw = items[i]
        if trackscount == 10:
            break
        if len(items[i]) < 2:
            continue
        songname = songraw.find_all('td')[1].text
        if ']' in songname:
            trackscount += 1
            uploader, song = songname.split(']')
            np = ''
            if "Current Song" in song:
                np = '**Играет прямо сейчас**'
                song = song.replace('Current Song', '')
            historylist = f"{historylist}{song.lstrip()} [{uploader}] {np}\n"
    await ctx.reply(historylist)


@bot.command(aliases=['rc'])
async def radioconnect(ctx, *args):
    inp = ' '.join(args)
    radiostations = {'soma':'https://ice6.somafm.com/cliqhop-256-mp3',
                     'ssr1':'https://systrum.net:8443/SSR1',
                     'ssr2':'https://systrum.net:8443/SSR2',
                     'unitoo':'https://radio.unitoo.it/listen/liveradio/radio-bestq.mp3',
                     'hdd':'http://radio.40gb.club/radio/8010/HD40Fm_Lite.mp3',
                     'synth':'https://stream.nightride.fm/chillsynth.mp3',
                     'nride':'https://stream.nightride.fm/nightride.mp3'}
    channel = ctx.message.author.voice.channel
    global player
    if len(inp) == 1:
        try:
            player = await channel.connect()
        except:
            pass
        player.play(discord.FFmpegPCMAudio('http://88.150.230.110:34522'))
    else:
        if radiostations[inp]:
            try:
                player = await channel.connect()
            except:
                player.stop()
            player.play(discord.FFmpegPCMAudio(radiostations[inp]))
        if not inp in radiostations:
            await ctx.reply('Такой радиостанции ещё не придумали, не пытайся.')

@bot.command(aliases=['rskip'])
async def radioskip(ctx):
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'}
    reqs = requests.get('http://88.150.230.110:34522', headers=headers)
    reqs.encoding='windows-1251'
    soup = bs(reqs.text, 'html.parser')
    items = soup.find_all('td')
    songname = ''
    radio_is_online = False
    for i in items:
        if ']' in i.text:
            songname = i.text
            radio_is_online = True
            break
    if radio_is_online:
        uploader, song = songname.split(']')
    else:
        await ctx.reply('Радио не робит, скипать нечего, чел ты чего')
    requester = str(ctx.message.author)
    await ctx.reply(f'Принял. В скором времени **{song}** будет скипнут.')
    me = await bot.fetch_user(447258887666663425)
    await me.send(f'**{requester}** проголосовал за скип текущего трека!\nСейчас играет: **{song}** от **{uploader}**')

wrong_str = ["чё?", "по-русски говорите, русский человек", "ты намеренно хуйню порешь, пёс?", "неправильно, попробуй ещё раз", "ты дурак что ли, эй", "лееее куда преш невидеш команда не та", "пиши нормально лол", "я те щас башку оторву, честное слово", "не понел", "оно немножечко не так пишется, тебе объяснить?", "а теперь ещё раз, медленнее и аккуратнее", "икскьюзьми?"]
@bot.event
async def on_command_error(ctx, error):
    author = str(ctx.message.author)
    missingarg_str = ["Аргумента нету, слушай. Без него ваще не могу.", "Видишь аргументы? И я не вижу, а они есть. Дуй в xxhelp и чекай, где обосрался.", "Не хватает аргумента. Перечитай ещё раз строчку с командой в xxhelp, чтобы уж точно понять, как ей пользоваться.", "Ошибка стоп-ноль-ноль-ноль-ноль-ноль-ААААА: аргумент не найден. Пропиши xxhelp и перечитай строчку с командой.", "Аргумента нет, ничё делать не буду. Шуруй в xxhelp.", "Где аргумент, Лебовски? Гони аргумент, Лебовски.", "Приписька не найдена. Вали в xxhelp и чтобы такого больше не повторилось, понял?"]
    if isinstance(error, commands.CommandNotFound):
        errmes = await ctx.send(embed=discord.Embed(description=(random.choice(wrong_str)), color=0xb33700))
        await asyncio.sleep(5.0)
        await errmes.delete()
        log(author, 'CommandNotFound')
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.reply(random.choice(missingarg_str), mention_author=True)
        log(author, 'MissingRequiredArgument')
    elif isinstance(error, commands.CommandOnCooldown):
        await ctx.reply('Во избежание дудоса команду можно повторить только через ' + str(round(error.retry_after, 2)) + ' секунд.', mention_author=True)

