import os
from telegram import Update, Bot
from telegram.ext import Updater, CommandHandler, CallbackContext

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set.")

bot = Bot(token=BOT_TOKEN)
updater = Updater(token=BOT_TOKEN, use_context=True)
dispatcher = updater.dispatcher

# Example /start command handler
def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Karibu kwenye Solana Token Vetting Bot!\nTuma /vet <token_address> kuangalia token."
    )

# Example /vet command handler (basic scaffold)
def vet(update: Update, context: CallbackContext):
    if len(context.args) != 1:
        update.message.reply_text("Tafadhali tuma token address moja pekee. Mfano: /vet 5umdEnYVe9c7YsGWzBAW1xbBGYDF6BwW8qruFmmPbonk")
        return
    
    token_address = context.args[0]
    # Hapa utabadilisha kuangalia token kwa ku-call APIs za Solscan au RugCheck (baadaye)
    update.message.reply_text(f"Ninaangalia token: {token_address}\n(Hii ni mfano, bado haijatengenezwa logic halisi.)")

dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(CommandHandler("vet", vet))

if __name__ == "__main__":
    print("Bot inawaka...")
    updater.start_polling()
    updater.idle()
