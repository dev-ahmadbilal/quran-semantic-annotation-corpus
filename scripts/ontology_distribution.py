import json
import csv
from collections import defaultdict
from pathlib import Path

# Files
DATA_DIR = Path(__file__).parent.parent / "data"
ONTOLOGY_FILE = DATA_DIR / "qsac-ontology.json"
CSV_FILE = DATA_DIR / "qsac-dataset.csv"

# Step 1: Load ontology and create mappings
with open(ONTOLOGY_FILE, encoding="utf-8") as f:
    ontology = json.load(f)

tag_to_category = {}
tag_to_domain = {}

for domain in ontology.get("domains", []):
    domain_name = domain.get("name")
    for category in domain.get("categories", []):
        category_name = category.get("name")
        for tag in category.get("tags", []):
            tag_name = tag.get("name")
            if tag_name:
                tag_to_category[tag_name] = category_name
                tag_to_domain[tag_name] = domain_name

# Step 2: Initialize counters
tag_counter = defaultdict(int)
category_counter = defaultdict(int)
domain_counter = defaultdict(int)

# Step 3: Read CSV and count tags
with open(CSV_FILE, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(filter(lambda row: not row.startswith('#'), f))
    for row in reader:
        tags_field = row.get("tags", "")
        tags = [t.strip() for t in tags_field.split("|") if t.strip()]
        for tag in tags:
            tag_counter[tag] += 1
            category = tag_to_category.get(tag, "UNKNOWN")
            domain = tag_to_domain.get(tag, "UNKNOWN")
            category_counter[category] += 1
            domain_counter[domain] += 1

# Step 4: Print distributions
print("=== Tag Distribution ===")
for tag, count in sorted(tag_counter.items(), key=lambda x: -x[1]):
    print(f"{tag}: {count}")

print("\n=== Category Distribution ===")
for cat, count in sorted(category_counter.items(), key=lambda x: -x[1]):
    print(f"{cat}: {count}")

print("\n=== Domain Distribution ===")
for dom, count in sorted(domain_counter.items(), key=lambda x: -x[1]):
    print(f"{dom}: {count}")