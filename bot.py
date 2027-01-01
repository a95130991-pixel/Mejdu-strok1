
import os
import requests

BOT_TOKEN = os.environ["9093574129:AAE97iOfZWmsHALxIZnw_zVtCF92ZcwE3ug"]
CHANNEL = os.environ["CHANNEL"]

def post_meme():
    url = "https://meme-api.com/gimme/wholesomememes"

    response = requests.get(url, timeout=20)
    response.raise_for_status()
    meme = response.json()

    image = meme["url"]
    title = meme.get("title", "😂 Мем дня")

    telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

    result = requests.post(
        telegram_url,
        data={
            "chat_id": CHANNEL,
            "photo": image,
            "caption": f"😂 {title}\n\nПодписывайся на Между Строк!"
        },
        timeout=30
    )

    result.raise_for_status()
    print("Мем опубликован!")

if __name__ == "__main__":
    post_meme()
