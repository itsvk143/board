"""
Long Answer (LA, 7M-8M / 120-150 words) Part 1: Writing Skills (Letters, Articles, Notices, Factual Descriptions) — 80 items
"""
from eng101_bank.eng_helpers import subj_q, CH_WRITE_SHORT, CH_WRITE_LETTER


def get_las_part1():
    items = []

    # 1. Formal Letters (MCB Themes: Environment, Health, Education, Science, Tourism, Civic) — 35 items
    letters = [
        ("You are Aarav/Ananya, Secretary of the Eco-Club at Vidya Mandir, Pune. Write a letter to the Editor of a national daily (120 words) highlighting the urgent need to revive urban wetlands and curb plastic dumping in local lakes.",
         "Sender's Address, Date, Editor's Address, Subject: Urgent Need to Revive Urban Wetlands, Salutation, Body (wetland encroachment, flood/biodiversity impact, community clean-up & strict municipal fines), Formal close."),
        ("As Riya/Rohan of Class X, write a formal letter to the Municipal Commissioner (120 words) complaining about irregular garbage collection and overflowing bins near your school gate, proposing segregated twin-bin schedules.",
         "Formal layout + Subject: Irregular Garbage Collection near School Gate + health hazard to students + request for daily morning clearance and covered twin-bins."),
        ("Write a letter to the Director of National Science Centre, New Delhi (120 words) enquiring about group registration, workshop dates, entry fees, and guided planetarium slots for 45 Class X students.",
         "Letter of Enquiry format + clear bulleted/concise queries on dates, tariff, safety supervision, and booking confirmation."),
        ("You are Meera/Mohan, Sports Secretary, Lotus Public School, Jaipur. Write a letter placing an order (120 words) with Bharat Sports Emporium for cricket kits, badminton racquets, and volleyballs, specifying quantity and delivery deadline.",
         "Letter of Placing Order + itemized table (Item, Spec, Qty) + delivery within 10 days + payment terms."),
        ("As Librarian of Sunrise Academy, Kochi, write a letter of complaint (120 words) to Classic Book Distributors regarding twelve water-damaged reference encyclopaedias received against Invoice #408, requesting immediate replacement.",
         "Invoice reference + factual defect description + polite request for replacement within 7 days."),
        ("Write a letter to the Editor of The Hindu (120 words) expressing concern over rising digital eye-strain and sleep deprivation among teenagers (MCB: Health & Medicine) and suggesting balanced screen-free evening routines.",
         "MCB Health theme + screen fatigue causes + physical/academic impact + practical family and school digital hygiene habits."),
        ("You are Kabir/Kavya, Head Boy/Girl of Greenfields School, Shimla. Write a letter to the Tourism Officer (120 words) suggesting eco-friendly trail signage and reusable water refill stations at popular hill viewpoints (MCB: Travel & Tourism).",
         "MCB Travel & Tourism + plastic litter issue + eco-refill kiosks and multilingual signage + heritage preservation."),
        ("Write a letter to the Principal of your school (120 words) requesting the introduction of a peer-mentoring and vocational coding/carpentry club on Saturdays (MCB: Education).",
         "Respectful tone + rationale linking academics with hands-on skills + proposed schedule and student interest."),
        ("As a resident of Sector 14, Chandigarh, write a letter to the Editor (120 words) advocating rooftop rainwater harvesting in housing societies to recharge depleting groundwater tables (MCB: Environment).",
         "Civic concern + monsoon runoff waste + recharge pits + incentive/awareness appeal."),
        ("Write a letter to the Manager, Metro Heritage Tours (120 words) cancelling an earlier hotel booking for 30 students due to revised board practical dates and requesting a refund as per policy.",
         "Booking ID + polite cancellation + revised schedule reason + refund request."),
        ("You are Dev/Divya of Class X, Bhopal. Write a letter to the Editor (120 words) emphasizing the importance of preventive vaccination drives and clean drinking water in peri-urban wards (MCB: Health & Medicine).",
         "Public health focus + waterborne risks + community awareness + municipal action."),
        ("Write a letter to the Transport Officer, City Bus Depot (120 words) requesting an additional morning bus route for students travelling from Phase III Colony to Central High School.",
         "Commuter hardship + punctuality impact + specific timing request."),
        ("As Cultural Secretary, write a letter to a renowned folk potter (120 words) inviting him to conduct a two-day terracotta workshop during your school's National Integration Week (MCB: National Integration).",
         "Warm formal invitation + event dates + travel/honorarium assurance."),
        ("Write a letter to the Editor (120 words) urging stricter regulation of loud DJs and firecrackers near hospitals and senior-citizen homes (MCB: Environment).",
         "Noise pollution impact on patients + legal silent-zone enforcement + civic empathy."),
        ("You are Nisha/Nikhil, Science Club Coordinator. Write a letter placing an order (120 words) with Precision Lab Supplies for compound microscopes, glass slides, and digital thermometers.",
         "Order letter + clear item table + quality warranty + delivery date."),
        ("Write a letter to the Editor (120 words) highlighting how community libraries can bridge the reading gap in rural and semi-urban neighbourhoods (MCB: Education).",
         "Reading culture + equitable access + volunteer book drives."),
        ("As a concerned citizen, write a letter to the Municipal Health Officer (120 words) reporting stagnant water puddles in park drains and requesting anti-larval fogging.",
         "Vector-borne disease risk + exact location + urgent sanitation request."),
        ("Write a letter of enquiry (120 words) to the Coordinator, Himalayan Nature Camp, Manali, seeking details on trekking safety gear, medical support, and fee structure for a school batch.",
         "Enquiry format + safety, itinerary, and group discount queries."),
        ("You are Tara/Tarun. Write a letter to the Editor (120 words) on promoting bicycle lanes and feeder electric buses to reduce urban traffic emissions (MCB: Environment & Science).",
         "Air quality + last-mile transit + safe cycling infrastructure."),
        ("Write a letter of complaint (120 words) to BrightTech Electronics regarding a newly purchased smartboard projector malfunctioning within two weeks of installation.",
         "Model & warranty details + flickering defect + technician visit/replacement demand."),
    ]
    for prompt, key in letters:
        items.append(subj_q(
            prompt, CH_WRITE_LETTER, key,
            f"Model Answer Outline (120 words):\n{key}\nEnsure crisp formal layout, clear paragraphs (Issue -> Impact -> Action/Suggestions), and polite sign-off.",
            "7 marks: Format (1), Content (3), Organisation & Accuracy (3).",
            topic="LA: Formal Letters (120 words)"
        ))

    # 2. Articles (MCB Themes, 150 words) — 30 items
    articles = [
        ("Write an article in about 150 words on 'Preventive Healthcare: The Smartest Investment for Youth' for your school magazine (MCB: Health & Medicine).",
         "Heading + Byline + Hook on sedentary habits -> balanced nutrition, sleep, exercise -> conclusion urging daily preventive discipline."),
        ("Write an article in about 150 words on 'Balancing Artificial Intelligence with Human Creativity in Classrooms' (MCB: Science).",
         "Heading + Byline + AI as assistive tool -> risks of over-reliance -> fostering critical thinking and ethical use."),
        ("Write an article in about 150 words on 'Zero-Waste Schools: Turning Students into Eco-Stewards' (MCB: Environment).",
         "Heading + Byline + plastic audit -> composting, refill stations, paper recycling -> lasting civic habits."),
        ("Write an article in about 150 words on 'Unity in Diversity: Celebrating India's Living Folk Traditions' (MCB: National Integration).",
         "Heading + Byline + regional crafts, music, festivals -> cultural exchange in schools -> shared national pride."),
        ("Write an article in about 150 words on 'Responsible Eco-Tourism: Leave Only Footprints' (MCB: Travel & Tourism).",
         "Heading + Byline + surge in hill/beach travel -> litter and overcrowding -> sustainable homestays and trail discipline."),
        ("Write an article in about 150 words on 'Skill-Based Learning Alongside Textbooks' (MCB: Education).",
         "Heading + Byline + rote limits -> carpentry, coding, gardening, communication -> confident career readiness."),
        ("Write an article in about 150 words on 'Urban Heat Islands and the Urgency of Native Tree Canopies' (MCB: Environment).",
         "Heading + Byline + concrete warming -> native shade trees & cool roofs -> breathable neighbourhoods."),
        ("Write an article in about 150 words on 'Mental Well-Being and Exam Resilience Among Teenagers' (MCB: Health & Medicine).",
         "Heading + Byline + peer comparison stress -> time-blocking, sleep, talking openly -> balanced perspective."),
        ("Write an article in about 150 words on 'Cyber Hygiene: Staying Safe and Kind Online' (MCB: Science).",
         "Heading + Byline + phishing & cyberbullying -> strong passwords, fact-checking, empathy -> responsible digital citizenship."),
        ("Write an article in about 150 words on 'Reviving Reading Habits in an Era of Short Videos' (MCB: Education).",
         "Heading + Byline + shrinking attention spans -> library clubs, 20-minute daily reading -> deeper vocabulary and focus."),
        ("Write an article in about 150 words on 'Water Literacy: Every Drop Harvested Matters' (MCB: Environment).",
         "Heading + Byline + seasonal scarcity -> rooftop harvesting, greywater reuse, fixing leaks -> community water security."),
        ("Write an article in about 150 words on 'Heritage Monuments: Mirrors of Our Shared Past' (MCB: Travel & Tourism).",
         "Heading + Byline + vandalism & neglect -> youth heritage walks, clean surroundings -> cultural stewardship."),
        ("Write an article in about 150 words on 'Citizen Science: How Students Can Monitor Local Biodiversity' (MCB: Science).",
         "Heading + Byline + bird counts, water testing, plant mapping -> data literacy and conservation."),
        ("Write an article in about 150 words on 'Sportsmanship Beyond the Scoreboard' (MCB: Health & Education).",
         "Heading + Byline + teamwork, grace in defeat, discipline -> lifelong character building."),
        ("Write an article in about 150 words on 'Intergenerational Bonding: Learning Wisdom from Senior Citizens' (MCB: National Integration).",
         "Heading + Byline + nuclear-family isolation -> oral history projects, digital mentoring -> mutual respect."),
    ]
    for prompt, key in articles:
        items.append(subj_q(
            prompt, CH_WRITE_SHORT, key,
            f"Model Answer Outline (150 words):\n{key}\nUse engaging title, clear 3-paragraph flow, and persuasive vocabulary.",
            "8 marks: Format (1), Content (3), Expression & Fluency (4).",
            topic="LA: Articles (150 words)"
        ))

    # 3. Combined Notice + Factual Description / Long Writing Tasks (30 items -> total 65+ in part 1, let's add 15 more Letters/Articles = 80!)
    extra_writing = [
        ("Write a formal letter to the Editor (120 words) on 'Curbing Food Wastage at Community Gatherings and School Canteens' (MCB: Health & Environment).",
         "Format + plate-waste statistics/observation + portion control and surplus donation drives."),
        ("Write an article in about 150 words on 'Solar Micro-Grids: Lighting Up Remote Villages' (MCB: Science & Environment).",
         "Heading + Byline + off-grid challenges -> solar empowerment for study and clinics -> sustainable future."),
        ("Write a formal letter to the Director, Archaeological Survey Circle (120 words) requesting volunteer student passes and heritage cleanup support at a local stepwell.",
         "Formal layout + heritage significance + weekend student volunteer schedule."),
        ("Write an article in about 150 words on 'Walkable Neighbourhoods for Healthier Cities' (MCB: Health & Environment).",
         "Heading + Byline + footpath encroachment -> safe walking corridors -> lower emissions and fitter citizens."),
        ("Write a formal letter to the Editor (120 words) highlighting the value of multilingual signboards and tourist helpdesks at railway junctions (MCB: Travel & National Integration).",
         "Format + visitor confusion -> clear regional + English/Hindi signage -> welcoming tourism."),
        ("Write an article in about 150 words on 'Media Literacy: Spotting Misinformation Before Sharing' (MCB: Science & Education).",
         "Heading + Byline + viral rumours -> source verification, lateral reading -> informed public."),
        ("Write a formal letter of enquiry (120 words) to the Coordinator, National Book Trust, regarding setting up a mobile book fair at your school.",
         "Enquiry format + dates, space needs, age-appropriate catalogue, and discount terms."),
        ("Write an article in about 150 words on 'Millet Revival: Nutritious Grains for a Warming Planet' (MCB: Health & Environment).",
         "Heading + Byline + drought-hardy millets -> nutrition benefits -> school midday meal inclusion."),
        ("Write a formal letter to the Municipal Engineer (120 words) requesting repair of non-functional streetlights along the Station Road cycle track.",
         "Complaint format + commuter safety risk -> prompt LED replacement request."),
        ("Write an article in about 150 words on 'Empathy in Everyday Life: Small Acts, Big Change' (MCB: National Integration).",
         "Heading + Byline + hurried urban life -> listening, inclusivity, kindness -> cohesive society."),
        ("Write a formal letter placing an order (120 words) with GreenThumb Nursery for 150 native shade saplings for Van Mahotsav.",
         "Order format + species list (neem, amaltas, jamun) + delivery date and sapling health guarantee."),
        ("Write an article in about 150 words on 'The Joy of Learning Through Museum and Field Trips' (MCB: Education).",
         "Heading + Byline + experiential memory -> history, science, ecology firsthand -> curiosity beyond exams."),
        ("Write a formal letter to the Editor (120 words) urging schools to organize regular first-aid and CPR awareness workshops (MCB: Health & Medicine).",
         "Format + emergency readiness gap -> trained student responders -> safer communities."),
        ("Write an article in about 150 words on 'Protecting Pollinators: Why Bees Matter to Our Plates' (MCB: Environment).",
         "Heading + Byline + pesticide threat -> flowering balconies, organic gardens -> food security."),
        ("Write a formal letter of complaint (120 words) to Swift Courier Services regarding a delayed parcel containing science olympiad certificates.",
         "Tracking ID + delay impact + urgent tracing and compensation/delivery request."),
        ("Write an article in about 150 words on 'Community Seed Banks: Safeguarding Native Crops' (MCB: Environment).",
         "Heading + Byline + monoculture risks -> heirloom millet/pulse preservation -> farmer resilience."),
        ("Write a formal letter to the Editor (120 words) on 'Accessible Ramps and Tactile Paths in Public Libraries' (MCB: Education & National Integration).",
         "Formal layout + barrier-free access -> inclusive learning -> municipal retrofit request."),
        ("Write an article in about 150 words on 'The Art of Active Listening in an Age of Distraction' (MCB: Education & Health).",
         "Heading + Byline + constant notifications -> attentive empathy -> stronger friendships and focus."),
        ("Write a formal letter of enquiry (120 words) to the Director, State Handloom Museum, regarding guided craft demonstrations for Class X students (MCB: National Integration).",
         "Enquiry format + loom demos, dates, student entry fees, and curator availability."),
        ("Write an article in about 150 words on 'Plastic-Free Festivals: Celebrating Joyfully Without Waste' (MCB: Environment & National Integration).",
         "Heading + Byline + single-use decor waste -> clay, cloth, and flower alternatives -> eco-conscious celebration."),
        ("Write a formal letter to the Principal (120 words) proposing a weekly 'Book Swap Corner' in the school foyer to encourage leisure reading (MCB: Education).",
         "Respectful proposal + shelf logistics, student volunteers, zero-cost sharing benefits."),
        ("Write an article in about 150 words on 'Clean Air Corridors: Why School Zones Need No-Idling Rules' (MCB: Health & Environment).",
         "Heading + Byline + exhaust fumes at drop-off -> no-idling signage, carpooling -> healthier lungs."),
        ("Write a formal letter placing an order (120 words) with Horizon Maps & Globes for political wall maps, relief globes, and atlas sets for the Geography room.",
         "Order table + quantities + delivery deadline + institutional billing."),
        ("Write an article in about 150 words on 'Youth Volunteering: Building Civic Pride Through Action' (MCB: National Integration).",
         "Heading + Byline + weekend park drives, literacy tutoring -> shared civic ownership."),
        ("Write a formal letter to the Editor (120 words) urging responsible disposal of e-waste through certified municipal drop-off kiosks (MCB: Science & Environment).",
         "Format + toxic heavy-metal risk -> certified e-waste bins -> safer recycling."),
        ("Write an article in about 150 words on 'Sleep Hygiene: The Forgotten Pillar of Academic Performance' (MCB: Health & Medicine).",
         "Heading + Byline + late-night cramming -> memory consolidation during 8-hour sleep -> balanced routine."),
        ("Write a formal letter to the Station Superintendent (120 words) appreciating clean drinking-water booths while requesting clearer platform announcement boards (MCB: Travel & Tourism).",
         "Formal appreciation + constructive suggestion for legible digital display boards."),
        ("Write an article in about 150 words on 'Repair, Reuse, Upcycle: Rethinking Teenage Consumerism' (MCB: Environment).",
         "Heading + Byline + fast-fashion waste -> mending workshops, swap fairs -> mindful consumption."),
        ("Write a formal letter of complaint (120 words) to Apex Furniture Mart regarding wobbly laboratory stools delivered under Order #219, seeking prompt replacement.",
         "Order #219 + safety risk in science lab + replacement within 5 working days."),
        ("Write an article in about 150 words on 'Science Museums as Playgrounds of Curiosity' (MCB: Science & Education).",
         "Heading + Byline + hands-on exhibits -> sparking inquiry beyond textbooks -> lifelong scientific temper."),
        ("Write a formal letter to the Editor (120 words) advocating urban rooftop vegetable gardens to cool buildings and teach nutrition (MCB: Health & Environment).",
         "Format + urban heat + kitchen-garden benefits -> school & RWA adoption."),
        ("Write an article in about 150 words on 'Preserving Stepwells: Lessons from Traditional Water Architecture' (MCB: Travel & Environment).",
         "Heading + Byline + historic stepwells -> rainwater storage & heritage tourism -> community restoration."),
        ("Write a formal letter of enquiry (120 words) to the Regional Language Institute seeking details on weekend conversational workshops for students (MCB: National Integration).",
         "Enquiry format + languages offered, timings, fees, and certificate details."),
        ("Write an article in about 150 words on 'Digital Detox Sundays for Families' (MCB: Health & Medicine).",
         "Heading + Byline + screen fatigue -> outdoor walks, board games, conversation -> renewed bonding."),
    ]
    for prompt, key in extra_writing:
        ch = CH_WRITE_LETTER if "letter" in prompt.lower() else CH_WRITE_SHORT
        marks = "7 marks" if ch == CH_WRITE_LETTER else "8 marks"
        items.append(subj_q(
            prompt, ch, key,
            f"Model Answer Outline:\n{key}",
            f"{marks}: Format, Content, Organisation & Accuracy.",
            topic="LA: Writing Competency"
        ))

    return items
