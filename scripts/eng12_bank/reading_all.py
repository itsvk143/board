"""Section A — Reading Skills (Q1: 12M Discursive/Literary + Q2: 10M Case-Based Data Passages) for English Core (301)."""

from .eng_helpers import E_READ, item_q


def get_reading_q1():
    """44 unique 12-mark Unseen Comprehension Passages."""
    topics = [
        ("The Architecture of Silence in Urban Libraries", "public libraries", "quiet reading rooms", "digital distraction", "civic sanctuary", "reflective and appreciative"),
        ("Slow Journalism in an Age of Instant Alerts", "long-form reporting", "fact-checking", "breaking-news haste", "editorial depth", "analytical and cautionary"),
        ("The Revival of Handloom Weaving in Rural Cooperatives", "artisan looms", "natural dyes", "synthetic fast fashion", "cultural heritage", "admiring and hopeful"),
        ("Urban Micro-Forests and Native Biodiversity", "Miyawaki groves", "soil microbes", "concrete heat islands", "ecological resilience", "informative and encouraging"),
        ("Why Walking Remains Humanity's Finest Thinking Tool", "unhurried walks", "associative thought", "sedentary screens", "mental clarity", "contemplative"),
        ("The Economics of Repair Cafés and Circular Living", "community repair", "planned obsolescence", "e-waste reduction", "shared skill", "pragmatic and optimistic"),
        ("Cartography Before Satellites: Mapping the Oceans", "compass bearings", "lead-line soundings", "uncharted reefs", "patient observation", "respectful and historical"),
        ("Acoustic Ecology: Listening to Vanishing Soundscapes", "dawn choruses", "traffic din", "bioacoustic monitoring", "natural harmony", "concerned yet constructive"),
        ("The Forgotten Art of Handwritten Correspondence", "fountain-pen letters", "tactile memory", "ephemeral texts", "emotional permanence", "nostalgic and thoughtful"),
        ("Community Seed Banks and Agricultural Resilience", "heirloom grains", "drought tolerance", "monoculture risk", "farmer autonomy", "serious and supportive"),
        ("Night-Sky Conservation and the Fight Against Light Pollution", "dark-sky reserves", "migratory birds", "unshielded LEDs", "astronomical wonder", "persuasive"),
        ("How Translators Bridge Worlds Without Losing Idiom", "cultural nuance", "metaphorical equivalence", "literal rigidity", "literary empathy", "insightful"),
        ("The Psychology of Boredom and Creative Daydreaming", "unstructured time", "default-mode network", "constant stimulation", "original insight", "measured and scientific"),
        ("Stepwells of Western India: Engineering Meets Community", "subterranean reservoirs", "monsoon harvesting", "modern borewells", "architectural grace", "reverent"),
        ("The Rise of Citizen Science in Bird Migration Tracking", "amateur birdwatchers", "seasonal checklists", "habitat loss", "collective data", "enthusiastic"),
        ("Public Parks as Democratic Equalizers in Megacities", "shaded benches", "shared footpaths", "gated exclusivity", "social cohesion", "civic-minded"),
        ("The Discipline of Classical Music Practice", "daily riyaz", "microtonal precision", "instant fame", "lifelong humility", "deeply respectful"),
        ("Mountain Glaciers as Archives of Ancient Atmosphere", "ice-core bubbles", "trapped pollen", "warming summers", "climatic record", "urgent and factual"),
        ("Why Old Bookshops Outlast Algorithmic Recommendations", "serendipitous shelves", "handwritten notes", "predictive feeds", "human curation", "warm and literary"),
        ("Mangrove Forests: Nature's Living Coastal Barriers", "intertidal roots", "cyclone buffering", "coastal reclamation", "blue carbon", "clear and urgent"),
        ("The Ethics of Documentary Photography", "human dignity", "patient consent", "sensational framing", "truthful witness", "principled"),
        ("From Clay Tablets to E-Ink: How Reading Surfaces Shape Thought", "deep linear reading", "skimming habits", "cognitive patience", "adaptive literacy", "balanced"),
        ("Urban Rooftop Farming and Hyperlocal Food Chains", "hydroponic beds", "reduced food miles", "heat mitigation", "neighbourhood nutrition", "practical"),
        ("The Subtle Leadership of Quiet Mentors", "patient listening", "timely encouragement", "loud self-promotion", "enduring confidence", "reflective"),
        ("Pollinator Corridors Along Railway Embankments", "wildflower strips", "native bees", "herbicide spraying", "linear habitats", "hopeful"),
        ("Preserving Oral Histories Before Elders Pass", "recorded dialect", "village memory", "written-only bias", "living heritage", "earnest"),
        ("The Paradox of Choice in Modern Consumer Culture", "decision fatigue", "curated simplicity", "endless aisles", "quiet contentment", "analytical"),
        ("Traditional Rainwater Channels and Flood Mitigation", "natural drains", "permeable soil", "encroached wetlands", "hydrological balance", "urgent"),
        ("Why Theatre Endures in the Streaming Era", "live breath", "shared silence", "isolating screens", "communal catharsis", "passionate"),
        ("The Craft of Botanical Illustration in Science", "stippled ink", "diagnostic clarity", "pixelated snapshots", "patient observation", "appreciative"),
        ("Minimalist Design and Visual Calm in Public Signage", "clear typography", "wayfinding ease", "cluttered billboards", "civic readability", "constructive"),
        ("How Fermentation Shaped Human Nutrition Across Cultures", "beneficial microbes", "seasonal preservation", "ultra-processed food", "culinary wisdom", "informative"),
        ("The Value of Unhurried Apprenticeships in Skilled Trades", "master-craftsman bond", "muscle memory", "rushed certificates", "quiet mastery", "respectful"),
        ("Reclaiming Industrial Canals as Pedestrian Greenways", "towpath trails", "restored reeds", "derelict concrete", "urban renewal", "optimistic"),
        ("The Science of Sleep and Adolescent Learning", "circadian rhythm", "memory consolidation", "late-night screens", "restorative rest", "advisory"),
        ("Island Ecosystems and the Fragility of Endemic Species", "evolutionary isolation", "invasive predators", "biosecurity checks", "irreplaceable fauna", "cautionary"),
        ("Letters to Editors as Mirrors of Civic Conscience", "reasoned dissent", "concise argument", "social-media outrage", "public accountability", "civic-minded"),
        ("The Geometry of Traditional Step-Terrace Agriculture", "contour bunds", "erosion control", "steep-slope runoff", "mountain sustenance", "admiring"),
        ("Why Failure Logs Accelerate Scientific Discovery", "null results", "honest replication", "publication bias", "rigorous method", "objective"),
        ("The Quiet Resilience of Neighbourhood Post Offices", "hand-sorted mail", "trustworthy delivery", "impersonal bots", "human connection", "affectionate"),
        ("Bamboo Architecture: Strength Without Heavy Carbon", "tensile culms", "rapid regrowth", "concrete emissions", "sustainable shelter", "forward-looking"),
        ("Reading Poetry Aloud: Restoring Rhythm and Breath", "cadence and pause", "vocal resonance", "silent rushing", "embodied meaning", "lyrical"),
        ("Estuaries: Where Freshwater Meets Tidal Salt", "brackish nurseries", "nutrient mixing", "dredging pressure", "migratory stopovers", "ecological"),
        ("The Art of Constructive Disagreement in Classrooms", "evidence-based debate", "intellectual humility", "echo chambers", "democratic maturity", "principled"),
    ]

    items = []
    for idx, (title, focus, mechanism, contrast, outcome, tone) in enumerate(topics, 1):
        passage = (
            f"**Read the passage given below:**\n\n"
            f"In contemporary discussions on **{title.lower()}**, observers frequently note a growing tension between {contrast} and {focus}. "
            f"While modern systems prize speed and immediate convenience, practitioners who cultivate {mechanism} demonstrate that enduring value emerges from deliberate attention. "
            f"Across communities and institutions, examples of {focus} reveal that small, consistent practices quietly build {outcome}.\n\n"
            f"Researchers studying this shift point out that {contrast} often fragments human attention and weakens shared standards. "
            f"By contrast, spaces designed around {mechanism} encourage deeper engagement, patience, and critical reflection. "
            f"Rather than rejecting modern tools outright, thoughtful reformers integrate them selectively while protecting the core habits that sustain {outcome}. "
            f"Ultimately, the author suggests that societies flourish when they balance efficiency with {focus}, ensuring progress remains humane and sustainable."
        )
        subs = [
            {"label": "(i)", "marks": 1, "questionText": f"What central tension does the passage highlight regarding {title.lower()}?",
             "correctAnswer": f"The tension between {contrast} and {focus}.", "solution": "Directly stated in paragraph 1."},
            {"label": "(ii)", "marks": 2, "questionText": f"How does {mechanism} contribute to {outcome} according to the passage?",
             "correctAnswer": f"It fosters deeper engagement, patience, and critical reflection rather than fragmented attention.", "solution": "Derived from paragraphs 1 and 2."},
            {"label": "(iii)", "marks": 1, "questionText": "The author's tone in the passage can best be described as:",
             "options": [f"(A) {tone.capitalize()}", "(B) Sarcastic and dismissive", "(C) Indifferent and detached", "(D) Hostile and alarmist"],
             "correctAnswer": f"(A) {tone.capitalize()}", "solution": "Paragraphs 1–2 adopt a balanced, constructive perspective."},
            {"label": "(iv)", "marks": 2, "questionText": f"Why do thoughtful reformers avoid rejecting modern tools outright?",
             "correctAnswer": f"They integrate modern tools selectively while safeguarding core practices that sustain {outcome}.", "solution": "Stated in paragraph 2."},
            {"label": "(v)", "marks": 2, "questionText": f"Identify one negative consequence of {contrast} mentioned in paragraph 2.",
             "correctAnswer": f"It fragments human attention and weakens shared standards.", "solution": "Explicitly stated in paragraph 2."},
            {"label": "(vi)", "marks": 2, "questionText": f"Infer what the author means by 'progress remains humane and sustainable'.",
             "correctAnswer": f"Efficiency and innovation should serve human well-being and long-term {outcome} rather than mere speed.", "solution": "Contextual inference from concluding sentence."},
            {"label": "(vii)", "marks": 2, "questionText": f"Suggest a suitable title and justify how {focus} supports the central idea.",
             "correctAnswer": f"Title: '{title}'; {focus} anchors the passage's argument for deliberate, sustainable practice.", "solution": "1M title + 1M central-idea justification."},
        ]
        items.append(item_q(
            f"**Passage {idx}: {title}**\n\n{passage}\n\n*Answer the comprehension questions (12 marks total).*",
            E_READ,
            f"Key themes: tension between {contrast} and {focus}; {mechanism} builds {outcome}; tone is {tone}.",
            "\n".join(f"{s['label']} {s['correctAnswer']}" for s in subs),
            "12 Marks: (i) 1M, (ii) 2M, (iii) 1M, (iv) 2M, (v) 2M, (vi) 2M, (vii) 2M.",
            12,
            qtype="Case-Based",
            topic="Unseen Comprehension Passage (12 Marks)",
            sub_questions=subs,
            competency="Analysing, Evaluating and Creating",
        ))
    return items


