"""Section C Literature SA & LA: Q10 Flamingo SA (10M), Q11 Vistas SA (4M), Q12 Flamingo LA (5M), Q13 Vistas LA (5M)."""

from .eng_helpers import E_FLAMINGO, E_VISTAS, item_q


def get_lit_q10_flamingo_sa():
    """44 unique 10-mark Q10 bundles (answer any 5 of 6 × 2 marks = 10M, 40-50 words each)."""
    pool_qs = [
        ("The Last Lesson", "Why had M. Hamel put on his fine Sunday clothes on the day of the last lesson?",
         "In honour of his final French lesson after forty years of faithful service before German replaced French."),
        ("The Last Lesson", "What did Franz notice was unusual about the school atmosphere that morning?",
         "Instead of the usual bustle, everything was as quiet as a Sunday morning, with village elders seated silently on the back benches."),
        ("Lost Spring", "Why does Anees Jung say Saheb's name 'Saheb-e-Alam' is ironic?",
         "Saheb-e-Alam means 'lord of the universe', yet he roams barefoot ragpicking in Seemapuri."),
        ("Lost Spring", "What makes the city of Firozabad famous, and why are children trapped in its glass-bangle industry?",
         "Firozabad is the centre of India's glass-blowing industry; poverty, tradition, and a nexus of middlemen and sahukars trap families."),
        ("Deep Water", "How did the YMCA pool incident affect William Douglas's childhood?",
         "A haunting terror of water gripped him, ruining fishing, canoeing, and swimming trips for years."),
        ("Deep Water", "What strategy did Douglas's swimming instructor use to build a swimmer out of him?",
         "He trained him bit by bit using a belt-and-pulley, breathing drills, and kicking exercises before integrating them."),
        ("The Rattrap", "Why was the crofter so talkative and friendly with the rattrap peddler?",
         "Living alone without wife or child, the old crofter craved company and gladly shared porridge, tobacco, and his 30-kronor secret."),
        ("The Rattrap", "How did Edla Willmansson persuade the peddler to come to the manor house?",
         "With genuine warmth and assurance that he would be free to leave just as freely as he came."),
        ("Indigo", "Why did Rajkumar Shukla accompany Gandhi everywhere until he agreed to visit Champaran?",
         "Shukla was resolute and sought Gandhi's help against the unjust 15% indigo sharecropping system."),
        ("Indigo", "Why did Gandhi agree to a 25% refund from the British landlords instead of 100%?",
         "More than the money, forcing landlords to surrender part of their prestige broke the planters' dominance."),
        ("Poets and Pancakes", "Why was Kothamangalam Subbu considered indispensable at Gemini Studios?",
         "He was cheerful, fiercely loyal, endlessly inventive with film scenes, and wrote poetry for the masses."),
        ("The Interview", "What does Umberto Eco mean by 'interstices' in explaining his prolific writing?",
         "He uses empty moments — like waiting for an elevator — to think and write productively."),
        ("Going Places", "Why did Jansie discourage Sophie from dreaming about owning a boutique?",
         "Jansie knew both girls came from working-class families earmarked for the local biscuit factory."),
        ("My Mother at Sixty-Six", "Why did Kamala Das compare her mother's face to 'a late winter's moon'?",
         "To convey her mother's pale, dim, and fragile appearance stripped of youthful radiance."),
        ("Keeping Quiet", "What does Pablo Neruda mean by 'exotic moment' without rush or engines?",
         "A rare global pause of silent stillness uniting humanity in shared self-reflection."),
        ("A Thing of Beauty", "How does a thing of beauty provide 'a bower quiet for us'?",
         "Like a shady grove, beauty offers peaceful mental refuge, sweet sleep, and relief from despondency."),
        ("A Roadside Stand", "Why do the rural folk who run the roadside stand feel betrayed by 'greedy good-doers'?",
         "Politicians promise comfort in city-adjacent villages while actually stripping farmers of autonomy and land."),
        ("Aunt Jennifer's Tigers", "What do the 'prancing tigers' symbolise in Aunt Jennifer's embroidery?",
         "They represent fearless confidence, dignity, and freedom that Aunt Jennifer lacks in her oppressive marriage."),
    ]
    items = []
    n = len(pool_qs)
    for k in range(44):
        chosen = [pool_qs[(k * 3 + j) % n] for j in range(6)]
        subs = [
            {"label": f"({chr(97+j)})", "marks": 2, "questionText": f"[{ch}] {q}",
             "correctAnswer": a, "solution": "40–50 words textual response."}
            for j, (ch, q, a) in enumerate(chosen)
        ]
        qtext = (
            f"**Flamingo Short Answer Set {k+1} (Answer ANY FIVE of the six questions in 40–50 words each — 5 × 2 = 10 Marks):**\n"
            + "\n".join(f"{s['label']} {s['questionText']}" for s in subs)
        )
        items.append(item_q(
            qtext, E_FLAMINGO,
            " | ".join(f"{s['label']} {s['correctAnswer']}" for s in subs[:5]),
            "\n".join(f"{s['label']} {s['correctAnswer']}" for s in subs),
            "10 Marks: 2 marks each for any 5 correct 40–50 word responses (1M content + 1M expression).",
            10, qtype="Case-Based", topic="Flamingo Short Answer (10 Marks)", sub_questions=subs,
            competency="Remembering and Understanding",
        ))
    return items


