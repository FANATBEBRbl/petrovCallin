import telebot
from urllib.request import urlopen
print('вроде работает')

bot = telebot.TeleBot('6195688863:AAGmQ2WyMfXsvQw6lN0p_YDFCTYsZtvKQTE')

# тригерры для бота

idpetrov = 749639460

@bot.message_handler()
def check_function(message):    
    
    if 'папупэ' in message.text.lower():
         bot.send_photo(message.chat.id, 'https://sun9-4.userapi.com/impg/h8E9bKCHA0jBy60GHtfbsKN3Vawc7qNBjs2jGw/aTjxJKqQ8Us.jpg?size=270x204&quality=95&sign=3da240910d5ce7297ebd638e669891e3&type=album', reply_to_message_id=message.message_id)

    elif 'петров' in message.text.lower():
         bot.reply_to(message, f'[петров](tg://user?id={idpetrov}), тут такое пишут про тебя\! я бы на твоем месте зашел посмотреть', parse_mode='MarkdownV2')

    elif 'миша' in message.text.lower():
         bot.reply_to(message, f'[мишаня](tg://user?id={idpetrov}), тебя обсуждаем', parse_mode='MarkdownV2')

    elif 'михаил' in message.text.lower():
         bot.reply_to(message, f'[ало](tg://user?id={idpetrov}), глянь че тут', parse_mode='MarkdownV2')

    elif 'алапама' in message.text.lower():
         bot.reply_to(message, f'[ебать](tg://user?id={idpetrov}), тут такое про тебя говорят, надевай вторые штаны, потому что первые слетят\!', parse_mode='MarkdownV2')

    elif 'אבא בא' in message.text.lower():
         bot.send_animation(message.chat.id,'https://media.tenor.com/gp-mo_qqNzUAAAAC/ryan-gosling-barbie.gif', reply_to_message_id=message.message_id)
    else: 
         pass
    
bot.polling(none_stop=True)
