
import os
import requests

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL"]

def post_meme():
    response = requests.get(
        "https://meme-api.com/gimme/wholesomememes",
        timeout=20
    )
    response.raise_for_status()

    meme = response.json()

    result = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto",
        data={
            "chat_id": CHANNEL,
            "photo": meme["url"],
            "caption": "😂 Между Строк"
        },
        timeout=30
    )

    print("Ответ Telegram:", result.text)
    result.raise_for_status()

if __name__ == "__main__":
    post_meme()
