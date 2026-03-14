""""Дані функції покликані ілюструвати самостійне виконання АІ-агентом певних дій"""
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F, Router
load_dotenv()

TELEGRAM_BOT_TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")
ADMIN_TG_CHAT_ID=os.getenv("ADMIN_TG_CHAT_ID")

bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

async def send_message2admin(chat_summary):
    await bot.send_message(chat_id=ADMIN_TG_CHAT_ID, text="The unresolved error occured")

tools_list = [send_message2admin]