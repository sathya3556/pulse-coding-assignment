from datetime import datetime

# Sample SaaS review dataset (can be extended)
DATASET = [
    {
        "company": "Notion",
        "title": "Great productivity tool",
        "review": "Notion has helped our team organize work efficiently.",
        "date": "2024-06-12",
        "rating": 5
    },
    {
        "company": "Notion",
        "title": "Needs offline support",
        "review": "The app is powerful but offline mode needs improvement.",
        "date": "2024-07-03",
        "rating": 4
    },
    {
        "company": "Notion",
        "title": "Too slow sometimes",
        "review": "Performance issues when working with large databases.",
        "date": "2024-07-21",
        "rating": 3
    }
]

def load_dataset_reviews(company_name, start_date, end_date):
    reviews = []

    for item in DATASET:
        if item["company"].lower() != company_name.lower():
            continue

        date = datetime.strptime(item["date"], "%Y-%m-%d")

        if start_date <= date <= end_date:
            reviews.append({
                "title": item["title"],
                "review": item["review"],
                "date": item["date"],
                "rating": item["rating"],
                "source": "Public SaaS Dataset (fallback)"
            })

    return reviews
