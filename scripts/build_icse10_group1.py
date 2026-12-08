"""Build ICSE Class 10 (2027) Group I Question Banks:
- icse-english-1 (Code 01-1)
- icse-english-2 (Code 01-2: Julius Caesar Acts III-V & Treasure Chest)
- icse-hindi (Code 05: Grammar, Sahitya Sagar & Ekanki Sanchay)
- icse-history-civics (Code 50-1: HCG Paper 1)
- icse-geography (Code 50-2: HCG Paper 2)
"""
from icse10_bank_common import make_mcq, make_vsa, make_case, write_bank_js


def build_eng1():
    ch_g = "Functional Grammar (Tenses, Prepositions, Synthesis & Transformation)"
    ch_c = "Unseen Comprehension & Precis (Summary Writing)"
    ch_l = "Letter Writing (Formal & Informal)"
    ch_n = "Notice and Email Writing"
    ch_comp = "Composition (Descriptive, Narrative, Argumentative, Story & Picture)"

    mcqs, vsa, cases = [], [], []
    subjects_pool = ["Rohan", "Meera", "Ananya", "Vikram", "Kabir", "Sanya", "Arjun", "Priya", "Dev", "Neha", "Aditya", "Kavya", "Siddharth", "Tanvi", "Ishaan", "Riya", "Nikhil", "Pooja", "Aarav", "Diya", "Karan", "Shreya", "Varun", "Nandini", "Harsh", "Kritika", "Pranav", "Aisha", "Manav", "Tanya", "Yash", "Simran", "Om", "Zoya", "Kunal", "Isha", "Gaurav", "Manya", "Raghav", "Sneha"]
    for p in range(40):
        name = subjects_pool[p]
        yr = 2016 + (p % 10)
        mcqs.extend([
            make_mcq(ch_g, f"Choose the correct preposition: {name} insisted ___ checking the laboratory logbook before leaving.", ["on", "for", "at", "with"], "on", "'Insist' takes the preposition 'on' followed by a gerund."),
            make_mcq(ch_g, f"Select the correct tense form ({name}, {yr}): By the time the bell rang, the students ___ their essays.", ["had completed", "have completed", "will complete", "are completing"], "had completed", "Past perfect ('had completed') shows an action finished before another past event."),
            make_mcq(ch_g, f"Transform using 'No sooner... than': As soon as {name} arrived, the assembly began.", [f"No sooner did {name} arrive than the assembly began.", f"No sooner had {name} arrived when the assembly began.", f"No sooner {name} arrived than the assembly began.", f"No sooner did {name} arrived than the assembly began."], f"No sooner did {name} arrive than the assembly began.", "'No sooner did + subject + V1 + than' is the exact ICSE transformation structure."),
            make_mcq(ch_g, f"Rewrite with 'Too... to' removed: The parcel was too heavy for {name} to lift.", [f"The parcel was so heavy that {name} could not lift it.", f"The parcel was so heavy that {name} cannot lift it.", f"The parcel was very heavy for {name} to lift.", f"The parcel is so heavy that {name} could not lift it."], f"The parcel was so heavy that {name} could not lift it.", "Past tense 'was' requires 'could not' in the 'so... that' clause."),
            make_mcq(ch_g, f"Identify the correct question tag: {name} rarely misses morning practice, ___?", ["does he/she", "doesn't he/she", "did he/she", "isn't he/she"], "does he/she", "'Rarely' is semi-negative, so it takes a positive tag ('does')."),
            make_mcq(ch_g, f"Choose the right conditional: If {name} had practised daily, he/she ___ won the inter-school trophy.", ["would have", "will have", "would", "had"], "would have", "Third conditional ('had + V3') pairs with 'would have + V3'."),
            make_mcq(ch_g, f"Convert to passive voice: The committee praised {name}'s science project.", [f"{name}'s science project was praised by the committee.", f"{name}'s science project is praised by the committee.", f"{name}'s science project has been praised by the committee.", f"{name}'s science project had praised by the committee."], f"{name}'s science project was praised by the committee.", "Simple past active converts to 'was/were + V3'."),
            make_mcq(ch_g, f"Choose the correct phrasal verb: In {name}'s neighbourhood ({yr}), the fire brigade was called ___ to control the blaze.", ["in", "off", "out", "over"], "in", "'Call in' means to summon someone for help."),
            make_mcq(ch_g, f"Select the correct indirect speech: {name} said, 'I am preparing for the ICSE board.'", [f"{name} said that they were preparing for the ICSE board.", f"{name} said that they are preparing for the ICSE board.", f"{name} told that they were preparing for the ICSE board.", f"{name} asked that they were preparing for the ICSE board."], f"{name} said that they were preparing for the ICSE board.", "Present continuous shifts to past continuous in reported speech."),
            make_mcq(ch_g, f"Identify the accurate synthesis without 'and/but/so': {name} was tired. {name} finished the painting.", [f"Although {name} was tired, {name} finished the painting.", f"{name} was tired and finished the painting.", f"{name} was tired so finished the painting.", f"Because {name} was tired, {name} finished the painting."], f"Although {name} was tired, {name} finished the painting.", "'Although' joins contrasting clauses cleanly."),
            make_mcq(ch_g, f"Choose the correct comparative form for {name}'s geography report: Few cities in India are as clean as Indore; Indore is ___ most cities.", ["cleaner than", "cleanest of", "more cleaner than", "as clean as"], "cleaner than", "Comparative degree uses 'cleaner than'."),
            make_mcq(ch_g, f"Begin with 'Hardly': Immediately after the train left, {name} reached the platform.", [f"Hardly had the train left when {name} reached the platform.", f"Hardly had the train left than {name} reached the platform.", f"Hardly did the train left when {name} reached the platform.", f"Hardly the train had left when {name} reached the platform."], f"Hardly had the train left when {name} reached the platform.", "'Hardly had' pairs with 'when'."),
            make_mcq(ch_g, f"Pick the correct preposition: The principal congratulated {name} ___ winning the debate.", ["on", "for", "at", "with"], "on", "'Congratulate' always takes the preposition 'on'."),
            make_mcq(ch_g, f"Choose the correct inversion ({name}, {yr}): She did not realise the danger until the storm hit.", [f"Not until the storm hit did she realise the danger.", f"Not until the storm hit she realised the danger.", f"Until the storm hit she did not realise.", f"Not until did the storm hit she realised the danger."], "Not until the storm hit did she realise the danger.", "'Not until...' triggers subject-auxiliary inversion."),
            make_mcq(ch_c, f"In ICSE Paper 1 Precis writing ({name}'s passage #{p+1}), what is the strict prescribed word limit for the summary grid?", ["50 words", "100 words", "150 words", "25 words"], "50 words", "CISCE Paper 1 Q4(b) prescribes a 50-word grid summary."),
        ])
        vsa.extend([
            make_vsa(ch_g, f"Rewrite using 'In spite of': Though {name} faced heavy rain, the trek was completed on schedule.", f"In spite of facing heavy rain, {name} completed the trek on schedule.", "Use 'In spite of + noun/gerund' followed by the main clause."),
            make_vsa(ch_n, f"List the five mandatory format elements of an ICSE Notice Writing task (5 Marks) for {name}'s school event.", "Catchy Heading, Name of Event, Date, Time, and Venue (plus Target Audience/Contact).", "CISCE allocates 1 mark each for Heading, Event Name, Date, Time, and Venue."),
            make_vsa(ch_l, f"State the correct salutation and subscription for a Formal Letter addressed to the Municipal Commissioner by {name}.", "Salutation: 'Dear Sir/Madam,' | Subscription: 'Yours faithfully,' followed by full name.", "CISCE formal letter format requires 'Yours faithfully,' when salutation is 'Dear Sir/Madam,'."),
        ])
        cases.extend([
            make_case(ch_comp, f"Descriptive Composition ({p+1})", f"Write a vivid descriptive composition (300–350 words) on a bustling morning railway station witnessed by {name}, highlighting sensory details of sight, sound, and smell.", [
                {"subId": "(i)", "marks": 4, "questionText": "Outline the opening setting and visual imagery.", "answer": "Establish dawn atmosphere, platform lights, announcements, and vendors."},
                {"subId": "(ii)", "marks": 3, "questionText": "Incorporate auditory and olfactory details.", "answer": "Tea-kettle hiss, train whistles, fresh samosas, wet concrete."},
                {"subId": "(iii)", "marks": 3, "questionText": "Conclude with a reflective personal impression.", "answer": "Contrast the transient crowd with enduring human stories."},
            ]),
            make_case(ch_comp, f"Argumentative Composition ({p+1})", f"'Artificial Intelligence will enhance rather than replace classroom teachers.' Present a balanced ICSE argumentative essay (300–350 words) for or against the motion (Context #{p+1}).", [
                {"subId": "(i)", "marks": 3, "questionText": "State a clear thesis taking one definite stand.", "answer": "Commit unequivocally either FOR or AGAINST the motion."},
                {"subId": "(ii)", "marks": 4, "questionText": "Provide two concrete examples supporting your stand.", "answer": "Cite adaptive tutoring/grading vs empathy and mentorship."},
                {"subId": "(iii)", "marks": 3, "questionText": "Address and rebut one counter-argument.", "answer": "Acknowledge automation limits and reaffirm the thesis."},
            ]),
            make_case(ch_l, f"Formal Letter to Civic Authority ({p+1})", f"Write a formal letter from {name} (Resident, Sector {p+1}) to the Municipal Health Officer requesting urgent fogging and drainage repair to prevent vector-borne diseases.", [
                {"subId": "(i)", "marks": 3, "questionText": "Format: Sender address, date, receiver address, subject, salutation.", "answer": "Accurate CISCE block/traditional layout with 'Yours faithfully,'."},
                {"subId": "(ii)", "marks": 4, "questionText": "Body: State problem, evidence, and specific remedies requested.", "answer": "Waterlogging, mosquito breeding, request weekly fogging and desilting."},
                {"subId": "(iii)", "marks": 3, "questionText": "Tone and formal closure.", "answer": "Courteous, concise civic register."},
            ]),
            make_case(ch_l, f"Informal Letter ({p+1})", f"Write an informal letter from {name} to a cousin advising how to balance board-exam revision with physical fitness and sleep.", [
                {"subId": "(i)", "marks": 3, "questionText": "Format: Sender address, date, 'Dear [Name],', 'Yours lovingly,'.", "answer": "Follows CISCE informal letter layout."},
                {"subId": "(ii)", "marks": 4, "questionText": "Three actionable study-health strategies.", "answer": "Pomodoro blocks, 30-min outdoor sport, 7.5 hours sleep."},
                {"subId": "(iii)", "marks": 3, "questionText": "Warm personal closing.", "answer": "Convey affection and best wishes."},
            ]),
            make_case(ch_n, f"Notice & Email Pair ({p+1})", f"As Cultural Secretary {name}, draft a Notice for an Inter-School Robotics & Science Quiz and an Email inviting a neighbouring Principal to send a two-member team (Event #{p+1}).", [
                {"subId": "(i)", "marks": 5, "questionText": "Draft the Notice with all 5 CISCE marking elements.", "answer": "Heading, Event Title, Date, Time, Venue, Registration deadline."},
                {"subId": "(ii)", "marks": 5, "questionText": "Draft the formal Email with valid address, subject line, and closure.", "answer": "principal@stxaviers.edu, formal invitation, date/time/venue, sign-off."},
            ]),
            make_case(ch_c, f"Comprehension & 50-Word Precis ({p+1})", f"Read the passage on {name}'s Himalayan rainwater-harvesting project (Case #{p+1}): 'Villagers restored stone check-dams across three seasonal streams, recharging springs within two monsoons.' Answer the comprehension and precis tasks.", [
                {"subId": "(i)", "marks": 3, "questionText": "Define 'recharging' and 'seasonal' in context.", "answer": "Recharging: replenishing groundwater; Seasonal: flowing only in monsoon."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain how stone check-dams helped the village.", "answer": "Slowed runoff, increased percolation, revived dry springs."},
                {"subId": "(iii)", "marks": 4, "questionText": "Draft a 50-word grid summary of the conservation impact.", "answer": "Concise 50-word summary covering problem, check-dam intervention, spring revival, and community benefit."},
            ]),
        ])
    write_bank_js("icse10EngLangBank.js", "ICSE_10_ENG_LANG_BANK", mcqs, vsa, cases)


def build_eng2():
    jc3 = "Drama: Julius Caesar (Act III)"
    jc4 = "Drama: Julius Caesar (Act IV)"
    jc5 = "Drama: Julius Caesar (Act V)"
    p1 = "Prose (Treasure Chest): With the Photographer & The Elevator"
    p2 = "Prose (Treasure Chest): The Girl Who Can & The Pedestrian"
    p3 = "Prose (Treasure Chest): The Last Lesson"
    po1 = "Poetry (Treasure Chest): Haunted Houses & The Glove and the Lions"
    po2 = "Poetry (Treasure Chest): When Great Trees Fall & A Considerable Speck"
    po3 = "Poetry (Treasure Chest): The Power of Music"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        mcqs.extend([
            make_mcq(jc3, f"[Paper {idx}] In Julius Caesar Act III Scene 1, who distracts Caesar by presenting a petition for his banished brother Publius Cimber?", ["Metellus Cimber", "Casca", "Trebonius", "Decius Brutus"], "Metellus Cimber", "Metellus Cimber kneels to plead for his brother Publius Cimber."),
            make_mcq(jc3, f"[Paper {idx}] Who strikes the first blow at Julius Caesar in the Capitol in Act III Scene 1?", ["Casca", "Brutus", "Cassius", "Cinna"], "Casca", "Casca cries 'Speak, hands, for me!' and strikes first."),
            make_mcq(jc3, f"[Paper {idx}] In Act III Scene 2, what rhetorical refrain does Mark Antony repeatedly use to undermine Brutus's claim?", ["'Brutus is an honourable man'", "'Ambition should be made of sterner stuff'", "'I come to bury Caesar'", "'Friends, Romans, countrymen'"], "'Brutus is an honourable man'", "Antony repeats 'Brutus is an honourable man' with growing irony."),
            make_mcq(jc3, f"[Paper {idx}] What happens to Cinna the Poet in Act III Scene 3?", ["He is torn apart by the Roman mob despite protesting he is not Cinna the conspirator.", "He escapes to Sardis.", "He joins Octavius's army.", "He delivers Caesar's will."], "He is torn apart by the Roman mob despite protesting he is not Cinna the conspirator.", "The frenzied mob attacks Cinna the Poet simply because he shares a name with the conspirator."),
            make_mcq(jc4, f"[Paper {idx}] In Act IV Scene 3, why does Brutus accuse Cassius in the tent at Sardis?", ["Of having an 'itching palm' and selling offices for gold.", "Of betraying Antony.", "Of fleeing from Philippi.", "Of burning Rome."], "Of having an 'itching palm' and selling offices for gold.", "Brutus condemns Cassius for taking bribes and withholding funds for the legions."),
            make_mcq(jc4, f"[Paper {idx}] Whose ghost appears to Brutus in his tent at Sardis in Act IV Scene 3?", ["Julius Caesar's ghost", "Portia's ghost", "Cassius's ghost", "Pompey's ghost"], "Julius Caesar's ghost", "The Ghost of Caesar warns Brutus: 'Thou shalt see me at Philippi.'"),
            make_mcq(jc5, f"[Paper {idx}] In Act V Scene 3, why does Cassius command Pindarus to kill him?", ["He mistakenly believes Titinius has been captured by enemy horsemen.", "He runs out of supplies.", "Brutus orders him to die.", "Antony captures his sword."], "He mistakenly believes Titinius has been captured by enemy horsemen.", "Pindarus misinterprets Titinius being surrounded by cheering friends as capture."),
            make_mcq(jc5, f"[Paper {idx}] What tribute does Antony pay to Brutus at the end of Act V Scene 5?", ["'This was the noblest Roman of them all.'", "'He was ambitious and cruel.'", "'Let his body lie unburied.'", "'He fought only for envy.'"], "'This was the noblest Roman of them all.'", "Antony acknowledges Brutus alone acted out of honest concern for Rome."),
            make_mcq(p1, f"[Paper {idx}] In Stephen Leacock's 'With the Photographer', why does the narrator finally reject the photograph?", ["The photographer had heavily retouched his eyes, eyebrows, and mouth beyond recognition.", "The print was blurred.", "The studio overcharged him.", "The frame was cracked."], "The photographer had heavily retouched his eyes, eyebrows, and mouth beyond recognition.", "The photographer erased his natural features using 'Delphide' and 'Sulphide'."),
            make_mcq(p1, f"[Paper {idx}] In 'The Elevator' by William Sleator, what is Martin's deepest fear?", ["Being trapped in the narrow, dimly lit apartment elevator with the mysterious fat lady.", "Failing his school exams.", "Moving back to his old house.", "Climbing the stairs with his father."], "Being trapped in the narrow, dimly lit apartment elevator with the mysterious fat lady.", "Martin suffers claustrophobia and dreads the silent fat lady in the elevator."),
            make_mcq(p2, f"[Paper {idx}] In Ama Ata Aidoo's 'The Girl Who Can', what does Nana initially criticize about Adjoa?", ["Her thin legs, which Nana thinks cannot support childbearing.", "Her handwriting.", "Her singing voice.", "Her refusal to cook."], "Her thin legs, which Nana thinks cannot support childbearing.", "Nana laments Adjoa's thin legs until Adjoa wins the district running cup."),
            make_mcq(p2, f"[Paper {idx}] In Ray Bradbury's 'The Pedestrian', why is Leonard Mead arrested by the police car?", ["For walking alone at night simply to see and breathe fresh air in a screen-obsessed city.", "For breaking a shop window.", "For speeding.", "For trespassing."], "For walking alone at night simply to see and breathe fresh air in a screen-obsessed city.", "Walking without a 'viewing screen' is treated as regressive behaviour in AD 2053."),
            make_mcq(p3, f"[Paper {idx}] In Alphonse Daudet's 'The Last Lesson', why is M. Hamel wearing his green coat and frilled shirt?", ["In honour of his final French lesson after Berlin ordered only German to be taught.", "Because it is Prize Day.", "For a wedding.", "To meet the mayor."], "In honour of his final French lesson after Berlin ordered only German to be taught.", "M. Hamel honours forty years of teaching French on his last day."),
            make_mcq(po1, f"[Paper {idx}] In Leigh Hunt's 'The Glove and the Lions', why does Count de Lorge throw the glove in the lady's face?", ["To expose her vanity for risking his life merely to display her power.", "Because the glove was torn.", "Out of fear of the lions.", "To signal King Francis."], "To expose her vanity for risking his life merely to display her power.", "King Francis approves: 'No love, quoth he, but vanity, sets love a task like that.'"),
            make_mcq(po3, f"[Paper {idx}] In Sukumar Ray's 'The Power of Music', how does Bhisma Lochan Sharma's singing finally stop?", ["A billy goat butts him with its horns, giving the world 'the golden gift of silence'.", "He loses his voice.", "Rain floods the stage.", "The police arrest him."], "A billy goat butts him with its horns, giving the world 'the golden gift of silence'.", "The sagacious billy goat charges and silences Bhisma's unbearable singing."),
        ])
        vsa.extend([
            make_vsa(jc4, f"[Paper {idx}] How does Brutus react privately to Portia's death in Act IV Scene 3, and what does this reveal about his Stoicism?", "Brutus conceals his grief before the officers and calmly discusses battle plans, showing Stoic self-control.", "Portia swallowed fire due to Brutus's absence and the growing power of Antony and Octavius."),
            make_vsa(po2, f"[Paper {idx}] In Robert Frost's 'A Considerable Speck', why does the poet spare the microscopic mite on his manuscript?", "Because it displays intelligence and a will to survive ('collectivistic regimenting love' rejected; respects 'mind').", "Frost values any trace of independent mind and agency."),
            make_vsa(po1, f"[Paper {idx}] What central idea does Longfellow convey about 'phantom' guests in 'Haunted Houses'?", "Harmless, quiet memories of departed loved ones linger in houses where they lived and died.", "Longfellow portrays spirits as peaceful reminders of human continuity."),
        ])
        cases.extend([
            make_case(jc3, f"Julius Caesar Act III Extract ({idx})", f"Read the extract from Act III Scene 2: 'Friends, Romans, countrymen, lend me your ears; I come to bury Caesar, not to praise him.' Answer the reference-to-context questions (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Under what conditions did Brutus permit Antony to speak?", "answer": "Not to blame the conspirators, speak all good of Caesar, and speak from the same pulpit after Brutus."},
                {"subId": "(ii)", "marks": 3, "questionText": "How does Antony refute Brutus's charge of ambition?", "answer": "Cites ransoms filling public coffers, weeping for the poor, and thrice refusing the crown at Lupercal."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain the dramatic turning point achieved by Caesar's will.", "answer": "75 drachmas to every citizen and public walks/orchards turn the mob against the conspirators."},
            ]),
            make_case(jc5, f"Julius Caesar Act V Extract ({idx})", f"Read the extract from Act V Scene 5: 'This was the noblest Roman of them all: All the conspirators save only he Did that they did in envy of great Caesar.' (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "How does Brutus meet his end in Scene 5?", "answer": "Strato holds his sword while Brutus runs upon it, declaring Caesar now be still."},
                {"subId": "(ii)", "marks": 3, "questionText": "Contrast Brutus's motive with the other conspirators.", "answer": "Others acted from envy; Brutus acted in 'a general honest thought and common good to all'."},
                {"subId": "(iii)", "marks": 4, "questionText": "What honour does Octavius decree for Brutus?", "answer": "Full soldier's rites and burial from Octavius's own tent."},
            ]),
            make_case(p3, f"The Last Lesson Extract ({idx})", f"Read the extract: 'My friends, said he, I—I— But something choked him. He could not go on. Then he turned to the blackboard and wrote Vive La France!' (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Why were the village elders seated at the back of the classroom?", "answer": "To thank M. Hamel for 40 years of faithful service and show respect for their lost language."},
                {"subId": "(ii)", "marks": 3, "questionText": "What regret does M. Hamel express about Alsace's attitude to learning?", "answer": "Parents sent children to work and he himself gave holidays to go fishing instead of prioritizing French."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain the symbolism of 'Vive La France!' at the end.", "answer": "Affirmation that language preserves cultural identity even under foreign occupation."},
            ]),
            make_case(p2, f"The Girl Who Can Extract ({idx})", f"Read the extract: 'Like all this business to do with my legs. I have always wanted to tell them not to worry.' (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Describe the generational conflict between Nana and Kaya.", "answer": "Nana values traditional childbearing roles while Kaya supports Adjoa's schooling."},
                {"subId": "(ii)", "marks": 3, "questionText": "How does Adjoa's athletic victory change Nana's outlook?", "answer": "Nana carries the gleaming cup on her back and admits thin legs can also be useful."},
                {"subId": "(iii)", "marks": 4, "questionText": "State the central theme of female empowerment in the story.", "answer": "A girl's worth lies in her capability and education, not rigid physical stereotypes."},
            ]),
            make_case(po2, f"When Great Trees Fall Extract ({idx})", f"Read the extract from Maya Angelou's 'When Great Trees Fall': 'When great souls die, the air around us becomes light, rare, sterile.' (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Explain the extended metaphor comparing great souls to great trees.", "answer": "Just as falling giant trees shake rocks and scatter animals, losing great people destabilizes society."},
                {"subId": "(ii)", "marks": 3, "questionText": "Describe the emotional stages of grief depicted in the poem.", "answer": "Shock, breathless silence, painful regret over unsaid words, and eventual healing."},
                {"subId": "(iii)", "marks": 4, "questionText": "What hopeful resolution closes the poem?", "answer": "'They existed. We can be. Be and be better. For they existed.'"},
            ]),
            make_case(po1, f"The Glove and the Lions Extract ({idx})", f"Read the extract: 'King Francis was a hearty king, and loved a royal sport, And one day as his lions fought, sat looking on the court.' (Set {idx}).", [
                {"subId": "(i)", "marks": 3, "questionText": "Describe the ferocity of the lions' combat in the pit.", "answer": "Ramped and roared, 'horrid laughing jaws', bloody foam and sand flying."},
                {"subId": "(ii)", "marks": 3, "questionText": "Why did the lady drop her glove into the arena?", "answer": "To test Count de Lorge's devotion publicly before the king and court."},
                {"subId": "(iii)", "marks": 4, "questionText": "Justify Count de Lorge's action and King Francis's verdict.", "answer": "Throwing the glove back exposes selfish vanity disguised as love; Francis applauds his dignity."},
            ]),
        ])
    write_bank_js("icse10EngLitBank.js", "ICSE_10_ENG_LIT_BANK", mcqs, vsa, cases)


