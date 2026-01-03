import requests
import time
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def get_stock_news():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "category": "business",
        "language": "en",
        "apiKey": os.getenv("NEWS_API_KEY")
    }
    response = requests.get(url, params=params).json()
    return response.get("articles", [])[:5]

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }
    requests.post(url, data=payload)

while True:
    news = get_stock_news()
    for article in news:
        message = f"📰 {article['title']}\n\n{article['url']}"
        send_message(message)
        time.sleep(10)

    time.sleep(3600)  # every 1 hour
