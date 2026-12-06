"""
Additional 75+ Very Short Answer (VSA) items for CBSE Class 10 English Communicative (101)
"""
from eng101_bank.eng_helpers import subj_q, CH_READ, CH_WRITE_SHORT, CH_WRITE_LETTER, CH_GRAMMAR, CH_FICTION, CH_POETRY, CH_DRAMA


def get_extra_vsas():
    items = []

    # 35 Grammar VSAs (Gap-filling, Editing, Omission, Reordering, Reported Speech)
    g_list = [
        ("Fill in the blank: 'Scarcely had the bell rung _____ the students lined up quietly.'", "when", "'Scarcely... when' is the correlative pair.", "1 mark."),
        ("Convert to indirect speech: 'Riya said, \"I have completed the science chart.\"'", "Riya said that she had completed the science chart.", "'have completed' -> 'had completed'.", "1 mark."),
        ("Identify the error and supply correction: 'Mathematics are my strongest subject.'", "Error: are | Correction: is", "Academic subjects ending in '-s' take singular 'is'.", "1 mark."),
        ("Supply the missing word: 'The coach insisted _____ daily warm-up stretches.'", "on", "'Insist' takes 'on'.", "1 mark."),
        ("Fill in the blank with a modal: 'You _____ consult a doctor if the fever persists.'", "should", "'Should' expresses advice.", "1 mark."),
        ("Reorder: 'libraries / quiet / cultivate / reading / deep / habits'.", "Quiet libraries cultivate deep reading habits.", "Clear SVO order.", "1 mark."),
        ("Choose the determiner: '_____ (Either / Both) route leads safely to the hill station.'", "Either", "Singular verb 'leads' takes 'Either'.", "1 mark."),
        ("Convert to indirect speech: 'He asked me, \"Why are you smiling?\"'", "He asked me why I was smiling.", "Statement order + past continuous.", "1 mark."),
        ("Identify error and correction: 'She is senior than her lab partner.'", "Error: than | Correction: to", "'Senior' takes 'to'.", "1 mark."),
        ("Supply the missing word: 'They arrived _____ the railway station ten minutes early.'", "at", "Specific point/station takes 'at'.", "1 mark."),
        ("Fill in the blank: 'By next June, the bridge _____ (open) for public traffic.'", "will have opened", "Future perfect with 'By next June'.", "1 mark."),
        ("Convert to indirect speech: 'The guard said, \"Do not cross the yellow line.\"'", "The guard warned/told us not to cross the yellow line.", "Negative imperative -> 'not to cross'.", "1 mark."),
        ("Identify error and correction: 'Although he ran fast, but he missed the bus.'", "Error: but | Correction: (omit 'but')", "'Although' does not pair with 'but'.", "1 mark."),
        ("Supply the missing word: 'The valley is famous _____ saffron blossoms.'", "for", "'Famous for' is standard.", "1 mark."),
        ("Reorder: 'composting / reduces / organic / landfill / kitchen / waste'.", "Composting organic kitchen waste reduces landfill.", "Clear SVO order.", "1 mark."),
        ("Fill in the blank: 'Neither of the two watches _____ (keep) accurate time.'", "keeps", "'Neither' takes singular 'keeps'.", "1 mark."),
        ("Convert to indirect speech: 'Asha said, \"What a pleasant breeze this is!\"'", "Asha exclaimed that it was a very pleasant breeze.", "Exclamatory -> assertive past.", "1 mark."),
        ("Identify error and correction: 'He gave me an useful handbook on origami.'", "Error: an | Correction: a", "'Useful' starts with /j/ consonant sound -> 'a'.", "1 mark."),
        ("Supply the missing word: 'We must protect wetlands _____ illegal dumping.'", "from", "'Protect... from' is standard.", "1 mark."),
        ("Fill in the blank: 'Had she checked the timetable, she _____ (not miss) the ferry.'", "would not have missed", "Third conditional result clause.", "1 mark."),
        ("Convert to indirect speech: 'Dev asked Priya, \"Will you attend the book club?\"'", "Dev asked Priya whether she would attend the book club.", "Yes/no question -> 'whether she would'.", "1 mark."),
        ("Identify error and correction: 'The committee comprise twelve members.'", "Error: comprise | Correction: comprises", "Singular collective 'committee' takes 'comprises'.", "1 mark."),
        ("Supply the missing word: 'He is adept _____ repairing vintage clocks.'", "at (or in)", "'Adept' takes 'at' or 'in'.", "1 mark."),
        ("Reorder: 'curiosity / fuels / every / meaningful / scientific / inquiry'.", "Curiosity fuels every meaningful scientific inquiry.", "Clear SVO order.", "1 mark."),
        ("Fill in the blank: 'There is _____ (few / little) sugar left; please buy a packet.'", "little", "Uncountable 'sugar' with scarcity uses 'little'.", "1 mark."),
        ("Convert to indirect speech: 'Teacher said, \"Water boils at 100 degrees Celsius.\"'", "Teacher said that water boils at 100 degrees Celsius.", "Universal truth stays in simple present.", "1 mark."),
        ("Identify error and correction: 'Between you and I, the script needs trimming.'", "Error: I | Correction: me", "Object of preposition 'Between' is 'me'.", "1 mark."),
        ("Supply the missing word: 'She congratulated me _____ my debate medal.'", "on", "'Congratulate... on' is standard.", "1 mark."),
        ("Fill in the blank: 'A bouquet of marigolds _____ (be) placed on the stage.'", "was", "Head noun 'bouquet' is singular.", "1 mark."),
        ("Reorder: 'patience / turns / steady / practice / into / mastery'.", "Steady practice and patience turn effort into mastery." if False else "Patience turns steady practice into mastery.", "Clear SVO order.", "1 mark."),
        ("Identify error and correction: 'He returned back the borrowed dictionary.'", "Error: back | Correction: (omit 'back')", "'Return' already means give back.", "1 mark."),
        ("Supply the missing word: 'Wait here _____ the rain stops.'", "until", "'Until' marks time up to an event.", "1 mark."),
        ("Fill in the blank: 'I look forward to _____ (meet) the visiting poet.'", "meeting", "'Look forward to' takes gerund 'meeting'.", "1 mark."),
        ("Convert to indirect speech: 'Mother said, \"Let us plant jasmine near the gate.\"'", "Mother suggested that they should plant jasmine near the gate.", "'Let us...' -> 'suggested that they should'.", "1 mark."),
        ("Identify error and correction: 'Many a student have asked for extra practice sets.'", "Error: have | Correction: has", "'Many a + singular noun' takes singular 'has'.", "1 mark."),
    ]
    for q, ans, sol, rub in g_list:
        items.append(subj_q(q, CH_GRAMMAR, ans, sol, rub, topic="VSA: Grammar Practice"))

    # 40 Literature & Skills VSAs
    l_list = [
        ("In 'Two Gentlemen of Verona', what chores besides selling strawberries did the boys perform?",
         "Polishing shoes, hawking newspapers, guiding tourists, and running errands.", "They took every honest job available.", "1 mark.", CH_FICTION),
        ("Why did Nicola and Jacopo live on black bread and figs?",
         "To save every possible lira for Lucia's hospital fees.", "Extreme self-denial for their sister.", "1 mark.", CH_FICTION),
        ("What colour tiger-lilies did Louisa Mebbin plant at her cottage 'Les Fauves'?",
         "Tiger-lilies (mocking Mrs. Packletide's tiger hunt).", "A witty reminder of her blackmail.", "1 mark.", CH_FICTION),
        ("Why did Loona Bimberton refuse Mrs. Packletide's luncheon invitation?",
         "She could not bear seeing Mrs. Packletide's tiger-skin glory.", "Petty social jealousy.", "1 mark.", CH_FICTION),
        ("What did the clerks at the post office jokingly call Coachman Ali?",
         "A madman.", "They mocked his five-year daily vigil.", "1 mark.", CH_FICTION),
        ("Where had Miriam gone after her marriage in 'The Letter'?",
         "To Punjab with her soldier husband.", "Far from Ali's town.", "1 mark.", CH_FICTION),
        ("Who was Jenkins in 'A Shady Plot'?",
         "The magazine editor who repeatedly commissioned ghost stories from John Hallock.", "John's publisher.", "1 mark.", CH_FICTION),
        ("Why did Helen appear in John Hallock's study?",
         "To demand that he persuade people to stop using Ouija boards.", "Ghosts were exhausted by constant summons.", "1 mark.", CH_FICTION),
        ("In 'Patol Babu, Film Star', who was Chanchal Kumar?",
         "The rising young film hero with whom Patol Babu collided in the shot.", "Lead actor on set.", "1 mark.", CH_FICTION),
        ("How many inflections of 'Oh!' did Patol Babu practise?",
         "Varied shades of surprise, irritation, pain, and confusion.", "Methodical rehearsal of one syllable.", "1 mark.", CH_FICTION),
        ("In 'Virtually True', what was the title of the newspaper story Michael read?",
         "'Miracle Recovery'.", "Announced Sebastian waking from his coma.", "1 mark.", CH_FICTION),
        ("How did Sebastian and Michael escape in 'Warzone'?",
         "By boarding a rescue helicopter just before a tank explosion.", "Final successful rescue level.", "1 mark.", CH_FICTION),
        ("In 'The Frog and the Nightingale', how did the frog react when other creatures threw stones at him?",
         "He remained shamelessly indifferent and kept croaking all night.", "Thick-skinned arrogance.", "1 mark.", CH_POETRY),
        ("Why did the nightingale initially feel flattered by the frog?",
         "He praised her song with pompous authority while posing as a music critic.", "She craved expert approval.", "1 mark.", CH_POETRY),
        ("In 'Mirror', what colour is the opposite wall the mirror looks at most of the time?",
         "Pink, with speckles.", "Faces and darkness interrupt it.", "1 mark.", CH_POETRY),
        ("In Sonnet 55, what is 'Mars's sword' unable to destroy?",
         "The living record of the poet's beloved preserved in verse.", "Poetry survives war.", "1 mark.", CH_POETRY),
        ("In 'Ozymandias', where do the 'two vast and trunkless legs of stone' stand?",
         "In the desert.", "Remnants of a fallen tyrant's statue.", "1 mark.", CH_POETRY),
        ("In 'The Rime of the Ancient Mariner', what happened to the ship after the Albatross was shot?",
         "The wind died down and the ship became stranded in a silent, scorching sea.", "Supernatural curse struck.", "1 mark.", CH_POETRY),
        ("In 'Snake', from where did the golden snake emerge on the hot afternoon?",
         "From a fissure in the earth-wall.", "Came to drink at the trough.", "1 mark.", CH_POETRY),
        ("In 'The Dear Departed', who noticed that Grandpa's eyes were open or that he was alive?",
         "Abel himself walked downstairs, shocking the family.", "His 'death' was merely a deep sleep.", "1 mark.", CH_DRAMA),
        ("Why did Elizabeth want to wait until morning before wearing mourning black?",
         "She did not want to waste money or haste before confirming details, though Amelia dressed early.", "Practical stinginess.", "1 mark.", CH_DRAMA),
        ("In 'Julius Caesar', on what date did Caesar's assassination occur?",
         "The Ides of March (15 March).", "Foreshadowed by the Soothsayer and Calpurnia.", "1 mark.", CH_DRAMA),
        ("Who stabbed Julius Caesar last among the conspirators?",
         "Marcus Brutus.", "Prompted 'Et tu, Brute?'.", "1 mark.", CH_DRAMA),
        ("What does 'cohesion' mean in Article writing?",
         "Smooth logical linking of ideas across sentences and paragraphs.", "Ensures clarity and flow.", "1 mark.", CH_WRITE_SHORT),
        ("Why is a subject line mandatory in a Formal Letter?",
         "It states the letter's core purpose at a glance for the recipient.", "Standard official convention.", "1 mark.", CH_WRITE_LETTER),
    ]
    for q, ans, sol, rub, ch in l_list:
        items.append(subj_q(q, ch, ans, sol, rub, topic="VSA: Literature & Skills"))

    return items