def build_hindi():
    g = "व्याकरण एवं रचना (प्रस्ताव, पत्र, अपठित गद्यांश, मुहावरे, वाक्य परिवर्तन)"
    gadya = "साहित्य सागर — गद्य (बात अठन्नी की, काकी, महायज्ञ का पुरस्कार, नेताजी का चश्मा)"
    padya = "साहित्य सागर — पद्य (साखी, गिरिधर की कुंडलियाँ, स्वर्ग बना सकते हैं, विनय के पद)"
    ekanki = "एकांकी संचय (संस्कार और भावना, बहू की विदा, मातृभूमि का मान, महाभारत की एक साँझ)"

    mcqs, vsa, cases = [], [], []
    names = ["रमेश", "सीता", "गोपाल", "गीता", "मोहन", "राधा", "सुरेश", "कमला", "दिनेश", "अनीता"]
    for p in range(40):
        idx = p + 1
        nm = names[p % len(names)]
        mcqs.extend([
            make_mcq(g, f"[सेट {idx}] 'आँखों का तारा' मुहावरे का सही अर्थ चुनिए ({nm} के प्रसंग में):", ["अत्यंत प्रिय होना", "क्रोधित होना", "भाग जाना", "निराश होना"], "अत्यंत प्रिय होना", "'आँखों का तारा' का अर्थ है बहुत प्यारा या अत्यंत प्रिय।"),
            make_mcq(g, f"[सेट {idx}] 'अमृत' शब्द का सही पर्यायवाची शब्द कौन-सा है?", ["सुधा", "गरल", "अनिल", "पावक"], "सुधा", "सुधा, पीयूष और सोम अमृत के पर्यायवाची हैं।"),
            make_mcq(g, f"[सेट {idx}] 'उत्कर्ष' शब्द का उचित विलोम शब्द क्या है?", ["अपकर्ष", "विकास", "प्रगति", "उदय"], "अपकर्ष", "उत्कर्ष का विलोम अपकर्ष होता है।"),
            make_mcq(g, f"[सेट {idx}] 'जो उपकार को मानता हो' वाक्यांश के लिए एक शब्द चुनिए:", ["कृतज्ञ", "कृतघ्न", "परोपकारी", "आस्तिक"], "कृतज्ञ", "उपकार मानने वाला 'कृतज्ञ' कहलाता है।"),
            make_mcq(g, f"[सेट {idx}] शुद्ध वर्तनी वाला शब्द चुनिए:", ["उज्ज्वल", "उज्वल", "उज्जवल", "उजवल"], "उज्ज्वल", "सही वर्तनी 'उज्ज्वल' (दो आधे ज) है।"),
            make_mcq(g, f"[सेट {idx}] 'सूर्य निकलते ही अंधकार मिट गया' — रचना के आधार पर वाक्य भेद बताइए:", ["सरल वाक्य", "मिश्र वाक्य", "संयुक्त वाक्य", "विस्मयादिबोधक"], "सरल वाक्य", "इसमें एक ही उद्देश्य और एक ही मुख्य क्रिया है।"),
            make_mcq(g, f"[सेट {idx}] 'कमल' शब्द का तद्भव रूप क्या होगा?", ["कँवल", "जलज", "पंकज", "नीरज"], "कँवल", "संस्कृत 'कमल' का तद्भव रूप 'कँवल' है।"),
            make_mcq(g, f"[सेट {idx}] 'अक्ल पर पत्थर पड़ना' मुहावरे का आशय है:", ["बुद्धि भ्रष्ट होना", "चोट लगना", "परिश्रम करना", "विजय पाना"], "बुद्धि भ्रष्ट होना", "संकट में सही निर्णय न ले पाना।"),
            make_mcq(gadya, f"[सेट {idx}] 'बात अठन्नी की' कहानी में रसीला किसके यहाँ नौकर था?", ["बाबू जगतसिंह", "शेख सलीमुद्दीन", "रमजान", "मजिस्ट्रेट"], "बाबू जगतसिंह", "रसीला इंजीनियर बाबू जगतसिंह के यहाँ काम करता था।"),
            make_mcq(gadya, f"[सेट {idx}] 'काकी' कहानी में श्यामू ने पतंग और डोर मँगाने के लिए किसकी जेब से पैसे निकाले?", ["अपने पिता विश्वेश्वर के कोट की जेब से", "भोला की जेब से", "जवाहर भैया से", "दादी के बक्से से"], "अपने पिता विश्वेश्वर के कोट की जेब से", "काकी को आकाश से नीचे लाने हेतु श्यामू ने कोट से अठन्नी निकाली।"),
            make_mcq(gadya, f"[सेट {idx}] 'महायज्ञ का पुरस्कार' में सेठ ने कुत्ते को रोटी क्यों खिलाई?", ["क्योंकि वह भूख से छटपटा रहा था और सेठ में करुणा थी।", "क्योंकि कुत्ता उनका पालतू था।", "क्योंकि धन्ना सेठ ने कहा था।", "क्योंकि रास्ते में और भोजन नहीं था।"], "क्योंकि वह भूख से छटपटा रहा था और सेठ में करुणा थी।", "निःस्वार्थ सेवा ही सच्चा महायज्ञ है।"),
            make_mcq(gadya, f"[सेट {idx}] 'नेताजी का चश्मा' पाठ में कैप्टन कौन था?", ["देशभक्त चश्मा बेचने वाला", "नगरपालिका अध्यक्ष", "एक फौजी अधिकारी", "पानवाला"], "देशभक्त चश्मा बेचने वाला", "मूर्ति पर असली चश्मा लगाकर वह नेताजी के प्रति सम्मान प्रकट करता था।"),
            make_mcq(padya, f"[सेट {idx}] कबीर की 'साखी' में 'गुरु गोविंद दोऊ खड़े' दोहे में गुरु को श्रेष्ठ क्यों बताया गया है?", ["क्योंकि गुरु ने ही गोविंद (ईश्वर) तक पहुँचने का मार्ग दिखाया।", "क्योंकि गुरु धनवान हैं।", "क्योंकि गुरु राजा के मंत्री हैं।", "क्योंकि गुरु आयु में बड़े हैं।"], "क्योंकि गुरु ने ही गोविंद (ईश्वर) तक पहुँचने का मार्ग दिखाया।", "सद्गुरु ईश्वर-प्राप्ति का माध्यम हैं।"),
            make_mcq(padya, f"[सेट {idx}] 'स्वर्ग बना सकते हैं' कविता के रचयिता कौन हैं?", ["रामधारी सिंह 'दिनकर'", "कबीरदास", "तुलसीदास", "गिरिधर कविराय"], "रामधारी सिंह 'दिनकर'", "यह कविता कुरुक्षेत्र से उद्धृत है।"),
            make_mcq(ekanki, f"[सेट {idx}] 'मातृभूमि का मान' एकांकी में बूंदी के नकली किले की रक्षा के लिए किसने प्राण दिए?", ["वीर सिंह (मेवाड़ सेना का हाड़ा सिपाही)", "राणा लाखा", "अभय सिंह", "चारणी"], "वीर सिंह (मेवाड़ सेना का हाड़ा सिपाही)", "हाड़ा वीर सिंह ने अपनी जन्मभूमि बूंदी के सम्मान के लिए बलिदान दिया।"),
        ])
        vsa.extend([
            make_vsa(g, f"[सेट {idx}] वाक्य परिवर्तित कीजिए ({nm}): 'परिश्रमी व्यक्ति अवश्य सफल होता है।' (मिश्र वाक्य में बदलिए)", "जो व्यक्ति परिश्रमी होता है, वह अवश्य सफल होता है।", "प्रधान व आश्रित उपवाक्य ('जो... वह') से मिश्र वाक्य बनता है।"),
            make_vsa(gadya, f"[सेट {idx}] 'नेताजी का चश्मा' के अंत में हालदार साहब की आँखें क्यों भर आईं?", "मूर्ति पर बच्चों द्वारा लगाया गया सरकंडे का चश्मा देखकर उन्हें नई पीढ़ी में देशभक्ति जीवित दिखी।", "सरकंडे का चश्मा बाल-मन की देशभक्ति का प्रतीक है।"),
            make_vsa(ekanki, f"[सेट {idx}] 'बहू की विदा' एकांकी में जीवनलाल का हृदय परिवर्तन कैसे होता है?", "जब उनकी अपनी बेटी गौरी की ससुराल से कम दहेज के कारण विदा नहीं होती, तब उन्हें कमला के प्रति अपने अन्याय का बोध होता है।", "समान परिस्थिति आने पर जीवनलाल को अपनी भूल समझ आती है।"),
        ])
        cases.extend([
            make_case(g, f"निबंध एवं पत्र लेखन (सेट {idx})", f"250 शब्दों में निबंध लिखिए (सेट {idx}): 'स्वच्छ भारत और विद्यार्थी का उत्तरदायित्व' तथा {nm} की ओर से नगर निगम अधिकारी को जल-निकासी सुधार हेतु औपचारिक पत्र लिखिए।", [
                {"subId": "(i)", "marks": 4, "questionText": "निबंध की प्रस्तावना और मुख्य बिंदु लिखिए।", "answer": "स्वच्छता का महत्व, विद्यालय परिसर एवं समाज में छात्रों की भूमिका।"},
                {"subId": "(ii)", "marks": 3, "questionText": "औपचारिक पत्र का प्रारूप लिखिए।", "answer": "प्रेषक पता, दिनांक, सेवा में, विषय, महोदय, भवदीय।"},
                {"subId": "(iii)", "marks": 3, "questionText": "प्रभावी उपसंहार दीजिए।", "answer": "नागरिक कर्तव्य और जन-सहभागिता का संदेश।"},
            ]),
            make_case(gadya, f"साहित्य सागर गद्य — बात अठन्नी की (सेट {idx})", f"अवतरण पढ़िए: 'रसीला के बच्चे बीमार थे और घर से बार-बार चिट्ठी आ रही थी।' (सेट {idx})", [
                {"subId": "(i)", "marks": 3, "questionText": "रसीला की आर्थिक कठिनाई का वर्णन कीजिए।", "answer": "दस रुपये वेतन में घर चलाना कठिन था; बाबू जगतसिंह ने उधार नहीं दिया।"},
                {"subId": "(ii)", "marks": 3, "questionText": "रमजान ने उसकी सहायता कैसे की?", "answer": "रमजान ने अपनी कोठरी से रुपये निकालकर रसीला की मदद की।"},
                {"subId": "(iii)", "marks": 4, "questionText": "कहानी के माध्यम से न्याय-व्यवस्था पर क्या व्यंग्य किया गया है?", "answer": "अठन्नी की हेराफेरी पर 6 माह की कैद, जबकि रिश्वतखोर अधिकारी मुक्त घूमते हैं।"},
            ]),
            make_case(gadya, f"साहित्य सागर गद्य — महायज्ञ का पुरस्कार (सेट {idx})", f"अवतरण पढ़िए: 'कुंदनपुर के धन्ना सेठ महायज्ञ खरीदते थे और सेठानी ने सेठ को उनके पास भेजा।' (सेट {idx})", [
                {"subId": "(i)", "marks": 3, "questionText": "धन्ना सेठ ने किस यज्ञ को खरीदने की बात कही?", "answer": "सेठ द्वारा भूखे कुत्ते को चारों रोटियाँ खिलाने के पुण्य कर्म को।"},
                {"subId": "(ii)", "marks": 3, "questionText": "सेठ ने यज्ञ बेचने से मना क्यों कर दिया?", "answer": "सेठ ने कहा कि जीव-दया कोई व्यापार नहीं, यह उनका कर्तव्य था।"},
                {"subId": "(iii)", "marks": 4, "questionText": "अंत में सेठ को ईश्वर का क्या पुरस्कार मिला?", "answer": "उनके घर के तहखाने में हीरों का भंडार प्रकट हुआ; सच्ची करुणा पुरस्कृत हुई।"},
            ]),
            make_case(padya, f"साहित्य सागर पद्य — साखी एवं कुंडलियाँ (सेट {idx})", f"दोहा पढ़िए: 'ऐसी बानी बोलिए, मन का आपा खोय। औरन को सीतल करै, आपहु सीतल होय।' (सेट {idx})", [
                {"subId": "(i)", "marks": 3, "questionText": "'आपा खोय' का क्या तात्पर्य है?", "answer": "अहंकार और क्रोध का त्याग करना।"},
                {"subId": "(ii)", "marks": 3, "questionText": "मधुर वाणी के दो लाभ लिखिए।", "answer": "सुनने वाले को शांति मिलती है और वक्ता स्वयं भी प्रसन्न रहता है।"},
                {"subId": "(iii)", "marks": 4, "questionText": "गिरिधर की कुंडलियाँ में 'लाठी' के क्या गुण बताए गए हैं?", "answer": "गहरे नाले पार करने, कुत्ते से रक्षा करने और संकट में काम आने का साधन।"},
            ]),
            make_case(ekanki, f"एकांकी संचय — संस्कार और भावना (सेट {idx})", f"अवतरण पढ़िए: 'माँ: अविनाश ने एक बंगाली लड़की से विवाह कर लिया है, मैं उसे कैसे स्वीकार करूँ?' (सेट {idx})", [
                {"subId": "(i)", "marks": 3, "questionText": "माँ की प्रारंभिक सोच कैसी थी?", "answer": "रूढ़िवादी संस्कारों के कारण वे अंतरजातीय/अंतरप्रांतीय विवाह के विरुद्ध थीं।"},
                {"subId": "(ii)", "marks": 3, "questionText": "माँ का मन कैसे बदला?", "answer": "बहू उमा की सेवा, त्याग और अतुल-विवाह के अनुभव से उन्होंने भावना को महत्व दिया।"},
                {"subId": "(iii)", "marks": 4, "questionText": "एकांकी का मूल संदेश स्पष्ट कीजिए।", "answer": "रूढ़ियों से ऊपर उठकर मानवीय भावना और प्रेम को अपनाना चाहिए।"},
            ]),
            make_case(ekanki, f"एकांकी संचय — मातृभूमि का मान (सेट {idx})", f"अवतरण पढ़िए: 'राणा लाखा: जब तक बूंदी पर मेवाड़ का झंडा न फहरे, मैं अन्न-जल ग्रहण नहीं करूँगा।' (सेट {idx})", [
                {"subId": "(i)", "marks": 3, "questionText": "राणा लाखा ने यह प्रतिज्ञा क्यों की?", "answer": "नीमरा के मैदान में बूंदी के राव हेमू से पराजय के अपमान के कारण।"},
                {"subId": "(ii)", "marks": 3, "questionText": "अभय सिंह ने क्या समाधान निकाला?", "answer": "चित्तौड़ के बाहर बूंदी का नकली दुर्ग बनवाकर विजय प्राप्त करने का सुझाव दिया।"},
                {"subId": "(iii)", "marks": 4, "questionText": "वीर सिंह का चरित्र-चित्रण कीजिए।", "answer": "निडर, स्वाभिमानी और मातृभूमि के सम्मान हेतु प्राण न्योछावर करने वाला सच्चा वीर।"},
            ]),
        ])
    write_bank_js("icse10HindiBank.js", "ICSE_10_HINDI_BANK", mcqs, vsa, cases)


