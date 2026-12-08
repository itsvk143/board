"""Build ISC Class 12 (2027) Languages & Humanities Question Banks:
- englishLanguage.js (801 Paper 1)
- literatureInEnglish.js (801 Paper 2: Macbeth Acts III-V, Prism, Rhapsody)
- history.js (851)
- politicalScience.js (852)
"""
from isc12_bank_common import make_mcq, make_subj, write_isc12_bank


def build_group_subject(filename, export_name, chs, mcq_specs, vsa_specs, sa_specs, la_specs):
    """Expands 14 distinct MCQ specs, 5 VSA specs, 7 SA specs, 3 LA specs across 40 papers cleanly."""
    names = [
        "Aarav", "Bhavya", "Chirag", "Devika", "Eshan", "Farah", "Gautam", "Harshita",
        "Ishaan", "Jhanvi", "Kabir", "Lavanya", "Manan", "Nandini", "Omkar", "Prisha",
        "Qasim", "Rhea", "Samarth", "Tanisha", "Uday", "Vaishnavi", "Wasim", "Yashika",
        "Zaid", "Ananya", "Brijen", "Chahat", "Darsh", "Eesha", "Faisal", "Garima",
        "Hriday", "Ira", "Jatin", "Kriti", "Lakshay", "Mehek", "Nakul", "Ojas"
    ]
    mcqs, vsa, sa, la = [], [], [], []
    for p in range(40):
        idx = p + 1
        nm = names[p]
        for ch_i, stem, opts, ans, sol in mcq_specs:
            mcqs.append(make_mcq(chs[ch_i], f"[Paper {idx} | {nm}] {stem}", opts, ans, sol))
        for ch_i, stem, ans, sol in vsa_specs:
            vsa.append(make_subj(chs[ch_i], f"[Paper {idx} | {nm}] {stem}", ans, sol, "2 marks"))
        for ch_i, stem, ans, sol in sa_specs:
            sa.append(make_subj(chs[ch_i], f"[Paper {idx} | {nm}] {stem}", ans, sol, "3 marks"))
        for ch_i, stem, ans, sol in la_specs:
            la.append(make_subj(chs[ch_i], f"[Paper {idx} | {nm}] {stem}", ans, sol, "6-8 marks"))
    write_isc12_bank(filename, export_name, mcqs, vsa, sa, la)


