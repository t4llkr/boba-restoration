import asyncio
import base64
import binascii
from bs4 import BeautifulSoup as bs
from datetime import datetime
import glob
from PIL import Image, ImageDraw, ImageFont
import random
import re
import requests
import time

import telebot
from telebot import types

print("i will eat your soul")

import sqlite3
from sqlite3 import Error

global db
db = sqlite3.connect('dbimport/descs.sqlite', check_same_thread=False)
global sql
sql = db.cursor()

def msglen(msg):
    return len(msg.text.split())

def args(msg):
    raw = msg.text.split()[1:]
    args = ''
    for i in raw:
        args += i + ' '
    return args[:-1]

def multiple_replace(target_str, replace_values):
    for i, j in replace_values.items():
        target_str = target_str.replace(i, j)
    return target_str

def log(author, info):
    with open('logtg.txt', 'a', encoding='utf-8') as file:
        file.write(str(datetime.now()) + ' ' + str(author) + ' ' + info + '\n')

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'привет я буба')
    log(message.from_user.username, 'start')

@bot.message_handler(commands=['fag', 'faggot'])
def fag(message):
    a = random.randint(1, 1000000)
    #a = 111111
    gets = ["", " двойной", " тройной", " четверной", " пятерной"]
    equalcounter = 0
    for i in range(len(str(a)) - 2, -1, -1):
        if str(a)[i] == str(a)[i + 1]:
            equalcounter += 1
        else:
            break
    if equalcounter in range (0, 5) and a%2 == 1:
        bot.send_message(message.chat.id, f"{a}\nты{gets[equalcounter]} пидор")
        log(message.from_user.username, f'fag {a} pdr')
    elif equalcounter == 5 and a%2 == 1:
        bot.send_message(message.chat.id, f"{a}\nты самый гейский гей бля динахуй")
        log(message.from_user.username, f'fag {a} abs_pdr')
    elif a%2 == 0:
        bot.send_message(message.chat.id, f"{a}\nты натурал, поздравляю")
        log(message.from_user.username, f'fag {a} gtr')
    elif a == 69420:
        bot.send_message(message.chat.id, f"{a}\n*n i c e*", parse_mode= 'Markdown')
        log(message.from_user.username, f'fag {a} NICE')

@bot.message_handler(commands=['rzhu', 'joke', 'nuzh', 'nuzhd'])
def rzhu(message):
    fch = sql.execute(f"SELECT * FROM rzhu ORDER BY RANDOM() LIMIT 1").fetchone()[0]
    filename = random.choice(glob.glob("rzhu//" + str(random.randint(0, 18)) + '.mp3'))
    with open(filename, 'rb') as audio:
        bot.send_audio(message.chat.id, audio, caption=fch)
    log(message.from_user.username, 'rzhu')

#АЙДИ СООБЩЕНИЙ НЕ ГЛОБАЛЕН, КОМАНДА НЕ НУЖНА
'''@bot.message_handler(commands=['roll'])
def roll(message):
    bot.send_message(message.chat.id, message.id)'''

@bot.message_handler(commands=['2d', 'hen', 'hentai'])
def hen(message):
    filename = random.choice(glob.glob("2d/*"))
    cap = random.choice(["лови аптечку", "гуляй рука балдей писюн", "время приручить своего удава", "на, еш", "ктрл-в можно делать одной рукой, держу в курсе", "контент пожаловал", "тянучек заказывали?", "приложи хуй к экрану", "найдёшь говняк - кричи", "нравится - сохраняй, не нравится - предлагай", "дрочить подано"])
    with open(filename, 'rb') as img:
        bot.send_photo(message.chat.id, img, caption=cap)
    log(message.from_user.username, f'2d {filename[2:]}')

@bot.message_handler(commands=['bashorg', 'bash', 'quote'])
def bash(message):
    if msglen(message) == 1:
        cursor = sql.execute(f"SELECT * FROM bashquotes ORDER BY RANDOM() LIMIT 1").fetchone()
        log(message.from_user.username, f'bash {cursor[0]}')
        bot.send_message(message.chat.id, f"*{cursor[0]}, {cursor[1]}*\n{cursor[2]}", parse_mode="markdown")
    else:
        cursor = sql.execute(f"SELECT * FROM bashquotes WHERE num = '#{args(message)}'").fetchone()
        if not cursor:
            bot.send_message(message.chat.id, 'Цитаты с таким номером не существует. Попробуй ещё раз.')
        else:
            bot.send_message(message.chat.id, f"``*{cursor[0]}, {cursor[1]}*``\n{cursor[2]}", parse_mode="markdown")
            log(message.from_user.username, f'bash arg:{cursor[0]}')

# ВИДОСЫ ИЛИ ГИФКИ ОТПРАВЛЯЮТСЯ КАК ПИКЧИ
@bot.message_handler(commands=['frog'])
def frog(message):
    filename = random.choice(glob.glob("funnyfrogs/*"))
    with open(filename, 'rb') as img:
        bot.send_photo(message.chat.id, img)
    log(message.from_user.username, f'frog {filename}')

# ВИДОСЫ ИЛИ ГИФКИ ОТПРАВЛЯЮТСЯ КАК ПИКЧИ
@bot.message_handler(commands=['cat'])
def cat(message):
    filename = random.choice(glob.glob("catz/*"))
    with open(filename, 'rb') as img:
        bot.send_photo(message.chat.id, img)
    log(message.from_user.username, f'cat {filename}')

# ВИДОСЫ ИЛИ ГИФКИ ОТПРАВЛЯЮТСЯ КАК ПИКЧИ
@bot.message_handler(commands=['pepe'])
def pepe(message):
    filename = random.choice(glob.glob("pepe/*"))
    with open(filename, 'rb') as img:
        bot.send_photo(message.chat.id, img)
    log(message.from_user.username, f'pepe {filename}')

@bot.message_handler(commands=['webm'])
def webm(message):
    cursor = sql.execute(f"SELECT * FROM webm WHERE used=0 ORDER BY RANDOM() LIMIT 1").fetchone()
    if not cursor:
        unuseall = sql.execute('UPDATE webm SET used = 0')
        cursor = sql.execute(f"SELECT * FROM webm WHERE used=0 ORDER BY RANDOM() LIMIT 1").fetchone()
        log(message.from_user.username, f'webm RESET')
    vid = cursor[0]
    markasused = sql.execute(f'UPDATE webm SET used = 1 WHERE name = "{vid}"')
    db.commit()
    used = sql.execute("SELECT COUNT(*) FROM webm WHERE used=1").fetchone()
    total = sql.execute("SELECT COUNT(*) FROM webm").fetchone()
    cap = f"`{cursor[0].partition('/')[2]}\n{str(used[0])}/{str(total[0])}`"
    bot.send_video(message.chat.id, open(vid, 'rb'), caption=cap, supports_streaming=True, parse_mode="markdown")
    log(message.from_user.username, f'webm {str(used[0])} {vid}')

