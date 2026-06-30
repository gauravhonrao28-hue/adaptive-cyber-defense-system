import requests

BOT_TOKEN = "YOUR_TOKEN"

CHAT_ID = "YOUR_CHAT_ID"

def send_telegram_alert(message):

    url = (

        f"https://api.telegram.org/bot"

        f"{BOT_TOKEN}/sendMessage"

    )

    requests.post(

        url,

        json={

            "chat_id": CHAT_ID,

            "text": message

        }

    )