def build_eng_lang():
    chs = [
        "Composition (Descriptive, Narrative, Argumentative, Short Story & Reflective)",
        "Directed Writing (Article, Book/Film Review, Speech, Report & Statement of Purpose)",
        "Proposal Writing (Heading, Objectives & List of Measures)",
        "Functional Grammar (Transformation of Sentences, Prepositions & Phrasal Verbs)",
        "Unseen Comprehension & Precis (Summary Writing)"
    ]
    mcq_specs = [
        (3, "Choose the correct transformation using 'Scarcely... when': As soon as the bell rang, the invigilator distributed the booklets.", ["Scarcely had the bell rung when the invigilator distributed the booklets.", "Scarcely had the bell rung than the invigilator distributed the booklets.", "Scarcely the bell had rung when the invigilator distributed.", "Scarcely did the bell rung when the invigilator distributed."], "Scarcely had the bell rung when the invigilator distributed the booklets.", "'Scarcely had' triggers inversion and pairs with 'when'."),
        (3, "Select the accurate preposition: The committee abstained ___ voting on the controversial amendment.", ["from", "of", "by", "against"], "from", "'Abstain' collocates strictly with 'from'."),
        (3, "Identify the correct phrasal verb: Due to heavy fog, the mountaineers had to call ___ the summit attempt.", ["off", "in", "out", "over"], "off", "'Call off' means to cancel."),
        (3, "Rewrite with 'Not only... but also': She authored the research paper and presented it at the symposium.", ["Not only did she author the research paper, but she also presented it at the symposium.", "Not only she authored the research paper, but also presented it.", "She not only authored, and also presented it.", "Not only did she authored, but also presented it."], "Not only did she author the research paper, but she also presented it at the symposium.", "Fronting 'Not only' requires do-support inversion."),
        (3, "Choose the right conditional: Were the curator to arrive early, the gallery ___ opened before noon.", ["would be", "will be", "has been", "was"], "would be", "Inverted second conditional ('Were... to') pairs with 'would + V1'."),
        (3, "Select the correct preposition: His views on fiscal discipline are diametrically opposed ___ mine.", ["to", "from", "with", "against"], "to", "'Opposed' takes the preposition 'to'."),
        (3, "Identify the correct phrasal verb: We must cut ___ non-essential expenses to balance the hostel budget.", ["down on", "out of", "off with", "up to"], "down on", "'Cut down on' means to reduce consumption/spending."),
        (3, "Transform into passive voice: Who composed this elegy?", ["By whom was this elegy composed?", "Who was this elegy composed?", "By who was this elegy composed?", "Whom was this elegy composed by?"], "By whom was this elegy composed?", "Interrogative 'Who' converts to 'By whom + aux + subject + V3'."),
        (3, "Choose the correct modal for past deduction: The lights are off and the gate is locked; they ___ already.", ["must have left", "can leave", "should leave", "will have left"], "must have left", "'Must have + V3' expresses strong logical certainty about the past."),
        (3, "Select the accurate reported speech: The mentor advised, 'Do not procrastinate before practical exams.'", ["The mentor advised us not to procrastinate before practical exams.", "The mentor advised us that do not procrastinate.", "The mentor told us to not procrastinated.", "The mentor asked us why we procrastinate."], "The mentor advised us not to procrastinate before practical exams.", "Negative imperative uses 'advised + object + not to + V1'."),
        (2, "In ISC Paper 1 Proposal Writing (10 Marks), how many distinct objectives are minimally required under 'Statement of Objectives'?", ["At least two clear objectives", "Ten objectives", "Zero objectives", "Only a budget table"], "At least two clear objectives", "CISCE Proposal format awards marks for Heading, 2 Objectives, and List of Measures."),
        (1, "Which essential element MUST appear at the end of a formal ISC Newspaper Report?", ["Byline/Reporter name, date, and place", "Dear Sir salutation", "Moral of the story", "Yours lovingly"], "Byline/Reporter name, date, and place", "Directed writing reports require headline, byline, place, and date."),
        (4, "In ISC Paper 1 Precis writing, what is the maximum permitted word count for the summary grid?", ["100 words", "50 words", "200 words", "300 words"], "100 words", "ISC Class 12 Paper 1 Q4(b) specifies a 100-word grid summary."),
        (0, "Which ISC composition prompt requires developing a story directly around a given opening or closing line?", ["Short Story", "Argumentative Essay", "Reflective Essay", "Descriptive Essay"], "Short Story", "ISC Q1(e) tests original short story writing."),
    ]
    vsa_specs = [
        (3, "Combine without using 'and, but, so': The bridge was damaged. Traffic was diverted for three days.", "Since the bridge was damaged, traffic was diverted for three days.", "Subordinating conjunction 'Since' establishes cause-effect."),
        (3, "Rewrite beginning with 'Despite': Although he lacked formal training, he mastered classical flute.", "Despite lacking formal training, he mastered classical flute.", "Use 'Despite + gerund/noun phrase'."),
        (2, "List the three mandatory structural sections of an ISC Proposal Writing task (10 Marks).", "1. Heading/Title, 2. Statement of Objectives (minimum 2), 3. List of Measures (including budget/timeline/person responsible).", "Follows CISCE ISC Paper 1 Q3 rubric."),
        (1, "State three essential features of a Statement of Purpose (SOP) in ISC Directed Writing.", "1. Academic motivation & background, 2. Co-curricular achievements & aptitude, 3. Future goals aligned with the institution.", "Tone must be formal, persuasive, and personal."),
        (4, "Explain how to handle proper nouns and hyphenated words in the 100-word ISC Precis grid.", "Each word (including hyphenated compounds counted per CISCE grid rule) occupies one cell; avoid title, examples, and direct lifting.", "Stick strictly to the 100-word ceiling."),
    ]
    sa_specs = [
        (3, "Transform: (a) 'Little did they know the truth.' (Assertive) (b) 'Unless you revise, you will falter.' (Use 'If')", "(a) They knew very little of the truth. (b) If you do not revise, you will falter.", "Accurate inversion removal and conditional substitution."),
        (1, "Draft the opening headline, byline, and lead paragraph for a Directed Writing Report on a School Science Expo.", "Headline + 'By [Name], Staff Reporter' + Date/City + concise Who/What/When/Where/Why lead.", "Covers all CISCE report conventions."),
        (2, "Write a Statement of Objectives and 4 concrete Measures for setting up a Campus Solar Reading Room.", "Objectives: eco-friendly study space & evening access. Measures: rooftop panels, LED desks, student roster, ₹40,000 CSR/PTA budget.", "Complete 10-mark proposal structure."),
        (4, "Summarize how to extract 6 content points for a 100-word Precis from an unseen passage.", "Scan each paragraph for core thesis/actions, omit anecdotes/figures of speech, draft rough grid, edit to <=100 words.", "6 marks content + 4 marks expression."),
        (0, "Outline the structure of a balanced ISC Argumentative Composition (400–450 words) 'For' or 'Against' a motion.", "Introduction defining terms & clear stand -> 3 reasoned arguments with evidence -> rebuttal of counter-claim -> decisive conclusion.", "Never sit on the fence in ISC argumentative essays."),
        (1, "Distinguish between a Book Review and a Film Review in ISC Directed Writing.", "Book Review evaluates plot, style, characterisation, and target readership; Film Review additionally evaluates cinematography, direction, score, and acting.", "Include rating/recommendation."),
        (3, "Fill appropriate phrasal verbs: (a) The inquiry fell ___. (b) She takes ___ her grandmother. (c) Hold ___ a moment.", "(a) through (failed) (b) after (resembles) (c) on (wait).", "Standard CISCE phrasal verbs."),
    ]
    la_specs = [
        (0, "Write a Reflective / Narrative Composition (400–450 words) exploring 'A moment of silence that spoke louder than words'.", "Structured 5-paragraph narrative with sensory setting, rising tension, turning-point silence, and mature reflection.", "20 marks: Content, Expression, Vocabulary, Accuracy."),
        (1, "Write an Article (300 words) for a national daily on 'Digital Detox for Adolescent Mental Health', covering causes, impact, and solutions.", "Title, Byline, 3 body paragraphs (screen fatigue, sleep/focus loss, school/family remedies), formal journalistic register.", "15 marks Directed Writing."),
        (4, "Analyse an unseen passage on Urban Microforests (Miyawaki method) and compose a 100-word Precis detailing ecological benefits.", "Identify 6 key benefits (biodiversity, cooling, soil moisture, native species, rapid canopy, carbon sink) within 100-word grid.", "Comprehension + Precis."),
    ]
    build_group_subject("englishLanguage.js", "ISC_12_ENG_LANG_BANK", chs, mcq_specs, vsa_specs, sa_specs, la_specs)


