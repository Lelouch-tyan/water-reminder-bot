import os
import threading
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
bot = telebot.TeleBot(BOT_TOKEN)

all_drink = 0
reminder_time = 0


@bot.message_handler(commands=["drank300"])
def drank_water(message):
    global all_drink
    all_drink += 300
    bot.send_message(
        message.chat.id,
        f"Ты выпил 300 мл. Всего: {all_drink} мл",
    )


@bot.message_handler(commands=["all"])
def water(message):
    bot.send_message(
        message.chat.id,
        f"Ты выпил всего {all_drink} мл",
    )


@bot.message_handler(commands=["setreminder"])
def set_reminder(message):
    global reminder_time
    text = message.text.split()

    if len(text) < 2 or not text[1].isdigit():
        bot.send_message(
            message.chat.id,
            "Напиши количество часов числом, например: /setreminder 1 или /setreminder 2",
        )
        return

    reminder_time = int(text[1])
    if reminder_time == 0:
        bot.send_message(message.chat.id, "Напоминания отключены.")
        return

    bot.send_message(
        message.chat.id,
        f"Я напомню тебе через {reminder_time} ч.",
    )
    reminder(message.chat.id)


def reminder(chat_id):
    if reminder_time == 0:
        return

    timer = threading.Timer(
        reminder_time * 60 * 60,
        send_reminder,
        args=[chat_id],
    )
    timer.start()


def send_reminder(chat_id):
    bot.send_message(
        chat_id,
        f"Попей воды! Прошло {reminder_time} ч.",
    )
    reminder(chat_id)


if __name__ == "__main__":
    bot.infinity_polling()
