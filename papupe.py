import telebot
import time 
import random
from datetime import datetime

# telebot - база // time - для команды "заебал сука блять нахуй" // random - для картинок // datatime - для "время скажи быстро"

print('пошла жара')

# основа = 6195688863:AAGmQ2WyMfXsvQw6lN0p_YDFCTYsZtvKQTE // тест = 6320290793:AAE1TCymMJBRwqZmQ3NZWGiXS_QpBe4p08k
bot = telebot.TeleBot('6195688863:AAGmQ2WyMfXsvQw6lN0p_YDFCTYsZtvKQTE')

# айди петрова = 749639460 // айди лени = 733741843 // айди гешки = 581900751
idpetrov = 749639460

# айди парни 2 = -1001942924537 //  айди чата разработчиков = -1001721760588
chat_id = None

###
poshelnahuy = 'https://sun1-20.userapi.com/impg/KWnPxavdGtPKoT8zHQ5io9aP7MInRD5QD6DeEQ/vr57OGkVkkg.jpg?size=270x204&quality=95&sign=7d978c8cb8a0dcdedcdbf90090f9730a&type=album'
overdrive = 'https://sun9-78.userapi.com/impg/W3qld9KCDkHmgIdVuxv1wPTWwXwO2_bVDhgWGg/hiuj6cV59qs.jpg?size=194x165&quality=95&sign=da93bfab675b2199b73583f77494c0be&type=album'
switzerland = 'https://sun9-42.userapi.com/impg/3PE59MwQAJiSBhxfYHWpbxd8OofkhPT-CoAy1A/ce1E2hLLnAw.jpg?size=720x343&quality=95&sign=4e429a67b9b5562c272c564050140c32&type=album'
headphones = 'https://sun9-78.userapi.com/impg/3uGwdpbbA0OqAbOX5r1eJb2gX-9-Tl4e_zn4eQ/ktN4w-Hrxpw.jpg?size=807x565&quality=96&sign=942ef62b5b994ececb17330588ecdff2&type=album'

kartinki = f'{poshelnahuy}', f'{overdrive}', f'{switzerland}', f'{headphones}'
###

#бля ради бога ничего снизу не трогать я так долго старался умоляю
@bot.message_handler()
def check_function(message):   
    
    now = datetime.now() 
    current_time = now.strftime("%H:%M:%S")

    if 'время скажи быстро' in message.text.lower():
         bot.reply_to(message, f'cейчас {current_time} ебанько блять')

    elif 'папупэ' in message.text.lower():
         bot.send_photo(message.chat.id, random.choice(kartinki), reply_to_message_id=message.message_id)

    elif 'петров' in message.text.lower():
         bot.reply_to(message, f'[петров](tg://user?id={idpetrov}), тут такое пишут про тебя\! я бы на твоем месте зашел посмотреть', parse_mode='MarkdownV2')  

    elif 'миш' in message.text.lower():
         bot.reply_to(message, f'[мишаня](tg://user?id={idpetrov}), тебя обсуждаем', parse_mode='MarkdownV2')

    elif 'михаил' in message.text.lower():
         bot.reply_to(message, f'[ало](tg://user?id={idpetrov}), глянь че тут', parse_mode='MarkdownV2')

    elif 'алапама' in message.text.lower():
         bot.reply_to(message, f'[ебать](tg://user?id={idpetrov}), тут такое про тебя говорят, надевай вторые штаны, потому что первые слетят\!', parse_mode='MarkdownV2')

    elif 'אבא בא' in message.text.lower():
         bot.send_animation(message.chat.id,'https://media.tenor.com/gp-mo_qqNzUAAAAC/ryan-gosling-barbie.gif', reply_to_message_id=message.message_id)

    elif 'заебал сука блять нахуй' in message.text.lower():
        for x in range(10):
         bot.send_message(message.chat.id, f'[Михаил](tg://user?id={idpetrov})', parse_mode='MarkdownV2')
         x+1
         time.sleep(1)

    else:
        pass
#бля ради бога ничего сверху не трогать я так долго старался умоляю
bot.polling()