def build_eng_lit():
    chs = [
        "Drama: Macbeth (Act III)",
        "Drama: Macbeth (Act IV)",
        "Drama: Macbeth (Act V)",
        "Prose (Prism): Atithi/Guest, The Cookie Lady & There Will Come Soft Rains",
        "Prose (Prism): Indigo & The Medicine Bag",
        "Poetry (Rhapsody): Telephone Conversation, Tithonus & Beethoven",
        "Poetry (Rhapsody): Small Towns and the River & Death Be Not Proud"
    ]
    mcq_specs = [
        (0, "In Macbeth Act III Scene 1, why does Macbeth fear Banquo above all others?", ["Banquo's 'royalty of nature' and the Witches' prophecy that Banquo's issue will be kings.", "Banquo commands the English army.", "Banquo knows of Macduff's flight.", "Banquo refuses to attend the banquet."], "Banquo's 'royalty of nature' and the Witches' prophecy that Banquo's issue will be kings.", "Macbeth feels he holds a 'fruitless crown'."),
        (0, "In Act III Scene 4, whose ghost sits in Macbeth's chair at the royal banquet?", ["Banquo's ghost", "Duncan's ghost", "Lady Macbeth's ghost", "Malcolm's ghost"], "Banquo's ghost", "Banquo's ghost shakes its 'gory locks' at Macbeth."),
        (1, "In Act IV Scene 1, what does the Second Apparition (a bloody child) promise Macbeth?", ["'None of woman born shall harm Macbeth.'", "'Beware Macduff, beware the Thane of Fife.'", "'Macbeth shall never vanquished be until Birnam Wood...' ", "'Banquo's line shall stretch to crack of doom.'"], "'None of woman born shall harm Macbeth.'", "Macduff was 'from his mother's womb untimely ripped'."),
        (1, "In Act IV Scene 3, how does Malcolm test Macduff's loyalty in England?", ["By falsely accusing himself of extreme lust, avarice, and tyranny.", "By challenging Macduff to a duel.", "By arresting Ross.", "By praising Macbeth."], "By falsely accusing himself of extreme lust, avarice, and tyranny.", "Macduff's grief for Scotland proves his integrity."),
        (2, "In Act V Scene 1, what symbolic action does Lady Macbeth perform while sleepwalking?", ["Frantically washing imaginary blood ('Out, damned spot!') from her hands.", "Writing a letter to Siward.", "Crowning Fleance.", "Burning Dunsinane."], "Frantically washing imaginary blood ('Out, damned spot!') from her hands.", "Guilt manifests psychologically as compulsive handwashing."),
        (2, "In Act V Scene 5, Macbeth's soliloquy 'Tomorrow, and tomorrow, and tomorrow' compares life to:", ["'A walking shadow, a poor player that struts and frets his hour upon the stage'", "'A golden crown'", "'A boundless ocean'", "'An eternal spring'"], "'A walking shadow, a poor player that struts and frets his hour upon the stage'", "Reflects nihilistic despair after Lady Macbeth's death."),
        (3, "In Rabindranath Tagore's 'Atithi (Guest)', why does Tarapada eventually leave Motilal Babu's household before the wedding?", ["His innate wanderlust and attachment to boundless freedom cannot be confined by domestic ties.", "Motilal Babu expels him.", "He falls ill.", "Charushashi asks him to leave."], "His innate wanderlust and attachment to boundless freedom cannot be confined by domestic ties.", "Tarapada belongs to the open world and slips away quietly."),
        (3, "In Ray Bradbury's 'There Will Come Soft Rains', what causes the automated smart house to finally burn down?", ["A falling tree bough crashes through the kitchen window, spilling cleaning solvent onto the stove.", "Nuclear missiles strike it directly.", "The dog short-circuits it.", "Robots rebel."], "A falling tree bough crashes through the kitchen window, spilling cleaning solvent onto the stove.", "Nature and fire overwhelm technology after humanity's extinction."),
        (3, "In Philip K. Dick's 'The Cookie Lady', what happens to Mrs. Drew after Bubber visits her?", ["She drains Bubber's youth, turning young herself while Bubber shrivels into dry trash/wind.", "She adopts Bubber.", "She moves to another town.", "She stops baking cookies."], "She drains Bubber's youth, turning young herself while Bubber shrivels into dry trash/wind.", "Dark fantasy critique of parasitic obsession."),
        (4, "In Satyajit Ray's 'Indigo', what uncanny experience befalls Aniruddha Bose in the Dumka dak bungalow?", ["He relives the final night of a 19th-century British indigo planter writing his farewell diary.", "He discovers buried gold.", "He meets his childhood friend.", "He wins a photography award."], "He relives the final night of a 19th-century British indigo planter writing his farewell diary.", "Ray blends historical guilt with supernatural time-slip."),
        (4, "In 'The Medicine Bag' by Virginia Driving Hawk Sneve, what object does Grandpa Joe Iron Shell pass on to Martin?", ["A sacred leather pouch containing a pebble, sage, and a piece of iron from his vision quest.", "A silver pocket watch.", "A deed to ranch land.", "A military medal."], "A sacred leather pouch containing a pebble, sage, and a piece of iron from his vision quest.", "Symbolizes Sioux heritage and coming-of-age continuity."),
        (5, "In Wole Soyinka's 'Telephone Conversation', what satire exposes the landlady's racism?", ["The speaker mocks her obsession with skin shade ('spectroscopic flight of fancy', 'raven black' vs 'brunette').", "He refuses to pay rent.", "He hangs up immediately.", "He pretends to be a diplomat."], "The speaker mocks her obsession with skin shade ('spectroscopic flight of fancy', 'raven black' vs 'brunette').", "Soyinka uses razor-sharp wit to dismantle prejudice."),
        (5, "In Tennyson's 'Tithonus', what tragic flaw lies in Eos's gift of immortality to Tithonus?", ["She asked for eternal life for him, but forgot to ask for eternal youth.", "He became invisible.", "He lost his voice.", "Zeus banished him to the underworld."], "She asked for eternal life for him, but forgot to ask for eternal youth.", "Tithonus withers endlessly in 'cruel immortality'."),
        (6, "In John Donne's 'Death, Be Not Proud', why is Death described as powerless?", ["Because death is merely a short sleep ('one short sleep past, we wake eternally') leading to eternal life.", "Because medicine cures everything.", "Because kings command death.", "Because poetry stops time."], "Because death is merely a short sleep ('one short sleep past, we wake eternally') leading to eternal life.", "Metaphysical paradox: 'Death, thou shalt die.'"),
    ]
    vsa_specs = [
        (0, "Explain the dramatic irony in Duncan's trust vs Macbeth's banquet scene in Act III.", "Macbeth pretends to wish Banquo were present right after ordering his murder, only to be haunted by Banquo's ghost.", "Exposes Macbeth's fractured conscience."),
        (1, "Why does Lady Macduff call her husband a 'traitor' in Act IV Scene 2, and how does Ross defend him?", "She feels abandoned in danger; Ross insists Macduff is 'noble, wise, judicious' acting for Scotland's good.", "Heightens tragedy before the castle massacre."),
        (4, "Why was Martin initially embarrassed by Grandpa's sudden arrival in 'The Medicine Bag', and how did his view change?", "He feared his friends would mock Grandpa's traditional appearance; seeing their respect and learning his heritage transforms shame into pride.", "Key theme of cultural identity."),
        (5, "How does Shane Koyczan portray Beethoven's deafness as a source of transcendent music in 'Beethoven'?", "Beethoven amputated the legs of his piano to feel vibrations through the floor, turning physical limitation and childhood abuse into 'passion'.", "Repeated refrain 'Listen'."),
        (6, "What does the river symbolize in Mamang Dai's 'Small Towns and the River'?", "Continuity, memory, and spiritual immortality ('The river has a soul') contrasting with transient human grief in small towns.", "Set in Arunachal Pradesh."),
    ]
    sa_specs = [
        (0, "Analyse Macbeth's transformation from hesitant conspirator to ruthless tyrant in Act III.", "Orders Banquo and Fleance's murder independently without consulting Lady Macbeth; 'I am in blood stepped in so far'.", "Marks moral point of no return."),
        (2, "Trace how the Witches' equivocations collapse in Act V Scenes 5–8.", "Birnam Wood moves via Malcolm's camouflaged soldiers; Macduff is 'not of woman born' (Caesarean); Macbeth dies disillusioned.", "Ambiguous prophecies seal his doom."),
        (3, "Examine how Bradbury contrasts human absence with mechanical routine in 'There Will Come Soft Rains'.", "House announces times, cooks breakfast, reads Sara Teasdale's poem, while human silhouettes remain charred on the wall.", "Warns against unchecked technological hubris."),
        (4, "Discuss the colonial backdrop and supernatural elements in Satyajit Ray's 'Indigo'.", "1860s Bengal Indigo exploitation haunts the isolated bungalow; Aniruddha writes in English fluently as the planter's ghost.", "Blends historical realism with eerie atmosphere."),
        (5, "Examine the dramatic monologue form in Tennyson's 'Tithonus'.", "Addressed silently to Aurora (Eos); contrasts cyclical renewal of nature ('woods decay') with Tithonus's irreversible ageing.", "Yearns for release into mortality."),
        (5, "How does Soyinka use colour imagery and tone shifts in 'Telephone Conversation'?", "Red booth, red pillar-box, red double-decker vs 'lipstick coated, long gold-rolled cigarette-holder pipped' voice exposing hypocritical politeness.", "Sharp anti-racist satire."),
        (6, "Discuss the metaphysical conceit and tone of defiance in Donne's 'Death, Be Not Proud'.", "Personifies Death as a boastful slave to 'fate, chance, kings, and desperate men', ending with Christian triumph over mortality.", "Holy Sonnet X."),
    ]
    la_specs = [
        (2, "Compare Lady Macbeth's mental state in Act III vs Act V Scene 1, showing how Shakespeare reverses her character arc.", "Earlier pragmatic ('What's done is done') -> later shattered by guilt, haunted by Duncan, Banquo, and Lady Macduff's deaths ('all the perfumes of Arabia').", "8 marks analytical essay."),
        (3, "Evaluate Tarapada in Tagore's 'Atithi' as an embodiment of nature's restless spirit vs Charushashi's possessive affection.", "Tarapada masters flute, kirtan, English effortlessly yet refuses confinement; storms and rivers mirror his untamed soul.", "Prism prose essay."),
        (6, "Compare how 'Small Towns and the River' and 'Death, Be Not Proud' confront mortality and eternity.", "Dai finds permanence in ancestral nature/river soul; Donne finds triumph through spiritual resurrection.", "Rhapsody poetry essay."),
    ]
    build_group_subject("literatureInEnglish.js", "ISC_12_ENG_LIT_BANK", chs, mcq_specs, vsa_specs, sa_specs, la_specs)


