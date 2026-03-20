import csv
from pathlib import Path

file_path = Path(__file__).parent.parent / "data" / "qsac-dataset.csv"

total_tags = 0
row_count = 0

with open(file_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(filter(lambda row: not row.startswith('#'), csvfile))
    
    for row in reader:
        tags = row['tags']
        
        # Split tags by '|'
        tag_list = tags.split('|') if tags else []
        
        total_tags += len(tag_list)
        row_count += 1

# Calculate average
average_tags = total_tags / row_count if row_count > 0 else 0

print(f"Average number of tags per row: {average_tags:.2f}")