@bot.message_handler(commands=['dice'])
def dice(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'в сообщении с командой обязательно прописывай количество граней. или количество кубиков с определённым количеством граней, по типу */dice 3d100*.', parse_mode="markdown")
    else:
        mult = 0
        multisalpha = False
        if 'd' in args(message):
            divide = args(message).split('d')
            if divide[0] != '':
                mult = int(divide[0])
                if mult > 100:
                    bot.send_message(message.chat.id, 'Самый умный тут чтоле?')
                    log(message.from_user.username, f'dice toomanydices')
                else:
                    dicesum = 0
                    multstr = ''
                    for i in range(0, mult):
                        r = random.randint(1, int(divide[1]))
                        multstr = multstr + str(r) + '  '
                        dicesum += r
                    bot.send_message(message.chat.id, 'Выпавшее число на ' + str(mult)+' костях из '+str(divide[1])+' граней:\n🎲\t*'+ multstr + '*\nСумма: '+str(dicesum), parse_mode="markdown")
                    log(message.from_user.username, f'dice ({str(mult)}) to {str(divide[1])}, result: {multstr.replace("  ", " ")}; (sum: {dicesum})')
            else:
                diap = random.randint(1, int(divide[1]))
                bot.send_message(message.chat.id, 'Выпавшее число на кости из ' + str(divide[1]) + ' граней:\n' + '🎲 *' + str(diap) + '*', parse_mode="markdown")
                log(message.from_user.username, f'dice to {str(divide[1])}, result: {diap}')
        elif len(args(message)) > 10:
            bot.send_message(message.chat.id, 'MemoryError: stack overflow (status code: 0x00p0sh3ln4hu1)')
            log(message.from_user.username, 'dice overflow')
        elif args(message).startswith("-"):
            bot.send_message(message.chat.id, 'ты алису в зазеркалье тут не устраивай, ок?')
            log(message.from_user.username, 'dice minus_error')
        elif args(message) == '0':
            bot.send_message(message.chat.id, 'ты как кость без граней себе представляешь, умник?')
            log(message.from_user.username, 'dice 0')
        elif args(message) == '1':
            bot.send_message(message.chat.id, 'Выпавшее число на кости из 1 грани:\n🎲 *1*\nА чего ты ещё ожидал?', parse_mode="markdown")
            log(message.from_user.username, 'dice 1')
        else:
            diap = random.randint(1, int(args(message)))
            bot.send_message(message.chat.id, 'Выпавшее число на кости из ' + str(args(message)) + ' граней:\n' + '🎲 *' + str(diap) + '*', parse_mode="markdown")
            log(message.from_user.username, f'dice to {args(message)}, result: {diap}')

@bot.message_handler(commands=['ost'])
def ost(message):
    datenum = int(time.strftime('%j'))
    # datenum = 5
    year = int('%d' % datetime.now().year)
    if year % 4 == 0:
        blin = 366
    else:
        blin = 365
    ostalos = blin - datenum
    skl = ostalos % 10
    if skl == 1:
        bot.send_message(message.chat.id, 'Блин блинский, до нового года остался ' + str(ostalos) + ' день')
    if skl in range(2, 5):
        bot.send_message(message.chat.id, 'Блин блинский, до нового года осталось ' + str(ostalos) + ' дня')
    if skl == 0 or skl in range(5, 10):
        bot.send_message(message.chat.id, 'Блин блинский, до нового года осталось ' + str(ostalos) + ' дней')
    log(message.from_user.username, f'ost {ostalos}')

@bot.message_handler(commands=['obl', 'oblique'])
def oblique(message):
    with open('oblique_strategies.txt', encoding = 'utf8') as f:
        lines = f.read().splitlines()
        chosen = random.choice(lines)
        bot.send_message(message.chat.id, chosen)
    log(message.from_user.username, f'oblique: {chosen}')

@bot.message_handler(commands=['cement'])
def cement(message):
    filename = random.choice(glob.glob("sdnem/*"))
    with open(filename, 'rb') as img:
        bot.send_photo(message.chat.id, img)
    log(message.from_user.username, f'cement {filename}')

@bot.message_handler(commands=['praz', 'party', 'day'])
def party(message):
    url = 'https://kakoysegodnyaprazdnik.ru/'
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
    req = requests.get(url, headers=headers)
    soup = bs(req.content.decode('utf-8'), 'lxml')
    day = soup.find('h2', class_="mainpage").text
    praz = soup.find_all('span', itemprop='text')
    items = []
    for item in praz:
        items.append(item.text)
    spis = random.sample(items,10)
    final = '\n'.join(spis)
    bot.send_message(message.chat.id, f"*{day}*\n{final}", parse_mode="markdown")
    log(message.from_user.username, 'party')

@bot.message_handler(commands=['bible'])
def bible(message):
    notf = ['Ничего не найдено. Вернись, когда преисполнишься.', 'Небогоугодная хуйня. Сходи в церковь и попробуй ещё раз.', 'Ты точно читал библию, сын мой?']
    found = False
    with open('bible.txt', encoding = 'utf8') as f:
        s = f.read().splitlines()
        if msglen(message) == 1: 
            d = random.choice(s).split('|')
            bot.send_message(message.chat.id, f"*{d[2]}*\n{d[3]}", parse_mode="markdown")
            log(message.from_user.username, f'bible {d[2]}')
            found = True
        elif msglen(message) > 1:
            for verse in s:
                inp = args(message)
                if inp in verse or inp in verse.lower():
                    entries = verse.split('|')
                    bot.send_message(message.chat.id, f"*{entries[2]}*\n{entries[3]}", parse_mode="markdown")
                    log(message.from_user.username, f'bible custom {args(message)}, found: {entries[2]}')
                    found = True
                    break
        if found == False:
           bot.send_message(message.chat.id, random.choice(notf))

@bot.message_handler(commands=['anek'])
def anek(message):
    filename = random.choice(glob.glob("anek//*"))
    with open(filename, 'rb') as audio:
        bot.send_audio(message.chat.id, audio)
    log(message.from_user.username, f'anek {filename.split(" ")[0]}')