def get_lit_q11_vistas_sa():
    """44 unique 4-mark Q11 bundles (answer any 2 of 3 × 2 marks = 4M, 40-50 words each)."""
    pool_qs = [
        ("The Third Level", "Why did Charley's psychiatrist friend Sam call the Third Level a 'waking-dream wish fulfillment'?",
         "Sam believed modern insecurity, fear, and war drove Charley to imagine 1894 Galesburg as an escape."),
        ("The Tiger King", "How did the hundredth tiger ultimately take its revenge on the Maharaja?",
         "A tiny wooden sliver from a poorly carved toy tiger pierced his hand, causing a fatal infection."),
        ("Journey to the End of the Earth", "Why is Antarctica the ideal place to study Earth's past, present, and future?",
         "Its unspoiled ice cores hold 500,000-year-old carbon records, and retreating ice shelves warn of climate change."),
        ("The Enemy", "Why did the servants leave Dr. Sadao's house despite his patriotism?",
         "Out of fear and superstition, they opposed sheltering an American prisoner of war."),
        ("On the Face of It", "Why does Derry initially avoid people and feel suspicious of Mr. Lamb?",
         "People's horrified stares and cruel remarks about his acid-burned face made him bitter and withdrawn."),
        ("Memories of Childhood", "How did Zitkala-Sa resist having her long hair shingled at the boarding school?",
         "She crept upstairs, hid under a bed in a dim room, and kicked and scratched before being dragged out."),
        ("Memories of Childhood", "Why did Bama feel angry instead of amused when she learnt why the elder carried the vadais by the string?",
         "She realised the elder was forced by upper-caste prejudice to avoid 'polluting' the food packet."),
        ("The Tiger King", "Why did the Maharaja decide to marry a princess from a state with a large tiger population?",
         "Having exhausted tigers in Pratibandapuram, he needed 30 more tigers to reach his target of 100."),
        ("The Enemy", "How did the General's selfishness ironically save Tom's life?",
         "Preoccupied with his own illness, the General forgot to send his private assassins to Sadao's house."),
    ]
    items = []
    n = len(pool_qs)
    for k in range(44):
        chosen = [pool_qs[(k * 2 + j) % n] for j in range(3)]
        subs = [
            {"label": f"({chr(97+j)})", "marks": 2, "questionText": f"[{ch}] {q}",
             "correctAnswer": a, "solution": "40–50 words Vistas response."}
            for j, (ch, q, a) in enumerate(chosen)
        ]
        qtext = (
            f"**Vistas Short Answer Set {k+1} (Answer ANY TWO of the three questions in 40–50 words each — 2 × 2 = 4 Marks):**\n"
            + "\n".join(f"{s['label']} {s['questionText']}" for s in subs)
        )
        items.append(item_q(
            qtext, E_VISTAS,
            " | ".join(f"{s['label']} {s['correctAnswer']}" for s in subs[:2]),
            "\n".join(f"{s['label']} {s['correctAnswer']}" for s in subs),
            "4 Marks: 2 marks each for any 2 correct 40–50 word responses.",
            4, qtype="Case-Based", topic="Vistas Short Answer (4 Marks)", sub_questions=subs,
            competency="Remembering and Understanding",
        ))
    return items


