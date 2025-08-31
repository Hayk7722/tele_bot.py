from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Քաղցրավենիքների տվյալներ
candies = {
    "truffle": {
        "name": "Տռյուֆել",
        "desc": "Շոկոլադե գնդիկներ՝ կակաոյի փոշիով պատված 🍫",
        "price": "500 դրամ / հատ"
    },
    "gata": {
        "name": "Գաթա",
        "desc": "Հայկական ավանդական քաղցրավենիք՝ շաքարով և խմորով 🥮",
        "price": "700 դրամ / հատ"
    },
    "marshmallow": {
        "name": "Մարշմելոու",
        "desc": "Փափուկ սպիտակ քաղցրավենիք՝ հալվող բերանում ☁️",
        "price": "350 դրամ / հատ"
    }
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Բարև 👋։ Ես քաղցրավենիքների բոտն եմ։ Գրիր /menu՝ քաղցրավենիքները տեսնելու համար։")

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    menu_text = "🍬 Հասանելի քաղցրավենիքներ՝\n"
    for key, item in candies.items():
        menu_text += f"- {item['name']} (info՝ /info {key})\n"
    await update.message.reply_text(menu_text)

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        candy_key = context.args[0].lower()
        candy = candies.get(candy_key)
        if candy:
            text = f"{candy['name']}\n{candy['desc']}\nԳին՝ {candy['price']}"
        else:
            text = "Նման քաղցրավենիք չկա։ Փորձիր /menu հրամանը։"
    else:
        text = "Օգտագործիր օրինակ՝ /info truffle"
    await update.message.reply_text(text)

async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
 await update.message.reply_text("📞 Կապ՝ +37477454921 \n📧 Email: candy@example.com")

async def location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📍 Հասցե՝ Երևան, Քաղցրավենիքի փողոց 12")

# Token-ը փոխիր քոնով
app = ApplicationBuilder().token("8327223380:AAHJ2_zpjgo9_atO3611J5s9yI4ExQnO8OM").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("menu", menu))
app.add_handler(CommandHandler("info", info))
app.add_handler(CommandHandler("contact", contact))
app.add_handler(CommandHandler("location", location))

print("🍭 Բոտը աշխատում է...")
app.run_polling()
