import re, json

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check posterUrl occurrences
posters = re.findall(r'"posterUrl":\s*"([^"]+)"', html)
print(f"Total posterUrl entries found in index.html: {len(posters)}")
if posters:
    print(f"Sample posterUrl[0]: {posters[0]}")
    print(f"Sample posterUrl[68]: {posters[68]}")

# Count MCU vs FOXU
mcu_count = len(re.findall(r'"universe":\s*"MCU"', html))
fox_count = len(re.findall(r'"universe":\s*"FOXU"', html))

print(f"MCU entries in html: {mcu_count}")
print(f"FOXU entries in html: {fox_count}")
