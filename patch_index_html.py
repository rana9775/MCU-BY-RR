import json
import re

# Read clean movies dataset
with open('movies_clean.json', 'r', encoding='utf-8') as f:
    movies = json.load(f)

# Read index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Build new JS allMovies string
js_movies = "const allMovies = " + json.dumps(movies, indent=4) + ";"

# Replace const allMovies = [...]; using string find/replace to avoid regex escape issues
start_marker = "const allMovies = ["
end_marker = "];\n\n    const charactersData = ["

if start_marker in html and end_marker in html:
    start_pos = html.find(start_marker)
    end_pos = html.find(end_marker) + 2
    
    new_html = html[:start_pos] + js_movies + html[end_pos:]
    print("Replaced allMovies block using string indexing.")
else:
    print("Could not locate markers in index.html! Searching alternative...")
    # fallback
    start_pos = html.find("const allMovies = [")
    end_pos = html.find("const charactersData = [")
    if start_pos != -1 and end_pos != -1:
        new_html = html[:start_pos] + js_movies + "\n\n    " + html[end_pos:]
        print("Replaced allMovies block using fallback markers.")

# Update renderEraChips function to include all eras
old_chips = '["All MCU", "Phase 1", "Phase 2", "Phase 3", "Phase 4", "Phase 5"]'
new_chips = '["All MCU", "Phase 1", "Phase 2", "Phase 3", "Phase 4", "Phase 5", "Sony Spider-Man Universe"]'

if old_chips in new_html:
    new_html = new_html.replace(old_chips, new_chips)
    print("Updated renderEraChips function.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print("index.html patched successfully!")
