import json
import re

# Load posters_data.json
with open('posters/posters_data.json', 'r', encoding='utf-8') as f:
    posters = json.load(f)

print(f"Total posters in posters_data.json: {len(posters)}")

# Read index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Extract allMovies array using regex
match = re.search(r'const allMovies = \[\s*(.*?)\s*\];', html_content, re.DOTALL)
if match:
    print("Found allMovies in index.html!")
    movies_block = match.group(1)
    
    # Extract titles using regex
    titles = re.findall(r'title:\s*"([^"]+)"', html_content)
    print(f"Total titles found in index.html: {len(titles)}")
    
    # Map poster titles to filenames
    poster_map = {}
    for p in posters:
        # Normalize title for matching
        norm_title = p['title'].lower().replace('&amp;', '&').replace('&', 'and').strip()
        poster_map[norm_title] = p['filename']
        poster_map[p['title'].lower().strip()] = p['filename']
    
    matched = 0
    unmatched = []
    for t in titles:
        norm_t = t.lower().replace('&amp;', '&').replace('&', 'and').strip()
        raw_t = t.lower().strip()
        if norm_t in poster_map or raw_t in poster_map:
            matched += 1
        else:
            unmatched.append(t)
            
    print(f"Matched: {matched}/{len(titles)}")
    if unmatched:
        print("Unmatched titles:", unmatched)
else:
    print("Could not find allMovies array!")
