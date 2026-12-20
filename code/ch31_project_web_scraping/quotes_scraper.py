"""Collect quotes from quotes.toscrape.com and save them to CSV."""
import csv
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

START_URL = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "PythonMyBestie-learning-scraper/1.0"}
MAX_PAGES = 2
DELAY_SECONDS = 1


def get_soup(url: str) -> BeautifulSoup:
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def scrape_quotes(start_url: str, max_pages: int) -> list[dict]:
    quotes = []
    url = start_url
    for page in range(1, max_pages + 1):
        print(f"Reading page {page}: {url}")
        soup = get_soup(url)
        for box in soup.select("div.quote"):
            quotes.append({
                "text": box.select_one("span.text").get_text(),
                "author": box.select_one("small.author").get_text(),
                "tags": ", ".join(a.get_text()
                                  for a in box.select("a.tag")),
            })
        next_link = soup.select_one("li.next a")
        if next_link is None:
            break                           # this was the last page
        url = urljoin(url, next_link["href"])
        time.sleep(DELAY_SECONDS)           # be polite
    return quotes


def save_csv(quotes: list[dict], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["text", "author",
                                                  "tags"])
        writer.writeheader()
        writer.writerows(quotes)


def main() -> None:
    quotes = scrape_quotes(START_URL, MAX_PAGES)
    save_csv(quotes, "quotes.csv")
    print(f"Saved {len(quotes)} quotes to quotes.csv")
    for q in quotes[:3]:
        print(f"- {q['author']}: {q['text'][:50]}...")


if __name__ == "__main__":
    main()
