from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

BOT_TOKEN = "8977910850:AAFkz1prEV6OGtagLs4uYkFHoGTt22eOmjg"
AIRTEL = "0788700594"
WHATSAPP = "https://wa.me/254117821015"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("✅ Check Last Wins - 582K", callback_data="wins")],
        [InlineKeyboardButton("🔒 Join VIP - 30% Share", callback_data="vip")],
        [InlineKeyboardButton("💬 WhatsApp Us", url=WHATSAPP)]
    ]
    markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "⚡️ *FLASH_SCORE24 - Fastest Football Bot* ⚽️\n\n"
        "We stake together, we win together.\n\n"
        "🏆 *YESTERDAY WON: Ksh 582,043*\n"
        "Stake 150 - Odds 2503.41\n"
        "Verify Code: NGUH1430T650Y0JEK\n\n"
        "💰 *HOW IT WORKS:*\n"
        "• I give you 5-10 odds daily\n"
        "• You stake\n"
        "• When you WIN, you send 30% of profit\n"
        "• No win = No pay\n\n"
        "Click below to start 👇",
        reply_markup=markup,
        parse_mode="Markdown"
    )

async def wins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ *FLASH_SCORE24 LAST WINS*\n\n"
        "🔥 02/11 - Ksh 582,043.23 WON\n"
        "Stake: 150.00 | Odds: 2503.41\n"
        "Status: Won 🏆\n"
        "Code: NGUH1430T650Y0JEK\n\n"
        "More wins loading...",
        parse_mode="Markdown"
    )
    # Sends win.jpg if you saved it in Pydroid folder
    try:
        if os.path.exists("win.jpg"):
            await context.bot.send_photo(
                chat_id=update.effective_chat.id,
                photo=open("win.jpg", "rb"),
                caption="💰 *582K PROOF!*\n\nWant same? Join VIP - /vip"
            )
    except:
        pass

async def vip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💬 Confirm on WhatsApp", url=WHATSAPP)]
    ]
    markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🔒 *VIP - 30% PROFIT SHARING*\n\n"
        "Only 20 slots per day.\n\n"
        "1️⃣ Pay Ksh 500 activation to:\n"
        f"Airtel Money: `{AIRTEL}`\n"
        f"Name: Flashscore24\n\n"
        "2️⃣ Send screenshot to WhatsApp\n"
        "3️⃣ Get added to VIP Group\n"
        "4️⃣ Get daily 5-10 odds\n"
        "5️⃣ After win, send 30% profit to same number\n\n"
        "Example: Stake 1000, win 5000, profit 4000, you send 1200.\n\n"
        "⚠️ No activation = No VIP\n"
        "Yesterday we won 582K - /wins",
        reply_markup=markup,
        parse_mode="Markdown"
    )

async def predictions(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚡️ TODAY FREE TIP (VIP gets 5 odds)\n\n"
        "Man City vs Arsenal - BTTS YES\n"
        "Odd: 1.70\n\n"
        "For full ticket 5+ odds, join VIP - /vip"
    )

async def today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📅 Use /predictions for today")

async def live(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔴 Live scores coming soon. Check /wins for proof")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("wins", wins))
app.add_handler(CommandHandler("vip", vip))
app.add_handler(CommandHandler("predictions", predictions))
app.add_handler(CommandHandler("today", today))
app.add_handler(CommandHandler("live", live))

print("Flashscore24 SELLING Bot Running...")
app.run_polling()
