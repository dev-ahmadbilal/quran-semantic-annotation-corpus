import json

ONTOLOGY_FILE = "qsac-ontology.json"

def extract_all_tags(node):
    tags = set()
    if isinstance(node, dict):
        if "tg" in node:
            for tag in node["tg"]:
                name = tag.get("n")
                if name:
                    tags.add(name)
        for key in node:
            tags.update(extract_all_tags(node[key]))
    elif isinstance(node, list):
        for item in node:
            tags.update(extract_all_tags(item))
    return tags

with open(ONTOLOGY_FILE, encoding="utf-8") as f:
    ontology = json.load(f)

all_tags = extract_all_tags(ontology)
print("All tags in ontology:")
for t in sorted(all_tags):
    print(f"- '{t}'")