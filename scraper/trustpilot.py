import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
}

# Known Trustpilot domains (extendable)
TRUSTPILOT_DOMAIN_MAP = {
    "notion": "www.notion.so",
    # add more if needed
}

def scrape_trustpilot_reviews(company_name, start_date, end_date, max_pages=5):
    reviews = []

    key = company_name.lower()
    if key not in TRUSTPILOT_DOMAIN_MAP:
        print("Trustpilot domain not mapped for:", company_name)
        return reviews

    domain = TRUSTPILOT_DOMAIN_MAP[key]
    base_url = f"https://www.trustpilot.com/review/{domain}"

    print("Trustpilot URL:", base_url)

    for page in range(1, max_pages + 1):
        url = f"{base_url}?page={page}"
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")

        review_blocks = soup.select("article[data-service-review-id]")

        if not review_blocks:
            break

        for review in review_blocks:
            try:
                title = review.select_one("h2").get_text(strip=True)
                body = review.select_one("p").get_text(strip=True)

                date_iso = review.select_one("time")["datetime"]
                date = datetime.fromisoformat(date_iso.replace("Z", ""))

                rating = review.select_one("div[data-service-review-rating]")
                rating_value = rating["data-service-review-rating"] if rating else None

                if start_date <= date <= end_date:
                    reviews.append({
                        "title": title,
                        "review": body,
                        "date": date.strftime("%Y-%m-%d"),
                        "rating": rating_value,
                        "source": "Trustpilot"
                    })
            except Exception:
                continue

        time.sleep(1)

    return reviews
