"""
75 Unique Long Answer (LA, 5M) Questions — Section B Creative Writing Skills
(Formal Letters: Editor, Complaint, Inquiry, Order + Analytical Paragraphs)
CBSE Class 10 English Language & Literature (Code 184)
"""
from eng184_bank.eng_helpers import subj_q

WRIT_L_CH = "Writing Skills: Formal Letters (Editor, Complaint, Inquiry, Order)"
WRIT_P_CH = "Writing Skills: Analytical Paragraph from Cues & Data"

def get_las_part1():
    items = []

    # 38 Formal Letters (varied senders, cities, topics, recipients)
    letters = [
        ("You are Aarav/Ananya of 14, Green Park, New Delhi. Write a letter to the Editor of a national daily in 100–120 words expressing concern over the growing neglect of public parks and suggesting community-led maintenance.",
         "Letter to the Editor highlighting neglected public parks, broken benches, and proposing RWA-school adoption drives.",
         "14, Green Park, New Delhi\n06 December 2026\n\nThe Editor, The National Herald, New Delhi\n\nSubject: Urgent need to restore and maintain public parks\n\nSir/Madam,\nThrough the columns of your esteemed newspaper, I wish to draw the attention of civic authorities to the deteriorating condition of neighbourhood parks in our locality. Broken swings, overflowing litter bins, and dried lawns have turned once-vibrant community spaces into eyesores, depriving children and senior citizens of safe recreation.\n\nRegular municipal upkeep, solar lighting, and community adoption by Residents' Welfare Associations and local school eco-clubs can revive these green lungs swiftly. I hope authorities act promptly.\n\nYours sincerely,\nAarav",
         "1M Format; 2M Content; 1M Organisation; 1M Accuracy.", "Letter to the Editor"),
        ("You are Rohan/Riya, Sports Secretary of Kendriya Vidyalaya, Pune. Write a letter in 100–120 words to M/s Bharat Sports Emporium, Pune, placing an order for cricket kits, footballs, and badminton racquets for the annual sports meet.",
         "Formal Order Letter with itemised table, quantities, institutional discount, delivery deadline, and payment terms.",
         "Kendriya Vidyalaya, Pune\n06 December 2026\n\nThe Sales Manager, M/s Bharat Sports Emporium, Pune\n\nSubject: Order for sports equipment\n\nSir/Madam,\nFurther to your quotation dated 28 November 2026, please supply the following sports items for our school's annual sports meet:\n1. Senior Cricket Kits (English Willow) – 4 sets\n2. Leather Footballs (Size 5) – 12 units\n3. Graphite Badminton Racquets – 15 units\n4. Feather Shuttlecocks (Boxes of 10) – 10 boxes\n\nKindly ensure all items are defect-free and delivered by 18 December 2026 after applying the agreed 15% institutional discount. Payment will be released via NEFT upon inspection.\n\nYours sincerely,\nRohan (Sports Secretary)",
         "1M Format; 2M Itemised Order & Terms; 1M Organisation; 1M Accuracy.", "Letter Placing an Order"),
        ("You are Kavya/Kabir, residing at 22, Rose Avenue, Chandigarh. You purchased a frost-free refrigerator last month from Bright Home Appliances, Sector 17, Chandigarh, which has stopped cooling. Write a letter of complaint in 100–120 words seeking immediate replacement or repair.",
         "Formal Complaint citing invoice number, purchase date, cooling defect, warranty, and requesting prompt technician visit/replacement.",
         "22, Rose Avenue, Chandigarh\n06 December 2026\n\nThe Customer Care Manager, Bright Home Appliances, Sector 17, Chandigarh\n\nSubject: Complaint regarding defective frost-free refrigerator (Invoice No. BHA/4821)\n\nSir/Madam,\nI purchased a 320-litre CoolStar frost-free refrigerator (Model CS-320X) from your showroom on 10 November 2026 vide Invoice No. BHA/4821. Unfortunately, within three weeks of installation, the cooling unit has failed completely and the compressor emits an unusual rattling noise.\n\nSince the appliance is well within its two-year comprehensive warranty, I request you to depute a senior technician within 48 hours and arrange an immediate replacement if the defect proves irreparable.\n\nYours sincerely,\nKavya",
         "1M Format; 2M Defect & Invoice Details; 1M Organisation; 1M Accuracy.", "Letter of Complaint"),
        ("You are Meera/Manav of Class X, Lotus Valley School, Jaipur. Write a letter in 100–120 words to the Director, Horizon Robotics Academy, Jaipur, enquiring about their 6-week winter workshop on coding and robotics.",
         "Formal Inquiry seeking batch dates, fee structure, eligibility, hands-on kit availability, and certification.",
         "Lotus Valley School, Jaipur\n06 December 2026\n\nThe Director, Horizon Robotics Academy, Jaipur\n\nSubject: Enquiry regarding 6-week winter robotics and coding workshop\n\nSir/Madam,\nI am a Class X student keen on enrolling in your upcoming 6-week winter workshop on robotics and Python coding. Kindly share the following details to help me register:\n1. Batch dates, daily timings, and total instructional hours\n2. Fee structure and any early-bird or student concessions\n3. Whether hardware sensor kits are provided during lab sessions\n4. Certification and project showcase details\n\nI would appreciate a brochure or prompt reply at your earliest convenience.\n\nYours sincerely,\nMeera",
         "1M Format; 2M Specific Queries; 1M Organisation; 1M Accuracy.", "Letter of Inquiry"),
    ]
    # Programmatically expand 34 more distinct formal letters with unique topics, cities, and scenarios
    letter_scenarios = [
        ("Letter to the Editor", "noise pollution from loudspeakers near hospitals and schools", "Mumbai", "29, Marine Drive", "creating strict silent zones and enforcing decibel limits"),
        ("Letter to the Editor", "growing screen addiction and declining outdoor play among teenagers", "Bengaluru", "45, Indiranagar", "school sports hours and digital detox awareness"),
        ("Letter to the Editor", "waterlogging and open potholes on arterial roads after light rain", "Chennai", "18, Adyar Main Road", "timely desilting of storm drains and road resurfacing"),
        ("Letter to the Editor", "stray cattle and traffic congestion near market intersections", "Lucknow", "7, Gomti Nagar", "dedicated cattle shelters and better traffic regulation"),
        ("Letter to the Editor", "unregulated e-waste dumping in neighbourhood scrapyards", "Hyderabad", "33, Jubilee Hills", "certified municipal e-waste collection kiosks"),
        ("Letter to the Editor", "importance of millet-based nutritious school canteens", "Bhopal", "12, Arera Colony", "banning ultra-processed snacks and promoting fresh local meals"),
        ("Letter to the Editor", "preserving heritage stepwells and historic stone monuments", "Jaipur", "56, Bapu Nagar", "heritage walks, anti-graffiti patrols, and restoration grants"),
        ("Letter to the Editor", "pedestrian safety and missing zebra crossings outside schools", "Kolkata", "8, Salt Lake Sector II", "raised speed breakers, traffic marshals, and clear signage"),
        ("Letter to the Editor", "promoting rooftop solar panels and rainwater harvesting in apartments", "Ahmedabad", "19, Navrangpura", "property-tax rebates and resident awareness camps"),
        ("Letter to the Editor", "declining urban sparrow and pollinator populations", "Dehradun", "11, Rajpur Road", "native flowering trees, birdbaths, and reduced pesticide use"),
        ("Letter of Complaint", "defective smart-watch battery draining within two hours (Order #SW-904)", "Kochi", "15, MG Road", "warranty replacement or full refund"),
        ("Letter of Complaint", "damaged wooden study desk delivered with cracked drawers (Bill #FD-312)", "Nagpur", "24, Civil Lines", "free pickup and undamaged replacement"),
        ("Letter of Complaint", "irregular drinking water supply and muddy tap water in Ward 12", "Patna", "6, Boring Road", "pipeline inspection and clean tanker supply"),
        ("Letter of Complaint", "non-functioning streetlights causing safety hazards along Canal Road", "Surat", "41, Athwa Lines", "urgent bulb replacement and wiring check"),
        ("Letter of Complaint", "overcharging and rude behaviour by a private courier branch", "Indore", "9, Vijay Nagar", "refund of excess charge and staff inquiry"),
        ("Letter of Complaint", "faulty air-purifier emitting loud motor noise within warranty", "Gurugram", "77, DLF Phase III", "engineer inspection and unit replacement"),
        ("Letter of Complaint", "missed garbage collection for ten consecutive days in Block C", "Noida", "102, Sector 62", "immediate sanitation drive and daily van schedule"),
        ("Letter of Complaint", "water-damaged hardcover encyclopaedias received via online order", "Guwahati", "5, Zoo Road", "replacement of damaged volumes"),
        ("Letter Placing an Order", "school laboratory microscopes, glass slides, and reagent bottles", "Vadodara", "St. Xavier's High School", "15% school discount and bubble-wrapped delivery within 10 days"),
        ("Letter Placing an Order", "200 copies of Class X NCERT reference atlases and dictionaries", "Thiruvananthapuram", "Model Public School", "20% bulk library discount and bill on delivery"),
        ("Letter Placing an Order", "musical instruments (6 tablas, 4 harmoniums, 5 guitars) for cultural fest", "Amritsar", "Heritage Academy", "safe packaging and delivery before 20 December"),
        ("Letter Placing an Order", "steel bookshelves and reading tables for the renovated school library", "Mysuru", "Vidya Niketan", "assembly at site and two-year structural warranty"),
        ("Letter Placing an Order", "eco-friendly jute folders, recycled notepads, and brass mementoes for seminar", "Bhubaneswar", "Kalinga Public School", "custom school logo printing and timely dispatch"),
        ("Letter Placing an Order", "first-aid kits, digital thermometers, and stretchers for school infirmary", "Shimla", "Pinewood Senior Secondary", "certified medical grade items and GST invoice"),
        ("Letter Placing an Order", "LED stage spotlights and cordless microphones for auditorium", "Ranchi", "Oakridge School", "installation check and 1-year service guarantee"),
        ("Letter of Inquiry", "certificate course in French and German during summer break", "Chandigarh", "88, Sector 22", "course duration, fee, batch size, and exam levels"),
        ("Letter of Inquiry", "guided educational heritage tour to Hampi for 45 Class X students", "Bengaluru", "Delhi Public School South", "group tariff, accommodation, safety escort, and itinerary"),
        ("Letter of Inquiry", "weekend classical vocal and sitar foundation classes", "Varanasi", "31, Lanka Road", "audition process, timings, monthly fee, and instrument availability"),
        ("Letter of Inquiry", "mountaineering and basic rock-climbing camp in Manali", "Shimla", "16, Mall Road", "age eligibility, medical fitness norms, gear provided, and camp cost"),
        ("Letter of Inquiry", "subscription rates and back-issue availability of a monthly science magazine", "Pune", "42, Kothrud", "annual student rate, digital access, and delivery timeline"),
        ("Letter of Inquiry", "internship and volunteering programme at an urban wildlife rescue centre", "Hyderabad", "27, Banjara Hills", "minimum age, weekend shifts, training, and certificate"),
        ("Letter of Inquiry", "pottery and sustainable terracotta craft workshop for teenagers", "Jaipur", "64, Malviya Nagar", "materials included, batch timings, and registration deadline"),
        ("Letter of Inquiry", "residential astronomy and telescope observation weekend camp", "Nainital", "10, Tallital", "travel arrangements, telescope access, and total fee"),
        ("Letter to the Editor", "need for barrier-free ramps and tactile paths for differently-abled citizens", "Visakhapatnam", "21, Beach Road", "strict accessibility audits in public buildings and buses"),
    ]
    for idx, (ltype, topic, city, addr, action) in enumerate(letter_scenarios, start=5):
        recipient = (
            f"The Editor, The Civic Times, {city}" if ltype == "Letter to the Editor"
            else f"The Manager / Authority Concerned, {city}" if ltype == "Letter of Complaint"
            else f"The Sales Manager, Premier Suppliers, {city}" if ltype == "Letter Placing an Order"
            else f"The Director, Institute / Organisation, {city}"
        )
        prompt = f"You are Sanya/Siddharth of {addr}, {city}. Write a {ltype.lower()} in 100–120 words regarding {topic}, specifically addressing {action}."
        sol = (
            f"{addr}, {city}\n06 December 2026\n\n{recipient}\n\n"
            f"Subject: {ltype} regarding {topic}\n\nSir/Madam,\n"
            f"I am writing to formally address the matter of {topic} in {city}. "
            f"This issue requires prompt attention, and I request concrete action focusing on {action}.\n\n"
            f"I hope for a timely and constructive response.\n\nYours sincerely,\nSanya"
        )
        letters.append((prompt, f"Well-structured {ltype} covering {topic} and {action} in 100–120 words.", sol, "1M Format; 2M Content; 1M Organisation; 1M Accuracy.", ltype))

    for prompt, ans, sol, rub, top in letters:
        items.append(subj_q(prompt, WRIT_L_CH, ans, sol, rub, topic=top, difficulty="Medium"))

    # 37 Analytical Paragraphs (unique datasets, tables, bar/pie/trend cues)
    para_data = [
        ("The table below shows the modes of transport used by 500 students of Sunrise School in 2020 and 2025: School Bus (2020: 42%, 2025: 38%), Bicycle (2020: 12%, 2025: 26%), Walking (2020: 18%, 2025: 20%), Private Car (2020: 28%, 2025: 16%). Write an analytical paragraph in 100–120 words.",
         "Analytical paragraph comparing 2020 vs 2025 transport shifts: sharp rise in cycling (+14% pts) and drop in private cars (-12% pts).",
         "The given table compares commuting choices of 500 Sunrise School students between 2020 and 2025. While the school bus remained the most popular mode in both years despite a slight dip from 42% to 38%, the most striking shift occurred in eco-friendly commuting. Bicycle usage more than doubled from 12% to 26%, and walking edged up from 18% to 20%. Conversely, private car usage declined sharply by 12 percentage points, falling from 28% in 2020 to 16% in 2025. Overall, the data reflects a clear transition toward active, sustainable school travel.",
         "1M Topic sentence; 2M Accurate data comparison; 1M Coherence; 1M Conclusion."),
        ("A survey of 400 teenagers on preferred weekend reading formats yielded: Print Fiction (38%), E-Books/Articles (27%), Audiobooks (15%), Graphic Novels (12%), Non-Reading/Other (8%). Write an analytical paragraph in 100–120 words.",
         "Analytical paragraph highlighting Print Fiction's lead (38%), followed by E-Books (27%), and smaller shares for Audiobooks and Graphic Novels.",
         "The survey data illustrates weekend reading preferences among 400 teenagers. Print fiction clearly dominated the choices at 38%, remaining over ten percentage points ahead of digital e-books and articles, which ranked second at 27%. Audio and visual formats occupied a modest share, with audiobooks attracting 15% and graphic novels 12% of respondents. Only 8% reported preferring non-reading activities. Taken together, 65% of surveyed teens favoured either traditional print fiction or e-books, demonstrating that despite growing audio and graphic options, conventional text-based reading continues to lead youth preferences.",
         "1M Intro; 2M Comparisons; 1M Cohesion; 1M Conclusion."),
    ]
    para_topics = [
        ("Monthly Household Electricity Usage (kWh)", "Cooling: 42%, Water Heating: 20%, Kitchen Appliances: 22%, Lighting: 16%", "Cooling consumes the largest share while efficient LED lighting accounts for the least."),
        ("City Waste Composition by Weight", "Organic Kitchen Waste: 52%, Plastics: 18%, Paper/Cardboard: 16%, Glass & Metal: 14%", "Over half the waste is biodegradable organic matter suitable for composting."),
        ("School Library Borrowing Trends (2021 vs 2025)", "Science Fiction: 180 to 310; Biographies: 120 to 190; Reference Atlases: 240 to 150; Poetry: 90 to 130", "Fiction and biographies surged while print reference atlases declined due to digital search."),
        ("Water Usage in an Urban Apartment", "Bathing & Laundry: 48%, Kitchen & Drinking: 22%, Toilet Flushing: 20%, Gardening: 10%", "Nearly half of domestic water goes to bathing and laundry, signalling key conservation targets."),
        ("Teen Sleep Duration on School Nights", "Less than 6 hrs: 24%, 6–7 hrs: 41%, 7–8 hrs: 25%, Over 8 hrs: 10%", "Nearly two-thirds of surveyed teens sleep under 7 hours, indicating widespread sleep deficit."),
        ("Annual Rainfall in Four Regions (mm)", "Western Coast: 2400 mm, North-East Hills: 2900 mm, Central Plains: 950 mm, Western Arid Zone: 320 mm", "Stark regional contrast shows North-East Hills receiving over nine times the arid zone's rainfall."),
        ("Student Participation in Co-Curricular Clubs", "Debate & Literary: 28%, Eco-Club: 24%, Robotics: 26%, Classical Music: 22%", "Participation is remarkably balanced across all four clubs, with Debate edging ahead."),
        ("Plastic Bag Reduction After Cloth-Bag Drive", "Month 1: 1200 bags/day, Month 2: 850, Month 3: 500, Month 4: 260", "Daily plastic bag usage fell by over 78% within four months of the awareness campaign."),
        ("Preferred Morning Breakfast Items (300 Students)", "Oats/Porridge: 22%, Traditional Poha/Idli: 44%, Bread/Eggs: 24%, Skipped Breakfast: 10%", "Traditional hot breakfasts lead at 44%, though 10% skipping breakfast remains a health concern."),
        ("E-Waste Recycling Channels Used by Citizens", "Authorised Drop-Off Centres: 34%, Informal Scrap Dealers: 41%, Stored Unused at Home: 25%", "Most e-waste still goes to informal dealers or sits idle, showing need for formal collection."),
        ("Solar vs Grid Power Cost Over 5 Years (₹/month)", "Year 1 Grid: ₹3500 vs Solar: ₹1200; Year 5 Grid: ₹4800 vs Solar: ₹900", "While grid tariffs climbed 37%, solar bills remained low and dropped slightly."),
        ("Public Park Visitor Demographics", "Morning Walkers (Seniors): 36%, Schoolchildren (Evening): 32%, Families (Weekends): 22%, Joggers: 10%", "Senior citizens and schoolchildren form over two-thirds of total park visitors."),
        ("Digital Payment Adoption in Local Markets", "UPI/QR: 64%, Cash: 24%, Debit/Credit Cards: 12%", "UPI dominates small retail transactions at nearly two-thirds of all payments."),
        ("Air Quality Index (AQI) Across Four Seasons", "Winter: 285 (Poor), Summer: 135 (Moderate), Monsoon: 62 (Satisfactory), Post-Monsoon: 240 (Poor)", "Monsoon rains cleanse the air dramatically, whereas winter inversions trap pollutants."),
        ("Screen Time vs Outdoor Play (Hours/Week)", "2018: Screen 10h, Outdoor 12h; 2025: Screen 22h, Outdoor 5h", "Weekly screen time more than doubled while outdoor play fell by more than half."),
        ("Organic Kitchen Garden Yield (kg/quarter)", "Tomatoes: 18 kg, Spinach: 14 kg, Chillies: 6 kg, Okra: 12 kg", "Tomatoes and spinach together contributed nearly two-thirds of the 50 kg harvest."),
        ("Volunteer Sign-ups for River Clean-up (Age Groups)", "15–20 yrs: 45%, 21–35 yrs: 30%, 36–50 yrs: 15%, Above 50: 10%", "Youth aged 15–20 formed the largest volunteer contingent at 45%."),
        ("Canteen Drink Sales Before & After Sugar-Tax Notice", "Fizzy Sodas: 40% to 15%; Fresh Lime/Buttermilk: 25% to 55%; Packaged Juice: 35% to 30%", "Traditional fresh drinks more than doubled in popularity as fizzy sodas plunged."),
        ("Book Fair Revenue by Genre (₹ Lakhs)", "Academic Guides: 4.5, Children's Illustrated: 3.8, Fiction Novels: 3.2, Biographies: 1.5", "Academic guides and children's books generated over 63% of total fair revenue."),
        ("Road Accident Causes in City Survey", "Overspeeding: 46%, Signal Jumping: 22%, Distracted Phone Use: 20%, Poor Lighting: 12%", "Overspeeding accounts for nearly half of all recorded incidents."),
        ("Smartphone Battery Health After 2 Years (Fast vs Standard Charging)", "Standard Charging: 88% capacity retained; Overnight Unregulated Fast Charging: 74% retained", "Moderate charging preserves battery longevity significantly better."),
        ("Language Learning App Usage by Age", "School Students: 40%, College Youth: 35%, Working Professionals: 18%, Seniors: 7%", "Students and young adults make up three-quarters of all app learners."),
        ("Tree Survival Rate by Planting Method", "Native Saplings with Tree-Guards: 86%; Unprotected Exotic Saplings: 34%", "Protective tree-guards and native species selection more than double survival rates."),
        ("Weekly Study Hours vs Exam Confidence (Survey of 200)", "15+ hrs/wk: 82% confident; 8–14 hrs/wk: 64% confident; <8 hrs/wk: 31% confident", "Consistent weekly study correlates strongly with higher exam confidence."),
        ("Hospital OPD Visits: Seasonal Flu vs Vector-Borne", "Summer: Flu 20%, Vector 10%; Monsoon: Flu 30%, Vector 55%; Winter: Flu 50%, Vector 35%", "Vector-borne cases spike sharply in monsoon, whereas flu peaks in winter."),
        ("Bicycle Lane Usage Before & After Dedicated Barriers", "Unprotected Painted Line: 140 riders/day; Bollard-Protected Lane: 490 riders/day", "Physical safety barriers increased daily ridership by 250%."),
        ("Noise Levels (dB) at Three City Zones", "Hospital Zone: Day 52 dB / Night 44 dB; Residential: 60 / 50 dB; Commercial Crossing: 82 / 71 dB", "Commercial crossings far exceed safe limits, while hospital zones stay relatively quiet."),
        ("Student Career Preferences in Class X Poll", "STEM & Engineering: 36%, Healthcare: 22%, Humanities & Law: 18%, Design & Media: 14%, Commerce: 10%", "STEM and Healthcare together attract 58% of surveyed students."),
        ("Compost Pit Output Across Four School Terms", "Term 1: 80 kg, Term 2: 145 kg, Term 3: 210 kg, Term 4: 265 kg", "Steady term-by-term growth reflects improved student waste segregation."),
        ("Public Transport Punctuality Comparison", "Metro Rail: 96% on time; City Express Bus: 74% on time; Suburban Rail: 84% on time", "Dedicated metro tracks ensure near-perfect punctuality compared to road buses."),
        ("Household Spending on Groceries vs Dining Out", "2020: Groceries 82%, Dining 18%; 2025: Groceries 68%, Dining 32%", "Dining out rose by 14 percentage points over five years."),
        ("Solar Streetlamp Faults Before & After Maintenance Contract", "Before: 28 faults/month; After: 4 faults/month", "Preventive maintenance cut streetlight failures by over 85%."),
        ("Reading Speed & Comprehension (Print vs Scrolling)", "Print: 210 wpm, 84% recall; Rapid Scrolling: 260 wpm, 62% recall", "Faster scrolling on screens came at a steep 22-percentage-point cost in recall."),
        ("Green Cover Change in Four Municipal Wards (2015–2025)", "Ward A: +8%, Ward B: +3%, Ward C: -6%, Ward D: +11%", "While three wards expanded green cover, Ward C's 6% loss requires urgent replanting."),
        ("Youth Sports Participation: Team vs Individual", "Cricket/Football (Team): 54%, Athletics/Badminton (Individual): 36%, Yoga/Chess: 10%", "Team sports remain the top choice, though individual sports hold over a third of participation."),
    ]
    for title, stats, insight in para_topics:
        prompt = f"The following data presents {title}: {stats}. Write an analytical paragraph in 100–120 words interpreting the key trends and comparisons."
        sol = (
            f"The provided data highlights key patterns regarding {title.lower()}. "
            f"Specifically, the recorded figures show: {stats}. "
            f"Comparing the highest and lowest categories reveals clear disparities across the dataset. "
            f"Overall, {insight}"
        )
        para_data.append((prompt, f"Objective analytical paragraph covering {title} with exact figures and trend synthesis.", sol, "1M Topic sentence; 2M Data comparison; 1M Cohesion; 1M Conclusion."))

    for prompt, ans, sol, rub in para_data:
        items.append(subj_q(prompt, WRIT_P_CH, ans, sol, rub, topic="Analytical Paragraph", difficulty="Medium"))

    return items

if __name__ == "__main__":
    l = get_las_part1()
    print("LAs Part 1 count:", len(l))
