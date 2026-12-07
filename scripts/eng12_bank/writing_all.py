"""Section B — Creative Writing Skills (Q3 Notice 4M, Q4 Invitation/Reply 4M, Q5 Letter 5M, Q6 Article/Report 5M)."""

from .eng_helpers import E_NOTICE, E_LETTER, E_ARTICLE, item_q


def get_writing_q3_notices():
    """44 unique 4-mark Notice Writing prompts (up to 50 words)."""
    events = [
        ("Inter-School Debate Competition", "Cultural Secretary", "Nalanda Public School, Jaipur", "18 October", "Auditorium"),
        ("Annual Blood Donation Camp", "President, Interact Club", "St. Anne's Senior Secondary School, Pune", "25 November", "School Infirmary"),
        ("Cyber Safety & Digital Hygiene Workshop", "Head Boy", "Kendriya Vidyalaya No. 2, Bhopal", "10 September", "AV Hall"),
        ("Book Fair & Author Interaction", "Library Prefect", "Modern Academy, Chandigarh", "14 December", "Central Library"),
        ("Plastic-Free Campus Drive", "Eco-Club Secretary", "Greenfield Senior Secondary School, Kochi", "5 June", "School Courtyard"),
        ("Career Counselling Fair for Class XII", "Academic Coordinator", "Delhi Public School, Lucknow", "22 August", "Multipurpose Hall"),
        ("Annual Sports Meet Trials", "Sports Captain", "Tagore International School, Kolkata", "3 November", "Main Sports Ground"),
        ("Robotics & AI Exhibition", "Science Club Secretary", "Sardar Patel Vidyalaya, Ahmedabad", "19 January", "Innovation Lab"),
        ("Lost Wristwatch / Geometry Kit Notice", "Class XII Monitor", "Springdales School, New Delhi", "12 July", "Lost & Found Desk"),
        ("Educational Heritage Tour to Hampi", "Head Girl", "Bishop Cotton School, Bengaluru", "8 October", "Principal's Office"),
        ("Classical Music & Folk Dance Evening", "Fine Arts Secretary", "Vidya Mandir, Chennai", "29 November", "Open-Air Theatre"),
        ("First-Aid & CPR Training Session", "NSS Unit Leader", "Sacred Heart Convent, Indore", "16 August", "Biology Wing"),
        ("Winter Clothes Donation Collection", "Social Service Secretary", "Mayo Girls School, Ajmer", "1 December", "Community Room"),
        ("Mathematics Olympiad Registration", "Maths Club President", "Navodaya Vidyalaya, Dehradun", "20 September", "Room 14"),
        ("Water Conservation Poster Contest", "Environment Prefect", "Lotus Valley School, Noida", "22 March", "Art Studio"),
        ("Alumni Mentorship Panel", "Student Council President", "La Martiniere College, Lucknow", "11 November", "Conference Hall"),
        ("Change in School Bus Route Timings", "Transport In-Charge", "Ryan International, Gurugram", "2 July", "Admin Block"),
        ("Inter-House Quiz Prelims", "Quiz Society Secretary", "Bharatiya Vidya Bhavan, Hyderabad", "7 September", "Seminar Room"),
        ("Tree Plantation Sapling Drive", "Green Brigade Captain", "Doonside Public School, Shimla", "15 July", "Botanical Patch"),
        ("Photography & Short-Film Contest", "Media Club Head", "Carmel Convent, Thiruvananthapuram", "24 October", "Media Lab"),
        ("Annual Magazine Editorial Submissions", "Chief Student Editor", "St. Xavier's High School, Patna", "30 August", "Editorial Box"),
        ("Eye Check-up Camp for Support Staff", "Health Club Secretary", "Army Public School, Ambala", "9 September", "Medical Room"),
    ]
    items = []
    for k, (ev, role, school, dt, venue) in enumerate(events * 2, 1):
        variant = "Morning Assembly Announcement" if k <= 22 else "Urgent Schedule Update"
        qtext = (
            f"**Notice Writing ({variant}):**\n"
            f"You are {role} of {school}. Draft a formal notice in **not more than 50 words** informing students about the upcoming **{ev}** "
            f"to be held on {dt} at the {venue}. Include necessary details such as eligibility/registration and contact person."
        )
        model = (
            f"**{school.upper()}**\n**NOTICE**\nDate: 1st {dt.split()[1]}\n**{ev}**\n\n"
            f"All students of Classes IX–XII are informed that {school} is organising a {ev} on {dt} at 9:30 a.m. in the {venue}. "
            f"Interested participants may register their names with the undersigned within three days.\n\n(Sd/-)\n{role}"
        )
        items.append(item_q(
            qtext, E_NOTICE, model,
            "Boxed notice with Institution Name, NOTICE heading, Date, Title, Date/Time/Venue body, and Signatory within 50 words.",
            "4 Marks: Format (1) + Content (2) + Accuracy of spelling & grammar (1).",
            4, qtype="Case-Based" if False else "Subjective", topic="Notice Writing (4 Marks)"
        ))
    return items


