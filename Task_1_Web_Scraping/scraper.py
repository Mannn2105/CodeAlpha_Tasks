
import requests
import pandas as pd
import time
import re

from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

books_data = []

current_url = BASE_URL

while current_url:

    print("Scraping:", current_url)

    response = requests.get(
        current_url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.content,
        "html.parser"
    )

    books = soup.select("article.product_pod")

    for book in books:

        title = book.h3.a["title"]

        price_text = book.select_one(
            ".price_color"
        ).get_text(strip=True)

        # Extract numerical price, avoiding currency encoding issues
        price = float(re.search(
            r"\d+\.\d+",
            price_text
        ).group())

        availability = book.select_one(
            ".availability"
        ).get_text(strip=True)

        rating_class = book.select_one(
            ".star-rating"
        )["class"][1]

        rating = rating_map.get(rating_class)

        product_url = urljoin(
            current_url,
            book.h3.a["href"]
        )

        books_data.append({
            "Product Name": title,
            "Price GBP": price,
            "Rating": rating,
            "Availability": availability,
            "Product URL": product_url
        })

    # Find the next page
    next_button = soup.select_one("li.next a")

    if next_button:
        current_url = urljoin(
            current_url,
            next_button["href"]
        )
    else:
        current_url = None

    time.sleep(0.3)


# Convert collected data into a DataFrame
df = pd.DataFrame(books_data)

# Save dataset
df.to_csv(
    "books_dataset.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n================================")
print("WEB SCRAPING COMPLETED")
print("================================")

print("Total books collected:", len(df))

print("\nDataset Preview:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nCSV file saved successfully!")
