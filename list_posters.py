import json

with open('posters/posters_data.json', 'r', encoding='utf-8') as f:
    posters = json.load(f)

for p in posters:
    print(f"{p['order']}: {p['title']} => {p['filename']}")
