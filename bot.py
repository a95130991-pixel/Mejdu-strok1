
import os
import requests
import random

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL"]

POSTS = [
    "😂 Когда решил лечь пораньше, но телефон думает иначе.",
    "💭 Иногда лучший ответ — просто улыбнуться и идти дальше.",
    "😂 Мой план на день: сделать всё. Мой результат: отдохнуть.",
    "✨ Не всё, что происходит, нужно объяснять. Иногда достаточно жить.",
    "😂 Уровень моей продуктивности сегодня: открыл список дел и устал.",
    "💭 Маленькие шаги тоже приближают к большим целям.",
    "😂 Когда сказал «сейчас» и сам не знаешь, когда именно.",
    "✨ Пусть сегодня случится что-нибудь хорошее."
]

def post_meme():
    text = random.choice(POSTS)

    response = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={
            "chat_id": CHANNEL,
            "text": text
        },
        timeout=30
    )

    print("Ответ Telegram:", response.text)
    response.raise_for_status()

if __name__ == "__main__":
    post_meme()
