import telebot

TOKEN = 7991984778: AAGT2VigqtPBXtImK7QSfx
3Uvz4kcKisyyU
ADMIN_ID = 5652166391

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "👋 پیام شما ناشناس ارسال می‌شود.")

@bot.message_handler(func=lambda message: True)
def get_message(message):
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name

    text = f"""
📩 پیام جدید

👤 اسم: {first_name}
🔗 یوزرنیم: @{username}
🆔 آیدی عددی: {user_id}

💬 متن:
{message.text}
"""

    bot.send_message(ADMIN_ID, text)
    bot.reply_to(message, "✅ پیام شما به صورت ناشناس ارسال شد.")

bot.polling()