def build_hcg1():
    c1 = "The Union Legislature (Lok Sabha & Rajya Sabha)"
    c2 = "The Union Executive (President, Prime Minister & Council of Ministers)"
    c3 = "The Judiciary (Supreme Court, High Courts & Subordinate Courts)"
    h1 = "The Indian National Movement (1857–1917): First War, Early & Assertive Nationalists"
    h2 = "Mass Phase of the National Movement (1915–1947): Gandhi, INA & Independence"
    h3 = "The Contemporary World: First & Second World Wars, Rise of Dictatorships"
    h4 = "United Nations (Agencies & Objectives) and Non-Aligned Movement (NAM)"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        mcqs.extend([
            make_mcq(c1, f"[Set {idx}] What is the minimum quorum required to constitute a sitting of either House of Parliament?", ["One-tenth of the total membership", "One-fourth of the total membership", "One-third of the total membership", "One-half of the total membership"], "One-tenth of the total membership", "Article 100(3) prescribes 1/10th of total strength as quorum."),
            make_mcq(c1, f"[Set {idx}] Which Parliamentary device allows members to raise a matter of urgent public importance without prior notice, suspending normal business?", ["Adjournment Motion", "Question Hour", "No-Confidence Motion", "Censure Motion"], "Adjournment Motion", "An Adjournment Motion interrupts normal business for an urgent public issue."),
            make_mcq(c1, f"[Set {idx}] How many members can the President nominate to the Rajya Sabha from fields of literature, science, art, and social service?", ["12", "2", "10", "14"], "12", "Article 80 provides for 12 nominated members in Rajya Sabha."),
            make_mcq(c2, f"[Set {idx}] Under which Article can the President of India declare a National Emergency due to war, external aggression, or armed rebellion?", ["Article 352", "Article 356", "Article 360", "Article 368"], "Article 352", "Article 352 covers National Emergency; 356 covers President's Rule; 360 Financial Emergency."),
            make_mcq(c2, f"[Set {idx}] Who presides over the meetings of the Union Cabinet and acts as chief advisor to the President?", ["The Prime Minister", "The Speaker of Lok Sabha", "The Vice President", "The Chief Justice of India"], "The Prime Minister", "Article 74–75 establishes the PM as head of the Council of Ministers."),
            make_mcq(c3, f"[Set {idx}] Which writ is issued by the Supreme Court or High Court to compel a public official to perform a legal duty?", ["Mandamus", "Habeas Corpus", "Certiorari", "Quo Warranto"], "Mandamus", "'Mandamus' literally means 'we command'."),
            make_mcq(c3, f"[Set {idx}] What is the retirement age of a Supreme Court Judge in India?", ["65 years", "62 years", "60 years", "70 years"], "65 years", "Supreme Court judges retire at 65 years; High Court judges at 62 years."),
            make_mcq(h1, f"[Set {idx}] Which Viceroy introduced the Subsidiary Alliance system, forcing Indian rulers to maintain British troops?", ["Lord Wellesley", "Lord Dalhousie", "Lord Canning", "Lord Curzon"], "Lord Wellesley", "Lord Wellesley introduced Subsidiary Alliance (1798)."),
            make_mcq(h1, f"[Set {idx}] Who founded the Servants of India Society in 1905 and was a leading Early Nationalist?", ["Gopal Krishna Gokhale", "Bal Gangadhar Tilak", "Lala Lajpat Rai", "Dadabhai Naoroji"], "Gopal Krishna Gokhale", "Gokhale founded the Servants of India Society in Pune in 1905."),
            make_mcq(h1, f"[Set {idx}] Who presided over the historic 1916 Lucknow Session that saw the Lucknow Pact between Congress and Muslim League?", ["Ambica Charan Mazumdar", "Annie Besant", "Surendranath Banerjee", "Motilal Nehru"], "Ambica Charan Mazumdar", "A.C. Mazumdar presided over the 1916 Lucknow Congress."),
            make_mcq(h2, f"[Set {idx}] Which event in February 1922 led Mahatma Gandhi to suspend the Non-Cooperation Movement?", ["Chauri Chaura Incident", "Jallianwala Bagh Massacre", "Kakori Conspiracy", "Dandi March"], "Chauri Chaura Incident", "Violence at Chauri Chaura (Gorakhpur) led Gandhi to halt NCM."),
            make_mcq(h2, f"[Set {idx}] In which year did Subhas Chandra Bose establish the Forward Bloc?", ["1939", "1942", "1938", "1943"], "1939", "Bose founded Forward Bloc in May 1939 after Tripuri Congress."),
            make_mcq(h3, f"[Set {idx}] Which treaty placed full 'war guilt' and heavy reparations on Germany in 1919?", ["Treaty of Versailles", "Treaty of Brest-Litovsk", "Treaty of Sevres", "Treaty of Trianon"], "Treaty of Versailles", "The Treaty of Versailles (June 28, 1919) imposed harsh terms on Germany."),
            make_mcq(h3, f"[Set {idx}] Which immediate event triggered the outbreak of the Second World War on 1 September 1939?", ["Germany's invasion of Poland", "Attack on Pearl Harbor", "Invasion of Manchuria", "Anschluss with Austria"], "Germany's invasion of Poland", "Hitler invaded Poland on 1 Sept 1939, prompting Britain and France to declare war."),
            make_mcq(h4, f"[Set {idx}] Where is the permanent headquarters of the International Court of Justice (ICJ)?", ["The Hague (Netherlands)", "Geneva (Switzerland)", "New York (USA)", "Vienna (Austria)"], "The Hague (Netherlands)", "ICJ sits at the Peace Palace in The Hague."),
        ])
        vsa.extend([
            make_vsa(c1, f"[Set {idx}] State two exclusive powers of the Lok Sabha that the Rajya Sabha does not enjoy.", "1. Money Bills can only be introduced in Lok Sabha. 2. A No-Confidence Motion against the Council of Ministers can only be passed in Lok Sabha.", "Articles 75(3) and 110 establish Lok Sabha supremacy on confidence and money bills."),
            make_vsa(h2, f"[Set {idx}] Mention any two objectives of the Indian National Army (INA) under Netaji Subhas Chandra Bose.", "1. Armed struggle to liberate India from British rule. 2. Mobilising overseas Indians ('Total Mobilisation') and forming the Provisional Government of Free India.", "INA fought under slogans 'Delhi Chalo' and 'Jai Hind'."),
            make_vsa(h4, f"[Set {idx}] Name any two founding architects of the Non-Aligned Movement (NAM) and state one objective.", "Founders: Jawaharlal Nehru (India), Josip Broz Tito (Yugoslavia), Gamal Abdel Nasser (Egypt). Objective: Maintain independence from Cold War military blocs.", "NAM promoted peaceful coexistence (Panchsheel) and anti-colonialism."),
        ])
        cases.extend([
            make_case(c1, f"Union Legislature Structure ({idx})", f"With reference to the Parliament of India (Case {idx}), answer the following structured questions on Lok Sabha and Rajya Sabha:", [
                {"subId": "(i)", "marks": 3, "questionText": "Compare the term and composition of Lok Sabha vs Rajya Sabha.", "answer": "Lok Sabha: 5-year term, max 550 members, directly elected. Rajya Sabha: permanent House (1/3rd retire every 2 years), max 250 members."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain the Speaker's role in maintaining order and certifying Money Bills.", "answer": "Speaker presides, decides disqualification under Anti-Defection Law, and certifies Money Bills (final decision)."},
                {"subId": "(iii)", "marks": 4, "questionText": "Describe how Parliament exercises financial control over the Executive.", "answer": "Annual Budget passage, Consolidated Fund authorization, Cut Motions, and Public Accounts Committee."},
            ]),
            make_case(c2, f"President & Prime Minister ({idx})", f"With reference to the Union Executive under the Constitution of India (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "Explain why the President is elected indirectly by an Electoral College.", "answer": "To keep the nominal head above partisan mass politics while representing both Union and States."},
                {"subId": "(ii)", "marks": 3, "questionText": "State three legislative powers of the President.", "answer": "Summoning/proroguing Parliament, addressing joint sessions, assenting to bills and issuing Ordinances (Art 123)."},
                {"subId": "(iii)", "marks": 4, "questionText": "Discuss the Prime Minister's position inside the Cabinet and in Parliament.", "answer": "Keystone of Cabinet arch: allocates portfolios, chairs Cabinet, advises dissolution of Lok Sabha, principal spokesperson."},
            ]),
            make_case(c3, f"Supreme Court & High Courts ({idx})", f"With reference to India's Integrated Single Judiciary (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "Define Original Jurisdiction of the Supreme Court with two examples.", "answer": "Disputes between Centre and States, or between two or more States, and enforcement of Fundamental Rights (Art 32)."},
                {"subId": "(ii)", "marks": 3, "questionText": "What is meant by Judicial Review and Court of Record?", "answer": "Judicial Review strikes down unconstitutional laws; Court of Record preserves judgments as binding precedents and punishes contempt."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain the significance of Lok Adalats in reducing judicial backlog.", "answer": "Quick, inexpensive, amicable settlement without court fees; award has force of civil court decree."},
            ]),
            make_case(h1, f"1857 Revolt & Early Nationalism ({idx})", f"With reference to the First War of Independence (1857) and Early Nationalists (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "State three political causes of the 1857 Revolt.", "answer": "Doctrine of Lapse (Dalhousie), Annexation of Awadh, disrespect shown to Bahadur Shah Zafar."},
                {"subId": "(ii)", "marks": 3, "questionText": "Mention three administrative changes under the Government of India Act 1858.", "answer": "End of East India Company rule, Crown governance via Viceroy, Secretary of State for India."},
                {"subId": "(iii)", "marks": 4, "questionText": "Contrast the methods of Early Nationalists vs Assertive Nationalists.", "answer": "Early: 3 Ps (Petitions, Prayers, Protests), constitutionalism. Assertive: Swadeshi, Boycott, National Education, passive resistance."},
            ]),
            make_case(h2, f"Gandhian Mass Movements & Independence ({idx})", f"With reference to the Civil Disobedience Movement, Quit India, and Mountbatten Plan (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "Why was Salt chosen as the symbol for Dandi March (1930)?", "answer": "Salt was an essential item taxed by British monopoly, uniting rich and poor across communities."},
                {"subId": "(ii)", "marks": 3, "questionText": "State three clauses of the Indian Independence Act 1947.", "answer": "Partition into India and Pakistan, end of British paramountcy over princely states, Constituent Assemblies empowered."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain the significance of the Quit India Movement (1942).", "answer": "Demonstrated nationwide readiness ('Do or Die') making continued British rule untenable."},
            ]),
            make_case(h3, f"World Wars & United Nations ({idx})", f"With reference to the Rise of Fascism/Nazism and the United Nations (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "State three causes for the rise of Nazism in Germany.", "answer": "Humiliation of Versailles Treaty, Great Depression unemployment, weakness of Weimar Republic."},
                {"subId": "(ii)", "marks": 3, "questionText": "State the composition and veto power of the UN Security Council.", "answer": "15 members: 5 permanent (USA, UK, France, Russia, China) with veto + 10 non-permanent elected for 2 years."},
                {"subId": "(iii)", "marks": 4, "questionText": "Describe the major functions of UNESCO and WHO.", "answer": "UNESCO: education, science, heritage preservation. WHO: disease eradication, vaccination, global public health standards."},
            ]),
        ])
    write_bank_js("icse10Hcg1Bank.js", "ICSE_10_HCG1_BANK", mcqs, vsa, cases)


