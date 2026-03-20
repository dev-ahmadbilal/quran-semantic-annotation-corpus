import json
from collections import Counter
from pathlib import Path

# Load JSON file
with open(Path(__file__).parent.parent / "data" / "qsac-ontology.json", "r", encoding="utf-8") as f:
    data = json.load(f)

domain_count = 0
category_count = 0
tag_count = 0
keyword_count = 0

domain_names = []
category_names = []
tag_names = []
keywords = []

for domain in data.get("domains", []):
    domain_count += 1
    domain_names.append(domain.get("name"))

    for category in domain.get("categories", []):
        category_count += 1
        category_names.append(category.get("name"))

        for tag in category.get("tags", []):
            tag_count += 1
            tag_names.append(tag.get("name"))

            for kw in tag.get("keywords", []):
                keyword_count += 1
                keywords.append(kw)


def find_duplicates(items):
    counter = Counter(items)
    return {k: v for k, v in counter.items() if v > 1}


dup_domains = find_duplicates(domain_names)
dup_categories = find_duplicates(category_names)
dup_tags = find_duplicates(tag_names)
dup_keywords = find_duplicates(keywords)

print("===== SUMMARY =====")
print(f"Domains: {domain_count}")
print(f"Categories: {category_count}")
print(f"Tags: {tag_count}")
print(f"Keywords: {keyword_count}")

print("\n===== DUPLICATES =====")

print("\nDuplicate Domains:")
print(dup_domains if dup_domains else "None")

print("\nDuplicate Categories:")
print(dup_categories if dup_categories else "None")

print("\nDuplicate Tags:")
print(dup_tags if dup_tags else "None")

print("\nDuplicate Keywords:")
print(dup_keywords if dup_keywords else "None")