@bot.message_handler(commands=['fortune', 'fortunecookie', 'fcookie'])
def fortune(message):
    idd = str(message.chat.id) + '.' + str(message.id)
    initialpoints = [0, 70, 90, 105]
    if msglen(message) == 1:
        with open('fortunes.txt', encoding = 'utf8') as file:
            fortunes = file.read().split('\n\n')
            msg = random.choice(fortunes)
        linecount = 0
        for line in msg.split('\n'):
            linecount += 1
        paper = f"bg{linecount}.png"
        initialpoint = initialpoints[linecount]
        '''if linecount == 1:
            paper = "bg1.png"
            initialpoint = 70
        elif linecount == 2:
            paper = "bg2.png"
            initialpoint = 90
        elif linecount == 3:
            paper = "bg3.png"
            initialpoint = 105'''
        with Image.open(paper).convert("RGBA") as im:
            W, H = (im.width, im.height)
            font = ImageFont.truetype("UpheavalPro-Regular.ttf", 40, encoding='UTF-8')
            #im = Image.new("RGBA",(W,H),"yellow")
            draw = ImageDraw.Draw(im)
            offset = 0
            for line in msg.split('\n'):
                w, h = draw.textsize(line, font=font)
                draw.text(((W-w)/2,(initialpoint+offset)/2), line, fill="black", font=font)
                offset += 66
            imgs = im.save("fortune/autogenerated/" + idd + ".png")
            with open("fortune/autogenerated/" + idd + ".png", 'rb') as img:
                bot.send_photo(message.chat.id, img)
            log(message.from_user.username, 'fortune ' + msg.replace("\n", "/"))
    else:
        linecount = 0
        overflow = False
        toomuchrows = False
        for line in args(message).split('/'):
            linecount += 1
            if len(line) > 22:
                overflow = True
                break
        if linecount in range(1, 4):
            paper = f"bg{linecount}.png"
            initialpoint = initialpoints[linecount]
        '''if linecount == 1:
            paper = "bg1.png"
            initialpoint = 70
        elif linecount == 2:
            paper = "bg2.png"
            initialpoint = 90
        elif linecount == 3:
            paper = "bg3.png"
            initialpoint = 105'''
        elif linecount > 3:
            toomuchrows = True
        if overflow:
            bot.send_message(message.chat.id, 'Длина строк не должна превышать 22 символа!')
        elif toomuchrows:
            bot.send_message(message.chat.id, 'Выходит слишком много строк! Юзай максимум три.')
        else:
            with Image.open(paper).convert("RGBA") as im:
                W, H = (im.width, im.height)
                font = ImageFont.truetype("UpheavalPro-Regular.ttf", 40, encoding='UTF-8')
                #im = Image.new("RGBA",(W,H),"yellow")
                draw = ImageDraw.Draw(im)
                offset = 0
                for line in args(message).split('/'):
                    w, h = draw.textsize(line, font=font)
                    draw.text(((W-w)/2,(initialpoint+offset)/2), line, fill="black", font=font)
                    offset += 66
                imgs = im.save("fortune/custom/" + idd + ".png")
                with open("fortune//custom//" + idd + ".png", 'rb') as img:
                    bot.send_photo(message.chat.id, img)
                log(message.from_user.username, f'fortune custom {args(message)}')

