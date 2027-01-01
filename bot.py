
import os
import requests
from openai import OpenAI

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL"]
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

def create_post():
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=(
            "Придумай один оригинальный короткий пост "
            "на русском языке для Telegram-канала «Между Строк». "
            "Чередуй юмор, жизненные мысли, иронию и интересные наблюдения. "
            "Не используй хештеги. Не повторяй известные цитаты. "
            "Верни только текст поста."
        )
    )
    return response.output_text.strip()

def post_meme():
    text = create_post()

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
