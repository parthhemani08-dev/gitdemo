
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")

    with open("scraped_data.txt", "w", encoding="utf-8") as file:
        for quote in quotes:
            print(quote.text)
            file.write(quote.text + "\n")

    print("\nData saved successfully!")

except requests.RequestException as e:
    print("Website error:", e)

