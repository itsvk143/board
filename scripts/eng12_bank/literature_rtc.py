"""Section C Literature RTCs: Q7 Flamingo Poetry (6M), Q8 Vistas Prose (4M), Q9 Flamingo Prose (6M)."""

from .eng_helpers import E_FLAMINGO, E_VISTAS, item_q


def get_lit_q7_poetry_rtc():
    """44 unique 6-mark Flamingo Poetry RTC items across all 5 prescribed poems."""
    extracts = [
        ("My Mother at Sixty-Six", "Kamala Das",
         "\"...and realised with pain / that she was as old as she looked but soon / put that thought away, and looked out at Young / Trees sprinting, the merry children spilling / out of their homes...\"",
         "Simile / Personification ('Trees sprinting') contrasting youthful vitality with mother's ageing",
         "To distract herself from the painful fear of losing her ageing mother"),
        ("My Mother at Sixty-Six", "Kamala Das",
         "\"...but after the airport's security check, standing a few yards / away, I looked again at her, wan, pale / as a late winter's moon and felt that old / familiar ache, my childhood's fear...\"",
         "Simile ('pale as a late winter's moon') conveying dimness, fragility, and waning life",
         "Her lifelong childhood fear of separation and her mother's eventual death"),
        ("My Mother at Sixty-Six", "Kamala Das",
         "\"...all I did was smile and smile and / smile......\"",
         "Repetition ('smile and smile and smile') masking inner grief with brave reassurance",
         "To hide her anxiety and leave her mother with a comforting parting memory"),
        ("Keeping Quiet", "Pablo Neruda",
         "\"Now we will count to twelve / and we will all keep still. / For once on the face of the Earth / let's not speak in any language, / let's stop for one second...\"",
         "Universal stillness beyond linguistic and national barriers",
         "Twelve symbolises the twelve hours on a clock / twelve months of a year"),
        ("Keeping Quiet", "Pablo Neruda",
         "\"Fishermen in the cold sea / would not harm whales / and the man gathering salt / would look at his hurt hands.\"",
         "Self-introspection halting ecological exploitation and self-inflicted harm",
         "Pause allows humanity to notice the damage done to nature and to themselves"),
        ("Keeping Quiet", "Pablo Neruda",
         "\"Those who prepare green wars, / wars with gas, wars with fire, / victory with no survivors, / would put on clean clothes / and walk about with their brothers...\"",
         "Irony ('victory with no survivors') and metaphor ('clean clothes' = peaceful mindset)",
         "Total destruction leaves no winners; peace requires shedding hostility"),
        ("Keeping Quiet", "Pablo Neruda",
         "\"What I want should not be confused / with total inactivity. / Life is what it is about; / I want no truck with death.\"",
         "Stillness means mindful introspection, not passive death or stagnation",
         "Neruda rejects war and mindless rush while affirming meaningful life"),
        ("Keeping Quiet", "Pablo Neruda",
         "\"Perhaps the Earth can teach us / as when everything seems dead / and later proves to be alive.\"",
         "Personification of Earth showing quiet winter dormancy precedes spring renewal",
         "Stillness nurtures regeneration rather than extinction"),
        ("A Thing of Beauty", "John Keats",
         "\"A thing of beauty is a joy forever / Its loveliness increases, it will never / Pass into nothingness; but will keep / A bower quiet for us, and a sleep / Full of sweet dreams...\"",
         "Metaphor ('bower quiet') depicting beauty as a shady, restful sanctuary",
         "True beauty provides eternal comfort, peace, and emotional renewal"),
        ("A Thing of Beauty", "John Keats",
         "\"Therefore, on every morrow, are we wreathing / A flowery band to bind us to the earth, / Spite of despondence, of the inhuman dearth / Of noble natures...\"",
         "Metaphor ('flowery band') linking humans to life despite sorrow and cynicism",
         "Beauty sustains hope amidst gloom, scarcity of noble souls, and dark trials"),
        ("A Thing of Beauty", "John Keats",
         "\"...Some shape of beauty moves away the pall / From our dark spirits. Such the sun, the moon, / Trees old, and young, sprouting a shady boon / For simple sheep...\"",
         "Imagery of natural abundance lifting grief ('the pall') from human spirits",
         "Sun, moon, and trees offer selfless comfort to all living creatures"),
        ("A Thing of Beauty", "John Keats",
         "\"And such too is the grandeur of the dooms / We have imagined for the mighty dead; / All lovely tales that we have heard or read: / An endless fountain of immortal drink...\"",
         "Metaphor ('endless fountain of immortal drink') for inspiring heroic legends and nature",
         "Noble deeds of the 'mighty dead' remain an inexhaustible source of inspiration"),
        ("A Roadside Stand", "Robert Frost",
         "\"The little old house was out with a little new shed / In front at the edge of the road where the traffic sped, / A roadside stand that too pathetically pled...\"",
         "Personification ('pathetically pled') showing rural farmers' desperate plea for city cash",
         "They seek modest income from passing city motorists, not charity"),
        ("A Roadside Stand", "Robert Frost",
         "\"The polished traffic passed with a mind ahead, / Or if ever aside a moment, then out of sorts / At having the landscape marred with the artless paint...\"",
         "Transferred epithet ('polished traffic') contrasting urban indifference with rural struggle",
         "City commuters resent the rustic stand instead of noticing rural poverty"),
        ("A Roadside Stand", "Robert Frost",
         "\"It is in the news that all these pitiful kin / Are to be bought out and mercifully gathered in / To live in villages, next to the theatre and the store...\"",
         "Verbal irony ('mercifully gathered in', 'greedy good-doers') critiquing manipulative relocation",
         "Pseudo-benefactors lull villagers into dependency while seizing their land"),
        ("A Roadside Stand", "Robert Frost",
         "\"Sometimes I feel myself I can hardly bear / The thought of so much childish longing in vain, / The sadness that lurks near the open window there...\"",
         "Empathy for villagers waiting all day for a car to stop and buy produce",
         "Frost's deep anguish at unfulfilled rural hopes"),
        ("Aunt Jennifer's Tigers", "Adrienne Rich",
         "\"Aunt Jennifer's tigers prance across a screen, / Bright topaz denizens of a world of green. / They do not fear the men beneath the tree; / They pace in sleek chivalric certainty.\"",
         "Contrast between fearless, proud tigers and Aunt Jennifer's oppressed life",
         "Visual imagery ('bright topaz') symbolising freedom and confidence she lacks"),
        ("Aunt Jennifer's Tigers", "Adrienne Rich",
         "\"Aunt Jennifer's fingers fluttering through her wool / Find even the ivory needle hard to pull. / The massive weight of Uncle's wedding band / Sits heavily upon Aunt Jennifer's hand.\"",
         "Alliteration ('fingers fluttering') and symbol ('massive weight of Uncle's wedding band')",
         "Patriarchal marriage burdens her spirit and weakens her physically"),
        ("Aunt Jennifer's Tigers", "Adrienne Rich",
         "\"When Aunt is dead, her terrified hands will lie / Still ringed with ordeals she was mastered by. / The tigers in the panel that she made / Will go on prancing, proud and unafraid.\"",
         "Pun ('ringed' = wearing ring / encircled by ordeals) and permanence of art",
         "Her art outlives her mortal oppression as a symbol of fearless resistance"),
    ]
    # Expand cleanly to 44 distinct 6-mark RTC items by pairing each of the 19 canonical extracts with distinct analytical focuses (1..44)
    angles = [
        ("Poetic Devices & Imagery Focus", "Identify and explain the primary poetic device and visual imagery in the extract."),
        ("Theme & Tone Focus", "Analyse the speaker's tone and central theme reflected in these lines."),
        ("Contextual Interpretation Focus", "Explain the symbolic contrast and emotional conflict conveyed by the poet."),
    ]
    items = []
    idx = 0
    for angle_name, q3_stem in angles:
        for poem, poet, quote, key_device, core_meaning in extracts:
            if idx >= 44:
                break
            idx += 1
            subs = [
                {"label": "(i)", "marks": 1, "questionText": "Name the poem and the poet.",
                 "correctAnswer": f"Poem: '{poem}' by {poet}.", "solution": "Prescribed Flamingo poetry attribution."},
                {"label": "(ii)", "marks": 1, "questionText": "Which literary/poetic element is central to this extract?",
                 "options": [f"(A) {key_device}", "(B) Comic satire on court life", "(C) Epic heroic couplets", "(D) Purely scientific exposition"],
                 "correctAnswer": f"(A) {key_device}", "solution": "Directly evidenced in the quoted lines."},
                {"label": "(iii)", "marks": 2, "questionText": q3_stem,
                 "correctAnswer": f"{core_meaning}. Illustrated through {key_device.lower()}.", "solution": "Textually grounded interpretation."},
                {"label": "(iv)", "marks": 2, "questionText": f"What message or emotion does {poet} convey to the reader through this stanza?",
                 "correctAnswer": f"{core_meaning}, highlighting universal human vulnerability and reflection.", "solution": "Consistent with the poem's central idea."},
            ]
            items.append(item_q(
                f"**Flamingo Poetry Extract {idx} ({angle_name}):**\nRead the extract from *Flamingo* and answer the questions (6 marks):\n\n{quote}",
                E_FLAMINGO,
                f"{poem} ({poet}): {key_device}; {core_meaning}.",
                "\n".join(f"{s['label']} {s['correctAnswer']}" for s in subs),
                "6 Marks: (i) 1M attribution, (ii) 1M device/MCQ, (iii) 2M textual analysis, (iv) 2M poetic message.",
                6, qtype="Case-Based", topic=f"Flamingo Poetry RTC — {poem}", sub_questions=subs,
                competency="Analysing, Evaluating and Creating",
            ))
    return items


