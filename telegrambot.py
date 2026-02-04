from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler , ContextTypes, CallbackQueryHandler

TOKEN = ''

async def start (update: Update , context : ContextTypes.DEFAULT_TYPE):
    
    tugma = [
        [
            InlineKeyboardButton('Ha' , callback_data='ha'),
            InlineKeyboardButton('Yoq', callback_data='yoq')
        ]
    ]


    markup = InlineKeyboardMarkup(tugma)

    await update.message.reply_text(
        'Tanlang',
        reply_markup=markup
    )

async def button(update: Update , context : ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'ha':
        await query.edit_message_text('Siz HA ni bosdingiz')

    else:
        await query.edit_message_text('Siz YOQ ni bosdingiz')

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler('start' , start))
app.add_handler(CallbackQueryHandler(button))
print("Bot ishga tushdi")
app.run_polling()