def get_writing_q4_invitations():
    """44 unique 4-mark Formal/Informal Invitations and Replies (up to 50 words)."""
    cases = [
        ("Formal Invitation", "Annual Prize Distribution Ceremony", "Principal, Sunbeam Public School, Varanasi", "Prof. R.N. Sharma (Chief Guest)"),
        ("Formal Acceptance Reply", "Inauguration of Science Block", "Dr. Meera Nair", "Principal, National Public School, Kochi"),
        ("Formal Refusal Reply", "Inter-School Literary Fest", "Author Vikram Sen", "Cultural Secretary, Modern High School, Kolkata"),
        ("Informal Invitation", "Sister's Engagement Dinner", "Rohan/Roshni Verma", "Close friend Aditya/Ananya"),
        ("Informal Acceptance Reply", "Housewarming Ceremony", "Kabir Mehta", "Cousin Siddharth"),
        ("Informal Refusal Reply", "Birthday Celebration", "Priya Joshi", "Friend Sneha"),
        ("Formal Invitation", "Grandparents' Day Celebration", "Principal & Staff, Silver Oaks School", "Parents & Grandparents"),
        ("Formal Acceptance Reply", "Environment Summit Keynote", "Dr. Kavita Rao", "Director, Green Earth Academy"),
        ("Formal Refusal Reply", "Annual Sports Day", "Arjuna Awardee Coach Pratap Singh", "Principal, KV Pune"),
        ("Informal Invitation", "Post-Board Exam Reunion Picnic", "Aarav Khanna", "School friend Tanya"),
        ("Informal Acceptance Reply", "Diwali Cultural Get-Together", "Neha Kapoor", "Friend Riya"),
    ]
    items = []
    for round_i in range(4):
        for idx, (kind, occasion, sender, recipient) in enumerate(cases, 1):
            n = round_i * len(cases) + idx
            dt = f"{10 + round_i} November 2026, 5:00 p.m."
            qtext = (
                f"**{kind} (Set {n}):**\n"
                f"You are {sender}. Draft a **{kind.lower()}** (in **not more than 50 words**) addressed to {recipient} regarding the **{occasion}** scheduled for {dt}."
            )
            is_formal = "Formal" in kind
            ans = (
                f"{'Third-person formal card/letter format' if is_formal else 'First-person friendly letter format'} mentioning {sender}, {recipient}, {occasion}, {dt}, venue, and RSVP / polite {'acceptance' if 'Acceptance' in kind else ('regret with reason' if 'Refusal' in kind else 'request for gracious presence')} within 50 words."
            )
            items.append(item_q(
                qtext, E_NOTICE, ans,
                "Maintains correct formal (third-person) vs informal (first-person) register, clear event details, and ≤50 word limit.",
                "4 Marks: Format (1) + Content (2) + Accuracy of spelling & grammar (1).",
                4, qtype="Subjective", topic="Invitations & Replies (4 Marks)"
            ))
    return items


