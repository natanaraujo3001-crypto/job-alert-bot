import os
import requests
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not BOT_TOKEN or not CHAT_ID:
    raise ValueError("BOT_TOKEN ou CHAT_ID não encontrados no .env")

session = requests.Session()


def send_message(text: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }

    try:
        response = session.post(url, data=payload, timeout=10)
        data = response.json()

        if not data.get("ok"):
            print(f"⚠️ Erro do Telegram: {data.get('description')}")

        return data
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Erro de conexão com o Telegram: {e}")
        return {"error": str(e)}