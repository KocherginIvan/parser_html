# Парсер author.today с применением библиотеки beautifulsoup
import requests
from bs4 import BeautifulSoup
import pprint
import json
def create_json(dictionary, name):
    with open(f'{name}.json', 'w', encoding='utf-8') as f:
        json.dump(dictionary, f, ensure_ascii=False, indent=4)
url ='https://author.today'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
big_body_div = soup.find_all('div', class_='bookcard-footer')
books = {}
for link in big_body_div:
    book = link.find('div', class_ = 'bookcard-title')
    if book:
        title = book.text.strip("\n")
        href = f'{url}{link.find('a').get('href')}'
    author = link.find('div', class_ = 'bookcard-authors')
    if author:
        author = author.text.strip("\n")
    books[author] = title, href
books_out = {}
num = 1
for author, title_href in books.items():
    book = {}
    response = requests.get(title_href[1])
    soup_a = BeautifulSoup(response.text, 'html.parser')
    content = soup_a.find('div', class_ = 'rich-content')
    content_book = content.text.strip("\n")
    content_book = content_book.strip("'\r\n'")
    book['Название книги'] = title_href[0]
    book['Автор'] = author
    book['Краткое содержание'] = content_book
    book['Ссылка на книгу'] = title_href[1]
    books_out[num] = book
    num += 1
    # if num>1:
    #     break
pprint.pprint(books_out)
create_json(books_out, 'books')