def build_hcg2():
    topo = "Interpretation of Topographical Maps (Grid Reference, Scale, Contours, Drainage)"
    ind = "Map of India (Mountains, Rivers, Soils, Winds, Cities & Minerals)"
    cli = "Climate of India (Monsoons & Seasons)"
    soil = "Soil Resources and Natural Vegetation of India"
    wat = "Water Resources and Irrigation"
    min = "Mineral & Energy Resources (Conventional & Non-Conventional)"
    agr = "Agriculture in India (Food Crops & Cash Crops)"
    indus = "Manufacturing Industries (Agro-Based & Mineral-Based)"
    tr = "Transport and Waste Management"

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        easting = 24 + (p % 10)
        northing = 12 + (p % 8)
        mcqs.extend([
            make_mcq(topo, f"[Set {idx}] On a 1:50,000 Survey of India Toposheet, what ground distance does 2 cm on the map represent?", ["1 km", "2 km", "500 m", "5 km"], "1 km", "1:50,000 means 2 cm = 1 km."),
            make_mcq(topo, f"[Set {idx}] What does a red broken line on a Survey of India topographical map signify?", ["Cart track", "Metalled road", "Perennial stream", "Railway line"], "Cart track", "Red double broken/single red broken line represents unmetalled/cart tracks; check legend."),
            make_mcq(topo, f"[Set {idx}] In grid square {easting}{northing}, closely spaced contour lines indicate what type of slope?", ["Steep slope", "Gentle slope", "Flat plain", "Floodplain"], "Steep slope", "Closely packed contours denote a steep gradient."),
            make_mcq(ind, f"[Set {idx}] Which river originates near Mahabaleshwar and flows eastward into the Bay of Bengal?", ["Krishna", "Narmada", "Tapi", "Mahi"], "Krishna", "Krishna rises near Mahabaleshwar; Narmada & Tapi flow westward."),
            make_mcq(cli, f"[Set {idx}] What local hot, dry winds blow over Northern Plains during May–June?", ["Loo", "Kalbaisakhi", "Mango Showers", "Cherry Blossoms"], "Loo", "Loo are hot dry summer winds in NW India."),
            make_mcq(cli, f"[Set {idx}] Which coast of India receives maximum rainfall from the retreating North-East Monsoon in Oct–Nov?", ["Coromandel Coast (Tamil Nadu)", "Malabar Coast", "Konkan Coast", "Gujarat Coast"], "Coromandel Coast (Tamil Nadu)", "NE winds pick up moisture over Bay of Bengal and rain over Tamil Nadu."),
            make_mcq(soil, f"[Set {idx}] Which soil is formed by weathering of Deccan Trap basalt and exhibits self-ploughing cracks when dry?", ["Black Soil (Regur)", "Alluvial Soil", "Laterite Soil", "Red Soil"], "Black Soil (Regur)", "Black cotton soil retains moisture and cracks when dry."),
            make_mcq(soil, f"[Set {idx}] Pneumatophores (breathing roots) are a characteristic feature of which forest type?", ["Littoral / Mangrove Forests", "Tropical Evergreen Forests", "Thorn Forests", "Montane Forests"], "Littoral / Mangrove Forests", "Sundari trees in tidal deltas develop stilt and breathing roots."),
            make_mcq(wat, f"[Set {idx}] Why is Tank Irrigation most prevalent in Peninsular India?", ["Hard rocky terrain prevents easy canal digging and natural depressions collect rainwater.", "Perennial snow-fed rivers abound.", "High water table in alluvial plains.", "Zero evaporation loss."], "Hard rocky terrain prevents easy canal digging and natural depressions collect rainwater.", "Impervious crystalline rocks reduce percolation."),
            make_mcq(min, f"[Set {idx}] Which is the oldest and largest coal-producing field in India (Jharkhand)?", ["Jharia", "Neyveli", "Singareni", "Makum"], "Jharia", "Jharia produces prime coking coal; Raniganj is oldest, Jharia largest."),
            make_mcq(min, f"[Set {idx}] Digboi in Assam is historically famous for which mineral resource?", ["Petroleum (Oldest oilfield in India)", "Bauxite", "Manganese", "Copper"], "Petroleum (Oldest oilfield in India)", "Digboi oilfield began production in the late 19th century."),
            make_mcq(agr, f"[Set {idx}] Which method of rice cultivation involves transplanting healthy seedlings into puddled fields?", ["Transplantation method", "Broadcasting method", "Drilling method", "Ratooning"], "Transplantation method", "Transplantation gives higher yields and saves seeds."),
            make_mcq(agr, f"[Set {idx}] 'Retting' is a microbiological process associated with the preparation of which crop?", ["Jute", "Tea", "Coffee", "Sugarcane"], "Jute", "Jute stalks are steeped in soft water for retting to separate fibre."),
            make_mcq(indus, f"[Set {idx}] Which integrated steel plant was set up in Odisha with German technical collaboration?", ["Rourkela Steel Plant", "Bhilai Steel Plant", "Durgapur Steel Plant", "Bokaro Steel Plant"], "Rourkela Steel Plant", "Rourkela (German), Bhilai & Bokaro (USSR), Durgapur (UK)."),
            make_mcq(tr, f"[Set {idx}] Which highway project connects Delhi, Mumbai, Chennai, and Kolkata?", ["Golden Quadrilateral", "North-South Corridor", "East-West Corridor", "Konkan Railway"], "Golden Quadrilateral", "The 5,846 km Golden Quadrilateral links the four metro cities."),
        ])
        vsa.extend([
            make_vsa(topo, f"[Set {idx}] Distinguish between 'Trellis' and 'Dendritic' drainage patterns seen on Toposheets.", "Dendritic resembles tree branches (uniform rock); Trellis shows tributaries joining main stream at right angles (alternating hard/soft rock).", "Drainage patterns reflect underlying lithology and slope."),
            make_vsa(soil, f"[Set {idx}] Give two reasons why Laterite soil is infertile yet useful for construction.", "Infertile due to intense leaching of silica/bases by heavy rain; hardens on exposure to air, making durable bricks.", "Found in Western Ghats and Eastern Ghats."),
            make_vsa(tr, f"[Set {idx}] Explain the difference between Composting and Sanitary Landfill in waste management.", "Composting aerobically decomposes biodegradable organic waste into humus; Sanitary Landfill compacts and covers non-recyclable waste in lined pits to prevent leachate contamination.", "Segregation at source enables safe composting."),
        ])
        cases.extend([
            make_case(topo, f"Toposheet G43S7 / G43S10 Analysis ({idx})", f"With reference to Survey of India Topographical Map Sheet (Grid {easting}{northing}, Scale 1:50,000, Case {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "Explain how to read a 6-figure grid reference for a Temple symbol.", "answer": "Divide easting and northing 2 cm squares into 10ths; read easting (3 digits) then northing (3 digits)."},
                {"subId": "(ii)", "marks": 3, "questionText": "Identify two natural features and two man-made features on a typical sheet.", "answer": "Natural: perennial river, contour hill, open scrub. Man-made: metalled road, lined perennial well, temple/post office."},
                {"subId": "(iii)", "marks": 4, "questionText": "How do you infer seasonal rainfall and chief occupation from the map?", "answer": "Dry streams/tanks + cart tracks indicate seasonal rainfall; yellow wash indicates cultivation/agriculture."},
            ]),
            make_case(cli, f"Indian Monsoon & Climate Data ({idx})", f"Analyze the climatic conditions of India's Western vs Eastern coast (Case {idx}):", [
                {"subId": "(i)", "marks": 3, "questionText": "Why does Mumbai receive heavy rain in July while Pune stays relatively dry?", "answer": "Mumbai lies on the windward side of Western Ghats; Pune lies in the rain-shadow leeward zone."},
                {"subId": "(ii)", "marks": 3, "questionText": "State the role of Western Disturbances in winter.", "answer": "Bring winter rainfall to Punjab/Haryana plains (benefiting Rabi wheat) and snowfall to Himalayas."},
                {"subId": "(iii)", "marks": 4, "questionText": "Why does Thar Desert remain arid despite SW Monsoon proximity?", "answer": "Aravalli range lies parallel to Arabian Sea branch, offering no orographic barrier."},
            ]),
            make_case(wat, f"Water Conservation & Irrigation ({idx})", f"With reference to Water Resources and Rainwater Harvesting in India (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "Give three reasons why modern irrigation is indispensable for Indian agriculture.", "answer": "Uncertainty of monsoon, uneven spatial distribution, and high water demand of HYV crops like rice/wheat."},
                {"subId": "(ii)", "marks": 3, "questionText": "Compare Drip Irrigation and Sprinkler Irrigation.", "answer": "Drip delivers water drop-by-drop to roots (minimal evaporation); Sprinkler sprays water like rain on undulating terrain."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain rooftop rainwater harvesting and recharge pits.", "answer": "Catchment roof -> PVC pipe -> first-flush filter -> storage/percolation pit to raise groundwater table."},
            ]),
            make_case(agr, f"Indian Agriculture: Tea, Cotton & Sugarcane ({idx})", f"With reference to Cash Crops in India (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "State climatic and soil needs for Cotton cultivation.", "answer": "21°C–30°C, 200 frost-free days, 50–100 cm rain, Black Regur soil."},
                {"subId": "(ii)", "marks": 3, "questionText": "Why is Tea grown on hill slopes in Assam and Darjeeling?", "answer": "Requires well-drained slopes so stagnant water does not rot roots, plus 150–250 cm rain and shade trees."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain 'Ratooning' in Sugarcane and why sugar mills are shifting to South India.", "answer": "Ratooning grows new cane from stubble; South India offers frost-free maritime climate, higher sucrose content, and cooperative mills."},
            ]),
            make_case(indus, f"Mineral & Agro-Based Industries ({idx})", f"With reference to India's Iron-Steel and Cotton Textile Industries (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "Why are major steel plants concentrated in the Chota Nagpur Plateau?", "answer": "Proximity to iron ore (Singhbhum/Keonjhar), coking coal (Jharia), limestone, and cheap power/labour."},
                {"subId": "(ii)", "marks": 3, "questionText": "Explain why Mumbai and Ahmedabad became leading cotton textile centres.", "answer": "Humid climate prevents thread snapping, black cotton hinterland, port access, and banking/transport."},
                {"subId": "(iii)", "marks": 4, "questionText": "Compare Petrochemical and Electronics industries in India's growth.", "answer": "Petrochemicals supply synthetic fibres/plastics; Bengaluru/Hyderabad electronics drive IT hardware & space tech."},
            ]),
            make_case(tr, f"Transport & Waste Management ({idx})", f"With reference to Transport Networks and Sustainable Waste Management (Case {idx}), answer:", [
                {"subId": "(i)", "marks": 3, "questionText": "Compare advantages of Roadways over Railways in hilly regions.", "answer": "Door-to-door service, negotiable steep gradients and sharp curves, lower initial capital."},
                {"subId": "(ii)", "marks": 3, "questionText": "Why is Inland Water Transport underutilised in Peninsular India?", "answer": "Seasonal river flow, waterfalls/rapids, and silting."},
                {"subId": "(iii)", "marks": 4, "questionText": "Explain the 3Rs (Reduce, Reuse, Recycle) with e-waste and biomedical waste examples.", "answer": "Reduce packaging, reuse glass/containers, recycle e-waste metals safely; incinerate infectious biomedical waste."},
            ]),
        ])
    write_bank_js("icse10Hcg2Bank.js", "ICSE_10_HCG2_BANK", mcqs, vsa, cases)


if __name__ == "__main__":
    build_eng1()
    build_eng2()
    build_hindi()
    build_hcg1()
    build_hcg2()
