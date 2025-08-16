import telebot
import os
import random
bot = telebot.TeleBot("7129939570:AAFIMgSnAkSuISukk6r8zBUftZhxZZHnZ10")

@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    bot.reply_to(message, f'Здравствуйте! Я бот {bot.get_me().first_name}! Если хотите узнать, что делает этот бот напишите /help')

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message, 'Этот бот умеет: рассказывать факты (с мемами) по команде /fakt, поддержать в твоих начинаниях или дать идею по команде /say, давать ссылку на фонды по команде /pomoch ')

@bot.message_handler(commands=['pomoch'])
def fond(message):
       bot.reply_to(message, 'Хотите помочь фондам? Это отлично! Вот сайты где можно отдать деньги в помощь: https://rusfond.ru/ , https://www.life-line.ru/ , а да, ещё несколько помощи животным: https://rayfund.ru/ , https://fond-nika.ru/ , https://www.mos.ru/city/projects/blago/fond/virta/ . Помогите детям и хвостикам❤️❤️❤️')

@bot.message_handler(commands=['fakt'])
def send_mem(message):
        Kar = os.listdir("Kar")
        img__name = random.choice(Kar)
        with open(f'Kar/{img__name}', 'rb') as f:   
            bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['say'])
def send_mem(message):
   bot.reply_to(message, 'Здравствуйте у Вас есть вариант как спасти природу? Напишите /Yes (да) или /No (нет).')

@bot.message_handler(commands=['Yes'])
def send_yes(message):
    bot.reply_to(message, 'Отлично, главное не бойтесь если Вам больше 18, то Вы можете подать заявку и найти спонсора, если Ваш проект одобрят. Если меньше, то попросите родителей. Надеюсь у Вас всё получится! Хорошего начала!')

@bot.message_handler(commands=['No'])
def send_no(message):
        bot.reply_to(message, 'Жаль. Давайте я Вам несколько вариантов подкину? Напишите /no (нет) или /yes (да)!')

@bot.message_handler(commands=['no'])
def send__no(message):
    bot.reply_to(message, 'Ну ладно,до свидания👋')
@bot.message_handler(commands=['yes'])
def send__yes(message):
    bot.reply_to(message, 'Слушайте: можно бонально не раскидывать мусор, но можно собрать компанию и собирать этот мусор. Что бы не тратилось много воды закрывай кран, даже с холодной водой например когда чистишь зубы. Не выкидывай батарейки в обычную помойку, нужно выкидывать в специальную. Больше тут: https://64.vtorproekt.com/article/okruzhayushchaya-sreda-kak-sokhranit-ee-v-sushchestvuyushchikh-usloviyakh.html')


    
@bot.message_handler(func=lambda message: True)
def echo_all(message):
   txt = (message.text)

   bot.reply_to(message, f"Вы написали: {txt}. Этот бот воспринимает команды /fakt, /say , /help, /pomoch.")


bot.polling()
