"""Demo web scraper for headlines and quotes - Project 04"""

import requests
from bs4 import BeautifulSoup

HEADLINES_URL = "https://www.bbc.com/news"
QUOTES_URL = "https://quotes.toscrape.com/"


def scrape_quotes():
    print("\n--- Sample Quotes ---")
    try:
        response = requests.get(QUOTES_URL, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        for number, quote in enumerate(soup.select(".quote")[:10], start=1):
            text = quote.select_one(".text")
            author = quote.select_one(".author")
            if text and author:
                print(f"{number}. {text.get_text(strip=True)}")
                print(f"   — {author.get_text(strip=True)}")
    except requests.RequestException as error:
        print(f"Could not retrieve quotes: {error}")


def scrape_headlines():
    print("\n--- BBC News Headlines (if accessible) ---")
    try:
        response = requests.get(
            HEADLINES_URL,
            headers={"User-Agent": "StudentLearningScraper/1.0"},
            timeout=15
        )
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        seen = set()
        count = 0
        for heading in soup.find_all(["h2", "h3"]):
            headline = heading.get_text(" ", strip=True)
            if headline and headline not in seen:
                seen.add(headline)
                count += 1
                print(f"{count}. {headline}")
                if count == 10:
                    break

        if count == 0:
            print("No headlines found. The website layout may have changed.")
    except requests.RequestException as error:
        print(f"Could not retrieve headlines: {error}")


def main():
    while True:
        print("\n=== Web Scraper: Headlines & Quotes ===")
        print("1. Fetch news headlines")
        print("2. Fetch sample quotes")
        print("3. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            scrape_headlines()
        elif choice == "2":
            scrape_quotes()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
