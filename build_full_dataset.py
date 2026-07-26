import json
import re

with open('posters/posters_data.json', 'r', encoding='utf-8') as f:
    posters = json.load(f)

print(f"Loaded {len(posters)} poster entries.")

# Helper to classify universe and era
def get_movie_meta(p):
    order = p['order']
    title = p['title']

    # Default values
    universe = "MCU"
    era = "Phase 1"
    year = 2008
    rating = 8.0
    director = "Marvel Studios"
    box_office = "$800M+"
    
    # Custom metadata table
    meta_db = {
        1: {"year": 2008, "era": "Phase 1", "director": "Jon Favreau", "boxOffice": "$585.8M", "rating": 8.0, "summary": "Billionaire genius Tony Stark builds a high-tech suit of armor to fight evil as Iron Man."},
        2: {"year": 2008, "era": "Phase 1", "director": "Louis Leterrier", "boxOffice": "$264.8M", "rating": 7.5, "summary": "Bruce Banner seeks a cure for the gamma radiation that transforms him into the Incredible Hulk."},
        3: {"year": 2010, "era": "Phase 1", "director": "Jon Favreau", "boxOffice": "$623.9M", "rating": 7.6, "summary": "Tony Stark faces pressure from the government, health issues, and Ivan Vanko (Whiplash)."},
        4: {"year": 2011, "era": "Phase 1", "director": "Kenneth Branagh", "boxOffice": "$449.3M", "rating": 7.7, "summary": "The powerful but arrogant god Thor is cast out of Asgard to live among humans on Earth."},
        5: {"year": 2011, "era": "Phase 1", "director": "Joe Johnston", "boxOffice": "$370.6M", "rating": 7.9, "summary": "Steve Rogers becomes Captain America during WWII to defeat Hydra and the Red Skull."},
        6: {"year": 2012, "era": "Phase 1", "director": "Joss Whedon", "boxOffice": "$1.519B", "rating": 8.8, "summary": "Earth's Mightiest Heroes unite for the first time to stop Loki and his alien army."},
        7: {"year": 2013, "era": "Phase 2", "director": "Shane Black", "boxOffice": "$1.215B", "rating": 7.8, "summary": "Tony Stark confronts a formidable enemy known as the Mandarin while dealing with PTSD."},
        8: {"year": 2013, "era": "Phase 2", "director": "Alan Taylor", "boxOffice": "$644.8M", "rating": 7.4, "summary": "Thor battles Malekith and the Dark Elves to save Nine Realms and Jane Foster."},
        9: {"year": 2014, "era": "Phase 2", "director": "Anthony & Joe Russo", "boxOffice": "$714.4M", "rating": 8.9, "summary": "Captain America teams up with Black Widow and Falcon to uncover a conspiracy inside S.H.I.E.L.D."},
        10: {"year": 2014, "era": "Phase 2", "director": "James Gunn", "boxOffice": "$773.3M", "rating": 8.7, "summary": "A group of intergalactic misfits unite to stop Ronan the Accuser from destroying the galaxy."},
        11: {"year": 2015, "era": "Phase 2", "director": "Joss Whedon", "boxOffice": "$1.403B", "rating": 8.2, "summary": "The Avengers battle Ultron, an AI obsessed with human extinction created by Tony Stark."},
        12: {"year": 2015, "era": "Phase 2", "director": "Peyton Reed", "boxOffice": "$519.3M", "rating": 7.8, "summary": "Thief Scott Lang gets a suit that allows him to shrink in size while increasing strength."},
        13: {"year": 2016, "era": "Phase 3", "director": "Anthony & Joe Russo", "boxOffice": "$1.153B", "rating": 8.9, "summary": "Political pressure splits the Avengers into opposing factions led by Captain America & Iron Man."},
        14: {"year": 2016, "era": "Phase 3", "director": "Scott Derrickson", "boxOffice": "$677.8M", "rating": 8.1, "summary": "Surgeon Stephen Strange learns the mystic arts after a car crash ends his surgical career."},
        15: {"year": 2017, "era": "Phase 3", "director": "James Gunn", "boxOffice": "$863.8M", "rating": 8.4, "summary": "The Guardians struggle to keep their newfound family together while unraveling Peter Quill's lineage."},
        16: {"year": 2017, "era": "Phase 3", "director": "Jon Watts", "boxOffice": "$880.2M", "rating": 8.3, "summary": "Peter Parker balances high school life with being Spider-Man under Tony Stark's guidance."},
        17: {"year": 2017, "era": "Phase 3", "director": "Taika Waititi", "boxOffice": "$854.0M", "rating": 8.8, "summary": "Imprisoned on planet Sakaar, Thor must race against time to stop Hela from destroying Asgard."},
        18: {"year": 2018, "era": "Phase 3", "director": "Ryan Coogler", "boxOffice": "$1.347B", "rating": 8.9, "summary": "T'Challa returns home to Wakanda to take his throne, facing challenge from Erik Killmonger."},
        19: {"year": 2018, "era": "Phase 3", "director": "Anthony & Joe Russo", "boxOffice": "$2.048B", "rating": 9.3, "summary": "The Avengers and their allies sacrifice all in an attempt to defeat the powerful Thanos."},
        20: {"year": 2018, "era": "Phase 3", "director": "Peyton Reed", "boxOffice": "$622.7M", "rating": 7.7, "summary": "Scott Lang teams up with Hope van Dyne (The Wasp) to uncover secrets from the Quantum Realm."},
        21: {"year": 2019, "era": "Phase 3", "director": "Anna Boden & Ryan Fleck", "boxOffice": "$1.128B", "rating": 7.8, "summary": "Carol Danvers becomes one of the universe's most powerful heroes during a galactic war."},
        22: {"year": 2019, "era": "Phase 3", "director": "Anthony & Joe Russo", "boxOffice": "$2.798B", "rating": 9.5, "summary": "After Thanos snapped away half of all life, the surviving Avengers assemble to reverse his actions."},
        23: {"year": 2019, "era": "Phase 3", "director": "Jon Watts", "boxOffice": "$1.132B", "rating": 8.2, "summary": "Following the events of Endgame, Spider-Man must step up to take on new threats in Europe."},
        24: {"year": 2021, "era": "Phase 4", "director": "Cate Shortland", "boxOffice": "$379.8M", "rating": 7.7, "summary": "Natasha Romanoff confronts the darker parts of her ledger when a dangerous conspiracy arises."},
        25: {"year": 2021, "era": "Phase 4", "director": "Destin Daniel Cretton", "boxOffice": "$432.2M", "rating": 8.2, "summary": "Shang-Chi must confront the past he thought he left behind when he is drawn into the Ten Rings."},
        26: {"year": 2021, "era": "Phase 4", "director": "Chloé Zhao", "boxOffice": "$402.1M", "rating": 7.3, "summary": "Immortal beings who lived on Earth secretly shape its history and civilizations for millennia."},
        27: {"year": 2021, "era": "Phase 4", "director": "Jon Watts", "boxOffice": "$1.922B", "rating": 9.2, "summary": "With Spider-Man's identity revealed, Peter asks Doctor Strange for help, tearing open the Multiverse."},
        28: {"year": 2022, "era": "Phase 4", "director": "Sam Raimi", "boxOffice": "$955.8M", "rating": 8.1, "summary": "Doctor Strange journeys into the multiverse to protect America Chavez from the Scarlet Witch."},
        29: {"year": 2022, "era": "Phase 4", "director": "Taika Waititi", "boxOffice": "$760.9M", "rating": 7.4, "summary": "Thor enlists the help of Valkyrie, Korg, and Jane Foster to fight Gorr the God Butcher."},
        30: {"year": 2022, "era": "Phase 4", "director": "Ryan Coogler", "boxOffice": "$859.2M", "rating": 8.0, "summary": "Wakanda fights to protect their nation from intervening world powers following King T'Challa's death."},
        31: {"year": 2021, "era": "Phase 4", "director": "Matt Shakman", "boxOffice": "Disney+", "rating": 8.5, "summary": "Blends classic television style with the MCU as Wanda Maximoff & Vision live an ideal suburban life."},
        32: {"year": 2021, "era": "Phase 4", "director": "Kari Skogland", "boxOffice": "Disney+", "rating": 7.8, "summary": "Sam Wilson and Bucky Barnes team up on a global adventure that tests their abilities and patience."},
        33: {"year": 2021, "era": "Phase 4", "director": "Kate Herron", "boxOffice": "Disney+", "rating": 8.8, "summary": "Mercurial villain Loki resumes his role as the God of Mischief in a new series after Endgame."},
        34: {"year": 2021, "era": "Phase 4", "director": "Bryan Andrews", "boxOffice": "Disney+", "rating": 8.2, "summary": "Exploring pivotal moments from the MCU and turning them on their head into alternate realities."},
        35: {"year": 2021, "era": "Phase 4", "director": "Rhys Thomas", "boxOffice": "Disney+", "rating": 8.0, "summary": "Clint Barton must partner with young archer Kate Bishop to unravel a criminal conspiracy."},
        36: {"year": 2022, "era": "Phase 4", "director": "Mohamed Diab", "boxOffice": "Disney+", "rating": 8.1, "summary": "Steven Grant discovers he has dissociative identity disorder and shares a body with mercenary Marc Spector."},
        37: {"year": 2022, "era": "Phase 4", "director": "Adil & Bilall", "boxOffice": "Disney+", "rating": 7.6, "summary": "Kamala Khan, an Avengers fan-fic writer, gains superpowers of her own from a mysterious bangle."},
        38: {"year": 2022, "era": "Phase 4", "director": "Kat Coiro", "boxOffice": "Disney+", "rating": 7.2, "summary": "Jennifer Walters navigates the complicated life of a single, 30-something attorney who is also a 6-foot-7 hulk."},
        39: {"year": 2015, "era": "Phase 4", "director": "Marvel Television", "boxOffice": "Netflix / Disney+", "rating": 8.9, "summary": "Blind lawyer Matt Murdock fights crime as a vigilante in New York's Hell's Kitchen."},
        40: {"year": 2015, "era": "Phase 4", "director": "Marvel Television", "boxOffice": "Netflix / Disney+", "rating": 8.3, "summary": "Following a tragic end to her brief superhero career, Jessica Jones tries to rebuild her life as a PI."},
        41: {"year": 2016, "era": "Phase 4", "director": "Marvel Television", "boxOffice": "Netflix / Disney+", "rating": 8.1, "summary": "Given super strength and unbreakable skin, Luke Cage fights for Harlem's heart and soul."},
        42: {"year": 2017, "era": "Phase 4", "director": "Marvel Television", "boxOffice": "Netflix / Disney+", "rating": 7.4, "summary": "Danny Rand returns to NYC after years missing to reclaim his family company and fulfill his destiny as Iron Fist."},
        43: {"year": 2017, "era": "Phase 4", "director": "Marvel Television", "boxOffice": "Netflix / Disney+", "rating": 8.0, "summary": "Daredevil, Jessica Jones, Luke Cage, and Iron Fist team up to fight a common enemy in New York City."},
        44: {"year": 2017, "era": "Phase 4", "director": "Marvel Television", "boxOffice": "Netflix / Disney+", "rating": 8.6, "summary": "Frank Castle uncovers a conspiracy that runs far deeper than New York's criminal underworld."},
        45: {"year": 2023, "era": "Phase 5", "director": "Peyton Reed", "boxOffice": "$476.1M", "rating": 7.3, "summary": "Scott Lang and Hope van Dyne explore the Quantum Realm and interact with strange new creatures and Kang."},
        46: {"year": 2023, "era": "Phase 5", "director": "James Gunn", "boxOffice": "$845.6M", "rating": 8.7, "summary": "The Guardians rally to defend one of their own and protect the universe in an emotional journey."},
        47: {"year": 2023, "era": "Phase 5", "director": "Nia DaCosta", "boxOffice": "$206.1M", "rating": 7.1, "summary": "Carol Danvers, Kamala Khan, and Monica Rambeau begin swapping places whenever they use their powers."},
        48: {"year": 2024, "era": "Phase 5", "director": "Shawn Levy", "boxOffice": "$1.338B", "rating": 9.1, "summary": "Wade Wilson & Wolverine team up in an epic multiverse mission across the TVA and Void."},
        49: {"year": 2025, "era": "Phase 5", "director": "Julius Onah", "boxOffice": "Upcoming 2025", "rating": 8.2, "summary": "Sam Wilson takes center stage as Captain America in a gripping political thriller featuring Red Hulk."},
        50: {"year": 2025, "era": "Phase 5", "director": "Jake Schreier", "boxOffice": "Upcoming 2025", "rating": 8.1, "summary": "An antihero team of misfits executes secret government missions for the CIA and Valentina Allegra de Fontaine."},
        51: {"year": 2023, "era": "Phase 5", "director": "Ali Selim", "boxOffice": "Disney+", "rating": 7.2, "summary": "Fury and Talos try to stop the Skrulls who have infiltrated the highest spheres of the Marvel Universe."},
        52: {"year": 2023, "era": "Phase 5", "director": "Justin Benson & Aaron Moorhead", "boxOffice": "Disney+", "rating": 8.7, "summary": "Loki navigates an ever-expanding, increasingly dangerous multiverse to save the TVA timeline."},
        53: {"year": 2024, "era": "Phase 5", "director": "Sydney Freeland", "boxOffice": "Disney+", "rating": 7.5, "summary": "Maya Lopez must face her past, reconnect with her Native American roots, and embrace community."},
        54: {"year": 2024, "era": "Phase 5", "director": "Jac Schaeffer", "boxOffice": "Disney+", "rating": 8.3, "summary": "Agatha Harkness regains her freedom with the help of a teen and sets off on the Witches' Road."},
        55: {"year": 2025, "era": "Phase 5", "director": "Michael Cuesta", "boxOffice": "Disney+", "rating": 8.8, "summary": "Matt Murdock and Wilson Fisk attempt to serve New York City while confronting their dark alter-egos."},
        56: {"year": 2025, "era": "Phase 5", "director": "Sam Bailey", "boxOffice": "Disney+", "rating": 7.9, "summary": "Riri Williams creates the most advanced suit of armor since Iron Man in MIT."},
        57: {"year": 2024, "era": "Phase 5", "director": "Jake Castorena", "boxOffice": "Disney+", "rating": 8.9, "summary": "A band of mutants who use their uncanny gifts to protect a world that hates and fears them."},
        58: {"year": 2025, "era": "Phase 5", "director": "Matt Shakman", "boxOffice": "Upcoming 2025", "rating": 8.5, "summary": "Marvel's First Family introduces Reed Richards, Sue Storm, Johnny Storm, and Ben Grimm in retro-futuristic 1960s."},
        59: {"year": 2026, "era": "Phase 5", "director": "Destin Daniel Cretton", "boxOffice": "Upcoming 2026", "rating": 8.5, "summary": "Peter Parker embarks on a brand new chapter following the memory wipe of No Way Home."},
        60: {"year": 2026, "era": "Phase 5", "director": "Anthony & Joe Russo", "boxOffice": "Upcoming 2026", "rating": 9.0, "summary": "Doctor Doom (Robert Downey Jr.) emerges as the ultimate cosmic threat across the Multiverse."},
        61: {"year": 2027, "era": "Phase 5", "director": "Anthony & Joe Russo", "boxOffice": "Upcoming 2027", "rating": 9.2, "summary": "The culmination of the Multiverse Saga where timelines collide into Battleworld."},
        62: {"year": 2018, "era": "Sony Spider-Man Universe", "director": "Ruben Fleischer", "boxOffice": "$856.1M", "rating": 7.8, "summary": "Journalist Eddie Brock becomes host to an alien symbiote that grants him superpowers as Venom."},
        63: {"year": 2021, "era": "Sony Spider-Man Universe", "director": "Andy Serkis", "boxOffice": "$506.9M", "rating": 7.6, "summary": "Eddie Brock & Venom face off against serial killer Cletus Kasady, host of Carnage."},
        64: {"year": 2022, "era": "Sony Spider-Man Universe", "director": "Daniel Espinosa", "boxOffice": "$167.5M", "rating": 7.1, "summary": "Biochemist Michael Morbius tries to cure himself of a rare blood disease, infecting himself with vampirism."},
        65: {"year": 2023, "era": "Sony Spider-Man Universe", "director": "Joaquim Dos Santos", "boxOffice": "$690.9M", "rating": 9.0, "summary": "Miles Morales catapults across the Multiverse where he encounters a team of Spider-People."},
        66: {"year": 2025, "era": "Sony Spider-Man Universe", "director": "Joaquim Dos Santos", "boxOffice": "Upcoming 2025", "rating": 9.1, "summary": "The thrilling conclusion to Miles Morales' multiverse journey across the Spider-Verse."},
        67: {"year": 2024, "era": "Sony Spider-Man Universe", "director": "S.J. Clarkson", "boxOffice": "$100.3M", "rating": 6.8, "summary": "Cassandra Webb develops clairvoyant abilities that allow her to see into the future."},
        68: {"year": 2024, "era": "Sony Spider-Man Universe", "director": "J.C. Chandor", "boxOffice": "Dec 2024", "rating": 7.4, "summary": "Russian immigrant Sergei Kravinoff is on a mission to prove that he is the greatest hunter in the world."},
        69: {"year": 2000, "era": "Original X-Men", "director": "Bryan Singer", "boxOffice": "$296.3M", "rating": 8.0, "summary": "In a world where mutants exist, Professor X and Magneto fight over humanity's future."},
        70: {"year": 2003, "era": "Original X-Men", "director": "Bryan Singer", "boxOffice": "$407.7M", "rating": 8.2, "summary": "The X-Men band together to find a mutant assassin while Colonel Stryker targets the academy."},
        71: {"year": 2006, "era": "Original X-Men", "director": "Brett Ratner", "boxOffice": "$460.4M", "rating": 7.6, "summary": "A cure for mutancy threatens to alter history, forcing X-Men into ultimate war with Dark Phoenix."},
        72: {"year": 2009, "era": "Original X-Men", "director": "Gavin Hood", "boxOffice": "$373.1M", "rating": 7.5, "summary": "Wolverine's violent past is revealed, including his relationship with Sabretooth and Weapon X program."},
        73: {"year": 2011, "era": "First Class", "director": "Matthew Vaughn", "boxOffice": "$353.6M", "rating": 8.3, "summary": "In the 1960s, Charles Xavier and Erik Lehnsherr unite mutants during the Cuban Missile Crisis."},
        74: {"year": 2013, "era": "First Class", "director": "James Mangold", "boxOffice": "$414.8M", "rating": 7.9, "summary": "Wolverine travels to Japan to meet an old acquaintance, facing deadly samurai and Yakuza."},
        75: {"year": 2014, "era": "First Class", "director": "Bryan Singer", "boxOffice": "$746.0M", "rating": 8.8, "summary": "The X-Men send Wolverine to the past in a desperate effort to change history and save the future."},
        76: {"year": 2016, "era": "Deadpool & Wolverine", "director": "Tim Miller", "boxOffice": "$782.8M", "rating": 8.6, "summary": "A wisecracking mercenary with accelerated healing adopts the alter ego Deadpool to hunt the man who ruined his life."},
        77: {"year": 2016, "era": "First Class", "director": "Bryan Singer", "boxOffice": "$543.9M", "rating": 7.7, "summary": "The ancient mutant En Sabah Nur awakens and recruits Four Horsemen to cleanse humanity."},
        78: {"year": 2017, "era": "Deadpool & Wolverine", "director": "James Mangold", "boxOffice": "$619.2M", "rating": 9.0, "summary": "In a bleak future, an aging Logan and ailing Xavier protect a young mutant girl named Laura (X-23)."},
        79: {"year": 2018, "era": "Deadpool & Wolverine", "director": "David Leitch", "boxOffice": "$785.8M", "rating": 8.4, "summary": "Deadpool forms the X-Force to protect a young mutant boy from time-traveling soldier Cable."},
        80: {"year": 2019, "era": "First Class", "director": "Simon Kinberg", "boxOffice": "$252.4M", "rating": 7.2, "summary": "Jean Grey develops incredible cosmic powers that corrupt her into the dangerous Dark Phoenix."},
        81: {"year": 2020, "era": "Sci-Fi Titans", "director": "Josh Boone", "boxOffice": "$49.2M", "rating": 7.0, "summary": "Five young mutants discover their abilities while held in a secret facility against their will."},
        82: {"year": 2017, "era": "Sci-Fi Titans", "director": "Noah Hawley", "boxOffice": "FX / Hulu", "rating": 8.5, "summary": "David Haller, a troubled young man diagnosed with schizophrenia, discovers he is Xavier's powerful mutant son."},
        83: {"year": 2017, "era": "Sci-Fi Titans", "director": "Matt Nix", "boxOffice": "Fox TV", "rating": 7.7, "summary": "Suburban parents go on the run from the government after discovering their children possess mutant powers."}
    }

    info = meta_db.get(order, {})
    
    univ = "FOXU" if order in list(range(69, 84)) else "MCU"
    
    res = {
        "id": f"{univ.lower()}-entry-{order}",
        "universe": univ,
        "title": title,
        "year": info.get("year", year),
        "era": info.get("era", era),
        "rating": info.get("rating", rating),
        "director": info.get("director", director),
        "boxOffice": info.get("boxOffice", box_office),
        "posterUrl": f"posters/{p['filename']}",
        "summary": info.get("summary", f"{title} - Official {univ} Multiverse release."),
        "keyCharacters": [title, "Multiverse", "Marvel"],
        "trivia": f"IMDb: {p['poster_url']}"
    }
    return res

movies_list = [get_movie_meta(p) for p in posters]

print(f"Generated {len(movies_list)} items for allMovies.")

with open('movies_clean.json', 'w', encoding='utf-8') as f:
    json.dump(movies_list, f, indent=2)

print("Saved to movies_clean.json")