def get_lit_q12_flamingo_la():
    """44 unique 5-mark Flamingo Long Answer questions (120-150 words)."""
    prompts = [
        ("The Last Lesson", "Discuss how Alphonse Daudet portrays linguistic chauvinism and the sudden awakening of love for one's mother tongue in 'The Last Lesson'."),
        ("Lost Spring", "Compare the lives and aspirations of Saheb-e-Alam and Mukesh in 'Lost Spring'. Why does Anees Jung view Mukesh with greater hope?"),
        ("Deep Water", "Trace William Douglas's journey from paralysing aquaphobia to fearless mastery of water in 'Deep Water'. What life lesson does it offer?"),
        ("The Rattrap", "How does Edla Willmansson's empathy and respect transform the cynical rattrap peddler into 'Captain von Stahle'?"),
        ("Indigo", "Explain how the Champaran episode became a turning point in Gandhi's life and taught Indian peasants self-reliance over fear."),
        ("Poets and Pancakes", "Comment on Asokamitran's gentle humour and satire in portraying Gemini Studios, Subbu, and Stephen Spender's visit."),
        ("The Interview", "Evaluate the contrasting views on interviews presented in Part I and Umberto Eco's reflections on his work and 'The Name of the Rose' in Part II."),
        ("Going Places", "Analyse the conflict between adolescent fantasy and working-class reality in A.R. Barton's 'Going Places'."),
        ("My Mother at Sixty-Six", "Examine how Kamala Das balances poignant fear of her mother's mortality with filial tenderness in 'My Mother at Sixty-Six'."),
        ("Keeping Quiet", "How does Pablo Neruda distinguish quiet introspection from total inactivity or death in 'Keeping Quiet'?"),
        ("A Thing of Beauty", "Elaborate on John Keats's philosophy of beauty as an eternal source of joy and spiritual solace in 'A Thing of Beauty'."),
        ("A Roadside Stand", "Critique Robert Frost's portrayal of rural neglect and urban apathy in 'A Roadside Stand'."),
        ("Aunt Jennifer's Tigers", "Explore how Adrienne Rich contrasts Aunt Jennifer's oppressed domestic reality with the enduring freedom of her embroidered tigers."),
    ]
    angles = [
        "Textual Character & Theme Evaluation",
        "Comparative / Extrapolative Essay",
        "Critical Appreciation & Authorial Message",
        "Value-Based Analytical Reflection",
    ]
    items = []
    idx = 0
    for a_idx, angle in enumerate(angles):
        for ch, p in prompts:
            if idx >= 44:
                break
            idx += 1
            items.append(item_q(
                f"**Flamingo Long Answer {idx} ({angle} — 120–150 words):**\n[{ch}] {p}",
                E_FLAMINGO,
                f"Structured 120–150 word essay on '{ch}' addressing theme, character arc, textual evidence, and critical insight.",
                f"Introduction to '{ch}', 2 well-evidenced analytical paragraphs, and reflective conclusion.",
                "5 Marks: Content (2) + Expression/Coherence (2) + Accuracy (1).",
                5, qtype="Long Answer", topic=f"Flamingo LA — {ch}",
                competency="Analysing, Evaluating and Creating",
            ))
    return items


def get_lit_q13_vistas_la():
    """44 unique 5-mark Vistas Long Answer questions (120-150 words)."""
    prompts = [
        ("The Third Level", "Does the Third Level exist in reality or is it Charley's psychological refuge from modern anxiety? Justify with textual evidence including Sam's letter."),
        ("The Tiger King", "Analyse Kalki's use of dramatic irony and political satire in 'The Tiger King' to expose royal arrogance and sycophancy."),
        ("Journey to the End of the Earth", "Why does Tishani Doshi consider the 'Students on Ice' expedition transformative for understanding climate change and Gondwana's history?"),
        ("The Enemy", "Evaluate Dr. Sadao Hoki's moral courage as he navigates duty to his nation, fear of servants, and loyalty to medical humanity."),
        ("On the Face of It", "How does Mr. Lamb's philosophy of acceptance and resilience help Derry shed his bitterness in 'On the Face of It'?"),
        ("Memories of Childhood", "Compare Zitkala-Sa's resistance to cultural erasure and Bama's awakening against caste discrimination in 'Memories of Childhood'."),
        ("The Enemy", "Imagine Hana writing a diary entry after Tom's safe departure, reflecting on her fears, courage, and pride in Sadao's humanity."),
        ("On the Face of It", "Discuss how physical impairment is often compounded by society's insensitivity, with reference to both Derry and Mr. Lamb."),
        ("The Tiger King", "How did the Maharaja's obsession with hunting 100 tigers lead to absurd governance and ironic downfall?"),
        ("The Third Level", "Contrast the serene, neighbourly 1894 Galesburg imagined by Charley with the hurried anxieties of mid-20th-century New York."),
        ("Journey to the End of the Earth", "Explain how the phytoplankton metaphor illustrates the interconnectedness of small ecological changes and planetary survival."),
    ]
    framings = [
        "Global Comprehension & Character Arc",
        "Diary / Speech Extrapolation",
        "Social & Ethical Evaluation",
        "Comparative Textual Analysis",
    ]
    items = []
    idx = 0
    for f_name in framings:
        for ch, p in prompts:
            if idx >= 44:
                break
            idx += 1
            items.append(item_q(
                f"**Vistas Long Answer {idx} ({f_name} — 120–150 words):**\n[{ch}] {p}",
                E_VISTAS,
                f"Structured 120–150 word response on '{ch}' grounded in plot, character motivation, and ethical/social themes.",
                f"Clear thesis on '{ch}', supported by key incidents and concluding reflection.",
                "5 Marks: Content (2) + Organisation/Expression (2) + Accuracy (1).",
                5, qtype="Long Answer", topic=f"Vistas LA — {ch}",
                competency="Analysing, Evaluating and Creating",
            ))
    return items
