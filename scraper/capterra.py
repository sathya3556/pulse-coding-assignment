import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
}

CAPTERRA_PRODUCT_MAP = {
    "notion": "https://www.capterra.com/p/172121/Notion/reviews/"
}

def scrape_capterra_reviews(company_name, start_date, end_date, max_pages=1):
    reviews = []

    key = company_name.lower()
    if key not in CAPTERRA_PRODUCT_MAP:
        print("Capterra product not mapped for:", company_name)
        return reviews

    base_url = CAPTERRA_PRODUCT_MAP[key]
    print("Capterra product URL:", base_url)

    url = f"{base_url}?page=1"
    response = requests.get(url, headers=HEADERS, timeout=10)

    print("HTTP status:", response.status_code)
    print("HTML length:", len(response.text))

    # 🔴 DEBUG: save HTML exactly as received
    with open("capterra_debug.html", "w", encoding="utf-8") as f:
        f.write(response.text)

    print("Saved capterra_debug.html")

    # stop here intentionally
    return []
