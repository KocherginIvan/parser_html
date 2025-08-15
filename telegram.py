import requests
import pprint
import telebot
from main import create_soup, parse_soup, create_json
import json
telegram_token = '8039446375:AAFy5ccON-dHIxPMWVxHhNMcWZW_KXmMSgg'
help_string = 'Я предоставляю информацию о самых популярных книгах с сайта https://author.today\nВы можете управлять мной, посылая эти команды:\n/start - приветствие нового пользователя\n/update - обновление списка книг\n/help - вызов справки\nЕсли в чат написать название книги из списка в ответ получите автора книги, краткое содержание и ссылку на книгу'
def read_data_json(name):
    with open(f'{name}.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data
bot = telebot.TeleBot(telegram_token)
@bot.message_handler(commands=['help'])
def help(message):
    bot.send_message(message.chat.id, help_string)
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, 'Привет новый пользователь!')
@bot.message_handler(commands=['update'])
def update(message):
    url = 'https://author.today'
    soup = create_soup(url)
    books_out = parse_soup(soup)
    create_json(books_out, 'books')
    bot.reply_to(message, 'Список книг обновлен!')
@bot.message_handler(content_types=['text'])
def parsing_author_today(message):
    books = read_data_json('books')
    if message.text == 'Список книг':
        book_string = ''
        for book in books:
            book_string += f'{books[book]["Название книги"]}\n'
        bot.send_message(message.chat.id, book_string)
    else:
        for book in books:
            if message.text == books[book]["Название книги"]:
                bot.send_message(message.chat.id, f'{books[book]["Автор"]}\n{books[book]["Название книги"]}\n{books[book]["Краткое содержание"]}\n{books[book]["Ссылка на книгу"]}')
                break
bot.polling()
