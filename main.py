import requests
from bs4 import BeautifulSoup

# Target URL
url = "http://books.toscrape.com/catalogue/page-1.html"

# Send HTTP request
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all book containers
books = soup.find_all('article', class_='product_pod')

# Extract data
for book in books:
    title = book.h3.a['title']
    price = book.find('p', class_='price_color').text
    print(f"📚 Title: {title} | 💰 Price: {price}")

for page in range(1, 4):  # Scrape first 3 pages
    url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        print(f"📘 Page {page} - {title}: {price}")
import csv

with open('books.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Title', 'Price'])

    for page in range(1, 4):
        url = f"http://books.toscrape.com/catalogue/page-{page}.html"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        books = soup.find_all('article', class_='product_pod')

        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            writer.writerow([title, price])