def build_history():
    chs = [
        "Section A (Indian History): Towards Independence and Partition (1939–1947)",
        "Section A (Indian History): Establishment & Consolidation of Indian Democracy (1947–1966)",
        "Section A (Indian History): Changing Face of Indian Democracy (1966–1986) & Movements",
        "Section B (World History): World War II (1939–1945) & Cold War (1945–1991)",
        "Section B (World History): De-Colonisation in Asia (China) and Africa (Ghana, Kenya)",
        "Section B (World History): Middle East (Israeli-Palestinian Conflict 1916–1993) & Protest Movements"
    ]
    mcq_specs = [
        (0, "Which 1942 mission offered Dominion Status after WWII but was rejected by Gandhi as a 'post-dated cheque'?", ["Cripps Mission", "Cabinet Mission", "Simon Commission", "Wavell Plan"], "Cripps Mission", "Sir Stafford Cripps's proposals (1942) failed to concede immediate transfer of power."),
        (0, "Who headed the 1946 Cabinet Mission that proposed a three-tier federal grouping of Indian provinces?", ["Lord Pethick-Lawrence, Sir Stafford Cripps & A.V. Alexander", "Lord Mountbatten alone", "Clement Attlee & Churchill", "Lord Linlithgow"], "Lord Pethick-Lawrence, Sir Stafford Cripps & A.V. Alexander", "Three British Cabinet ministers visited India in 1946."),
        (1, "Which commission (1953) recommended reorganising Indian states primarily on a linguistic basis?", ["States Reorganisation Commission (Fazl Ali Commission)", "Sarkaria Commission", "Mandal Commission", "Kothari Commission"], "States Reorganisation Commission (Fazl Ali Commission)", "Led to the States Reorganisation Act, 1956."),
        (1, "Through which military operation in September 1948 was Hyderabad integrated into the Indian Union?", ["Operation Polo", "Operation Vijay", "Operation Blue Star", "Operation Meghdoot"], "Operation Polo", "Police action under Sardar Patel integrated Hyderabad."),
        (2, "Which grassroots movement in Uttarakhand (1973) saw villagers hugging trees to halt commercial logging?", ["Chipko Movement", "Narmada Bachao Andolan", "Silent Valley Movement", "Appiko Movement"], "Chipko Movement", "Led by Sunderlal Bahuguna, Chandi Prasad Bhatt, and Gaura Devi."),
        (2, "During which years was the National Emergency declared under Article 352 on grounds of 'internal disturbance'?", ["1975–1977", "1962–1965", "1984–1986", "1971–1972"], "1975–1977", "Declared on 25 June 1975 and lifted in March 1977."),
        (3, "Which 1947 US initiative pledged massive economic aid to rebuild war-torn Western Europe and contain communism?", ["Marshall Plan (European Recovery Program)", "Molotov Plan", "Warsaw Pact", "Schuman Plan"], "Marshall Plan (European Recovery Program)", "Complemented the Truman Doctrine's containment policy."),
        (3, "Which 1962 Cold War confrontation brought the USA and USSR to the brink of nuclear war?", ["Cuban Missile Crisis", "Berlin Airlift", "Korean War", "Suez Crisis"], "Cuban Missile Crisis", "Resolved via Kennedy-Khrushchev diplomacy."),
        (3, "Which Soviet leader's policies of Glasnost and Perestroika accelerated the dissolution of the USSR in 1991?", ["Mikhail Gorbachev", "Leonid Brezhnev", "Nikita Khrushchev", "Boris Yeltsin"], "Mikhail Gorbachev", "Openness and restructuring ended Communist Party monopoly."),
        (4, "Who led Ghana (formerly Gold Coast) to become the first sub-Saharan African nation to gain independence in 1957?", ["Kwame Nkrumah", "Jomo Kenyatta", "Julius Nyerere", "Nelson Mandela"], "Kwame Nkrumah", "Nkrumah led the Convention People's Party."),
        (4, "Which 1958–1962 campaign in China aimed at rapid collectivisation and backyard steel furnaces, ending in severe famine?", ["Great Leap Forward", "Cultural Revolution", "Hundred Flowers Campaign", "Long March"], "Great Leap Forward", "Mao Zedong's Second Five-Year Plan."),
        (4, "Which anti-colonial uprising in Kenya (1952–1960) was led mainly by the Kikuyu against British land alienation?", ["Mau Mau Uprising", "Zulu Rebellion", "Boer War", "Maji Maji Revolt"], "Mau Mau Uprising", "Preceded Kenya's independence under Jomo Kenyatta (1963)."),
        (5, "Which 1917 British letter expressed support for 'a national home for the Jewish people' in Palestine?", ["Balfour Declaration", "Sykes-Picot Agreement", "Camp David Accords", "Oslo Accords"], "Balfour Declaration", "Issued by Foreign Secretary Arthur Balfour."),
        (5, "Which 1978–79 US-brokered agreement led to a historic peace treaty between Egypt (Sadat) and Israel (Begin)?", ["Camp David Accords", "Oslo Accords", "Dayton Agreement", "Brest-Litovsk Treaty"], "Camp David Accords", "Egypt became the first Arab state to recognise Israel."),
    ]
    vsa_specs = [
        (0, "State two key proposals of the Mountbatten Plan (June 3, 1947).", "1. Partition of British India into India and Pakistan. 2. Punjab & Bengal assemblies to vote on partition; Boundary Commission under Sir Cyril Radcliffe.", "Led to Indian Independence Act 1947."),
        (1, "Mention two major challenges of the 1951–52 First General Election in India.", "1. Universal adult franchise for ~173 million mostly illiterate voters (colour-coded ballot boxes & symbols). 2. Training 1.9 lakh polling booths across newly integrated states.", "World's largest democratic exercise."),
        (3, "Distinguish between the Truman Doctrine and the Molotov Plan.", "Truman Doctrine (1947) provided US military/economic aid to Greece & Turkey against communism; Molotov Plan (1947) was USSR's counter-aid package for Eastern Bloc.", "Formalised Cold War economic division."),
        (4, "State two reasons why Kwame Nkrumah fell from power in Ghana in 1966.", "1. Economic crisis from falling cocoa prices and costly prestige projects. 2. Authoritarian one-party state & Preventive Detention Act alienating opposition.", "Overthrown by military coup."),
        (5, "What was the significance of the 1993 Oslo Accords in the Israeli-Palestinian conflict?", "Mutual recognition between Israel (Rabin) and PLO (Arafat) and creation of the Palestinian Authority for interim self-governance in Gaza/Jericho.", "First direct Israeli-PLO agreement."),
    ]
    sa_specs = [
        (0, "Analyse the role of Subhas Chandra Bose and the INA in India's freedom struggle (1943–45).", "Formed Provisional Government of Free India in Singapore, marched to Imphal/Kohima, and INA Trials at Red Fort sparked nationwide mutinies (RIN 1946).", "Accelerated British withdrawal."),
        (1, "Explain Sardar Patel's strategy in integrating Junagadh and Kashmir (1947–48).", "Instrument of Accession + Standstill Agreement; Junagadh plebiscite (Feb 1948); Kashmir Instrument of Accession signed Oct 1947 following tribal invasion.", "Unified 565 princely states."),
        (2, "Discuss the causes and outcomes of the JP Movement (1974–75) in Bihar and Gujarat.", "Inflation, unemployment, corruption sparked student protests led by Jayaprakash Narayan ('Total Revolution'), culminating in 1975 Emergency and 1977 Janata victory.", "Reshaped multiparty democracy."),
        (3, "Trace the causes and resolution of the Berlin Blockade (1948–49).", "Stalin blockaded West Berlin after Western currency reform; USA/UK airlifted 2.3M tons of supplies for 11 months until Stalin lifted blockade.", "Led to NATO & two German states."),
        (4, "Compare the decolonisation paths of Ghana (Nkrumah) and Kenya (Kenyatta).", "Ghana: mass strikes/CPP peaceful pressure (1957); Kenya: violent Mau Mau insurgency + Lancaster House talks (1963).", "Both achieved independence but faced post-colonial challenges."),
        (5, "Explain the origins and impact of the 1967 Six-Day War in the Middle East.", "Pre-emptive Israeli strikes defeated Egypt, Jordan, Syria; Israel captured Sinai, Gaza, West Bank, East Jerusalem, and Golan Heights.", "Created lasting refugee & territorial disputes."),
        (5, "Describe the achievements of the US Civil Rights Movement under Martin Luther King Jr.", "Montgomery Bus Boycott, 1963 March on Washington, Civil Rights Act (1964) & Voting Rights Act (1965) ending legal segregation.", "Non-violent Satyagraha influence."),
    ]
    la_specs = [
        (0, "Evaluate the Cabinet Mission Plan (1946): its grouping proposals, why Congress and Muslim League clashed over it, and Direct Action Day.", "Three-tier union (Defence/Foreign/Comm), compulsory vs optional province grouping dispute, Jinnah's Direct Action Day (16 Aug 1946) communal riots.", "ISC Section A essay."),
        (3, "Analyse the factors that led to the collapse of the Soviet Union in 1991.", "Economic stagnation, Afghan War drain, Chernobyl, Gorbachev's Glasnost/Perestroika unleashing nationalist movements in Baltics, August 1991 coup.", "ISC Section B essay."),
        (5, "Trace the Israeli-Palestinian conflict from the 1947 UN Partition Plan through the 1973 Yom Kippur War to the First Intifada.", "UN Resolution 181, 1948 War & Nakba, 1956 Suez, 1967 Six-Day War, 1973 OPEC oil shock, 1987 Intifada.", "ISC Section B essay."),
    ]
    build_group_subject("history.js", "ISC_12_HISTORY_BANK", chs, mcq_specs, vsa_specs, sa_specs, la_specs)


