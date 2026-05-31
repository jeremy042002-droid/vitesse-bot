from telegram import Bot
import asyncio

TOKEN = "8609794391:AAEcZqvMja53Y1vEWQyDUOucivNXgMq8a5w"
CHAT_ID = 1550547093


async def main():
    bot = Bot(token=TOKEN)
    await bot.send_message(
        chat_id="JOUW_CHAT_ID",
        text="🚨 Vitesse Geruchten Bot werkt!"
    )

asyncio.run(main())