import requests
import sqlite3
import asyncio
from bs4 import BeautifulSoup
from telegram import Bot
from apscheduler.schedulers.blocking import BlockingScheduler

# ===== INSTELLINGEN =====

TOKEN = "8609794391:AAEcZqvMja53Y1vEWQyDUOucivNXgMq8a5w"
CHAT_ID = 1550547093

URL = "https://www.voetbalprimeur.nl/clubs/vitesse"

# ===== DATABASE =====

db = sqlite3.connect(
    "articles.db",
    check_same_thread=False
)

db.execute("""
CREATE TABLE IF NOT EXISTS articles(
    title TEXT UNIQUE
)
""")

db.commit()

# ===== TELEGRAM =====

bot = Bot(token=TOKEN)

import re

def clean_title(title):

    title = title.replace("Breaking", "")
    title = title.replace("Interview", "")
    title = title.replace("Video", "")

    title = re.sub(
        r"\d+\s*(dag|dagen|week|weken|maand|maanden).*?$",
        "",
        title
    )

    return title.strip()

async def check_news():

    html = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"}
    ).text

    soup = BeautifulSoup(html, "html.parser")

    count = 0

    for link in soup.find_all("a"):

        title = clean_title(
            link.get_text(strip=True)
        )

        print("SCHOON:", title)

        # Alleen Vitesse-gerelateerde artikelen
        if "vitesse" not in title.lower() \
           and "arnhem" not in title.lower() \
           and "büttner" not in title.lower():
            continue

        # Te korte teksten overslaan
        if len(title) < 40:
            continue

        # Populaire lijstjes overslaan
        if "keer gelezen" in title.lower():
            continue

        # Reacties overslaan
        if "likes" in title.lower():
            continue

        if "reacties" in title.lower():
            continue

        count += 1

        if count > 15:
            break

        exists = db.execute(
            "SELECT 1 FROM articles WHERE title=?",
            (title,)
        ).fetchone()

        if exists:
            continue

        db.execute(
            "INSERT INTO articles(title) VALUES(?)",
            (title,)
        )

        db.commit()

        message = f"""
🚨 Vitesse Nieuws

{title}

📰 VoetbalPrimeur
"""

        await bot.send_message(
            chat_id=CHAT_ID,
            text=message
        )

        print("Verzonden:", title)

import requests
import sqlite3
import asyncio
from bs4 import BeautifulSoup
from telegram import Bot
from apscheduler.schedulers.blocking import BlockingScheduler

# ===== INSTELLINGEN =====

TOKEN = "8609794391:AAEcZqvMja53Y1vEWQyDUOucivNXgMq8a5w"
CHAT_ID = 1550547093

URL = "https://www.voetbalprimeur.nl/clubs/vitesse"

# ===== DATABASE =====

db = sqlite3.connect(
    "articles.db",
    check_same_thread=False
)

db.execute("""
CREATE TABLE IF NOT EXISTS articles(
    title TEXT UNIQUE
)
""")

db.commit()

# ===== TELEGRAM =====

bot = Bot(token=TOKEN)

import re

def clean_title(title):

    title = title.replace("Breaking", "")
    title = title.replace("Interview", "")
    title = title.replace("Video", "")

    title = re.sub(
        r"\d+\s*(dag|dagen|week|weken|maand|maanden).*?$",
        "",
        title
    )

    return title.strip()

async def check_news():

    html = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"}
    ).text

    soup = BeautifulSoup(html, "html.parser")

    count = 0

    for link in soup.find_all("a"):

        title = clean_title(
            link.get_text(strip=True)
        )

        print("SCHOON:", title)

        # Alleen Vitesse-gerelateerde artikelen
        if "vitesse" not in title.lower() \
           and "arnhem" not in title.lower() \
           and "büttner" not in title.lower():
            continue

        # Te korte teksten overslaan
        if len(title) < 40:
            continue

        # Populaire lijstjes overslaan
        if "keer gelezen" in title.lower():
            continue

        # Reacties overslaan
        if "likes" in title.lower():
            continue

        if "reacties" in title.lower():
            continue

        count += 1

        if count > 15:
            break

        exists = db.execute(
            "SELECT 1 FROM articles WHERE title=?",
            (title,)
        ).fetchone()

        if exists:
            continue

        db.execute(
            "INSERT INTO articles(title) VALUES(?)",
            (title,)
        )

        db.commit()

        message = f"""
🚨 Vitesse Nieuws

{title}

📰 VoetbalPrimeur
"""

        await bot.send_message(
            chat_id=CHAT_ID,
            text=message
        )

        print("Verzonden:", title)

scheduler = BlockingScheduler()

scheduler.add_job(
    import re

def clean_title(title):

    title = title.replace("Breaking", "")
    title = title.replace("Interview", "")
    title = title.replace("Video", "")

    title = re.sub(r"\d.*$", "", title)

    return title.strip()
    lambda: asyncio.run(check_news()),
    "interval",
    minutes=1
)

print("Bot draait... controle elke 10 minuten")

scheduler.start()
    lambda: asyncio.run(check_news()),
    "interval",
    minutes=1
)

print("Bot draait... controle elke 10 minuten")

scheduler.start()