def build_pol_sci():
    chs = [
        "Forms of Government (Totalitarian, Authoritarian & Democratic; Unitary & Federal)",
        "Constitution (Meaning, Types & Amendment Procedures) & Franchise/Representation",
        "Organs of Government: The Legislature (Parliament) & The Executive (President, PM)",
        "Organs of Government: The Judiciary (Supreme Court, Judicial Review & Activism)",
        "Indian Democracy: Local Self-Government (73rd & 74th Amendments)",
        "Challenges Faced by Indian Democracy (Caste, Communalism & Regionalism)"
    ]
    mcq_specs = [
        (0, "Which feature fundamentally distinguishes a Federal State from a Unitary State?", ["Constitutional division of powers between Centre and States with an independent Judiciary", "Absence of written constitution", "Concentration of all power in one central legislature", "Hereditary monarchy"], "Constitutional division of powers between Centre and States with an independent Judiciary", "Federalism guarantees dual polity and supremacy of Constitution."),
        (0, "In a Parliamentary Executive (like India/UK), who holds the real executive authority?", ["The Prime Minister and Council of Ministers responsible to the Legislature", "The Constitutional Monarch/President alone", "The Chief Justice", "State Governors"], "The Prime Minister and Council of Ministers responsible to the Legislature", "Collective responsibility to Lok Sabha (Art 75(3))."),
        (1, "A constitution that requires a special majority and state ratification for amendments (e.g. USA) is classified as:", ["Rigid Constitution", "Flexible Constitution", "Unwritten Constitution", "Conventions only"], "Rigid Constitution", "UK has a flexible constitution; India blends rigid and flexible."),
        (1, "Which Article grants Universal Adult Suffrage (voting right at age 18) in India?", ["Article 326", "Article 324", "Article 352", "Article 368"], "Article 326", "61st Amendment lowered voting age from 21 to 18 under Art 326."),
        (1, "Which electoral system elects India's Lok Sabha MPs?", ["First-Past-The-Post (Single-Member Plurality)", "Proportional Representation List", "Two-Round Runoff", "Cumulative Voting"], "First-Past-The-Post (Single-Member Plurality)", "Candidate with highest votes in a constituency wins."),
        (2, "What is the maximum gap permitted between two sessions of the Indian Parliament?", ["Six months", "Three months", "One year", "Nine months"], "Six months", "Article 85 mandates at least two sessions a year."),
        (2, "In the USA's Presidential system, why are the Executive and Legislature strictly separated?", ["The President is not a member of Congress and has a fixed 4-year term independent of Congressional confidence.", "Congress appoints the President.", "The President can dissolve Congress.", "Cabinet ministers sit in Senate."], "The President is not a member of Congress and has a fixed 4-year term independent of Congressional confidence.", "Checks and balances prevent concentration of power."),
        (3, "Which landmark 1973 Supreme Court ruling established the 'Basic Structure Doctrine' limiting Parliament's amending power?", ["Kesavananda Bharati v. State of Kerala", "Golaknath v. State of Punjab", "Maneka Gandhi v. Union of India", "S.R. Bommai v. Union of India"], "Kesavananda Bharati v. State of Kerala", "13-judge bench held Art 368 cannot destroy the Basic Structure."),
        (3, "What does Public Interest Litigation (PIL) allow in India?", ["Any public-spirited citizen/NGO to approach High Court/Supreme Court on behalf of disadvantaged groups.", "Only government ministers to sue.", "Bypassing criminal trials.", "Parliament to overrule judgments."], "Any public-spirited citizen/NGO to approach High Court/Supreme Court on behalf of disadvantaged groups.", "Relaxed locus standi since late 1970s."),
        (4, "Which Constitutional Amendment granted constitutional status to Panchayati Raj Institutions (11th Schedule)?", ["73rd Constitutional Amendment Act, 1992", "74th Constitutional Amendment Act, 1992", "42nd Amendment", "86th Amendment"], "73rd Constitutional Amendment Act, 1992", "73rd covers rural Panchayats; 74th covers urban Municipalities (12th Schedule)."),
        (4, "What percentage of seats in Panchayati Raj institutions is mandatorily reserved for women under the 73rd Amendment?", ["Not less than one-third (33%)", "10%", "15%", "50% across all states"], "Not less than one-third (33%)", "Article 243D mandates minimum 1/3rd reservation for women."),
        (5, "Which Constitutional provision prohibits discrimination on grounds of religion, race, caste, sex, or place of birth?", ["Article 15", "Article 19", "Article 21", "Article 32"], "Article 15", "Part of Fundamental Right to Equality (Arts 14–18)."),
        (5, "Which phenomenon refers to placing regional/linguistic loyalty above national unity, sometimes demanding secession or son-of-the-soil preference?", ["Regionalism", "Secularism", "Federalism", "Bicameralism"], "Regionalism", "Balanced regional development and cooperative federalism mitigate extremism."),
        (0, "Which country is a classic example of a Totalitarian / Single-Party Authoritarian system vs Liberal Democracy?", ["Totalitarian state concentrates total political, media, and civic control in one party/leader without free opposition.", "Switzerland", "United Kingdom", "Canada"], "Totalitarian state concentrates total political, media, and civic control in one party/leader without free opposition.", "Liberal democracies guarantee civil liberties and multiparty elections."),
    ]
    vsa_specs = [
        (0, "State two differences between a Parliamentary and a Presidential form of government.", "1. Parliamentary has dual executive (nominal/real) with Cabinet responsible to legislature; Presidential has single executive with fixed tenure. 2. Separation vs fusion of powers.", "India/UK vs USA."),
        (1, "Distinguish between First-Past-The-Post and Proportional Representation.", "FPTP awards seat to highest vote-getter in single-member constituency; PR allocates seats in proportion to party vote share.", "FPTP favours stable majorities; PR gives minority representation."),
        (2, "Mention two checks and balances in the US Presidential system.", "1. President can veto bills (Congress can override by 2/3rd). 2. Senate must ratify treaties & judicial/cabinet appointments; Supreme Court exercises Judicial Review.", "Prevents tyranny."),
        (4, "Name the three tiers of Panchayati Raj under the 73rd Amendment.", "1. Gram Panchayat (village level), 2. Panchayat Samiti (block/intermediate level), 3. Zilla Parishad (district level).", "Uniform 3-tier structure for states >20 lakh population."),
        (5, "State two measures to curb the negative role of Caste and Communalism in Indian politics.", "1. Strict enforcement of Representation of the People Act against hate speech/religious appeals. 2. Value-based civic education and equitable socio-economic uplift.", "Safeguards secular democracy."),
    ]
    sa_specs = [
        (0, "Explain why India is described as 'quasi-federal' (federal in structure, unitary in spirit).", "Dual polity, written Constitution, 7th Schedule lists (federal) vs Single citizenship, All-India Services, Art 356 emergency powers, Governor appointment (unitary bias).", "K.C. Wheare's classic formulation."),
        (1, "Contrast Written vs Unwritten Constitutions using India and the UK.", "India's written Constitution is supreme over Parliament with Judicial Review; UK's unwritten constitution rests on statutes, conventions, and Parliamentary Sovereignty.", "Different historical evolutions."),
        (2, "Compare the powers of the Indian Lok Sabha vs the US House of Representatives.", "Both originate money bills; Lok Sabha controls Cabinet survival via No-Confidence Motion; US House shares impeachments/budget without removing President for policy disagreement.", "Reflects Parliamentary vs Presidential logic."),
        (3, "Explain Judicial Review and Judicial Activism with examples from India.", "Judicial Review invalidates unconstitutional laws (e.g. NJAC); Judicial Activism expands rights via PIL (e.g. Vishaka guidelines, clean air under Art 21).", "Balances legislative overreach."),
        (4, "Outline the key features and challenges of Municipal Corporations under the 74th Amendment.", "Elected councillors, Mayor, 12th Schedule (18 urban functions), Ward Committees; challenges include inadequate financial devolution and state control.", "Urban local self-governance."),
        (5, "Analyse how Regionalism can be both constructive (preserving cultural diversity) and destructive (separatism).", "Constructive: linguistic states, regional parties voicing local needs. Destructive: militant insurgency, inter-state water/border hostility.", "Solved via cooperative federalism."),
        (1, "Discuss the merits and demerits of Universal Adult Franchise in a developing democracy.", "Merits: political equality, legitimacy, empowerment of marginalised; Demerits: vulnerability to vote-bank populism if literacy/awareness lag.", "Cornerstone of Indian Constitution."),
    ]
    la_specs = [
        (3, "Evaluate the role of the Supreme Court of India as Guardian of the Constitution and Protector of Fundamental Rights.", "Original/Appellate/Advisory jurisdictions, Writs (Art 32), Basic Structure Doctrine, PIL, independence safeguards (tenure, charged salary).", "8-mark ISC essay."),
        (4, "Critically examine the 73rd and 74th Constitutional Amendments in deepening grassroots democracy in India.", "3-tier Panchayats, Gram Sabha, State Election Commission, State Finance Commission, SC/ST/Women reservation vs bureaucratic dominance and fund crunch.", "8-mark ISC essay."),
        (5, "Discuss the major challenges to Indian Democracy—Casteism, Communalism, and Regionalism—and suggest constitutional remedies.", "Analyse electoral mobilisation, violence/polarisation, uneven growth; cite secularism, Art 14-17, Finance Commission equity, and EC reforms.", "8-mark ISC essay."),
    ]
    build_group_subject("politicalScience.js", "ISC_12_POL_SCI_BANK", chs, mcq_specs, vsa_specs, sa_specs, la_specs)


if __name__ == "__main__":
    build_eng_lang()
    build_eng_lit()
    build_history()
    build_pol_sci()
