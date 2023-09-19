from typing import Final
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN: Final = '6195688863:AAGmQ2WyMfXsvQw6lN0p_YDFCTYsZtvKQTE'
BOT_USERNAME: Final = 'pinganylPetrova_bot'

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Петров здарова! Теперь я тебя буду кошмарить')

# triggers

def handle_responses(text:str) -> str:
    processed: str = text.lower()

    if 'петров' in processed: 
        return 'тебя обсуждаем @lightbringer4290'
    
    if 'миша' in processed:
        return 'мишган глянь че тут @lightbringer4290'


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_type: str = update.message.chat.type
    text: str = update.message.text

    print(f'User ({update.message.chat.id}) in {message_type}: "{text}"')

    if message_type == 'group':
        if BOT_USERNAME in text:
            new_text: str = text.replace(BOT_USERNAME, '').strip()
            response: str = handle_responses(new_text)

        else:
            return
    else:
        response: str = handle_responses(text)
    
    print('Bot:', response)
    await update.message.reply_text(response)


async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'Обновите {update} потому что я заебался блять я не могу из за этой хуйни работать {context.error}')

# commands
if __name__ == '__main__':
    print('запуск пидора')
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler('start', start_command))

    # messages
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    # errors
    app.add_error_handler(error)

    # polls
    print('проверка')
    app.run_polling(poll_interval=5)