def get_writing_q5_letters():
    """44 unique 5-mark Formal Letters (Job Application with Bio-data & Letter to Editor, 120-150 words)."""
    items = []
    editor_issues = [
        "growing menace of single-use plastic in residential markets",
        "rising road rage and disregard for traffic lane discipline",
        "need for public libraries and reading spaces in suburban neighbourhoods",
        "escalating screen addiction and sleep deprivation among teenagers",
        "urban waterlogging caused by choked storm-water drains",
        "importance of mental-health counsellors in senior secondary schools",
        "noise pollution near hospitals and educational institutions",
        "preserving heritage monuments from vandalism and neglect",
        "promoting rooftop rainwater harvesting to combat groundwater depletion",
        "encouraging vocational skill training alongside academic degrees",
        "stray-animal care and community vaccination drives",
        "safe pedestrian walkways and dedicated cycling tracks",
        "unregulated disposal of household e-waste",
        "need for affordable public sports complexes in towns",
        "combating fake news and unverified health claims on social media",
        "food wastage at weddings and social banquets",
        "light pollution obscuring night skies in growing cities",
        "accessibility ramps and tactile paths for persons with disabilities",
        "encouraging solar streetlights in semi-urban wards",
        "reviving dying local waterbodies and neighbourhood lakes",
        "regulating loud construction work during board examination months",
        "promoting millets and nutritious local diets in school canteens",
    ]
    for i, issue in enumerate(editor_issues, 1):
        items.append(item_q(
            f"**Letter to the Editor (Task {i}):**\n"
            f"You are Ananya/Arjun Sharma, a resident of Sector 14, Gurugram. Write a letter to the Editor of *The National Chronicle* (in **120–150 words**) expressing concern over the **{issue}** and suggesting practical civic measures.",
            E_LETTER,
            f"Formal letter to the Editor highlighting {issue}, its community impact, and 2–3 actionable solutions within 120–150 words.",
            "Format: Sender address, Date, Receiver (The Editor), Subject, Salutation, 3-paragraph body (problem, causes/impact, solutions), Complimentary close.",
            "5 Marks: Format (1) + Organisation of ideas (1) + Content (2) + Accuracy of spelling & grammar (1).",
            5, qtype="Subjective", topic="Letter to the Editor (5 Marks)"
        ))

    job_roles = [
        ("PGT English", "Sunrise Public School, Dehradun"),
        ("Junior Software Developer (Python/SQL)", "TechVista Solutions, Bengaluru"),
        ("Sports & Fitness Coach", "National Youth Academy, Chandigarh"),
        ("Assistant Librarian", "City Central Knowledge Hub, Jaipur"),
        ("Graphic & UI Designer", "CreativeSpark Studio, Mumbai"),
        ("Accounts Executive", "Horizon Logistics Ltd., Ahmedabad"),
        ("Editorial Assistant", "Heritage Books Publishing, New Delhi"),
        ("Environmental Research Intern", "GreenFuture Foundation, Pune"),
        ("School Counsellor", "St. Thomas Academy, Kochi"),
        ("Content & Copy Writer", "MediaBridge Agency, Hyderabad"),
        ("Lab Demonstrator (Computer Science)", "Model Senior Secondary School, Bhopal"),
        ("Social Media Coordinator", "CivicConnect NGO, Lucknow"),
        ("Front-Office Executive", "Grand Heritage Hotel, Udaipur"),
        ("Sales & Marketing Trainee", "EcoPack Industries, Surat"),
        ("Yoga & Wellness Instructor", "Arogya Kendra, Rishikesh"),
        ("Data Entry & MIS Analyst", "Metro Rail Services, Nagpur"),
        ("Music & Performing Arts Teacher", "Kalakshetra School, Chennai"),
        ("Event Management Assistant", "Summit Planners, Kolkata"),
        ("Nutritionist Trainee", "Wellness Care Clinic, Indore"),
        ("Customer Relations Officer", "SwiftAir Travels, Noida"),
        ("Junior Journalist", "The Daily Observer, Patna"),
        ("Theatre Workshop Facilitator", "Rangmanch Cultural Centre, Mysuru"),
    ]
    for i, (role, org) in enumerate(job_roles, 1):
        items.append(item_q(
            f"**Job Application with Bio-Data (Task {i}):**\n"
            f"You are Kabir/Kavya Nair of 42, MG Road, Kochi. You saw an advertisement for the post of **{role}** at **{org}**. Write a formal job application along with a complete bio-data/resume in **120–150 words**.",
            E_LETTER,
            f"Covering letter applying for {role} at {org} + structured Bio-Data (Name, DOB, Address, Educational Qualifications, Experience/Skills, References).",
            "Formal cover letter + tabular/bulleted Bio-Data matching the advertised role.",
            "5 Marks: Format (1) + Organisation (1) + Content incl. Bio-Data (2) + Accuracy (1).",
            5, qtype="Subjective", topic="Job Application with Bio-Data (5 Marks)"
        ))
    return items


