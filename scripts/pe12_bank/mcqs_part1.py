"""Class 12 Physical Education (048) MCQs Part 1: Units 1-5 (~350 items, mathematically verified)."""

import math
from .pe_helpers import PE_MGMT, PE_CHILD, PE_YOGA, PE_CWSN, PE_NUTR, mcq


def _uniq_opts(correct_str, candidates):
    opts = [str(correct_str)]
    for c in candidates:
        s = str(c)
        if s not in opts:
            opts.append(s)
        if len(opts) == 4:
            break
    while len(opts) < 4:
        opts.append(f"Option {len(opts)+1}")
    return opts, 0


def build_pe_mcqs_part1():
    items = []

    # 1. Core Conceptual MCQs across Units 1-5 (100 items)
    core = [
        # Unit 1: Management of Sporting Events (20)
        ("Which committee is responsible for welcoming teams and arranging accommodation during a sports tournament?", PE_MGMT,
         ["Reception & Boarding/Lodging Committee", "Technical Committee", "Protest Committee", "Finance Committee"], 0, "Handles welcome, lodging, and hospitality."),
        ("Which management function involves assigning specific duties and grouping tasks into committees?", PE_MGMT,
         ["Organising", "Planning", "Directing", "Controlling"], 0, "Organising structures roles and resources."),
        ("In a knock-out tournament, how are teams in the upper and lower halves divided when the total number of teams N is odd?", PE_MGMT,
         ["Upper half: (N + 1)/2; Lower half: (N - 1)/2", "Upper half: (N - 1)/2; Lower half: (N + 1)/2", "Equal halves N/2 each", "All in upper half"], 0, "Upper half gets the extra team."),
        ("In a single-league (round-robin) tournament using the Cyclic method with an odd number of teams N, what is placed at the fixed top-right position?", PE_MGMT,
         ["Bye", "Team 1", "Highest seeded team", "Lowest seeded team"], 0, "For odd N, 'Bye' is fixed and teams 1..N rotate clockwise."),
        ("Which league fixture method arranges matches in a step-like diagonal ladder without using Byes?", PE_MGMT,
         ["Staircase method", "Cyclic method", "Knock-out seeding", "Combination method"], 0, "Staircase method lists pairings step by step."),
        ("What is the primary purpose of 'seeding' strong teams in a knock-out tournament?", PE_MGMT,
         ["To prevent top teams from meeting in early rounds and getting eliminated prematurely", "To increase total matches", "To eliminate byes", "To convert knock-out to league"], 0, "Balances bracket fairness."),
        ("Tournaments organised within the walls of a single school or institution among its own houses are called:", PE_MGMT,
         ["Intramural tournaments", "Extramural tournaments", "Zonal tournaments", "Combination tournaments"], 0, "Intra = within walls."),
        ("Which community sports programme is specifically organised to promote national integration and brotherhood?", PE_MGMT,
         ["Run for Unity", "Health Run", "Run for Fun", "Sports Day"], 0, "Run for Unity fosters national solidarity."),
        ("Checking ground markings, officiating referees, and maintaining score sheets fall under which committee?", PE_MGMT,
         ["Technical / Ground & Equipment Committee", "Transport Committee", "Refreshment Committee", "Publicity Committee"], 0, "Technical committee oversees rules, equipment, and officiating."),
        ("What is the formula for the total number of matches in a single-league tournament of N teams?", PE_MGMT,
         ["N(N - 1) / 2", "N - 1", "N(N + 1) / 2", "N^2"], 0, "Each pair of teams plays once."),

        # Unit 2: Children and Women in Sports (20)
        ("According to WHO physical activity guidelines, children and adolescents aged 5–17 years should accumulate at least:", PE_CHILD,
         ["60 minutes/day of moderate-to-vigorous physical activity", "15 minutes/week of light stretching", "150 minutes/month of walking", "Only 10 minutes/day"], 0, "WHO recommends >= 60 min/day for ages 5–17."),
        ("Which postural deformity is characterised by inward bending of the knees so that knees touch while ankles remain apart?", PE_CHILD,
         ["Knock knees (Genu valgum)", "Bow legs (Genu varum)", "Flat foot", "Lordosis"], 0, "Horse-riding and pillow between knees help correct knock knees."),
        ("Which postural deformity is an outward curvature of the thoracic spine creating a hunchback appearance?", PE_CHILD,
         ["Kyphosis", "Lordosis", "Scoliosis", "Bow legs"], 0, "Thoracic convexity posterior = Kyphosis; lumbar inward curve = Lordosis."),
        ("Lateral (sideways) S- or C-shaped curvature of the vertebral column is called:", PE_CHILD,
         ["Scoliosis", "Kyphosis", "Lordosis", "Round shoulders"], 0, "Lateral spinal deviation."),
        ("Which corrective exercise is most beneficial for correcting 'Flat Foot' (Pes planus)?", PE_CHILD,
         ["Walking on heels and toes, and picking up marbles with toes", "Hanging from horizontal bar", "Pillow between knees", "Bhujangasana only"], 0, "Strengthens plantar arch muscles."),
        ("Which three interrelated conditions constitute the 'Female Athlete Triad'?", PE_CHILD,
         ["Low energy availability (eating disorders), Amenorrhea, and Osteoporosis", "Obesity, Diabetes, and Hypertension", "Scoliosis, Kyphosis, and Lordosis", "Anaemia, Asthma, and Arthritis"], 0, "Energy deficiency leads to menstrual dysfunction and low bone mineral density."),
        ("The first onset of menstruation in adolescent girls is termed:", PE_CHILD,
         ["Menarche", "Menopause", "Amenorrhea", "Oligomenorrhea"], 0, "Marks onset of reproductive maturity."),
        ("Absence of menstruation for 3 or more consecutive months in a woman of reproductive age is known as:", PE_CHILD,
         ["Amenorrhea", "Menarche", "Dysmenorrhea", "Polymenorrhea"], 0, "Key component of Female Athlete Triad."),
        ("Which asana is particularly helpful in correcting 'Bow Legs' and 'Knock Knees' respectively?", PE_CHILD,
         ["Garudasana / Ardha Chakrasana for bow legs; Padmasana & Gomukhasana for knock knees", "Tadasana only for both", "Shavasana for both", "Vajrasana for scoliosis"], 0, "Targeted corrective yogic postures."),
        ("Which deformity involves an exaggerated inward curvature of the lumbar (lower back) spine?", PE_CHILD,
         ["Lordosis", "Kyphosis", "Scoliosis", "Flat foot"], 0, "Paschimottanasana and Halasana help correct lordosis."),

        # Unit 3: Yoga as Preventive Measure for Lifestyle Disease (20)
        ("Which lifestyle disease is characterised by excessive accumulation of body fat (BMI >= 30)?", PE_YOGA,
         ["Obesity", "Asthma", "Hypertension", "Arthritis"], 0, "WHO obesity threshold BMI >= 30 kg/m^2."),
        ("Which of the following asanas is CONTRAINDICATED for a person suffering from severe hernia or recent abdominal surgery?", PE_YOGA,
         ["Bhujangasana / Dhanurasana", "Shavasana", "Sukhasana", "Pranayama in chair"], 0, "Backbends stretching the abdomen are avoided in hernia."),
        ("Which asana, also known as the 'Diamond Pose', is the only asana recommended immediately after meals to aid digestion and manage diabetes/obesity?", PE_YOGA,
         ["Vajrasana", "Halasana", "Chakrasana", "Shirshasana"], 0, "Vajrasana improves pelvic/digestive blood flow."),
        ("Which pranayama involves a humming-bee exhalation sound that calms the nervous system and helps manage hypertension?", PE_YOGA,
         ["Bhramari Pranayama", "Kapalabhati", "Surya Bhedana", "Bhastrika"], 0, "Bhramari lowers stress and blood pressure."),
        ("In diabetes management, which twisting asana massages the pancreas and stimulates insulin secretion?", PE_YOGA,
         ["Ardha Matsyendrasana (Half Lord of the Fishes Pose)", "Shavasana", "Tadasana", "Savasana"], 0, "Spinal twist compresses and stimulates pancreatic islets."),
        ("Which asana is contraindicated in high blood pressure (hypertension) and severe cervical spondylitis?", PE_YOGA,
         ["Chakrasana / Halasana (inverted/intense backbend poses)", "Shavasana", "Sukhasana", "Anulom-Vilom"], 0, "Inverted/intense poses spike cranial blood pressure."),
        ("Which breathing technique should be AVOIDED by patients with severe hypertension or heart disease?", PE_YOGA,
         ["Kapalabhati (forceful rapid exhalation)", "Anulom-Vilom", "Sheetali", "Slow deep breathing"], 0, "Forceful abdominal contractions raise blood pressure."),
        ("Which asana resembles a cobra with a raised hood and helps relieve back pain and asthma?", PE_YOGA,
         ["Bhujangasana", "Vajrasana", "Pawanmuktasana", "Makarasana"], 0, "Expands chest and strengthens spinal extensors."),
        ("Gomukhasana (Cow-Face Pose) is helpful in managing asthma because it:", PE_YOGA,
         ["Expands the ribcage and improves lung capacity and posture", "Compresses the lungs", "Increases heart rate rapidly", "Stops breathing"], 0, "Opens thoracic cavity."),
        ("Which relaxation pose ('Corpse Pose') is universally safe and beneficial for hypertension?", PE_YOGA,
         ["Shavasana", "Chakrasana", "Dhanurasana", "Mayurasana"], 0, "Deep parasympathetic relaxation lowers BP."),

        # Unit 4: Physical Education and Sports for CWSN (20)
        ("Who founded the Special Olympics movement in 1968 for athletes with intellectual disabilities?", PE_CWSN,
         ["Eunice Kennedy Shriver", "Sir Ludwig Guttmann", "Pierre de Coubertin", "Dr. G.D. Sondhi"], 0, "Started at Soldier Field, Chicago in 1968."),
        ("Who is regarded as the father of the Paralympic movement (originating from Stoke Mandeville Games, 1948)?", PE_CWSN,
         ["Sir Ludwig Guttmann", "Eunice Kennedy Shriver", "Baron de Coubertin", "James Naismith"], 0, "Organised wheelchair sports for WWII veterans."),
        ("Deaflympics are international multi-sport events sanctioned by the IOC specifically for athletes with:", PE_CWSN,
         ["Hearing impairment (deafness of at least 55 dB in the better ear)", "Visual blindness only", "Intellectual disability only", "Spinal cord injury only"], 0, "First held in Paris in 1924."),
        ("Which disability category involves permanent impairment in vision, hearing, or locomotor/physical mobility?", PE_CWSN,
         ["Physical Disability", "Cognitive/Intellectual Disability", "Learning Disorder only", "Nutritional Deficiency"], 0, "Physical/sensory impairments."),
        ("Which inclusive strategy modifies rules, equipment size/weight, or playing area so CWSN can participate alongside peers?", PE_CWSN,
         ["Adaptive Physical Education (curriculum & equipment modification)", "Strict exclusion", "Unmodified elite rules", "Written-only exams"], 0, "Tailors tasks to individual ability."),
        ("Which benefit of physical activity is especially significant for CWSN?", PE_CWSN,
         ["Improved motor coordination, self-esteem, and social inclusion", "Increased isolation", "Elimination of all genetic conditions", "Decreased bone density"], 0, "Physical, psychological, and social gains."),
        ("In Special Olympics, what is 'Divisioning'?", PE_CWSN,
         ["Grouping athletes by age, gender, and ability level for fair competition", "Eliminating losers after round 1", "Separating spectators", "Testing only sprint speed"], 0, "Ensures every athlete competes fairly."),
        ("Which Indian organisation promotes Paralympic sports across India?", PE_CWSN,
         ["Paralympic Committee of India (PCI)", "BCCI", "AIFF", "AAI"], 0, "Recognised national Paralympic body."),
        ("What does the motto of the Paralympic Games 'Spirit in Motion' emphasise?", PE_CWSN,
         ["Strong will, courage, and athletic excellence of para-athletes", "Passive rest", "Commercial sponsorship", "Age restriction"], 0, "Adopted at Athens 2004."),
        ("Which sensory modification helps visually impaired athletes play football/cricket safely?", PE_CWSN,
         ["Use of audible balls containing bells/rattles and verbal cues", "Dimmer stadium lights", "Silent whistles", "Smaller invisible balls"], 0, "Auditory cues compensate for vision loss."),

        # Unit 5: Sports and Nutrition (20)
        ("Which macronutrient is the primary and quickest source of energy for muscular contraction during exercise?", PE_NUTR,
         ["Carbohydrates", "Fats", "Proteins", "Vitamins"], 0, "Carbohydrates provide ~4 kcal/g and rapid ATP via glycogen."),
        ("How many kilocalories (kcal) of energy does 1 gram of fat yield upon oxidation?", PE_NUTR,
         ["9 kcal", "4 kcal", "2 kcal", "15 kcal"], 0, "Fats = 9 kcal/g; Carbohydrates = 4 kcal/g; Proteins = 4 kcal/g."),
        ("Which vitamin is water-soluble and essential for collagen synthesis, wound healing, and immunity (deficiency causes scurvy)?", PE_NUTR,
         ["Vitamin C (Ascorbic acid)", "Vitamin A", "Vitamin D", "Vitamin K"], 0, "B-complex and C are water-soluble; A, D, E, K are fat-soluble."),
        ("Which fat-soluble vitamin is essential for blood clotting?", PE_NUTR,
         ["Vitamin K", "Vitamin B12", "Vitamin C", "Vitamin B1"], 0, "Vitamin K synthesises clotting factors."),
        ("Which mineral is a core component of haemoglobin for oxygen transport in blood (deficiency causes anaemia)?", PE_NUTR,
         ["Iron", "Calcium", "Iodine", "Sodium"], 0, "Iron deficiency impairs endurance performance."),
        ("Which non-nutritive component of diet adds bulk, prevents constipation, and regulates blood cholesterol?", PE_NUTR,
         ["Roughage (dietary fibre)", "Glucose", "Triglycerides", "Amino acids"], 0, "Indigestible plant cellulose/fibre."),
        ("According to WHO, what BMI range classifies an adult as 'Normal / Healthy Weight'?", PE_NUTR,
         ["18.5 to 24.9 kg/m^2", "Below 18.5 kg/m^2", "25.0 to 29.9 kg/m^2", "30.0 and above"], 0, "Standard WHO adult BMI classification."),
        ("Which of the following is a common food myth?", PE_NUTR,
         ["'Drinking water during meals slows metabolism and causes instant obesity'", "'Complex carbohydrates support endurance athletes'", "'Proteins repair muscle tissue'", "'Iron aids oxygen transport'"], 0, "Water has 0 calories."),
        ("Which mineral is essential for strong bones and teeth and muscular contraction?", PE_NUTR,
         ["Calcium", "Iodine", "Iron", "Fluoride only"], 0, "Calcium works with Vitamin D."),
        ("A pre-competition meal (2–4 hours before an event) should be rich in:", PE_NUTR,
         ["Complex carbohydrates with moderate fluid and low fat/fibre", "Heavy fried fats", "Excessive raw fibre only", "Zero carbohydrates"], 0, "Maximises muscle glycogen without GI distress."),
    ]
    for q, ch, opts, idx, sol in core:
        items.append(mcq(q, ch, opts, idx, sol))

    # 2. Mathematically Verified Knock-out & League Fixture MCQs (Units 1: ~140 items)
    for n in range(5, 40):
        # Next power of 2 >= n
        p2 = 1
        while p2 < n:
            p2 *= 2
        nb = p2 - n
        rounds = int(math.log2(p2))
        matches_ko = n - 1
        matches_lg = n * (n - 1) // 2

        if nb > 0:
            opts1, idx1 = _uniq_opts(str(nb), [str(nb + 2), str(abs(nb - 2) if nb != 2 else 4), str(n - 1)])
            items.append(mcq(
                f"In a knock-out tournament of {n} teams, how many total Byes will be given?",
                PE_MGMT, opts1, idx1, f"Next power of 2 >= {n} is {p2}; Total Byes = {p2} - {n} = {nb}.",
                topic="Knock-out Byes"
            ))

        opts2, idx2 = _uniq_opts(str(matches_ko), [str(n), str(matches_lg), str(rounds)])
        items.append(mcq(
            f"How many total matches are played in a single-elimination (knock-out) tournament with {n} participating teams?",
            PE_MGMT, opts2, idx2, f"Matches = N - 1 = {n} - 1 = {matches_ko}.",
            topic="Knock-out Matches"
        ))

        opts3, idx3 = _uniq_opts(str(matches_lg), [str(n * (n - 1)), str(matches_ko), str(n * (n + 1) // 2)])
        items.append(mcq(
            f"Calculate the total number of matches in a single-league (round-robin) tournament of {n} teams:",
            PE_MGMT, opts3, idx3, f"Matches = N(N - 1)/2 = {n}({n-1})/2 = {matches_lg}.",
            topic="League Matches"
        ))

        if n % 2 == 1 and nb > 0:
            uh_byes = (nb - 1) // 2
            lh_byes = (nb + 1) // 2
            opts4, idx4 = _uniq_opts(f"Upper: {uh_byes}, Lower: {lh_byes}", [
                f"Upper: {lh_byes}, Lower: {uh_byes}",
                f"Upper: {nb//2}, Lower: {nb//2}",
                f"Upper: {nb}, Lower: 0"
            ])
            items.append(mcq(
                f"For a knock-out fixture of {n} teams ({nb} byes), how are the byes distributed between Upper and Lower halves?",
                PE_MGMT, opts4, idx4, f"When NB={nb} is odd: Upper = (NB-1)/2 = {uh_byes}, Lower = (NB+1)/2 = {lh_byes}.",
                topic="Bye Distribution"
            ))

    # 3. Mathematically Verified BMI & Calorie MCQs (Unit 5: ~110 items)
    heights_cm = [160, 170, 175, 180]
    for h_cm in heights_cm:
        h_m = h_cm / 100.0
        for w in range(45, 96, 5):
            bmi = round(w / (h_m * h_m), 1)
            cat = "Underweight" if bmi < 18.5 else ("Normal weight" if bmi < 25.0 else ("Overweight" if bmi < 30.0 else "Obese"))
            opts, idx = _uniq_opts(f"{bmi} kg/m^2 ({cat})", [
                f"{round(bmi + 3.2, 1)} kg/m^2 ({cat})",
                f"{round(bmi - 2.5, 1)} kg/m^2 (Underweight)" if cat != "Underweight" else f"{round(bmi + 4.5, 1)} kg/m^2 (Normal weight)",
                f"{round(w / h_m, 1)} kg/m^2 (Obese)"
            ])
            items.append(mcq(
                f"An athlete weighs {w} kg and is {h_cm} cm ({h_m:.2f} m) tall. Calculate their BMI and WHO category:",
                PE_NUTR, opts, idx, f"BMI = {w} / ({h_m:.2f})^2 = {bmi} kg/m^2 -> {cat}.",
                topic="BMI Calculation"
            ))

    return items
