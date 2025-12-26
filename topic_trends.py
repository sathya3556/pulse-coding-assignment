import json
from collections import defaultdict
from datetime import datetime, timedelta

# --- Load reviews ---
with open("output/notion_trustpilot_reviews.json", "r", encoding="utf-8") as f:
    reviews = json.load(f)

# --- Topic rules (seed topics) ---
TOPIC_RULES = {
    "Productivity benefit": ["organize", "productivity", "efficient"],
    "Offline support issue": ["offline"],
    "Performance issue": ["slow", "performance"]
}

# --- Assign topic to each review ---
def classify_topic(text):
    text = text.lower()
    for topic, keywords in TOPIC_RULES.items():
        if any(word in text for word in keywords):
            return topic
    return "Other"

# --- Build date range (T-30 to T) ---
dates = sorted(
    {r["date"] for r in reviews}
)

# --- Initialize trend table ---
trend_table = defaultdict(lambda: defaultdict(int))

for review in reviews:
    topic = classify_topic(review["review"])
    trend_table[topic][review["date"]] += 1

# --- Print trend table ---
print("\nTREND ANALYSIS REPORT\n")
header = ["Topic"] + dates
print("{:<30}".format(header[0]), end="")
for d in dates:
    print("{:>12}".format(d), end="")
print()

for topic, date_counts in trend_table.items():
    print("{:<30}".format(topic), end="")
    for d in dates:
        print("{:>12}".format(date_counts.get(d, 0)), end="")
    print()