@bot.message_handler(commands=['lemur'])
def lemur(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь поменять.')
    else:
        rep = {"п":"б", "П":"Б", "к":"г", "К":"Г", "т":"д", "Т":"Д", "с":"з", "С":"З", "ф":"в", "Ф":"В", "ш":"ж", "Ш":"Ж", "p":"b",
               "P":"B", "t":"d", "T":"D", "f":"v", "F":"V", "k":"g", "K":"G", "s":"z", "S":"Z", "c":"g", "C":"G"}
        obsh = multiple_replace(args(message), rep)
        bot.send_message(message.chat.id, f"`{obsh}`", parse_mode="markdown")
    log(message.from_user.username, f'lemur {args(message)}')

@bot.message_handler(commands=['les'])
def les(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь поменять.')
    else:
        inp = args(message)
        res = ""
        n = 0
        prep = "ёЁйцукенгшщзхъфывапролджэячсмитьбюЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮqwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM"
        for i in inp:
            if i in prep:
                if(n % 2 == 0):
                    res += i.lower()
                else:
                    res += i.upper()
                n += 1
            else:
                res += i
        bot.send_message(message.chat.id, f"`{res}`", parse_mode="markdown")
        log(message.from_user.username, f'les {args(message)}')

@bot.message_handler(commands=['og', 'oldg', 'oldgames'])
def oldg(message):
    host = 'https://old-games.ru/game/'
    for i in range(0, 20):
        rng = str(random.randint(0, 13079))
        # url = 'https://www.old-games.ru/game/10538.html'
        url = host + rng + '.html'
        l = requests.get(url)
        if l.status_code == 200:
            break
        elif l.status_code == 404:
            pass
    soup = bs(l.content.decode('utf-8'), 'lxml')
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
    if screenlist:
        img = random.choice(screenlist)
    else:
        img = 'https://cdn.discordapp.com/attachments/883101706756436008/897900086284156980/nocover-rus-0000_down2.jpg'
    cap = f"*{title}*\n*Жанр:* {genre}\n*Язык:* {transf}\n*Разработчик:* {devsf[:-2]}\n*Издатель:* {publisher}\n*{rec[0]}: *{rec[1]}\n*{users[0]}:* {users[1]}"
    buttons = [types.InlineKeyboardButton('Подробнее', url=url),
               types.InlineKeyboardButton('Скачать игру', url=download)]
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(*buttons)
    bot.send_photo(message.chat.id, img, caption=cap, parse_mode="Markdown", reply_markup=keyboard)
    log(message.from_user.username, f'oldg {rng}')

@bot.message_handler(commands=['fruit', 'fangame', 'fg'])
def fruit(message):
    inp = args(message)
    if msglen(message) == 1:
        site = 'https://delicious-fruit.com/ratings/game_details.php?random=1'
        #site = 'https://delicious-fruit.com/ratings/game_details.php?id=21809'
        #site = 'https://delicious-fruit.com/ratings/game_details.php?id=26412'
        l = requests.get(site)
        soup = bs(l.content, "lxml")
        title = soup.find("meta",  property="og:title")
        ee = str(title["content"] if title else "No meta title given")
        au = soup.find('h2', id='creator-label')
        ce = ''
        authors = au.find_all('a')
        if len(authors) > 1:
            auth_str = 'Авторы'
        else:
            auth_str = 'Автор'
        for i in authors:
            ce = ce + i.text + ', '
        url = soup.find("meta",  property="og:url")
        de = str(url["content"] if url else "No meta title given")
        rating = soup.find("span", {"id": "avgRating"})
        sed = (rating.text + '\n').replace(' / ', '/')
        diff = soup.find("span", {"id": "avgDifficulty"})
        ted = (diff.text + '\n').replace(' / ', '/')
        links = soup.find('a', class_='standalone').get('href')
        rew = str(soup.find('h2', text=re.compile('Reviews:'))).replace('<h2 style="clear:both;">', '').replace('Reviews:</h2>', '').replace('<h2>', '')
        tag = soup.findAll('a', text=re.compile(' \('))
        tagd = 'Теги: '
        for item in tag:
            tagd = tagd + item.text + ', '
        if tagd == "Теги: ":
            tagd = "Тегов нет!!"
        pic = requests.get(de)
        ssoup = bs(pic.content.decode('utf-8'), 'lxml')
        images = ssoup.find_all(class_=re.compile("pi"))[0].findAll('img')
        if str(images[0]) == '<img src=""/>':
            imgg = ('https://cdn.discordapp.com/attachments/806477880305254413/1122850158493831268/noimage.png')
        else:
            imgg = ('https://delicious-fruit.com' + random.choice(images).get('src') + ".png")
        yeslink = ''
        if not links:
            yeslink = '\n[<b>Скачивание недоступно</b>]'
        cap = f"<b>{ee}\n{auth_str}:</b> {ce[:-2]}\n<b>Качество:</b> {sed}<b>Сложность:</b> {ted}<b>Кол-во оценок:</b> {rew}\n<b>Теги:</b> {tagd[:-2].replace('Теги: ', '')}{yeslink}"
        buttonsnormal = [types.InlineKeyboardButton('Подробнее', url=de),
                   types.InlineKeyboardButton('Скачать фангейм', url=links)]
        buttonsnotavail = [types.InlineKeyboardButton('Подробнее', url=de),
                   types.InlineKeyboardButton('Найти в архиве', url=f"https://archive.dappermink.com/search?q={ee}")]
        keyboard = types.InlineKeyboardMarkup(row_width=2)
        if links:
            keyboard.add(*buttonsnormal)
        else:
            keyboard.add(*buttonsnotavail)
        bot.send_photo(message.chat.id, imgg, caption=cap, parse_mode="HTML", reply_markup=keyboard)
        log(message.from_user.username, f'fruit {ee}')
    else:
        wanna = 'wanna'
        bethe = 'be the'
        if bethe in inp.lower() or wanna in inp.lower():
            for char in inp.split():
                if char == wanna or bethe in inp:
                    bot.send_message(message.chat.id, 'Давай договоримся: вводи название нужного тебе фангейма без вот этих вот "i wanna be the", так как они и так есть у каждого фангейма. Пиши коротко и по делу')
                    break
        elif len(inp) < 4:
            bot.send_message(message.chat.id, 'Слишком короткий запрос. Вводи подробнее.')
        else:
            host = 'https://delicious-fruit.com'
            url = 'https://delicious-fruit.com/ratings/full.php?s=' + inp.replace(' ', '+')
            req = requests.get(url)
            soup = bs(req.content.decode('utf-8'), 'lxml')
            dump = soup.find('tbody')
            if not dump:
                bot.send_message(message.chat.id, 'По твоему запросу ничего не найдено. Подумой и повтори.')
            else:
                names = dump.find_all('a')
                if len(names) == 1:
                    site = 'https://delicious-fruit.com' + str(names[0].get('href'))
                    l = requests.get(site)
                    soup = bs(l.content, "lxml")
                    title = soup.find("meta",  property="og:title")
                    ee = str(title["content"] if title else "No meta title given")
                    au = soup.find('h2', id='creator-label')
                    ce = ''
                    authors = au.find_all('a')
                    if len(authors) > 1:
                        auth_str = 'Авторы'
                    else:
                        auth_str = 'Автор'
                    for i in authors:
                        ce = ce + i.text + ', '
                    url = soup.find("meta",  property="og:url")
                    de = str(url["content"] if url else "No meta title given")
                    rating = soup.find("span", {"id": "avgRating"})
                    sed = (rating.text + '\n').replace(' / ', '/')
                    diff = soup.find("span", {"id": "avgDifficulty"})
                    ted = (diff.text + '\n').replace(' / ', '/')
                    links = soup.find('a', class_='standalone').get('href')
                    rew = str(soup.find('h2', text=re.compile('Reviews:'))).replace('<h2 style="clear:both;">', '').replace('Reviews:</h2>', '').replace('<h2>', '')
                    tag = soup.findAll('a', text=re.compile(' \('))
                    tagd = 'Теги: '
                    for item in tag:
                        tagd = tagd + item.text + ', '
                    if tagd == "Теги: ":
                        tagd = "Тегов нет!!"
                    pic = requests.get(de)
                    ssoup = bs(pic.content.decode('utf-8'), 'lxml')
                    images = ssoup.find_all(class_=re.compile("pi"))[0].findAll('img')
                    if str(images[0]) == '<img src=""/>':
                        imgg = ('https://cdn.discordapp.com/attachments/806477880305254413/1122850158493831268/noimage.png')
                    else:
                        imgg = ('https://delicious-fruit.com' + random.choice(images).get('src') + ".png")
                    yeslink = ''
                    if not links:
                        yeslink = '\n[<b>Скачивание недоступно</b>]'
                    cap = f"<b>{ee}\n{auth_str}:</b> {ce[:-2]}\n<b>Качество:</b> {sed}<b>Сложность:</b> {ted}<b>Кол-во оценок:</b> {rew}\n<b>Теги:</b> {tagd[:-2].replace('Теги: ', '')}{yeslink}"
                    buttonsnormal = [types.InlineKeyboardButton('Подробнее', url=de),
                               types.InlineKeyboardButton('Скачать фангейм', url=links)]
                    buttonsnotavail = [types.InlineKeyboardButton('Подробнее', url=de),
                               types.InlineKeyboardButton('Найти в архиве', url=f"https://archive.dappermink.com/search?q={ee}")]
                    keyboard = types.InlineKeyboardMarkup(row_width=2)
                    if links:
                        keyboard.add(*buttonsnormal)
                    else:
                        keyboard.add(*buttonsnotavail)
                    bot.send_photo(message.chat.id, imgg, caption=cap, parse_mode="HTML", reply_markup=keyboard)
                    log(message.from_user.username, f'fruit custom {ee}')
                else:
                    if len(names) > 100:
                        bot.send_message(message.chat.id, f'Слишком много результатов поиска ({len(names)}). Укажи более конкретное название.')
                        log(message.from_user.username, f'fruit custom {args(message)} toomany')
                    elif len(names) > 20:
                        namesview = names[:20]
                    else:
                        namesview = names
                    result = ''
                    for name in namesview:
                        result += str(name).replace('/ratings', 'https://delicious-fruit.com/ratings') + '\n'
                    bot.send_message(message.chat.id, '<b>Результатов поиска: ' + str(len(names)) + ' (отображено ' + str(len(namesview)) + ')</b>\n' + result, parse_mode="HTML", disable_web_page_preview=True)
                    log(message.from_user.username, f'fruit custom: {args(message)}, results: {len(names)}')

@bot.message_handler(commands=['rps'])
def rps(message):
    global choosepanel
    global figcli
    global rpsauthor
    rpsauthor = message.from_user.username
    figcli = args(message)
    if msglen(message) == 1:
        choosebuttons = [types.InlineKeyboardButton('✊', callback_data="rock"),
                         types.InlineKeyboardButton('✌️', callback_data="scissors"),
                         types.InlineKeyboardButton('🖐', callback_data="paper")]
        keyboard = types.InlineKeyboardMarkup(row_width=3)
        keyboard.add(*choosebuttons)
        choosepanel = bot.send_message(message.chat.id, "Выбери фигуру", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: True)
def answer(call):
    figbot = ["✊ Камень!", "✌️ Ножницы!", "🖐 Бумага!"]
    figvals = [0, 1, 2]
    figrand = str(random.choice(figvals))
    # figval: finish
    # finishes: 0 - win, 1 - lose, 2 - tie
    rockvar = {0:2, 1:1, 2:0}
    papervar = {0:1, 1:0, 2:2}
    scissorsvar = {0:0, 1:2, 2:1}
    finishes = [["Ахахахааааааа! Я умнее тебя!))))))", "я пабедил пасаси)", "Азахазаахаз наканецта", "Что и следовало ожидать собсна", "Удача явно не на твоей стороне"],
               ["Ладно, в следующий раз я точно отыграюсь", "Ля, ну ты фартовый", "Ну бля(9(99(9((", "ыаыаыыаыыаыы эх", "ьомьамьеьо ьеьыьеьока("],
               ["Ничья, го ещё раз", "оооо повезло повезло", "Гении думают одинаково, погнали ещё раз"]]
    logstatuses = ["lose", "win", "tie"]
    d100 = random.randint(1, 100)
    if call.data in 'rockpaperscissors' and d100 == 1:
        bot.delete_message(call.message.chat.id, choosepanel.message_id)
        bot.send_message(call.message.chat.id, '🖕 Лови миддлфингер\nпротив фака нету знака')
        log(rpsauthor, 'rps middlefinger')
    elif call.data == 'rock':
        bot.delete_message(call.message.chat.id, choosepanel.message_id)
        val = random.choice(figvals)
        bot.send_message(call.message.chat.id, f"Твой выбор: {figbot[0]}\nМой выбор: {figbot[val]}\n{random.choice(finishes[rockvar[val]])}")
        log(rpsauthor, f'rps rock {logstatuses[rockvar[val]]}')
    elif call.data == 'scissors':
        bot.delete_message(call.message.chat.id, choosepanel.message_id)
        val = random.choice(figvals)
        bot.send_message(call.message.chat.id, f"Твой выбор: {figbot[1]}\nМой выбор: {figbot[val]}\n{random.choice(finishes[scissorsvar[val]])}")
        log(rpsauthor, f'rps scissors {logstatuses[scissorsvar[val]]}')
    elif call.data == 'paper':
        bot.delete_message(call.message.chat.id, choosepanel.message_id)
        val = random.choice(figvals)
        bot.send_message(call.message.chat.id, f"Твой выбор: {figbot[2]}\nМой выбор: {figbot[val]}\n{random.choice(finishes[papervar[val]])}")
        log(rpsauthor, f'rps paper {logstatuses[papervar[val]]}')

@bot.message_handler(commands=['miniigri', 'alawar', 'mg'])
def miniigri(message):
    file = open('miniigri-links.txt', encoding='utf-8').read().splitlines()
    r = random.randint(0, len(file))
    while r % 2 == 1:
        r = random.randint(0, len(file))
    url = file[r]
    cat = file[r+1]
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
    req = requests.get(url, headers=headers)
    soup = bs(req.text, 'lxml')
    name = soup.find('div', class_='vtitle').text
    imgs = soup.find_all('a', class_='highslide')
    img = random.choice(imgs)['href']
    size = re.search('<br/>Размер: (.*)<br/>', str(soup)).group(0).replace('<br/>', '')
    dload = soup.find('div', class_='quote').find('a')['href']
    cap = f"*{name}*\n*Жанр:* {cat}\n*{size}*"
    buttons = [types.InlineKeyboardButton('Подробнее', url=url),
               types.InlineKeyboardButton('Скачать игру', url=dload)]
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(*buttons)
    bot.send_photo(message.chat.id, img, caption=cap, parse_mode="Markdown", reply_markup=keyboard)
    log(message.from_user.username, f'miniigri {name}')

@bot.message_handler(commands=['kahvi', 'java'])
def kahvi(message):
    headers = ['', '', '', 'Разработчик', 'Издатель', 'Жанр', '', 'Описание', 'Разрешение экрана', 'Статус', 'Заметки']
    months_7 = {'01':'январь', '02':'февраль', '03':'март', '04':'апрель', '05':'май', '06':'июнь', '07':'июль', '08':'август', '09':'сентябрь', '10':'октябрь', '11':'ноябрь', '12':'декабрь'}
    months_10 = {'01':'января', '02':'февраля', '03':'марта', '04':'апреля', '05':'мая', '06':'июня', '07':'июля', '08':'августа', '09':'сентября', '10':'октября', '11':'ноября', '12':'декабря'}
    if msglen(message) == 1:
        cursor = sql.execute(f"SELECT * FROM kahvi ORDER BY RANDOM() LIMIT 1").fetchone()
        fullinfo = f"*{cursor[2]}*\n"
        for i in range(0, len(cursor)):
            if i == 6 and cursor[i]:
                release = cursor[i]
                if len(release) == 4:
                  release = "*Год выхода:* "+release
                elif len(release) == 7:
                  release = "*Дата выхода:* "+months_7[release.split('-')[1]]+' '+release[0:4]
                elif len(release) == 10:
                  release = "*Дата выхода:* "+release[-2:]+' '+months_10[release.split('-')[1]]+' '+release[0:4]
                fullinfo += release+'\n'
            if i != 6 and cursor[i] != '' and headers[i] != '':
                fullinfo += f"*{headers[i]}:* {cursor[i]}\n"
        print(fullinfo)
        for i in glob.glob('kahvi\scrshot\*.png'):
            if cursor[0] in i:
                format = 'png'
                break
        if format != 'png':
            format = 'jpg'
        pic = f"kahvi\scrshot\{cursor[0]}-01.{format}"
        with open(pic, 'rb') as img:
            bot.send_photo(message.chat.id, img, caption=fullinfo, parse_mode="Markdown")
        with open(f"kahvi\jar\{cursor[1]}", 'rb') as jar:
            bot.send_document(message.chat.id, jar)
        log(message.from_user.username, f'kahvi random {cursor[2]}')
    else:
        if len(args(message)) <= 3:
            bot.send_message(message.chat.id, "Слишком короткий запрос. Давай подлиннее.")
        else:
            cursor = sql.execute(f"SELECT * FROM kahvi WHERE title LIKE '%{args(message)}%'").fetchall()
            print(cursor)
            if not cursor:
                bot.send_message(message.chat.id, "Игры с такими названием не найдено. Может, ты где-то опечатался?")
            elif len(cursor) == 1:
                cursor = cursor[0]
                fullinfo = f"*{cursor[2]}*\n"
                for i in range(0, len(cursor)):
                    if i == 6 and cursor[i]:
                        release = cursor[i]
                        if len(release) == 4:
                          release = "*Год выхода:* "+release
                        elif len(release) == 7:
                          release = "*Дата выхода:* "+months_7[release.split('-')[1]]+' '+release[0:4]
                        elif len(release) == 10:
                          release = "*Дата выхода:* "+release[-2:]+' '+months_10[release.split('-')[1]]+' '+release[0:4]
                        fullinfo += release+'\n'
                    if i != 6 and cursor[i] != '' and headers[i] != '':
                        fullinfo += f"*{headers[i]}:* {cursor[i]}\n"
                print(fullinfo)
                for i in glob.glob('kahvi\scrshot\*.png'):
                    if cursor[0] in i:
                        format = 'png'
                        break
                if format != 'png':
                    format = 'jpg'
                pic = f"kahvi\scrshot\{cursor[0]}-01.{format}"
                with open(pic, 'rb') as img:
                    bot.send_photo(message.chat.id, img, caption=fullinfo, parse_mode="Markdown")
                with open(f"kahvi\jar\{cursor[1]}", 'rb') as jar:
                    bot.send_document(message.chat.id, jar)
                log(message.from_user.username, f'kahvi custom {cursor[2]}')
            if len(cursor) > 1:
                if len(cursor) <= 20:
                    possible = len(cursor)
                else:
                    possible = 20
                titles = ""
                for c in cursor:
                    titles += f"{c[2]}\n"
                bot.send_message(message.chat.id, f"*Результаты поиска (всего {len(cursor)}, отображено {possible}):*\n{titles}", parse_mode="Markdown")
                log(message.from_user.username, f'kahvi search {args(message)} ({len(cursor)} matches)')
            
            #log(message.from_user.username, f'kahvi {cursor[2]}')
            #bot.send_message(message.chat.id, f"*{cursor[0]}, {cursor[1]}*\n{cursor[2]}", parse_mode="markdown")

@bot.message_handler(commands=['report'])
def report(message):
    bot.send_message(message.chat.id, 'Напиши в следующем сообщении пожелания или претензии к работе бота, идеи для новых команд либо просто обратную связь по нему.')
    bot.register_next_step_handler(message, reportfinish)
def reportfinish(message):
    inp = message.text
    author = message.from_user.username
    if inp == "/cancel":
        bot.send_message(message.chat.id, "Всё, понял, отмена. Можешь пользоваться командами дальше.")
    elif len(inp) > 15:
        with open('quotes.txt', 'a') as file:
            file.write(str(datetime.now()) + ' TELEGRAM ' + author + ' ' + inp + '\n')
        bot.send_message(message.chat.id, "Спасибо за отзыв! Я обязательно приму твоё обращение к сведению.\nНо если ты написал сюда вместо репорта несусветную поебень, то знай: *я тебя найду. Все твои контакты теперь находятся в моих руках.*", parse_mode="markdown")
    else:
        reporttooshort(message)
def reporttooshort(message):
    bot.send_message(message.chat.id, "Скорее всего, ты меня сейчас послал. На всякий случай - сам такой.\nЕсли же нет, то давай поподробнее.\nЕсли же ты передумал отправлять отзыв, пропиши /cancel.")
    bot.register_next_step_handler(message, reportfinish)



# КОМИКСЫ

@bot.message_handler(commands=['ueb'])
def ueb(message):
    num = args(message)
    count = 6
    if msglen(message) == 1:
        r = str(random.randint(0, count))
        with open("Бред/uebanskii/ueb" + r + ".png", 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'ueb random {r}')
    elif num.isdigit() and int(num) <= count:
        with open("Бред/uebanskii/ueb" + num + ".png", 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'ueb custom {num}')
    elif num.isdigit() and int(num) > count:
        bot.send_message(message.chat.id, "этот комикс ещё не вышел, уёбище")
        log(message.from_user.username, f'ueb not_released {num}')
    else:
        bot.send_message(message.chat.id, "блять чё ты делаешь")

@bot.message_handler(commands=['bred'])
def bred(message):
    arg = args(message)
    count = 39
    special = {"hvori": "Бред/1e59ee431093bb2b.png",
               "lesya": "Бред/lecyaukrainkaebat.png", "16a1": "Бред/бред16альтофф.png",
               "16a2": "Бред/бред16альторех.png", "16a3": "Бред/бред16альтрасти.png",
               "iceberg": "Бред/iceberg/cfab733326b7df15.jpg", "bonus1": "Бред/bonusbred_1.png",
               "bonus2": "Бред/bonusbred_2.png", "bonus3": "Бред/bonusbred_3.png",
               "bonus4": "Бред/bonusbred_4.png", "bonus5": "Бред/bonusbred_5.png",
               "17a": "Бред/17_alt.png", "hvorihd": "Бред/hvorihd.png"}
    if msglen(message) == 1:
        filename = random.choice(glob.glob("Бред/*"))
        with open(filename, 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'bred random {filename}')
    elif arg in special:
        with open(special[arg], 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'bred bonus {special[arg]}')
    elif arg == "archive":
        with open("bred_complete_collection.rar", 'rb') as arc:
            bot.send_document(message.chat.id, arc)
            log(message.from_user.username, 'bred archive')
    elif arg == "help":
        bot.send_message(message.chat.id, "*0-39* - все вышедшие на данный момент каноничные части (нулевая - пилот)\n*hvori* - шоукейс персонажей с их именами и особенностями\n*hvorihd* - фанатская перерисовка хворей\n*lesya* - спешл с лесей украинкой\n*16a1-16a3* - версии 16 бреда с альтернативными концовками\n*17a* - альтернативная версия 17 части\n*bonus1-bonus5* - бонусные комиксы, вышедшие вместе с 29 частью\n*iceberg* - айсберг по бреду\n*archive* - все комиксы в одном архиве", parse_mode="Markdown")
    elif arg.isdigit() and int(arg) <= count:
        with open("Бред/" + str(arg) + ".png", 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'bred custom {arg}')
    elif arg.isdigit() and int(arg) > count:
        bot.send_message(message.chat.id, "этот бред ещё не вышел")
        log(message.from_user.username, f'bred not_released {arg}')
    else:
        bot.send_message(message.chat.id, "либо не тот аргумент, либо ты страдаешь хуйнёй.")

@bot.message_handler(commands=['flord'])
def flord(message):
    arg = args(message)
    count = 37
    if msglen(message) == 1:
        filename = random.choice(glob.glob("Бред/flord/*"))
        with open(filename, 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'flord random {filename}')
    elif arg == "fan1":
        with open("Бред/flord/flordfan1.png", 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'flord fan1')
    elif arg == "help":
        bot.send_message(message.chat.id, "*1-37* - все вышедшие на данный момент части\n*fan1* - фан-комикс от расти", parse_mode="Markdown")
    elif arg.startswith("-") and arg[1:].isdigit():
        bot.send_message(message.chat.id, "ты ебанутый?")
    elif arg == '0':
        bot.send_message(message.chat.id, "чё программист дохуя? с единицы начинай.")
    elif arg.isdigit() and int(arg) == 35:
        bot.send_message(message.chat.id, "Ребята, не стоит вскрывать эту тему. Вы молодые, шутливые, вам всё легко. Это не то. Это не Чикатило и даже не архивы спецслужб. Сюда лучше не лезть. Серьезно, любой из вас будет жалеть. Лучше закройте тему и забудьте что тут писалось. Я вполне понимаю, что данным сообщением вызову дополнительный интерес, но хочу сразу предостеречь пытливых - стоп. Остальные просто не найдут.")
        log(message.from_user.username, 'flord custom 35')
    elif arg.isdigit() and int(arg) <= count:
        with open("Бред/flord/flord" + str(arg) + ".png", 'rb') as img:
            bot.send_photo(message.chat.id, img)
            log(message.from_user.username, f'flord custom {arg}')
    elif arg.isdigit() and int(arg) > count:
        bot.send_message(message.chat.id, "комикса с таким номером пока нет. жди.")
        log(message.from_user.username, f'flord not_released {arg}')
    else:
        bot.send_message(message.chat.id, "совсем делать нехуй?")



# CRYPTO

@bot.message_handler(commands=['base64', 'b64'])
def b64(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь зашифровать.')
    else:
        e = base64.b64encode(args(message).encode("UTF-8")).decode("UTF-8")
        bot.send_message(message.chat.id, f"`{e}`", parse_mode="markdown")

@bot.message_handler(commands=['debase64', 'deb64'])
def deb64(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь расшифровать.')
    else:
        e = base64.b64decode(args(message).encode("UTF-8")).decode("UTF-8")
        bot.send_message(message.chat.id, f"`{e}`", parse_mode="markdown")

@bot.message_handler(commands=['base32', 'b32'])
def b32(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь зашифровать.')
    else:
        e = base64.b32encode(args(message).encode("UTF-8")).decode("UTF-8")
        bot.send_message(message.chat.id, f"`{e}`", parse_mode="markdown")

@bot.message_handler(commands=['debase32', 'deb32'])
def deb32(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь расшифровать.')
    else:
        e = base64.b32decode(args(message).encode("UTF-8")).decode("UTF-8")
        bot.send_message(message.chat.id, f"`{e}`", parse_mode="markdown")

@bot.message_handler(commands=['base85', 'b85'])
def b85(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь зашифровать.')
    else:
        e = base64.b85encode(args(message).encode("UTF-8")).decode("UTF-8")
        bot.send_message(message.chat.id, f"`{e}`", parse_mode="markdown")

@bot.message_handler(commands=['debase85', 'deb85'])
def deb85(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь расшифровать.')
    else:
        e = base64.b85decode(args(message).encode("UTF-8")).decode("UTF-8")
        bot.send_message(message.chat.id, f"`{e}`", parse_mode="markdown")

@bot.message_handler(commands=['bacon'])
def bacon(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь зашифровать.')
    else:
        my_str = args(message)
        low_str = my_str.lower()
        zero = low_str.replace(' ', '')
        repl = {"a":"AAAAA ", "b":"AAAAB ", "c":"AAABA ", "d":"AAABB ", "e":"AABAA ", "f":"AABAB ", "g":"AABBA ", "h":"AABBB ",
                "i":"ABAAA ", "j":"ABAAB ", "k":"ABABA ", "l":"ABABB ", "m":"ABBAA ", "n":"ABBAB ", "o":"ABBBA ", "p":"ABBBB ",
                "q":"BAAAA ", "r":"BAAAB ", "s":"BAABA ", "t":"BAABB ", "u":"BABAA ", "v":"BABAB ", "w":"BABBA ", "x":"BABBB ",
                "y":"BBAAA ", "z":"BBAAB "}
        obsh = multiple_replace(zero, repl)
        bot.send_message(message.chat.id, f"`{obsh}`", parse_mode="markdown")

@bot.message_handler(commands=['debacon'])
def debacon(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь расшифровать.')
    else:
        my_str = args(message)
        repl = {"AAAAA":"a", "AAAAB":"b", "AAABA":"c", "AAABB":"d", "AABAA":"e", "AABAB":"f", "AABBA":"g", "AABBB":"h", "ABAAA":"i",
                "ABAAB":"j", "ABABA":"k", "ABABB":"l", "ABBAA":"m", "ABBAB":"n", "ABBBA":"o", "ABBBB":"p", "BAAAA":"q", "BAAAB":"r",
                "BAABA":"s", "BAABB":"t", "BABAA":"u", "BABAB":"v", "BABBA":"w", "BABBB":"x", "BBAAA":"y", "BBAAB":"z"}
        final = {" ":""}
        perv = multiple_replace(my_str, repl)
        obsh = multiple_replace(perv, final)
        bot.send_message(message.chat.id, f"`{obsh}`", parse_mode="markdown")

@bot.message_handler(commands=['latgib', 'lgib'])
def latgib(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь зашифровать.')
    else:
        text = args(message)
        rev = ""
        for word in text.split():
            ends = ["us", "um", "it", "ae", "is", "em", "ei", "a", "on", "en", "u", "er", "am", "as", "ibus", "ebus", "erum", "i"]
            oko = random.choice(ends)
            if len(word) > 2:
                rev = "{} {}".format(rev, word[::-1] + oko)
            else:
                rev = "{} {}".format(rev, word)
        bot.send_message(message.chat.id, f"`{rev[1:]}`", parse_mode="markdown")

@bot.message_handler(commands=['bin'])
def bin(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь зашифровать.')
    else:
        bot.send_message(message.chat.id, '`'+' '.join(map(lambda x: "{0:b}".format(ord(x)).zfill(16), args(message)))+'`', parse_mode="markdown")

@bot.message_handler(commands=['debin'])
def debin(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь расшифровать.')
    else:
        result = ''
        input_string = args(message)
        for word in input_string.strip().split(' '):
            number = int(word, 2)
            result += chr(number)
        bot.send_message(message.chat.id, f"`{result}`", parse_mode="markdown")

@bot.message_handler(commands=['torus'])
def torus(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь перевести в русскую раскладку.')
    else:
        layout = dict(zip(map(ord, "qwertyuiop[]asdfghjkl;'zxcvbnm,./`"
                                   'QWERTYUIOP{}ASDFGHJKL:"ZXCVBNM<>?~'),
                                   "йцукенгшщзхъфывапролджэячсмитьбю.ё"
                                   'ЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ,Ё'))
        a = args(message)
        bot.send_message(message.chat.id, f"`{a.translate(layout)}`", parse_mode="markdown")

@bot.message_handler(commands=['toeng'])
def toeng(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь перевести в английскую раскладку.')
    else:
        layout = dict(zip(map(ord, "йцукенгшщзхъфывапролджэячсмитьбю.ё"
                                   'ЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ,Ё'),
                                   "qwertyuiop[]asdfghjkl;'zxcvbnm,./`"
                                   'QWERTYUIOP{}ASDFGHJKL:"ZXCVBNM<>?~'))
        a = args(message)
        bot.send_message(message.chat.id, f"`{a.translate(layout)}`", parse_mode="markdown")

@bot.message_handler(commands=['trans'])
def trans(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь перевести в транслит.')
    else:
        my_str = args(message)
        sp = {'а':'a', 'б':'b', 'в':'v', 'г':'g', 'д':'d', 'е':'e', 'ё':'yo', 'ж':'zh', 'з':'z', 'и':'i', 'й':'y', 'к':'k', 'л':'l', 'м':'m', 'н':'n',
              'о':'o', 'п':'p', 'р':'r', 'с':'s', 'т':'t', 'у':'u', 'ф':'f', 'х':'h', 'ц':'ts', 'ч':'ch', 'ш':'sh', 'щ':'sch', "ъ":"'", 'ы':'y', "ь":"'",
              'э':'e', 'ю':'yu', 'я':'ya', }
        result = []
        for word in my_str.split():
            word2 = []
            for i in word:
                if i not in sp:
                    word2.append(i)
                elif i == sp[i].upper():
                    word2.append(sp[i].upper())
                else:
                    word2.append(sp[i])
            result.append(''.join(word2))
        bot.send_message(message.chat.id, f"`{' '.join(result)}`", parse_mode="markdown")

# ПЕРЕРАБОТАТЬ ПОД РАБОТУ С КИРИЛЛИЦЕЙ И КАПСОМ, КАК TRANS
@bot.message_handler(commands=['detrans'])
def detrans(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь перевести из транслита.')
    else:
        my_str = args(message)
        sp = {'sch':'щ', 'ya':'я', 'yu':'ю', 'oo':'у', 'yo':'ё', 'zh':'ж', 'ii':'ий', 'yi':'ый', 'ch':'ч', 'sh':'ш'}
        spp = {'a':'а', 'b':'б', 'v':'в', 'g':'г', 'd':'д', 'e':'е', 'z':'з', 'i':'и', 'y':'й', 'k':'к', 'l':'л',
               'm':'м', 'n':'н', 'o':'о', 'p':'п', 'r':'р', 's':'с', 't':'т', 'u':'у', 'f':'ф', 'h':'х', 'c':'ц', "'":'ь'}
        first = multiple_replace(my_str, sp)
        obsh = multiple_replace(first, spp)
        bot.send_message(message.chat.id, f"`{obsh}`", parse_mode="markdown")

@bot.message_handler(commands=['vernam'])
def vernam(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь зашифровать.')
    else:
        inp = args(message)
        def debin(binary):
            deb = ''
            for word in binary.strip().split(' '):
                number = int(word, 2)
                deb += chr(number)
            return deb
        #преобразование в бинарку
        bin = ' '.join(map(lambda x: "{0:b}".format(ord(x)).zfill(16), inp))
        #генерация бинарного ключа, равного по длине с исходным текстом
        charnumb = len(inp)
        key = ''
        for i in range(0, charnumb):
            for j in range(0, 16):
                key += str(random.randint(0,1))
            key += ' '
        #ксор
        xored = ''
        for i in range(0, len(bin)):
            if bin[i] == ' ':
                xored += ' '
            elif bin[i] != key[i]:
                xored += '1'
            elif bin[i] == key[i]:
                xored += '0'
        bot.send_message(message.chat.id, 'Результат шифровки:\n`' + debin(xored) + '`\nВ бинарном виде:\n`' + xored + '`\nКлюч:\n`' + debin(key) + '`\nКлюч в бинарном виде:\n`' + key + '`', parse_mode="markdown")

@bot.message_handler(commands=['devernam'])
def devernam(message):
    if msglen(message) == 1:
        bot.send_message(message.chat.id, 'Пропиши в сообщении с командой текст, который ты хочешь расшифровать, слеш и ключ для расшифровки.')
    else:
        def tobin(inp):
            return ' '.join(map(lambda x: "{0:b}".format(ord(x)).zfill(16), inp))
        def debin(binary):
            deb = ''
            for word in binary.strip().split(' '):
                number = int(word, 2)
                deb += chr(number)
            return deb
        input = args(message)
        text = input.split('/')
        inp = tobin(text[0])
        key = ''
        if len(text) != 1:
            key = tobin(text[1])
        if len(text) == 1 or '|' not in input or key == '' or len(text) > 2:
            bot.send_message(message.chat.id, 'Тут что-то не так. Перечитай шаблон пользования командой и проверь, вставил ли ты шифртекст или ключ.')
        elif key:
            xored = ''
            for i in range(0, len(inp)):
                if inp[i] == ' ':
                    xored += ' '
                elif inp[i] != key[i]:
                    xored += '1'
                elif inp[i] == key[i]:
                    xored += '0'
            bot.send_message(message.chat.id, 'Результат дешифровки:\n`' + debin(xored) + '`', parse_mode="markdown")

@bot.message_handler(commands=['hexc', 'hexcol'])
def hexc(message):
    if msglen(message) > 1:
        idd = str(message.chat.id) + '.' + str(message.id)
        text = args(message)
        a = str(binascii.hexlify(bytes(text, encoding="utf8")))
        b = a.replace("b'", "").replace("'", "")
        c = [b[x:x+6] for x in range(0, len(b), 6)]
        if len(c) > 20:
            w = 1000
        else:
            w = len(c)*50
        h = 50+(50*round(len(c)/20))
        img = Image.new("RGBA", (w, h)) # RGBA - альфа-канал
        img1 = ImageDraw.Draw(img)
        xsum, ysum = 0, 0
        for i in c:
            if xsum >= 1000:
                xsum = xsum - 1000
                ysum = ysum + 50
            if len(i) < 6:
                for n in range(0, 6-len(i)):
                    i = i + '0'
            img1.rectangle([(xsum, ysum), (xsum+50, ysum+50)], fill="#" + i)
            xsum = xsum + 50
        imgs = img.save("hexcol/" + idd + ".png")
        with open("hexcol/" + idd + ".png", 'rb') as img:
            bot.send_photo(message.chat.id, img)

@bot.message_handler(commands=['dehexc', 'dehexcol'])
def dehexc(message):
    input = args(message)
    x, y = 1, 25
    if msglen(message) == 1:
        #КАКОГО ХУЯ
        url = dehexc_file(message)
        print(url)
    if msglen(message) > 1:
        if 'https://' in input:
            if requests.get(input).ok:
                url = input
        else:
            bot.send_message(message.chat.id, 'прикрепи рабочую ссылку, а то чо как я не знаю')
    img = Image.open(requests.get(url, stream=True).raw)
    width, height = img.size
    stroka = ''
    for i in range(0, int(width/50)*int(height/50)):
        if x >= 1001 or x >= width:
            x = x - 1000
            y = y + 50
        pix = img.getpixel((x, y))
        hexified = '%02x%02x%02x' % (pix[0], pix[1], pix[2])
        stroka = stroka + hexified
        x = x + 50
    bot.send_message(message.chat.id, f'`{str(bytes.fromhex(stroka).decode("utf-8"))}`', parse_mode="markdown")
@bot.message_handler(content_types=['document', 'photo'])
def dehexc_file(message):
    if message.content_type == 'photo':
        file_info = bot.get_file(message.photo[len(message.photo)-1].file_id)
        return f"https://api.telegram.org/file/bot{token}/{file_info.file_path}"

bot.infinity_polling()
