import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"
response = requests.get(url)

if response.status_code == 200:
    print("Страница скачана успешно!")
else:
    print("Ошибка:", response.status_code)
    exit()

soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.find_all("div", class_="quote")

for q in quotes:
    text = q.find("span", class_="text").text
    author = q.find("small", class_="author").text
    print(f"«{text}» — {author}")