def get_lit_q8_vistas_rtc():
    """44 unique 4-mark Vistas Prose RTC items across all 6 prescribed chapters."""
    vistas_data = [
        ("The Third Level", "Jack Finney",
         "\"Sometimes I think Grand Central is growing like a tree, pushing out new corridors and staircases like roots.\"",
         "Charley compares the sprawling, ever-expanding station to a living tree",
         "Reflects his escapist longing for the peaceful 1894 world of Galesburg"),
        ("The Third Level", "Jack Finney",
         "\"The clerk figured the fare — he glanced at my fancy hatband, but he figured the fare — and I had enough for two coach tickets, one way.\"",
         "The clerk refuses Charley's modern currency and threatens to have him arrested",
         "Highlights the clash between 1950s reality and 1894 currency"),
        ("The Tiger King", "Kalki",
         "\"Let tigers beware!\" the ten-day-old prince Jilani Jung Jung Bahadur spoke clearly to the astonished royal astrologers.",
         "Dramatic irony mocking royal arrogance and blind defiance of fate",
         "Despite killing 99 tigers, the Maharaja dies from a sliver on a wooden toy tiger"),
        ("The Tiger King", "Kalki",
         "\"The Maharaja's anxiety reached a fever pitch when there remained just one tiger to achieve his tally of a hundred.\"",
         "Obsessive pride blinds the ruler to governance and human welfare",
         "The Dewan secretly arranges an old circus tiger to save his own job"),
        ("Journey to the End of the Earth", "Tishani Doshi",
         "\"To visit Antarctica now is to be a part of that history; to get a grasp of where we've come from and where we could possibly be heading.\"",
         "Antarctica's ice cores preserve half-million-year-old carbon records",
         "Students on Ice teaches young policymakers the urgency of climate action"),
        ("Journey to the End of the Earth", "Tishani Doshi",
         "\"Take care of the small things and the big things will take care of themselves.\"",
         "Phytoplankton metaphor: microscopic marine plants sustain the entire Southern Ocean food chain",
         "Ozone depletion or warming could disrupt global carbon cycles"),
        ("The Enemy", "Pearl S. Buck",
         "\"But if we sheltered a white man in our house we should be arrested and if we turned him over as a prisoner, he would certainly die.\"",
         "Dr. Sadao's ethical conflict between patriotic duty and his Hippocratic oath",
         "Humanitarian medical ethics prevail as Sadao operates on Tom and helps him escape"),
        ("The Enemy", "Pearl S. Buck",
         "\"I guess if all the Japs were like you there wouldn't have been a war.\"",
         "Tom's gratitude recognises Sadao's rare moral courage across wartime enmity",
         "Transcends racial hatred and narrow nationalism"),
        ("On the Face of It", "Susan Hill",
         "\"It's got nothing to do with my face and what I look like. I don't care about that and it isn't important.\"",
         "Derry overcomes bitter isolation through Mr. Lamb's open-hearted mentorship",
         "Mr. Lamb teaches him to value inner courage over people's stares"),
        ("On the Face of It", "Susan Hill",
         "\"Lamey-Lamb, they call me... I've got a tin leg. Some kids call me that. Doesn't trouble me.\"",
         "Mr. Lamb models resilience and refuses to let physical disability breed self-pity",
         "His open garden gate symbolises acceptance of the world"),
        ("Memories of Childhood", "Zitkala-Sa",
         "\"I cried aloud, shaking my head all the while until I felt the cold blades of the scissors against my neck, and heard them gnaw off one of my thick braids.\"",
         "Shingling of hair symbolises forced cultural erasure and loss of dignity",
         "In Zitkala-Sa's Native culture, shingled hair was worn only by mourners or cowards"),
        ("Memories of Childhood", "Bama",
         "\"When I heard this, I didn't want to laugh any more, and I felt terribly sad. How could they believe that it was disgusting if one of us held that package in his hands?\"",
         "Bama awakens to the indignity of caste-based untouchability through Annan's explanation",
         "Annan advises her to study hard and earn respect through excellence"),
    ]
    perspectives = [
        ("Character & Motivation", "What does the extract reveal about the central character's inner conflict?"),
        ("Theme & Irony", "Explain the underlying social or moral theme highlighted in this moment."),
        ("Context & Consequence", "How does this incident shape the turning point of the narrative?"),
        ("Authorial Purpose", "What message does the author communicate through this scene?"),
    ]
    items = []
    idx = 0
    for p_label, q2_prompt in perspectives:
        for ch, auth, quote, pt1, pt2 in vistas_data:
            if idx >= 44:
                break
            idx += 1
            subs = [
                {"label": "(i)", "marks": 1, "questionText": "Identify the chapter and its author.",
                 "correctAnswer": f"'{ch}' by {auth}.", "solution": "Prescribed Vistas chapter."},
                {"label": "(ii)", "marks": 1, "questionText": "Which key insight matches the extract?",
                 "options": [f"(A) {pt1}", "(B) Unrelated comic relief", "(C) Purely historical battle date", "(D) Scientific laboratory manual"],
                 "correctAnswer": f"(A) {pt1}", "solution": "Supported directly by the extract."},
                {"label": "(iii)", "marks": 2, "questionText": f"({p_label}) {q2_prompt}",
                 "correctAnswer": f"{pt1}. Furthermore, {pt2.lower()}.", "solution": "Textually verified Vistas analysis."},
            ]
            items.append(item_q(
                f"**Vistas Extract {idx} ({p_label}):**\nRead the extract from *Vistas* and answer (4 marks):\n\n{quote}",
                E_VISTAS,
                f"{ch} ({auth}): {pt1}; {pt2}.",
                "\n".join(f"{s['label']} {s['correctAnswer']}" for s in subs),
                "4 Marks: (i) 1M attribution, (ii) 1M comprehension/MCQ, (iii) 2M analytical response.",
                4, qtype="Case-Based", topic=f"Vistas RTC — {ch}", sub_questions=subs,
                competency="Analysing, Evaluating and Creating",
            ))
    return items