def get_reading_q2():
    """44 unique 10-mark Case-Based Factual Passages with verified hypothetical survey tables."""
    themes = [
        ("Youth Reading Habits Across Print and Digital Formats", "Print Books", "E-Books/Audiobooks", "Articles/Short Reads"),
        ("Commuter Mode Choice in Indian Tier-2 Cities", "Metro/Bus", "Cycle/Walk", "Private Two-Wheeler"),
        ("Household Waste Segregation Participation Survey", "Wet Composting", "Dry Recyclables", "Unsegregated"),
        ("Solar Rooftop Adoption in Residential Societies", "Grid-Tied Solar", "Battery Hybrid", "Conventional Grid"),
        ("Student Participation in Co-Curricular Clubs", "Sports & Athletics", "Literary & Debate", "Robotics & Coding"),
        ("E-Waste Recycling Awareness Among College Youth", "Authorised Drop-off", "Scrap Dealer", "Stored at Home"),
        ("Water Conservation Practices in Urban Schools", "Rainwater Harvesting", "Low-Flow Taps", "No Active Measure"),
        ("Screen-Time vs Sleep Duration Survey", "< 2 hrs Screen", "2–4 hrs Screen", "> 4 hrs Screen"),
        ("Public Library Membership Trends (2022–2025)", "Youth (15–24)", "Adults (25–50)", "Seniors (50+)"),
        ("Local Farmer Adoption of Drip Irrigation", "Full Drip Setup", "Sprinkler", "Flood Irrigation"),
        ("School Canteen Healthy Snack Preference", "Millet/Fruit Bowls", "Sandwiches/Juices", "Packaged Snacks"),
        ("Public Park Usage by Time of Day", "Morning (5–8 AM)", "Evening (5–8 PM)", "Midday"),
        ("Volunteer Participation in Community Cleanups", "Monthly Regulars", "Occasional", "First-Timers"),
        ("Skill-Workshop Preferences Among Class XII Students", "Data & Python", "Public Speaking", "Design & Media"),
        ("Bicycle Commute Adoption After Dedicated Lanes", "Daily Cyclists", "Weekend Only", "Non-Users"),
        ("Paperless Office Transition Across Institutions", "Fully Digital", "Hybrid Filing", "Paper-Heavy"),
        ("Plastic-Free Packaging Shift in Local Markets", "Cloth/Paper Bags", "Biodegradable", "Single-Use Plastic"),
        ("Teen Participation in Classical & Folk Arts", "Music", "Dance/Theatre", "Visual Crafts"),
        ("Dietary Iron & Protein Awareness Survey", "Balanced Intake", "Partial Awareness", "Needs Guidance"),
        ("Public Transport Punctuality Satisfaction", "Satisfied", "Neutral", "Dissatisfied"),
        ("Community Composting Yield in Apartment Blocks", "Block A", "Block B", "Block C"),
        ("Online Course Completion Rates by Format", "Cohort Live", "Self-Paced", "Hybrid Mentored"),
    ]
    # Expand cleanly to 44 distinct datasets by pairing 22 themes × 2 distinct survey cohorts (Urban vs Semi-Urban / Year A vs Year B)
    items = []
    cohorts = [("Survey Cohort I (2024)", 0), ("Survey Cohort II (2025)", 5)]
    idx = 0
    for c_label, shift in cohorts:
        for t_idx, (title, cat1, cat2, cat3) in enumerate(themes):
            idx += 1
            v1 = 35 + ((t_idx * 3 + shift) % 16)
            v2 = 25 + ((t_idx * 2 + shift) % 14)
            v3 = 100 - v1 - v2
            assert v1 > 0 and v2 > 0 and v3 > 0 and (v1 + v2 + v3 == 100)
            highest = cat1 if v1 >= max(v2, v3) else (cat2 if v2 >= v3 else cat3)
            lowest = cat3 if v3 <= min(v1, v2) else (cat2 if v2 <= v1 else cat1)
            diff = max(v1, v2, v3) - min(v1, v2, v3)

            passage = (
                f"**Case-Based Factual Passage {idx}: {title} ({c_label})**\n\n"
                f"A hypothetical educational research survey of 1,000 respondents examined **{title.lower()}** during {c_label}. "
                f"Respondents were grouped into three mutually exclusive primary categories:\n"
                f"- **{cat1}:** {v1}% ({v1 * 10} respondents)\n"
                f"- **{cat2}:** {v2}% ({v2 * 10} respondents)\n"
                f"- **{cat3}:** {v3}% ({v3 * 10} respondents)\n\n"
                f"Researchers noted that awareness campaigns and infrastructure accessibility strongly influenced the leading category ({highest}), "
                f"while targeted policy support was recommended to address gaps reflected in {lowest}."
            )
            subs = [
                {"label": "(i)", "marks": 1, "questionText": "Which category recorded the highest percentage in the survey?",
                 "options": [f"(A) {highest}", f"(B) {lowest if lowest != highest else cat2}", "(C) All categories were equal", "(D) Data not provided"],
                 "correctAnswer": f"(A) {highest}", "solution": f"{highest} leads with {max(v1, v2, v3)}%."},
                {"label": "(ii)", "marks": 1, "questionText": "How many respondents out of 1,000 chose the second category (" + cat2 + ")?",
                 "correctAnswer": f"{v2 * 10} respondents ({v2}%).", "solution": f"{v2}% of 1,000 = {v2 * 10}."},
                {"label": "(iii)", "marks": 2, "questionText": "Calculate the percentage-point difference between the highest and lowest categories.",
                 "correctAnswer": f"{diff} percentage points ({max(v1,v2,v3)}% - {min(v1,v2,v3)}%).", "solution": "Exact difference from verified totals."},
                {"label": "(iv)", "marks": 2, "questionText": f"What combined share of respondents belong to {cat1} and {cat2} together?",
                 "correctAnswer": f"{v1 + v2}% ({(v1 + v2) * 10} respondents).", "solution": f"{v1}% + {v2}% = {v1 + v2}%."},
                {"label": "(v)", "marks": 2, "questionText": "Based on the passage, identify two factors that explain why the leading category performed strongly.",
                 "correctAnswer": "Awareness campaigns and infrastructure accessibility.", "solution": "Explicitly stated in paragraph 2."},
                {"label": "(vi)", "marks": 2, "questionText": f"Suggest one evidence-based recommendation implied by the survey for {lowest}.",
                 "correctAnswer": f"Targeted policy support and improved accessibility to address gaps in {lowest}.", "solution": "Grounded in concluding line of passage."},
            ]
            items.append(item_q(
                passage + "\n\n*Answer the data-interpretation questions (10 marks total).*",
                E_READ,
                f"Highest: {highest} ({max(v1,v2,v3)}%); {cat2}: {v2*10}; gap: {diff} pp; {cat1}+{cat2}: {v1+v2}%.",
                "\n".join(f"{s['label']} {s['correctAnswer']}" for s in subs),
                "10 Marks: (i) 1M, (ii) 1M, (iii) 2M, (iv) 2M, (v) 2M, (vi) 2M.",
                10,
                qtype="Case-Based",
                topic="Case-Based Factual Passage (10 Marks)",
                sub_questions=subs,
                competency="Analysing, Evaluating and Creating",
            ))
    return items
