import os
import requests
from bs4 import BeautifulSoup
import time
from telegram import Bot

TOKEN = os.getenv("8244185184:AAEbkogNd3NYXJK_6BJwCaRh2Wvd3gnHaS8")
CHAT_ID = int(os.getenv("710894848"))

URL = "https://toronto.pasport.org.ua/solutions/e-queue"
CHECK_EVERY = 60

last_state = None
bot = Bot(token=TOKEN)

def check_slots():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    r = requests.get(URL, headers=headers, timeout=15)
    soup = BeautifulSoup(r.text, "html.parser")

    # ищем доступные даты
    slots = soup.find_all("button", class_="calendar-day")

    available = []
    for s in slots:
        if "disabled" not in s.get("class", []):
            available.append(s.text.strip())

    return available


while True:
    try:
        slots = check_slots()

        if slots and slots != last_state:
            msg = "🔥 Появились новые слоты:\n" + "\n".join(slots)
            bot.send_message(chat_id=CHAT_ID, text=msg)

        last_state = slots
        time.sleep(CHECK_EVERY)

    except Exception as e:
        bot.send_message(chat_id=CHAT_ID, text=f"⚠️ Ошибка: {e}")
        time.sleep(120)
