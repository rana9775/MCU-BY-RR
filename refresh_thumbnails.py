import json
import os
import re

print("Refreshing poster thumbnails with cache busters based on file modification times...")

# Read posters_data.json
with open('posters/posters_data.json', 'r', encoding='utf-8') as f:
    posters_data = json.load(f)

# Read movies_clean.json if exists
try:
    with open('movies_clean.json', 'r', encoding='utf-8') as f:
        movies = json.load(f)
except Exception:
    movies = []

# Map order/filename to mtime
poster_mtimes = {}
for p in posters_data:
    filename = p['filename']
    filepath = os.path.join('posters', filename)
    if os.path.exists(filepath):
        mtime = int(os.path.getmtime(filepath))
    else:
        mtime = 1
    poster_mtimes[filename] = mtime

# Update movies list
for m in movies:
    # Extract base filename without query string
    raw_path = m.get('posterUrl', '')
    filename = os.path.basename(raw_path.split('?')[0])
    
    filepath = os.path.join('posters', filename)
    if os.path.exists(filepath):
        mtime = int(os.path.getmtime(filepath))
        m['posterUrl'] = f"posters/{filename}?v={mtime}"
        print(f"Updated {m['title']} -> posters/{filename}?v={mtime}")
    else:
        m['posterUrl'] = f"posters/{filename}"

# Write back to movies_clean.json
with open('movies_clean.json', 'w', encoding='utf-8') as f:
    json.dump(movies, f, indent=2)

# Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_marker = "const allMovies = ["
end_marker = "const charactersData = ["

if start_marker in html and end_marker in html:
    start_pos = html.find(start_marker)
    end_pos = html.find(end_marker)
    
    js_movies = "const allMovies = " + json.dumps(movies, indent=4) + ";\n\n    "
    new_html = html[:start_pos] + js_movies + html[end_pos:]
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("Successfully patched index.html with refreshed poster thumbnail URLs!")
else:
    print("Error: Could not locate allMovies block markers in index.html")
