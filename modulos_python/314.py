import requests
from bs4 import BeautifulSoup

url = 'http://localhost:3333/'

response = requests.get(url)
raw_html = response.content #o content envia a resposta em bytes

parsed_html = BeautifulSoup(raw_html,'html.parser',from_encoding='utf-8')

#print(parsed_html.h2)

top_jobs_heading = parsed_html.select_one('#intro > div > div > article > h2')

print(top_jobs_heading)
if top_jobs_heading is not None:
    article = top_jobs_heading.parent
    print(article)
    if article is not None:
        for p in article.select('p'):
            print(p.text)
        

