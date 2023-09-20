import telebot
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from urllib.request import urlopen
print('вроде работает')

bot = telebot.TeleBot('6195688863:AAGmQ2WyMfXsvQw6lN0p_YDFCTYsZtvKQTE')

# тригерры для бота

@bot.message_handler()
def check_function(message):
    
    if message.text.lower() == "папупэ":
         bot.send_photo(message.chat.id, 'https://virtualpiano.net/wp-content/uploads/2020/08/Scatman-John-Artist-on-Virtual-Piano-Play-Piano-Online.jpg', reply_to_message_id=message.message_id)
         return True
    elif message.text.lower() == "петров":
         bot.reply_to(message, 'тут такое пишут про тебя! я бы на твоем месте зашел посмотреть')
         return True
    elif message.text.lower() == "михаил":
         bot.reply_to(message, 'тебя обсуждаем')
         return True
    elif message.text.lower() == "миш":
         bot.reply_to(message, 'глянь че тут')
         return True
    elif message.text.lower() == "алапама":
         bot.reply_to(message, 'тут такое про тебя говорят, надевай вторые штаны, потому что первые слетят!')
         return True
    elif message.text.lower() == "אבא בא":
         bot.send_animation(message.chat.id,'https://media.tenor.com/gp-mo_qqNzUAAAAC/ryan-gosling-barbie.gif', reply_to_message_id=message.message_id)
    else: 
         pass
    
bot.polling(none_stop=True)