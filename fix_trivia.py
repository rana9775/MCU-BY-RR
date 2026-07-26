import json
import re

with open('movies_clean.json', 'r', encoding='utf-8') as f:
    movies = json.load(f)

# Custom interesting trivia for key films
trivia_map = {
    "Iron Man": "The iconic Tony Stark line 'I am Iron Man' was ad-libbed by Robert Downey Jr. and became the defining quote of the MCU.",
    "The Incredible Hulk": "Edward Norton rewrote large portions of the script during production before Mark Ruffalo took over the role in 2012.",
    "Iron Man 2": "Introduced Scarlett Johansson as Natasha Romanoff (Black Widow) and Don Cheadle as James Rhodes (War Machine).",
    "Thor": "Tom Hiddleston originally auditioned for the role of Thor before Kenneth Branagh cast him as the God of Mischief, Loki.",
    "Captain America: The First Avenger": "Sebastian Stan was considered for Captain America before being cast as Bucky Barnes, setting up the Winter Soldier arc.",
    "The Avengers": "Grossed over $1.5 Billion worldwide and solidified the shared universe concept as a groundbreaking cinematic milestone.",
    "Iron Man 3": "First MCU movie after The Avengers, focusing on Tony Stark's PTSD and panic attacks following the Battle of New York.",
    "Thor: The Dark World": "Featured the Reality Stone (Aether) for the first time, leading directly into Guardians of the Galaxy's Collector scene.",
    "Captain America: The Winter Soldier": "Inspired by 1970s political spy thrillers like 'All the President's Men' and 'Three Days of the Condor'.",
    "Guardians of the Galaxy": "Chris Pratt lost 60 pounds in 6 months to transform into Star-Lord, becoming one of Marvel's breakout superstars.",
    "Avengers: Age of Ultron": "James Spader provided both the voice and motion-capture performance for the malevolent artificial intelligence Ultron.",
    "Ant-Man": "Edgar Wright worked on the film's development for over eight years before Peyton Reed stepped in to direct.",
    "Captain America: Civil War": "Introduced both Tom Holland's Spider-Man and Chadwick Boseman's Black Panther into the MCU.",
    "Doctor Strange": "Benedict Cumberbatch also provided motion capture and voice work for Dormammu, fighting himself in the climax.",
    "Guardians of the Galaxy Vol. 2": "Kurt Russell plays Ego the Living Planet, making him Peter Quill's celestial father in a cosmic story of family.",
    "Spider-Man: Homecoming": "The title refers both to the high school homecoming dance and Spider-Man's official return home to Marvel Studios.",
    "Thor: Ragnarok": "Taika Waititi improvised many lines as Korg and completely revamped Thor's tone into a cosmic comedy masterpiece.",
    "Black Panther": "First superhero movie ever nominated for Best Picture at the Academy Awards, winning three Oscars.",
    "Avengers: Infinity War": "Shot entirely with IMAX cameras, ending in the shocking 'Snap' that dissolved half of all life in the universe.",
    "Ant-Man and the Wasp": "First MCU film to feature a female hero in the title line-up with Evangeline Lilly as Hope van Dyne.",
    "Captain Marvel": "Brie Larson underwent nine months of intense strength training, learning judo, boxing, and wrestling for the role.",
    "Avengers: Endgame": "Became the highest-grossing film of all time upon release, capping off the 22-film Infinity Saga.",
    "Spider-Man: Far From Home": "Explores the grief and legacy left behind by Tony Stark in the aftermath of the Avengers' victory.",
    "Black Widow": "Set between Civil War and Infinity War, introducing Florence Pugh as Yelena Belova.",
    "Shang-Chi and the Legend of the Ten Rings": "Features groundbreaking martial arts choreography inspired by wuxia classics and Jackie Chan.",
    "Eternals": "Directed by Academy Award winner Chloé Zhao, featuring Marvel's first deaf superhero and first openly gay superhero.",
    "Spider-Man: No Way Home": "Brought back Tobey Maguire and Andrew Garfield alongside villain actors Willem Dafoe, Alfred Molina, and Jamie Foxx.",
    "Doctor Strange in the Multiverse of Madness": "Sam Raimi returned to superhero directing, blending MCU multiverse lore with classic horror elements.",
    "Thor: Love and Thunder": "Natalie Portman returned as Jane Foster, wielding Mjolnir as the Mighty Thor alongside Christian Bale's Gorr.",
    "Black Panther: Wakanda Forever": "Honored the legacy of Chadwick Boseman, passing the mantle of Black Panther to Letitia Wright's Shuri.",
    "WandaVision": "Nominated for 23 Primetime Emmy Awards, launching Phase 4 of the MCU on Disney+.",
    "The Falcon and the Winter Soldier": "Explores the racial and social weight of Steve Rogers' shield as Sam Wilson accepts the mantle of Captain America.",
    "Loki": "Introduced the TVA (Time Variance Authority) and Jonathan Majors as He Who Remains, initiating the Multiverse Saga.",
    "What If...?": "Features the final voice performance of Chadwick Boseman as T'Challa / Star-Lord.",
    "Deadpool & Wolverine": "First R-rated film in the MCU, breaking box office records with Ryan Reynolds and Hugh Jackman.",
    "X-Men": "Released in 2000, launching the modern superhero movie era and Hugh Jackman's 24-year run as Wolverine.",
    "X2: X-Men United": "Widely regarded as one of the greatest superhero sequels, adapting the classic 'God Loves, Man Kills' storyline.",
    "Logan": "First live-action superhero film nominated for Best Adapted Screenplay at the Academy Awards.",
    "Deadpool": "Became the highest-grossing R-rated film at the time of its release after a decade of passion from Ryan Reynolds."
}

for m in movies:
    t = m['title']
    if t in trivia_map:
        m['trivia'] = trivia_map[t]
    else:
        m['trivia'] = f"Key entry in the {m['universe']} {m['era']} universe timeline."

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
    print("Updated index.html with clean trivia!")
else:
    print("Could not find markers in index.html!")
