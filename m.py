import telebot
import os

# Get token from environment variable
BOT_TOKEN = "7913272382:AAGnvD29s4bu_jmsejNmT5eWbl7HZnGy_OM"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_command(message):
    bot.reply_to(
        message,
        "👋 Hello!\n\nWelcome to the bot.\nUse /help to see commands."
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "📌 Available Commands:\n\n"
        "/start - Start the bot\n"
        "/help - Show help message"
    )

print("✅ Bot is running...")
bot.infinity_polling()