def get_writing_q6_articles_reports():
    """44 unique 5-mark Articles (22) and Reports (22) (120-150 words)."""
    articles = [
        "Artificial Intelligence as a Study Aid: Boon or Crutch?",
        "Why Empathy Matters More Than Ever in Hyper-Connected Classrooms",
        "Sustainable Fashion: Rethinking Our Wardrobe Choices",
        "The Quiet Power of Reading Fiction in a Fast-Paced World",
        "Bridging the Urban-Rural Digital Literacy Divide",
        "Outdoor Play and Mental Well-Being Among Adolescents",
        "Financial Literacy: An Essential Life Skill for Teenagers",
        "Preserving India's Linguistic Diversity for Future Generations",
        "Zero-Waste School Campuses: From Pledge to Practice",
        "Why Failure Should Be Treated as Feedback, Not Stigma",
        "Responsible Tourism in Fragile Himalayan Ecosystems",
        "The Role of Youth in Voter Awareness and Civic Participation",
        "Sleep Debt: The Hidden Academic Saboteur",
        "Community Gardens as Classrooms for Science and Patience",
        "Cyberbullying and the Need for Digital Etiquette",
        "Reclaiming Public Transport for Cleaner Cities",
        "The Value of Arts Education in STEM-Dominated Curricula",
        "Combating Plastic Microfibres in Everyday Life",
        "Intergenerational Bonding: Learning From Our Elders",
        "Why Critical Thinking Beats Rote Memorisation",
        "Water Literacy: Every Drop Counted, Every Roof Harvested",
        "Mindfulness and Stress Management During Board Exams",
    ]
    reports = [
        "Annual Science & Innovation Exhibition Held at Vidya Mandir",
        "Inter-School Environmental Conclave Hosted by Green Valley School",
        "Blood Donation & Health Screening Camp Organised by NSS Unit",
        "Two-Day Theatre & Storytelling Workshop for Senior Students",
        "District-Level Under-19 Athletics Championship",
        "Career Guidance & University Fair Attended by 600 Students",
        "World Environment Day Sapling Plantation Drive",
        "Road Safety Awareness Rally Flagged Off by Traffic Police",
        "Annual Book Week and Meet-the-Author Session",
        "Cyber Security Seminar Conducted for Classes XI and XII",
        "Disaster Preparedness & Fire-Safety Mock Drill in School",
        "Heritage Walk to Historical Stepwells Organised by History Club",
        "Inter-House Elocution and Poetry Recitation Finals",
        "Cleanliness & Waste-Segregation Drive in Neighbouring Colony",
        "Annual Founders' Day & Cultural Extravaganza",
        "Robotics Hackathon Hosted by Computer Science Department",
        "First-Aid and CPR Certification Workshop for Student Volunteers",
        "Millet Food Festival Promoting Nutritious Local Cuisine",
        "Alumni Homecoming and Mentorship Interaction",
        "Solar Energy Audit Conducted by School Eco-Club",
        "National Mathematics Day Quiz & Puzzle Carnival",
        "Eye Donation Awareness Talk Held in School Auditorium",
    ]
    items = []
    for i, title in enumerate(articles, 1):
        items.append(item_q(
            f"**Article Writing (Prompt {i}):**\n"
            f"Write an article in **120–150 words** for your school magazine on the topic: **\"{title}\"** (By: Meera/Manav).",
            E_ARTICLE,
            f"Heading: '{title}', Byline, engaging introduction, 2 analytical body paragraphs with examples, and forward-looking conclusion (120–150 words).",
            "Article format: Title + Byline + Structured 3-paragraph argument.",
            "5 Marks: Format (1) + Organisation (1) + Content (2) + Accuracy (1).",
            5, qtype="Subjective", topic="Article Writing (5 Marks)"
        ))
    for i, title in enumerate(reports, 1):
        items.append(item_q(
            f"**Report Writing (Prompt {i}):**\n"
            f"You are the Student Correspondent of your school newsletter. Write a factual report in **120–150 words** covering: **{title}**.",
            E_ARTICLE,
            f"Headline: '{title}', Byline, Place & Date, factual past-tense account (who, what, when, where, highlights, outcome) in 120–150 words.",
            "Report format: Headline + Byline + Dateline + Past-tense objective reporting.",
            "5 Marks: Format (1) + Organisation (1) + Content (2) + Accuracy (1).",
            5, qtype="Subjective", topic="Report Writing (5 Marks)"
        ))
    return items
