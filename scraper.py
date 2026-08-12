from database import insert_cologne, init_db
from bs4 import BeautifulSoup
from curl_cffi import requests
import time

init_db()

def scrape_url(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    time.sleep(1) 
    response = requests.get(url, headers=headers, impersonate="chrome120")

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'lxml')

        grid = soup.find('div', role='main')
        brand = grid.h1.text.strip()
        print(f"Brand: {brand}")

        name = grid.p.a.text.strip()
        print(f"Designer: {name}")

        concentration = grid.h2.text.strip()
        print(f"Concentration: {concentration}")

        price = soup.find('span', class_='sale-price-val').text.strip()
        print(f"Price: {price}")

        insert_cologne(brand, name, concentration, price, url)
    else:
        print(f"Failed to fetch page. Status code: {response.status_code}")
