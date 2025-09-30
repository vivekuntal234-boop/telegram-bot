import telebot
from openai import OpenAI
import os

# --- Replace with your BotFather token ---
TELEGRAM_TOKEN = "7754731293:AAGSvzBljkeTM2BeR4GrImvKx6gFInxq4vU"
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# --- DeepSeek / OpenAI API ---
client = OpenAI(api_key="sk-f6525720d4f5443a82eb30b7f025b261")

@bot.message_handler(func=lambda message: True, content_types=['text'])
def handle_text(message):
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": message.text}],
        )
        bot.reply_to(message, response.choices[0].message.content)
    except Exception as e:
        bot.reply_to(message, f"Error: {str(e)}")

print("🤖 Bot is running...")
bot.polling()
