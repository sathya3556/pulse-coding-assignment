import argparse
import json
import os
from datetime import datetime
from scraper.capterra import scrape_capterra_reviews
from scraper.trustpilot import scrape_trustpilot_reviews
from scraper.dataset import load_dataset_reviews



def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Scrape SaaS product reviews from multiple platforms"
    )

    parser.add_argument(
        "--company",
        type=str,
        required=True,
        help="Company / product name (e.g., Notion, Swiggy)"
    )

    parser.add_argument(
        "--start-date",
        type=str,
        required=True,
        help="Start date in YYYY-MM-DD format"
    )

    parser.add_argument(
        "--end-date",
        type=str,
        required=True,
        help="End date in YYYY-MM-DD format"
    )

    parser.add_argument(
        "--source",
        type=str,
        required=True,
        choices=["g2", "capterra", "trustpilot"],
        help="Review source"
    )

    return parser.parse_args()


def validate_dates(start_date, end_date):
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Dates must be in YYYY-MM-DD format")

    if start > end:
        raise ValueError("Start date cannot be after end date")

    return start, end


if __name__ == "__main__":
    args = parse_arguments()

    try:
        start_date, end_date = validate_dates(
            args.start_date, args.end_date
        )
    except ValueError as e:
        print(f"Error: {e}")
        exit(1)

    if args.source == "capterra":
        print("Capterra blocked by bot protection (HTTP 403).")
        data = []
    elif args.source == "g2":
        print("G2 blocked by Cloudflare bot protection.")
        data = []
    elif args.source == "trustpilot":
     print("Trustpilot blocked by dynamic rendering. Using fallback dataset.")
     data = load_dataset_reviews(
         args.company, start_date, end_date
     )

    else:
        data = []

    print(f"Total reviews collected: {len(data)}")
    
    # Ensure output directory exists
    os.makedirs("output", exist_ok=True)
    
    output_path = f"output/{args.company.lower()}_{args.source}_reviews.json"
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    
    print(f"Reviews saved to {output_path}")
