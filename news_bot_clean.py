import requests
import sqlite3
import asyncio
import re

from bs4 import BeautifulSoup
from telegram import Bot
from apscheduler.schedulers.blocking import BlockingScheduler

TOKEN = "8609794391:AAEcZqvMja53Y1vEWQyDUOucivNXgMq8a5w"
CHAT_ID = 1550547093

URL = "https://www.voetbalprimeur.nl/clubs/vitesse"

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

bot = Bot(token=TOKEN)


import re

def clean_title(title):

    title = title.replace("Breaking", "")
    title = title.replace("Interview", "")
    title = title.replace("Video", "")

    title = re.sub(
        r"\d+\s+(dag|dagen|week|weken|maand|maanden).*",
        "",
        title
    )

    title = re.sub(r"\s+", " ", title)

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

        if "vitesse" not in title.lower() \
           and "arnhem" not in title.lower() \
           and "büttner" not in title.lower():
            continue

        if "transfer" not in title.lower() \
           and "contract" not in title.lower() \
           and "vertrek" not in title.lower() \
           and "speler" not in title.lower() \
           and "büttner" not in title.lower():
            continue

        if len(title) < 40:
            continue

        if "keer gelezen" in title.lower():
            continue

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

        count += 1

        if count >= 15:
            break


scheduler = BlockingScheduler()

scheduler.add_job(
    lambda: asyncio.run(check_news()),
    "interval",
    minutes=1
)

print("Bot draait...")

scheduler.start()