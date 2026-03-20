import json
import csv
import unicodedata
import re

# ملفات (change paths as needed)
ONTOLOGY_FILE = "qsac-ontology-v1.json"
INPUT_CSV = "en.sahih.tagged.csv"
OUTPUT_CSV = "invalid_tags.csv"

def normalize(tag: str) -> str:
    if not tag:
        return ""
    tag = unicodedata.normalize("NFKC", tag)
    tag = tag.lower()
    tag = re.sub(r"\s+", " ", tag)
    return tag.strip()

def extract_all_tags(node):
    """Recursively extract all 'n' values under 'tg' from ontology"""
    tags = set()
    if isinstance(node, dict):
        if "tags" in node:
            for tag in node["tags"]:
                name = tag.get("name")
                if name:
                    tags.add(normalize(name))
        for key in node:
            tags.update(extract_all_tags(node[key]))
    elif isinstance(node, list):
        for item in node:
            tags.update(extract_all_tags(item))
    return tags

def find_invalid_rows(valid_tags):
    invalid_rows = []
    with open(INPUT_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            tags_field = row.get("tags", "")
            tags = [t.strip() for t in tags_field.split("|") if t.strip()]
            invalid_tags = [t for t in tags if normalize(t) not in valid_tags]
            if invalid_tags:
                row["invalid_tags"] = "|".join(invalid_tags)
                invalid_rows.append(row)
    return invalid_rows

def main():
    with open(ONTOLOGY_FILE, encoding="utf-8") as f:
        ontology = json.load(f)

    valid_tags = extract_all_tags(ontology)
    print(f"Loaded {len(valid_tags)} normalized tags from ontology.")

    invalid_rows = find_invalid_rows(valid_tags)

    if invalid_rows:
        print(f"⚠️ Found {len(invalid_rows)} rows with invalid tags.")
        with open(OUTPUT_CSV, "w", newline='', encoding="utf-8") as f:
            fieldnames = list(invalid_rows[0].keys())
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(invalid_rows)
        print(f"Output written to: {OUTPUT_CSV}")
    else:
        print("✅ No invalid tags found.")

if __name__ == "__main__":
    main()