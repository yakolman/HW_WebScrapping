import requests
import bs4
from fake_headers import Headers

headers = Headers(browser='chrome', os='mac').generate()
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

response = requests.get('https://habr.com/ru/articles', headers = headers)
soup = bs4.BeautifulSoup(response.text, features= 'lxml')
articles = soup.select('article.tm-articles-list__item')

for article in articles:
    link = 'https://habr.com'+article.select_one('h2.tm-title a')['href']
    response = requests.get(link)
    article_soup = bs4.BeautifulSoup(response.text, features='lxml')
    hubs = article_soup.select_one('span.tm-publication-hub__link-container').text.lower().removesuffix(' * ').strip()
    title_soup = article_soup.select_one('title').text.strip()

    for word in KEYWORDS:
        if word in hubs or word in title_soup:
        # if word.find(hubs) and word.find(title_soup) == -1:
        #     pass
        # else:
            title = article_soup.select_one('title').text.strip()
            datatime = article_soup.select_one('span.tm-article-datetime-published time')['title']
            link = 'https://habr.com' + article.select_one('h2.tm-title a')['href']
            print (f'<{datatime}> - <{title}> - <{link}>')
