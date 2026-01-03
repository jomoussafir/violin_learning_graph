import networkx as nx

def get_violin_data():
    """
    Returns a list of skills, where each skill is a dictionary:
    {
        "id": "unique_id",
        "label": "Display Name",
        "level": 1-10 (difficulty),
        "description": "...",
        "prerequisites": ["id_of_prereq", ...],
        "pieces": ["Piece 1", "Piece 2", ...],
        "exercises": ["Fischer Basics p.X", "Galamian p.Y"]
    }
    """
    skills = [
        # --- Level 1: Foundations ---
        {
            "id": "posture_standing",
            "label": "Standing Posture",
            "level": 1,
            "description": "Balanced stance, feet shoulder-width apart, weight distribution.",
            "prerequisites": [],
            "pieces": [],
            "exercises": ["Fischer Basics: Posture", "Menuhin: Six Lessons"]
        },
        {
            "id": "holding_violin",
            "label": "Holding the Violin",
            "level": 1,
            "description": "Placement on collarbone, jaw support, no left hand support (freedom of head).",
            "prerequisites": ["posture_standing"],
            "pieces": [],
            "exercises": ["Fischer Basics: Holding the violin"]
        },
        {
            "id": "bow_hold",
            "label": "Bow Hold",
            "level": 1,
            "description": "Placement of fingers on the frog, curved thumb, pronation.",
            "prerequisites": ["posture_standing"],
            "pieces": [],
            "exercises": ["Fischer Basics: Bow Hold", "Rabbit ears exercise"]
        },
        {
            "id": "open_strings",
            "label": "Open Strings",
            "level": 1,
            "description": "Drawing a straight bow on open strings parallel to the bridge.",
            "prerequisites": ["holding_violin", "bow_hold"],
            "pieces": ["Suzuki Book 1: Twinkle Variations (Rhythms)"],
            "exercises": ["Open string cycles", "Fischer: Straight Bowing"]
        },
        {
            "id": "left_hand_frame",
            "label": "Left Hand Frame",
            "level": 1,
            "description": "Placement of 1st, 2nd, 3rd, 4th fingers in 1st position (Tetrachords).",
            "prerequisites": ["holding_violin"],
            "pieces": [],
            "exercises": ["Schradieck Book 1: No. 1", "Gemini tetrachords"]
        },
        {
            "id": "finger_placement_1st",
            "label": "1st Finger Placement",
            "level": 1,
            "description": "Accurate intonation of the 1st finger.",
            "prerequisites": ["left_hand_frame"],
            "pieces": [],
            "exercises": ["Sevcik Op. 1 Part 1"]
        },
        {
            "id": "finger_placement_2nd",
            "label": "2nd Finger (High/Low)",
            "level": 1,
            "description": "Distinguishing between major and minor patterns (high 2 vs low 2).",
            "prerequisites": ["finger_placement_1st"],
            "pieces": ["Suzuki Book 1: Song of the Wind"],
            "exercises": ["Sevcik Op. 1 Part 1"]
        },
        {
            "id": "g_major_1oct",
            "label": "G Major Scale (1 Octave)",
            "level": 1,
            "description": "First position G major scale starting on G string.",
            "prerequisites": ["open_strings", "finger_placement_2nd"],
            "pieces": ["Suzuki Book 1: Etude"],
            "exercises": ["Flesch: Scale System (Beginner)"]
        },

        # --- Level 2: Basic Bowing & Left Hand ---
        {
            "id": "legato",
            "label": "Legato",
            "level": 2,
            "description": "Smooth bow changes, connecting notes without gaps.",
            "prerequisites": ["open_strings"],
            "pieces": ["Wohlfahrt Op. 45 No. 1", "Kayser Op. 20 No. 1", "Mazas Op. 36 No. 1"],
            "exercises": ["Sevcik Op. 2 Part 1"]
        },
        {
            "id": "detache",
            "label": "Détaché",
            "level": 2,
            "description": "Separate bows for each note, smooth connection, middle of the bow.",
            "prerequisites": ["open_strings"],
            "pieces": ["Suzuki Book 1: Perpetual Motion", "Wohlfahrt Op. 45 No. 16", "Kreutzer No. 2"],
            "exercises": ["Galamian: Son Filé"]
        },
        {
            "id": "string_crossing",
            "label": "String Crossing",
            "level": 2,
            "description": "Changing strings smoothly using the elbow level.",
            "prerequisites": ["open_strings"],
            "pieces": ["Wohlfahrt Op. 45 No. 15", "Mazas Op. 36 No. 7"],
            "exercises": ["Sevcik Op. 2 Part 1", "Kreutzer No. 13"]
        },
        {
            "id": "finger_placement_4th",
            "label": "4th Finger Strengthening",
            "level": 2,
            "description": "Using the pinky instead of open strings.",
            "prerequisites": ["left_hand_frame"],
            "pieces": ["Suzuki Book 1: Minuet 1", "Rieding Concerto in B Minor (1st Mvt)"],
            "exercises": ["Schradieck Book 1", "Sevcik Op. 1 Part 1"]
        },
        {
            "id": "finger_independence",
            "label": "Finger Independence",
            "level": 2,
            "description": "Moving fingers independently without sympathetic motion.",
            "prerequisites": ["left_hand_frame"],
            "pieces": [],
            "exercises": ["Schradieck Book 1", "Geminiani: The Art of Playing on the Violin"]
        },
        {
            "id": "slurs",
            "label": "Slurs",
            "level": 2,
            "description": "Playing multiple notes in one bow stroke.",
            "prerequisites": ["legato"],
            "pieces": ["Suzuki Book 1: Chorus from Judas Maccabaeus", "Wohlfahrt Op. 45 No. 3"],
            "exercises": ["Sevcik Op. 2 Part 1"]
        },

        # --- Level 3: Intermediate Techniques ---
        {
            "id": "martle",
            "label": "Martelé",
            "level": 3,
            "description": "Hammered stroke, bite at the beginning, release of pressure.",
            "prerequisites": ["detache", "bow_hold"],
            "pieces": ["Suzuki Book 2: Musette", "Mazas Op. 36 No. 5", "Rode Caprice No. 1"],
            "exercises": ["Kreutzer No. 6", "Kreutzer No. 7"]
        },
        {
            "id": "portato",
            "label": "Portato (Louré)",
            "level": 3,
            "description": "Pulsing notes within a slur, slight separation.",
            "prerequisites": ["slurs", "bow_division"],
            "pieces": ["Bach: Partita No. 3 (Loure)", "Mazas Op. 36 No. 45"],
            "exercises": ["Galamian: Bowing Patterns"]
        },
        {
            "id": "shifting_3rd",
            "label": "Shifting to 3rd Position",
            "level": 3,
            "description": "Moving the hand to 3rd position, thumb movement.",
            "prerequisites": ["left_hand_frame", "g_major_1oct"],
            "pieces": ["Suzuki Book 3: Humoresque", "Vivaldi Concerto in A Minor (1st Mvt)", "Mazas Op. 36 No. 3"],
            "exercises": ["Sevcik Op. 8", "Whistler: Introducing the Positions", "Sitt Op. 32"]
        },
        {
            "id": "bow_division",
            "label": "Bow Division",
            "level": 3,
            "description": "Planning bow usage (Whole, Half, Quarter).",
            "prerequisites": ["legato", "detache"],
            "pieces": ["Kayser Op. 20", "Mazas Op. 36 No. 10"],
            "exercises": ["Galamian: Bowing patterns"]
        },
        {
            "id": "dynamics",
            "label": "Dynamics (p, f)",
            "level": 3,
            "description": "Controlling volume via bow speed, pressure, and sounding point.",
            "prerequisites": ["tone_production"],
            "pieces": ["Seitz Concerto No. 5 (1st Mvt)"],
            "exercises": ["Fischer: Sounding Points"]
        },

        # --- Level 4: Tone & Vibrato ---
        {
            "id": "vibrato_4th_finger",
            "label": "Vibrato on 4th Finger",
            "level": 5,
            "description": "Developing vibrato specifically for the weakest finger.",
            "prerequisites": ["vibrato_basics", "finger_placement_4th"],
            "pieces": [],
            "exercises": ["Fischer: Vibrato exercises"]
        },
        {
            "id": "vibrato_basics",
            "label": "Vibrato Basics",
            "level": 4,
            "description": "Developing the oscillation motion (Arm, Wrist, Finger).",
            "prerequisites": ["left_hand_frame", "shifting_3rd"],
            "pieces": ["Massenet: Meditation from Thais (Simplified)", "Ave Maria (Bach/Gounod)"],
            "exercises": ["Fischer: Vibrato exercises", "Rivka Golani exercises"]
        },
        {
            "id": "ornaments_basic",
            "label": "Ornaments (Grace Notes)",
            "level": 4,
            "description": "Grace notes, mordents, turns.",
            "prerequisites": ["finger_independence"],
            "pieces": ["Dancla: Airs Variés", "Mozart: Violin Concerto No. 3"],
            "exercises": ["Sevcik Op. 1 Part 2"]
        },
        {
            "id": "chromatic_glissando",
            "label": "Chromatic Glissando",
            "level": 4,
            "description": "Sliding between notes chromatically.",
            "prerequisites": ["shifting_3rd"],
            "pieces": ["Saint-Saëns: The Swan"],
            "exercises": ["Yost: System of Violin Bowing"]
        },
        {
            "id": "tone_production",
            "label": "Tone Production",
            "level": 4,
            "description": "Sound point, speed, pressure relationship (Kreutzer 1).",
            "prerequisites": ["bow_division"],
            "pieces": ["Bach: Air on the G String"],
            "exercises": ["Simon Fischer: Tone", "Kreutzer No. 1"]
        },
        {
            "id": "shifting_2nd",
            "label": "Shifting to 2nd Position",
            "level": 4,
            "description": "Intermediate position work.",
            "prerequisites": ["shifting_3rd"],
            "pieces": ["Mazas Op. 36 No. 25"],
            "exercises": ["Sevcik Op. 8", "Sitt Op. 32"]
        },
        {
            "id": "colle",
            "label": "Collé",
            "level": 4,
            "description": "Finger stroke, starting from the string.",
            "prerequisites": ["bow_hold", "martle"],
            "pieces": [],
            "exercises": ["Galamian: Collé exercises"]
        },

        # --- Level 5: Advanced Bowing & Shifting ---
        {
            "id": "spiccato",
            "label": "Spiccato",
            "level": 5,
            "description": "Bouncing bow stroke at the balance point.",
            "prerequisites": ["detache", "colle"],
            "pieces": ["Bohm: Perpetual Motion", "Kreutzer No. 2", "Mazas Op. 36 No. 28", "Mozart Symphony No. 39 (Finale)"],
            "exercises": ["Sevcik Op. 2 Part 1 (Spiccato var.)"]
        },
        {
            "id": "sul_tasto",
            "label": "Sul Tasto",
            "level": 5,
            "description": "Playing over the fingerboard for a soft, airy tone.",
            "prerequisites": ["tone_production"],
            "pieces": ["Debussy: Sonata for Violin (1st Mvt)"],
            "exercises": []
        },
        {
            "id": "sul_ponticello",
            "label": "Sul Ponticello",
            "level": 5,
            "description": "Playing near the bridge for a metallic, glassy sound.",
            "prerequisites": ["tone_production"],
            "pieces": ["Bartok: Romanian Folk Dances"],
            "exercises": []
        },
        {
            "id": "g_major_3oct",
            "label": "G Major Scale (3 Octaves)",
            "level": 5,
            "description": "Full range G major scale involving high positions.",
            "prerequisites": ["g_major_1oct", "shifting_3rd", "shifting_5th"],
            "pieces": ["Mozart: Violin Concerto No. 3 (1st mvt)", "Haydn: Violin Concerto in G Major"],
            "exercises": ["Flesch: Scale System", "Galamian Scales"]
        },
        {
            "id": "shifting_4th",
            "label": "Shifting to 4th Position",
            "level": 5,
            "description": "Position work.",
            "prerequisites": ["shifting_3rd"],
            "pieces": ["Accolay: Violin Concerto in A Minor"],
            "exercises": ["Sevcik Op. 8"]
        },
        {
            "id": "shifting_5th",
            "label": "Shifting to 5th Position",
            "level": 5,
            "description": "Position work.",
            "prerequisites": ["shifting_3rd"],
            "pieces": ["Dancla: Air Varié No. 5"],
            "exercises": ["Sevcik Op. 8"]
        },
        {
            "id": "staccato",
            "label": "Staccato (Firm)",
            "level": 5,
            "description": "Series of short, clean notes in one bow.",
            "prerequisites": ["martle"],
            "pieces": ["Kreutzer No. 4", "Rode Caprice No. 7"],
            "exercises": ["Kreutzer No. 4"]
        },

        # --- Level 6: Double Stops ---
        {
            "id": "double_stops_intro",
            "label": "Double Stops Intro",
            "level": 6,
            "description": "Playing on two strings simultaneously.",
            "prerequisites": ["left_hand_frame", "bow_division"],
            "pieces": ["Bach: Double Concerto (2nd Violin)", "Mazas Op. 36 No. 18"],
            "exercises": ["Trott: Melodious Double Stops", "Polo: Double Stops"]
        },
        {
            "id": "double_stops_3rds",
            "label": "Double Stops (3rds)",
            "level": 6,
            "description": "Playing thirds.",
            "prerequisites": ["double_stops_intro"],
            "pieces": ["Kreutzer No. 33", "Dont Op. 35 No. 1"],
            "exercises": ["Trott: Melodious Double Stops", "Flesch: Scale System", "Sevcik Op. 9"]
        },
        {
            "id": "double_stops_6ths",
            "label": "Double Stops (6ths)",
            "level": 6,
            "description": "Playing sixths.",
            "prerequisites": ["double_stops_intro"],
            "pieces": ["Kreutzer No. 34", "Dont Op. 35 No. 8"],
            "exercises": ["Trott: Melodious Double Stops", "Sevcik Op. 9"]
        },
        {
            "id": "extensions",
            "label": "Finger Extensions",
            "level": 6,
            "description": "Extending 4th finger up or 1st finger back without shifting.",
            "prerequisites": ["left_hand_frame", "finger_independence"],
            "pieces": ["Wieniawski: Legende"],
            "exercises": ["Sevcik Op. 1 Part 1", "Schradieck Book 1"]
        },
        {
            "id": "col_legno",
            "label": "Col Legno",
            "level": 6,
            "description": "Striking the strings with the wood of the bow.",
            "prerequisites": ["spiccato"],
            "pieces": ["Saint-Saëns: Danse Macabre", "Holst: The Planets (Mars)"],
            "exercises": []
        },
        {
            "id": "trills",
            "label": "Trills",
            "level": 6,
            "description": "Rapid alternation between two adjacent notes.",
            "prerequisites": ["finger_placement_2nd"],
            "pieces": ["Kreutzer No. 15-22", "Tartini: Devil's Trill Sonata (Themes)"],
            "exercises": ["Sevcik Op. 7 (Trill Studies)", "Kreutzer No. 15"]
        },

        # --- Level 7: Advanced Technique ---
        {
            "id": "double_stops_octaves",
            "label": "Double Stops (Octaves)",
            "level": 7,
            "description": "Playing octaves (1-4 finger frame).",
            "prerequisites": ["double_stops_intro", "shifting_3rd"],
            "pieces": ["Kreutzer No. 24", "Wieniawski: Violin Concerto No. 2 (1st Mvt)"],
            "exercises": ["Flesch: Scale System", "Sevcik Op. 9"]
        },
        {
            "id": "arm_rotation_high_pos",
            "label": "Arm Rotation (High Pos)",
            "level": 6,
            "description": "Bringing the elbow around to reach high positions comfortably.",
            "prerequisites": ["shifting_5th"],
            "pieces": [],
            "exercises": ["Sevcik Op. 8"]
        },
        {
            "id": "sautille",
            "label": "Sautillé",
            "level": 7,
            "description": "Rapid bouncing stroke driven by the stick's elasticity.",
            "prerequisites": ["spiccato", "detache"],
            "pieces": ["Ries: Perpetual Motion", "Kreutzer No. 8", "Paganini: Moto Perpetuo"],
            "exercises": ["Sevcik Op. 2 Part 1"]
        },
        {
            "id": "flautando",
            "label": "Flautando",
            "level": 7,
            "description": "Flute-like sound produced by fast bow speed and light pressure near fingerboard.",
            "prerequisites": ["sul_tasto", "tone_production"],
            "pieces": ["Sarasate: Zigeunerweisen"],
            "exercises": []
        },
        {
            "id": "fouette",
            "label": "Fouetté (Whipped)",
            "level": 7,
            "description": "Whipped bow stroke, accented up-bow.",
            "prerequisites": ["martle", "spiccato"],
            "pieces": ["Kreutzer No. 35", "Bruch: Scottish Fantasy"],
            "exercises": []
        },
        {
            "id": "shifting_high",
            "label": "High Positions (6th-10th)",
            "level": 7,
            "description": "Navigating the upper fingerboard.",
            "prerequisites": ["shifting_5th", "arm_rotation_high_pos"],
            "pieces": ["Bruch: Violin Concerto No. 1 (1st Mvt)", "Saint-Saëns: Introduction and Rondo Capriccioso"],
            "exercises": ["Flesch: Scale System", "Dont Op. 35"]
        },
        {
            "id": "harmonics_natural",
            "label": "Natural Harmonics",
            "level": 7,
            "description": "Lightly touching nodes on open strings.",
            "prerequisites": ["left_hand_frame"],
            "pieces": ["Lalo: Symphonie Espagnole (5th Mvt)"],
            "exercises": []
        },

        # --- Level 8: Virtuoso Basics ---
        {
            "id": "double_stops_10ths",
            "label": "Double Stops (10ths)",
            "level": 8,
            "description": "Stretching the hand for tenths.",
            "prerequisites": ["double_stops_octaves"],
            "pieces": ["Paganini Caprice No. 4"],
            "exercises": ["Flesch: Scale System"]
        },
        {
            "id": "ricochet",
            "label": "Ricochet",
            "level": 8,
            "description": "Thrown bow bouncing multiple times.",
            "prerequisites": ["spiccato"],
            "pieces": ["Paganini Caprice No. 1 (Intro)", "Bazzini: Dance of the Goblins"],
            "exercises": ["Sevcik Op. 2"]
        },
        {
            "id": "harmonics_artificial",
            "label": "Artificial Harmonics",
            "level": 8,
            "description": "Stopping a note and touching a 4th above.",
            "prerequisites": ["harmonics_natural", "double_stops_4ths"],
            "pieces": ["Czardas (Monti)", "Sarasate: Zigeunerweisen"],
            "exercises": ["Sevcik Op. 1 Part 4"]
        },
        {
            "id": "double_stops_4ths",
            "label": "Double Stops (4ths)",
            "level": 8,
            "description": "Perfect fourths, difficult to tune.",
            "prerequisites": ["double_stops_intro"],
            "pieces": ["Wieniawski: Etude-Caprice Op. 18 No. 1"],
            "exercises": []
        },
        {
            "id": "bach_solo_polyphony",
            "label": "Bach Polyphony",
            "level": 8,
            "description": "Playing chords and multiple voices.",
            "prerequisites": ["double_stops_intro", "tone_production"],
            "pieces": ["Bach: Sonata No. 1 in G Minor (Adagio)", "Bach: Partita No. 2 in D Minor (Chaconne)"],
            "exercises": []
        },

        # --- Level 9: Virtuoso ---
        {
            "id": "fingered_octaves",
            "label": "Fingered Octaves",
            "level": 9,
            "description": "Octaves played with 1-3 and 2-4 fingering.",
            "prerequisites": ["double_stops_octaves"],
            "pieces": ["Paganini Caprice No. 17", "Wieniawski: Violin Concerto No. 1"],
            "exercises": ["Flesch: Scale System", "Dont Op. 35"]
        },
        {
            "id": "upbow_staccato",
            "label": "Up-bow Staccato",
            "level": 9,
            "description": "Rapid stiff arm staccato.",
            "prerequisites": ["staccato"],
            "pieces": ["Hora Staccato", "Wieniawski: Violin Concerto No. 2 (3rd Mvt)", "Elgar: La Capricieuse"],
            "exercises": ["Kreutzer No. 4 (Fast)"]
        },
        {
            "id": "left_hand_pizz",
            "label": "Left Hand Pizzicato",
            "level": 9,
            "description": "Plucking with left hand fingers.",
            "prerequisites": ["left_hand_frame"],
            "pieces": ["Paganini Caprice No. 24", "Sarasate: Carmen Fantasy"],
            "exercises": ["Sevcik Op. 1 Part 4"]
        },

        # --- Level 10: Master ---
        {
            "id": "flying_staccato",
            "label": "Flying Staccato",
            "level": 10,
            "description": "Staccato that leaves the string.",
            "prerequisites": ["upbow_staccato", "spiccato"],
            "pieces": ["Mendelssohn Concerto (3rd mvt)", "Paganini Caprice No. 5"],
            "exercises": []
        }
    ]
    return skills

def build_graph(skills):
    G = nx.DiGraph()
    for skill in skills:
        G.add_node(skill["id"], **skill)
        for prereq in skill["prerequisites"]:
            G.add_edge(prereq, skill["id"])
    return G
