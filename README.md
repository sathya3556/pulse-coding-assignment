# Pulse Coding Assignment – SaaS Review Scraper & Trend Analysis

## Overview
This project is developed as part of the **Pulse Coding Assignment**.  
It implements a modular system to collect SaaS product reviews for a given company and time range, handle platform restrictions gracefully, and generate a topic-wise trend analysis report.

The solution focuses on **robust engineering practices**, **ethical data handling**, and **clear output generation**, rather than bypassing platform security mechanisms.

---

## Features
- Command-line interface (CLI) for input handling
- Modular scraper architecture
- Graceful handling of blocked platforms (G2, Capterra)
- Fallback dataset integration for reliable output
- Structured JSON output
- Topic extraction and trend analysis
- Easy extensibility for new sources or AI-based topic agents

---

## Supported Sources
- **G2** – Detected and handled Cloudflare bot protection
- **Capterra** – Detected HTTP 403 bot protection
- **Trustpilot** – Attempted, with fallback to public SaaS dataset
- **Public SaaS Review Dataset (Fallback)** – Ensures consistent output

---

## Project Structure

```text
pulse-coding-assignment/
│
├── scrape_reviews.py
├── topic_trends.py
│
├── scraper/
│   ├── __init__.py
│   ├── g2.py
│   ├── capterra.py
│   ├── trustpilot.py
│   └── dataset.py
│
├── output/
│   └── notion_trustpilot_reviews.json
│
├── requirements.txt
└── README.md

```

---

## Usage

### 1. Run Review Scraper
```bash
python scrape_reviews.py \
  --company Notion \
  --start-date 2024-06-01 \
  --end-date 2024-08-01 \
  --source trustpilot
```
### 2. Output

Reviews are saved as a JSON file in the output/ directory.
```
Example:
output/notion_trustpilot_reviews.json
```
### 3. Topic Trend Analysis

After collecting reviews, topic-wise trend analysis is generated using:
```
python topic_trends.py
```
Example Trend Report
```
Topic                           2024-06-12  2024-07-03  2024-07-21
Productivity benefit                     1           0           0
Offline support issue                    0           1           0
Performance issue                        0           0           1

```

- Rows represent consolidated topics
- Columns represent dates
- Cells represent frequency of topic occurrence