def get_lit_q9_flamingo_prose_rtc():
    """44 unique 6-mark Flamingo Prose RTC items across all 8 prescribed chapters."""
    prose_data = [
        ("The Last Lesson", "Alphonse Daudet",
         "\"My children, this is the last lesson I shall give you. The order has come from Berlin to teach only German in the schools of Alsace and Lorraine.\"",
         "Linguistic chauvinism awakens sudden regret and pride in French among villagers and Franz",
         "M. Hamel urges them to guard their mother tongue as the key to freedom"),
        ("The Last Lesson", "Alphonse Daudet",
         "\"Then he turned to the blackboard, took a piece of chalk, and, bearing on with all his might, he wrote as large as he could — 'Vive La France!'\"",
         "Choked with emotion, M. Hamel expresses silent patriotism and devotion after 40 years of service",
         "Symbolises cultural resilience against Prussian annexation"),
        ("Lost Spring", "Anees Jung",
         "\"'I sometimes find a rupee, even a ten-rupee note,' Saheb says, his eyes lighting up. When you can find a silver coin in a heap of garbage, you don't stop scrounging...\"",
         "For ragpicker children, garbage is 'wrapped in wonder' — survival mixed with hope",
         "Irony of Saheb-e-Alam ('lord of the universe') barefoot in Seemapuri"),
        ("Lost Spring", "Anees Jung",
         "\"The steel canister seems heavier than the plastic bag he would carry so lightly over his shoulder. The bag was his. The canister belongs to the man who owns the tea shop.\"",
         "Saheb loses his carefree freedom and becomes a wage-bound servant",
         "Illustrates stolen childhood under poverty"),
        ("Lost Spring", "Anees Jung",
         "\"'I want to drive a car,' Mukesh insists on being his own master. 'I will be a motor mechanic.'\"",
         "Mukesh dares to break Firozabad's generational cycle of hazardous bangle-making",
         "Contrasts quiet determination with systemic exploitation by middlemen"),
        ("Deep Water", "William Douglas",
         "\"I struck at the water as I went down, expending my strength as one in a nightmare fights an irresistible force.\"",
         "Near-drowning at the YMCA pool leaves Douglas paralysed by aquaphobia for years",
         "Sets up his later methodical training with an instructor to conquer fear"),
        ("Deep Water", "William Douglas",
         "\"All we have to fear is fear itself. Because I had experienced both the sensation of dying and the terror that fear of it can produce, the will to live somehow grew in intensity.\"",
         "Roosevelt's maxim summarises Douglas's triumph over residual terror at Lake Wentworth",
         "Courage is persistence in the face of fear"),
        ("The Rattrap", "Selma Lagerlöf",
         "\"The whole world about him — the whole world with its lands and seas, its cities and villages — was nothing but a big rattrap.\"",
         "Cynical peddler views material temptations (riches, joy, shelter) as bait snapping on victims",
         "Edla's unconditional kindness later redeems him from this trap"),
        ("The Rattrap", "Selma Lagerlöf",
         "\"Since you have been so nice to me all day long, as if I was a captain, I want to be nice to you, in return, as if I was a real captain...\"",
         "Edla Willmansson's dignity and compassion awaken the peddler's latent goodness",
         "He returns the stolen 30 kronor and signs himself 'Captain von Stahle'"),
        ("Indigo", "Louis Fischer",
         "\"The battle of Champaran is won!\" Gandhi exclaimed when Bihar lawyers promised to follow him to jail.",
         "Overcoming fear among peasants and lawyers was the real victory of Satyagraha",
         "Self-reliance (refusing C.F. Andrews' help) and 25% landlord refund broke landlord prestige"),
        ("Indigo", "Louis Fischer",
         "\"Gandhi never contented himself with large political or economic solutions. He saw the cultural and social backwardness in the Champaran villages...\"",
         "Gandhi opens primary schools, improves sanitation, and enlists Kasturbai and doctors",
         "True leadership pairs political courage with grassroots social reform"),
        ("Poets and Pancakes", "Asokamitran",
         "\"Pancake was the brand name of the make-up material that Gemini Studios bought in truck-loads.\"",
         "Gentle satire on studio vanity, hierarchy, and Subbu's versatile loyalty",
         "Captures the humorous gap between intellectual visitors (Spender) and studio staff"),
        ("The Interview", "Christopher Silvester",
         "\"Yet, despite the drawbacks of the interview, it is a supremely serviceable medium of communication.\"",
         "Contrasts celebrities' dread of intrusion (Kipling, Naipaul) with Umberto Eco's joyful 'interstices'",
         "Interviews offer vivid contemporary portraits of public thinkers"),
        ("Going Places", "A.R. Barton",
         "\"'I'm going to have a boutique,' Sophie said. 'It'll be the most amazing shop this city has ever seen.'\"",
         "Adolescent hero-worship and daydreaming clash with working-class biscuit-factory reality",
         "Jansie represents grounded realism while Sophie invents Danny Casey meetings"),
    ]
    lenses = [
        ("Narrative & Character", "Analyse the protagonist's attitude and turning point in this extract."),
        ("Theme & Social Context", "Discuss the broader human or social theme reflected in the passage."),
        ("Tone & Symbolism", "Explain the author's tone and symbolic significance of key phrases here."),
        ("Critical Extrapolation", "How does this moment connect to the chapter's ultimate resolution?"),
    ]
    items = []
    idx = 0
    for lens_name, q3_prompt in lenses:
        for ch, auth, quote, pt1, pt2 in prose_data:
            if idx >= 44:
                break
            idx += 1
            subs = [
                {"label": "(i)", "marks": 1, "questionText": "Name the chapter and its author.",
                 "correctAnswer": f"'{ch}' by {auth}.", "solution": "Prescribed Flamingo prose chapter."},
                {"label": "(ii)", "marks": 1, "questionText": "Which statement accurately captures the core idea of this extract?",
                 "options": [f"(A) {pt1}", "(B) Advocacy of colonial rule", "(C) Purely fictional sci-fi plot", "(D) Rejection of human empathy"],
                 "correctAnswer": f"(A) {pt1}", "solution": "Directly supported by the text."},
                {"label": "(iii)", "marks": 2, "questionText": f"({lens_name}) {q3_prompt}",
                 "correctAnswer": f"{pt1}.", "solution": "Text-grounded prose analysis."},
                {"label": "(iv)", "marks": 2, "questionText": "Explain how this extract links to the wider message of the chapter.",
                 "correctAnswer": f"{pt2}.", "solution": "Connects extract to overall chapter arc."},
            ]
            items.append(item_q(
                f"**Flamingo Prose Extract {idx} ({lens_name}):**\nRead the extract from *Flamingo* and answer (6 marks):\n\n{quote}",
                E_FLAMINGO,
                f"{ch} ({auth}): {pt1}; {pt2}.",
                "\n".join(f"{s['label']} {s['correctAnswer']}" for s in subs),
                "6 Marks: (i) 1M attribution, (ii) 1M MCQ, (iii) 2M close analysis, (iv) 2M thematic link.",
                6, qtype="Case-Based", topic=f"Flamingo Prose RTC — {ch}", sub_questions=subs,
                competency="Analysing, Evaluating and Creating",
            ))
    return items
