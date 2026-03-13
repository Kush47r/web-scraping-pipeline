import requests
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

BASE_URL = "http://quotes.toscrape.com"

def scrape_quotes():
    """Scrape all quotes from quotes.toscrape.com with pagination."""
    all_quotes = []
    page = 1

    while True:
        url = f"{BASE_URL}/page/{page}/"
        logger.info(f"Scraping page {page}: {url}")

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.RequestException as e:
            logger.error(f"Failed to fetch page {page}: {e}")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        quote_blocks = soup.find_all("div", class_="quote")

        if not quote_blocks:
            logger.info("No more quotes found. Scraping complete.")
            break

        for block in quote_blocks:
            text    = block.find("span", class_="text").get_text(strip=True)
            author  = block.find("small", class_="author").get_text(strip=True)
            tags    = [t.get_text(strip=True) for t in block.find_all("a", class_="tag")]

            all_quotes.append({
                "text":   text,
                "author": author,
                "tags":   ", ".join(tags)
            })

        # Check if next page exists
        next_btn = soup.find("li", class_="next")
        if not next_btn:
            logger.info("Reached last page.")
            break

        page += 1

    logger.info(f"Total quotes scraped: {len(all_quotes)}")
    return all_quotes
