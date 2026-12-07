"""
Additional ~190 Unique MCQs for CBSE Class 12 Physical Education (Code 048).
Covers all 10 prescribed units cleanly with Python-verified calculations.
"""

from .pe_helpers import (
    mcq,
    PE_MGMT, PE_CHILD, PE_YOGA, PE_CWSN, PE_NUTR,
    PE_TEST, PE_PHYS, PE_BIO, PE_PSY, PE_TRN,
)


def build_pe_mcqs_part3():
    qs = []

    # 1. Fixture & Management MCQs (25)
    for n in [10, 12, 14, 15, 16, 18, 20, 22, 24, 26, 28, 30]:
        p = 1
        while p < n:
            p *= 2
        byes = p - n
        upper_b = byes // 2 if byes % 2 == 0 else (byes - 1) // 2
        lower_b = byes - upper_b
        qs.append(mcq(
            f"In a knock-out tournament of {n} teams, how many total matches are played to decide the champion?",
            PE_MGMT,
            [str(n - 1), str(n), str(n - 2), str(n + 1)],
            0,
            f"Total matches in single knock-out = N - 1 = {n} - 1 = {n - 1}.",
            topic="Knock-out Fixture",
        ))
        if byes > 0:
            alt1 = upper_b if upper_b != lower_b else lower_b + 1
            alt2 = byes if byes not in (lower_b, alt1) else lower_b + 2
            alt3 = lower_b + 3 if (lower_b + 3) not in (lower_b, alt1, alt2) else lower_b + 4
            qs.append(mcq(
                f"If {n} teams participate in a knock-out tournament, how many byes are allotted to the lower half?",
                PE_MGMT,
                [str(lower_b), str(alt1), str(alt2), str(alt3)],
                0,
                f"Total byes = {p} - {n} = {byes}. Lower half receives {lower_b} byes.",
                topic="Knock-out Fixture",
            ))

    for n in [5, 7, 9, 11, 13]:
        m_dl = n * (n - 1)
        qs.append(mcq(
            f"In a double league tournament with {n} teams, what is the total number of matches played?",
            PE_MGMT,
            [str(m_dl), str(m_dl // 2), str(n - 1), str(m_dl + n)],
            0,
            f"Double league matches = N(N - 1) = {n}({n - 1}) = {m_dl}.",
            topic="League Fixture",
        ))

    # 2. Children & Women MCQs (20)
    child_mcqs = [
        ("Which postural deformity is also called 'Genu Valgum'?", ["Knock Knees", "Bow Legs", "Flat Foot", "Scoliosis"], 0, "Genu Valgum = Knock Knees."),
        ("Which postural deformity is clinically termed 'Genu Varum'?", ["Bow Legs", "Knock Knees", "Kyphosis", "Lordosis"], 0, "Genu Varum = Bow Legs."),
        ("Pes Planus is the medical term for which foot deformity?", ["Flat Foot", "Club Foot", "Hammer Toe", "High Arch"], 0, "Pes Planus = Flat Foot."),
        ("Which spinal deformity shows an inward curvature of the lumbar spine?", ["Lordosis", "Kyphosis", "Scoliosis", "Round Shoulders"], 0, "Lordosis = excessive lumbar inward curve."),
        ("Which spinal deformity presents as a lateral 'S' or 'C' curvature?", ["Scoliosis", "Kyphosis", "Lordosis", "Knock Knees"], 0, "Scoliosis = lateral curvature."),
        ("Chakrasana and Dhanurasana are most effective for correcting which upper-body posture?", ["Round Shoulders", "Flat Foot", "Bow Legs", "Knock Knees"], 0, "Both stretch tight pectorals and retract shoulders."),
        ("Horse riding is a classic corrective exercise recommended for:", ["Knock Knees", "Flat Foot", "Kyphosis", "Scoliosis"], 0, "Horse riding strengthens hip abductors and separates knees."),
        ("Picking up marbles with toes helps strengthen the foot arch in:", ["Flat Foot", "Bow Legs", "Lordosis", "Round Shoulders"], 0, "Trains intrinsic plantar muscles."),
        ("According to WHO, adults aged 18–64 should perform muscle-strengthening activities on at least:", ["2 days a week", "1 day a month", "7 days a week", "0 days if walking"], 0, "WHO advises >= 2 days/week of muscle strengthening."),
        ("For older adults (65+ years), WHO recommends multicomponent physical activity emphasizing balance on at least:", ["3 days a week", "1 day a week", "Once a month", "5 days of sprints"], 0, "WHO advises >= 3 days/week balance/functional training."),
        ("Absence of menstrual periods for three or more consecutive months in an athlete is called:", ["Amenorrhea", "Menarche", "Dysmenorrhea", "Menopause"], 0, "Amenorrhea = absence of menstruation."),
        ("The first onset of menstruation in adolescent females is termed:", ["Menarche", "Amenorrhea", "Osteopenia", "Oligomenorrhea"], 0, "Menarche = first menstrual period."),
        ("Which hormone drops sharply due to low energy availability in the Female Athlete Triad, impairing bone density?", ["Oestrogen", "Insulin", "Thyroxine", "Adrenaline"], 0, "Low oestrogen reduces calcium deposition in bone."),
        ("Which eating disorder involves binge eating followed by self-induced vomiting or excessive exercise?", ["Bulimia Nervosa", "Anorexia Nervosa", "Rickets", "Scurvy"], 0, "Bulimia Nervosa = binge-purge cycle."),
        ("Which vitamin deficiency in childhood is a primary cause of Bow Legs and Knock Knees?", ["Vitamin D", "Vitamin C", "Vitamin K", "Vitamin B12"], 0, "Vitamin D deficiency causes rickets."),
        ("Walking on the inner edge of the feet is a corrective exercise for:", ["Bow Legs", "Knock Knees", "Kyphosis", "Lordosis"], 0, "Helps correct outward tibial bowing."),
        ("Trikonasana (Triangle Pose) is particularly helpful in correcting:", ["Scoliosis", "Flat Foot", "Bow Legs", "Knock Knees"], 0, "Lateral stretch counters lateral spinal curve."),
        ("Halasana and Paschimottanasana are recommended corrective asanas for:", ["Lordosis", "Bow Legs", "Flat Foot", "Round Shoulders"], 0, "Stretch tight lumbar extensors."),
        ("Which age bracket does WHO define for the '60 minutes daily moderate-to-vigorous activity' guideline?", ["5–17 years", "18–64 years", "Under 1 year", "65+ years"], 0, "Children and adolescents aged 5–17 years."),
        ("Which female Indian athlete won Olympic medals in two consecutive editions (Rio 2016 and Tokyo 2020) in badminton?", ["P. V. Sindhu", "Saina Nehwal", "Mary Kom", "Mirabai Chanu"], 0, "P. V. Sindhu won silver (2016) and bronze (2020)."),
    ]
    for q_t, opts, idx, sol in child_mcqs:
        qs.append(mcq(q_t, PE_CHILD, opts, idx, sol, topic="Children & Women in Sports"))

    # 3. Yoga & Lifestyle Disease MCQs (20)
    yoga_mcqs = [
        ("Which supine relaxation pose is safest and most effective for lowering blood pressure in Hypertension?", ["Shavasana", "Kapalbhati", "Dhanurasana", "Sirsasana"], 0, "Shavasana induces deep parasympathetic relaxation."),
        ("Which asana translates to 'Frog Pose' and stimulates the pancreas for Diabetes management?", ["Mandukasana", "Tadasana", "Shavasana", "Vrikshasana"], 0, "Mandukasana gently compresses the pancreas."),
        ("Which breathing practice is strictly contraindicated in uncontrolled Hypertension and Heart Disease?", ["Kapalbhati", "Anulom-Vilom", "Shavasana", "Makarasana"], 0, "Forceful exhalations in Kapalbhati spike BP."),
        ("Uttanmandukasana is primarily prescribed for the management of:", ["Asthma and Back Pain", "Knock Knees", "Flat Foot", "Myopia"], 0, "Expands chest and strengthens back."),
        ("Which standing asana improves spinal alignment and helps expand the thoracic cage in Asthma?", ["Tadasana", "Pawanmuktasana", "Shavasana", "Mandukasana"], 0, "Tadasana aligns the spine and lifts ribcage."),
        ("Pawanmuktasana (Wind-Relieving Pose) should be avoided by individuals with:", ["Recent abdominal surgery or hernia", "Mild obesity", "Sedentary lifestyle", "Stiff calves"], 0, "Abdominal compression risks surgical/hernia strain."),
        ("Which prone pose literally means 'Crocodile Pose' and relaxes the lower back?", ["Makarasana", "Bhujangasana", "Halasana", "Trikonasana"], 0, "Makarasana relaxes lumbar muscles."),
        ("Katichakrasana is a standing spinal twist useful in managing:", ["Obesity and Hypertension", "Fractured femur", "Acute appendicitis", "Vertigo"], 0, "Gentle waist twist aids metabolism and relaxation."),
        ("In Ardha Matsyendrasana, twisting the torso massages which organ to aid Diabetes control?", ["Pancreas", "Thyroid", "Pituitary", "Ear drum"], 0, "Improves pancreatic insulin sensitivity."),
        ("Which asana resembles a 'Bow' and helps reduce abdominal fat in Obesity?", ["Dhanurasana", "Shavasana", "Vajrasana", "Sukhasana"], 0, "Dhanurasana tones abdominal organs."),
        ("Which asana can be safely practiced immediately after meals to aid digestion?", ["Vajrasana", "Halasana", "Chakrasana", "Dhanurasana"], 0, "Vajrasana is the only asana advised right after meals."),
        ("Gomukhasana helps open the chest and relieve stiffness in:", ["Asthma and Back Pain", "Acute shoulder dislocation", "Severe knee ligament tear", "Hernia"], 0, "Expands ribcage and stretches upper back."),
        ("Which pranayama involves alternate nostril breathing without breath retention?", ["Anulom-Vilom", "Bhastrika", "Kapalbhati", "Surya Bhedana"], 0, "Anulom-Vilom balances autonomic nervous system."),
        ("Sarala Matsyasana (Easy Fish Pose) opens the chest and throat, benefiting patients with:", ["Asthma", "Cervical fracture", "Severe vertigo", "Hernia"], 0, "Opens bronchi and thoracic cavity."),
        ("Paschimottanasana is contraindicated in patients suffering from:", ["Acute slip disc / sciatica", "Mild diabetes", "Obesity", "Sedentary stiffness"], 0, "Deep forward flexion worsens disc herniation."),
        ("Ushtrasana (Camel Pose) stretches the anterior torso and is helpful for:", ["Obesity, Asthma, and Back Pain", "Severe hypertension", "Migraine", "Neck fracture"], 0, "Opens chest and strengthens back."),
        ("Vakrasana is a simpler preparatory version of which spinal twist asana?", ["Ardha Matsyendrasana", "Bhujangasana", "Tadasana", "Halasana"], 0, "Vakrasana is a half-spinal twist."),
        ("Which BMI value marks the WHO threshold for Obesity in adults?", ["30.0 kg/m^2 or higher", "18.5 kg/m^2", "22.0 kg/m^2", "15.0 kg/m^2"], 0, "BMI >= 30 is classified as Obese."),
        ("In Urdhwahastasana, the arms are stretched:", ["Upward overhead with palms facing or interlocked", "Behind the lower back", "Crossed over the chest", "Resting on knees"], 0, "Urdhva = upward, Hasta = hands."),
        ("Bhujangasana should be avoided by individuals with:", ["Peptic ulcer or hernia", "Mild back stiffness", "Diabetes", "Asthma"], 0, "Prone extension stretches the anterior abdominal wall."),
    ]
    for q_t, opts, idx, sol in yoga_mcqs:
        qs.append(mcq(q_t, PE_YOGA, opts, idx, sol, topic="Yoga & Lifestyle"))

    # 4. CWSN MCQs (20)
    cwsn_mcqs = [
        ("Who founded the Stoke Mandeville Games in 1948, laying the foundation for the Paralympics?", ["Sir Ludwig Guttmann", "Pierre de Coubertin", "Eunice Kennedy Shriver", "G. D. Sondhi"], 0, "Sir Ludwig Guttmann pioneered wheelchair sports."),
        ("Where and when were the first official Paralympic Games held?", ["Rome, 1960", "London, 1948", "Paris, 1924", "Tokyo, 1964"], 0, "Rome 1960 hosted the first Paralympic Games."),
        ("What is the official motto of the Paralympic Movement?", ["Spirit in Motion", "Faster, Higher, Stronger", "Let me win", "Equality through Sport"], 0, "Paralympic motto: 'Spirit in Motion'."),
        ("Which organization oversees Special Olympics programmes in India (recognized in 2001)?", ["Special Olympics Bharat", "Paralympic Committee of India", "All India Deaf Sports Council", "Sports Authority of India"], 0, "Special Olympics Bharat serves athletes with intellectual disabilities."),
        ("When and where were the first Deaflympics (International Silent Games) held?", ["Paris, 1924", "Rome, 1960", "Chicago, 1968", "Berlin, 1936"], 0, "Paris 1924 was the first Deaflympics."),
        ("What minimum hearing loss in the better ear is required to compete in the Deaflympics?", ["55 dB", "20 dB", "15 dB", "90 dB"], 0, "Minimum 55 dB hearing loss in the better ear."),
        ("Are hearing aids or cochlear implants permitted during Deaflympics competition?", ["No, they are strictly prohibited", "Yes, mandatory", "Only in track finals", "Only for swimmers"], 0, "Prohibited during competition for fair equal conditions."),
        ("How many eligible impairment types are recognized in Paralympic Classification?", ["10", "3", "5", "15"], 0, "8 physical, 1 visual, 1 intellectual = 10 impairments."),
        ("In Special Olympics, what is the maximum allowed ability variance within a division?", ["15%", "50%", "5%", "75%"], 0, "Divisioning aims for <= 15% performance variance."),
        ("Which adaptive sport uses a bell-filled ball and blindfolds for athletes with visual impairment?", ["Goalball", "Boccia", "Wheelchair Rugby", "Sitting Volleyball"], 0, "Goalball is played with an audible ball."),
        ("Boccia is a precision ball sport specifically designed in the Paralympics for athletes with:", ["Severe cerebral palsy / motor coordination impairment", "Hearing loss only", "Visual impairment only", "Intellectual disability only"], 0, "Boccia tests muscle control and accuracy."),
        ("In Paralympic athletics, the prefix 'T' in classes like T11 or T44 stands for:", ["Track and jumping events", "Throwing events", "Table tennis", "Triathlon"], 0, "T = Track/Jump; F = Field throws."),
        ("In Paralympic athletics, the prefix 'F' in classes like F34 or F57 stands for:", ["Field (throwing) events", "Football", "Fencing", "Freestyle swimming"], 0, "F = Field throwing events."),
        ("Who founded Special Olympics International in 1968?", ["Eunice Kennedy Shriver", "Ludwig Guttmann", "Maria Montessori", "Helen Keller"], 0, "Eunice Kennedy Shriver founded Special Olympics."),
        ("Which visual signal replaces the starting gun in Deaflympics track events?", ["Flashing strobe/LED start lights", "Loud whistle", "Air horn", "Clapping"], 0, "Visual light cues ensure equal start reaction."),
        ("What does the acronym CWSN stand for in CBSE Physical Education?", ["Children With Special Needs", "Council for Women's Sports Network", "Central Welfare Sports Nodes", "Competitive Youth Sports Nations"], 0, "CWSN = Children With Special Needs."),
        ("Which strategy best supports an inclusive PE class for a student with Autism Spectrum Disorder?", ["Structured predictable routine with visual cues", "Sudden loud whistle changes", "Unstructured chaotic games", "Excluding from warm-up"], 0, "Predictable structure and visual schedules aid participation."),
        ("In Seated Volleyball, how does the court size and net height compare to able-bodied volleyball?", ["Smaller court and lower net", "Double court and higher net", "Same net height", "No net used"], 0, "Smaller court (10m x 6m) and lower net (1.15m men / 1.05m women)."),
        ("What is the primary goal of Divisioning in Special Olympics?", ["Ensure every athlete competes in a fair, competitive heat of similar ability", "Eliminate weaker athletes in Round 1", "Select only Olympic medallists", "Separate by height only"], 0, "Creates fair competition across ability levels."),
        ("Which Indian para-athlete won two Paralympic gold medals in javelin throw (Tokyo 2020 and Paris 2024)?", ["Sumit Antil", "Devendra Jhajharia", "Avani Lekhara", "Mariyappan Thangavelu"], 0, "Sumit Antil won F64 javelin gold in 2020 and 2024."),
    ]
    for q_t, opts, idx, sol in cwsn_mcqs:
        qs.append(mcq(q_t, PE_CWSN, opts, idx, sol, topic="CWSN & Adaptive Sports"))

    # 5. Sports & Nutrition MCQs (20)
    nutr_mcqs = [
        ("How many kilocalories does 1 gram of Carbohydrate provide?", ["4 kcal", "9 kcal", "7 kcal", "2 kcal"], 0, "Carbohydrates and proteins yield ~4 kcal/g."),
        ("How many kilocalories does 1 gram of Fat provide?", ["9 kcal", "4 kcal", "5 kcal", "12 kcal"], 0, "Fats yield ~9 kcal/g."),
        ("Which mineral is the core component of Haemoglobin for oxygen transport?", ["Iron", "Calcium", "Iodine", "Fluoride"], 0, "Iron deficiency leads to anaemia."),
        ("Deficiency of Vitamin C causes which disease?", ["Scurvy", "Rickets", "Beriberi", "Goitre"], 0, "Vitamin C deficiency causes bleeding gums/scurvy."),
        ("Deficiency of Vitamin B1 (Thiamine) causes:", ["Beriberi", "Pellagra", "Night Blindness", "Scurvy"], 0, "Thiamine deficiency causes Beriberi."),
        ("Which vitamin is essential for blood clotting?", ["Vitamin K", "Vitamin A", "Vitamin C", "Vitamin B6"], 0, "Vitamin K synthesizes clotting factors."),
        ("Which set contains ONLY water-soluble vitamins?", ["Vitamin B-complex and Vitamin C", "Vitamin A and Vitamin D", "Vitamin E and Vitamin K", "Vitamin D and Vitamin K"], 0, "B-complex and C are water-soluble."),
        ("Which set contains ONLY fat-soluble vitamins?", ["Vitamins A, D, E, and K", "Vitamins B1, B2, C", "Vitamins C and B12", "Vitamins B6 and Folate"], 0, "A, D, E, K are fat-soluble."),
        ("Roughage (dietary fibre) is classified as a:", ["Non-nutritive component of diet", "Macronutrient yielding 9 kcal/g", "Trace mineral", "Fat-soluble vitamin"], 0, "Fibre provides bulk without calories."),
        ("Which condition is an immune-system IgE reaction to a food protein such as peanuts?", ["Food Allergy", "Food Intolerance", "Dehydration", "BMI Deficit"], 0, "Allergies involve immune response; intolerance is digestive."),
        ("Lactose bloating due to insufficient lactase enzyme is an example of:", ["Food Intolerance", "Food Allergy", "Anaphylaxis", "Vitamin Toxicity"], 0, "Enzyme deficiency causes food intolerance."),
        ("What is the recommended carbohydrate-to-protein ratio in a post-endurance recovery snack?", ["3:1 to 4:1", "1:10", "10:1 fat to carb", "0:1"], 0, "3:1–4:1 carbs to protein speeds glycogen and muscle recovery."),
        ("Which mineral deficiency causes Goitre (enlarged thyroid gland)?", ["Iodine", "Iron", "Sodium", "Phosphorus"], 0, "Iodine is needed for thyroid hormone."),
        ("Which WHO BMI range defines 'Normal / Healthy Weight' for adults?", ["18.5 to 24.9 kg/m^2", "12.0 to 16.0 kg/m^2", "25.0 to 29.9 kg/m^2", "30.0 to 34.9 kg/m^2"], 0, "18.5–24.9 is normal weight."),
        ("Which WHO BMI range classifies an adult as 'Overweight'?", ["25.0 to 29.9 kg/m^2", "18.5 to 24.9 kg/m^2", "Below 18.5 kg/m^2", "Above 40.0 kg/m^2"], 0, "25.0–29.9 is overweight."),
        ("Which phytochemical group gives bright colours to berries and acts as an antioxidant?", ["Anthocyanins / Flavonoids", "Saturated trans fats", "Sodium chloride", "Casein"], 0, "Plant pigments act as antioxidants."),
        ("Approximately what percentage of adult human body weight is Water?", ["60%–70%", "10%–15%", "95%", "5%"], 0, "Water makes up ~60–70% of body mass."),
        ("Which electrolyte is lost in the largest quantity through sweat during prolonged exercise?", ["Sodium", "Iron", "Zinc", "Iodine"], 0, "Sodium is the primary sweat electrolyte."),
        ("What is the main nutritional pitfall of skipping meals to lose weight rapidly?", ["Slows basal metabolic rate and causes lean muscle loss", "Increases bone density", "Builds glycogen stores", "Improves reaction time"], 0, "Crash dieting lowers BMR and breaks down muscle."),
        ("Which nutrient should form 55%–65% of an endurance athlete's total daily energy intake?", ["Carbohydrates", "Fats", "Minerals", "Alcohol"], 0, "Carbs are primary aerobic/anaerobic fuel."),
    ]
    for q_t, opts, idx, sol in nutr_mcqs:
        qs.append(mcq(q_t, PE_NUTR, opts, idx, sol, topic="Sports Nutrition"))

    # 6. Test & Measurement MCQs (20)
    test_mcqs = [
        ("Which SAI Khelo India Fitness Test item (ages 5–8) measures static balance?", ["Flamingo Balance Test", "Plate Tapping Test", "50 m Dash", "600 m Run/Walk"], 0, "Flamingo Balance counts falls on a beam in 60 s."),
        ("Which SAI Khelo India test (ages 5–8) measures limb speed and coordination?", ["Plate Tapping Test", "Flamingo Balance Test", "Sit and Reach", "Arm Curl"], 0, "25 cycles (50 taps) between discs 60 cm apart."),
        ("In the Plate Tapping Test, what is the centre-to-centre distance between the two yellow discs?", ["60 cm", "20 cm", "100 cm", "15 cm"], 0, "Standard spacing is 60 cm."),
        ("In the SAI Khelo India battery (9–18 yrs), which test measures abdominal strength and endurance?", ["Partial Curl-Up", "Push-Ups", "50 m Dash", "Sit and Reach"], 0, "Partial Curl-Up tests abdominal endurance."),
        ("In the SAI Khelo India battery (9–18 yrs), girls perform which upper-body strength test?", ["Modified Push-Ups (knees on floor)", "100 kg Bench Press", "Arm Curl 10 lb", "600 m Walk"], 0, "Girls perform Modified Push-Ups."),
        ("What fitness component does the Sit and Reach Test measure?", ["Lower-back and hamstring flexibility", "Upper-body explosive power", "Aerobic VO2 max", "Hand-eye agility"], 0, "Measures posterior chain flexibility."),
        ("In the Rikli and Jones Senior Citizen Fitness Test, how long is the Chair Stand Test?", ["30 seconds", "60 seconds", "3 minutes", "6 minutes"], 0, "30-second Chair Stand Test."),
        ("In the Rikli and Jones Arm Curl Test, what dumbbell weights are used for women and men respectively?", ["5 lb (women) and 8 lb (men)", "2 lb and 4 lb", "10 lb and 20 lb", "15 lb and 25 lb"], 0, "5 lb for women, 8 lb for men."),
        ("Which Rikli and Jones test measures agility and dynamic balance in senior citizens?", ["8-Foot Up-and-Go Test", "Back Scratch Test", "Six-Minute Walk Test", "Arm Curl Test"], 0, "Rise, walk around cone at 8 ft, and sit."),
        ("Which Rikli and Jones test measures upper-body (shoulder) flexibility?", ["Back Scratch Test", "Chair Sit-and-Reach", "Chair Stand Test", "8-Foot Up-and-Go"], 0, "Back Scratch measures shoulder ROM."),
        ("In the Rikli and Jones Six-Minute Walk Test, what is the perimeter of the rectangular course?", ["50 yards (45.7 m)", "400 metres", "100 yards", "10 metres"], 0, "Standard 50-yard rectangular loop."),
        ("Who developed the Harvard Step Test in 1943?", ["Lucien Brouha and associates", "Rikli and Jones", "Carl Jung", "Dr. Kenneth Cooper"], 0, "Lucien Brouha at Harvard Fatigue Lab (1943)."),
        ("What is the standard stepping cadence in the Harvard Step Test?", ["30 steps per minute", "60 steps per minute", "15 steps per minute", "100 steps per minute"], 0, "30 steps/min (120 bpm metronome)."),
        ("What is the bench height for women in the Harvard Step Test?", ["16 inches", "20 inches", "24 inches", "10 inches"], 0, "Men: 20 inches; Women: 16 inches."),
        ("In the Harvard Step Test, recovery pulse is counted for 30 seconds at:", ["1–1.5, 2–2.5, and 3–3.5 minutes", "0–0.5, 1–1.5, and 5–5.5 minutes", "10–15 minutes", "Only once at 5 minutes"], 0, "Three 30-s recovery intervals."),
        ("What does BMR stand for in fitness and nutrition assessment?", ["Basal Metabolic Rate", "Body Mass Ratio", "Basic Muscle Recovery", "Blood Oxygen Rate"], 0, "Basal Metabolic Rate."),
        ("Which motor educability test consists of Front Roll, Back Roll, Jumping Half-Turns, and Jumping Full-Turns?", ["Johnsen–Methney Test", "Harvard Step Test", "Barrow Motor Ability Test", "Cooper 12-min Run"], 0, "Johnsen–Methney Test of Motor Educability."),
        ("In SAI Khelo India 600 m Run/Walk, what component of fitness is assessed?", ["Cardiovascular endurance", "Static balance", "Shoulder flexibility", "Grip strength"], 0, "600 m assesses aerobic/cardiovascular endurance."),
        ("Which Rikli and Jones test measures lower-body flexibility?", ["Chair Sit-and-Reach Test", "Back Scratch Test", "Arm Curl Test", "Chair Stand Test"], 0, "Chair Sit-and-Reach tests hamstring flexibility."),
        ("A Harvard Step Test Fitness Index score above 90 is classified as:", ["Excellent", "Poor", "Low Average", "Needs Urgent Medical Care"], 0, "FI > 90 is rated Excellent."),
    ]
    for q_t, opts, idx, sol in test_mcqs:
        qs.append(mcq(q_t, PE_TEST, opts, idx, sol, topic="Fitness Testing"))

    # 7. Physiology & Injuries MCQs (20)
    phys_mcqs = [
        ("What is the formula for Cardiac Output (Q)?", ["Heart Rate × Stroke Volume", "Heart Rate / Stroke Volume", "Tidal Volume × Vital Capacity", "Mass × Acceleration"], 0, "Q = HR × SV."),
        ("Which muscle fibre type is best suited for marathon running due to high mitochondrial density?", ["Type I (Slow-Twitch / Red fibres)", "Type IIb (Fast-Twitch)", "Cardiac pacemaker only", "Smooth visceral fibres"], 0, "Slow-twitch fibres are fatigue-resistant and aerobic."),
        ("Which muscle fibre type dominates in 100 m sprinters and shot putters?", ["Type II (Fast-Twitch / White fibres)", "Type I (Slow-Twitch)", "Smooth muscle", "Cartilage"], 0, "Fast-twitch fibres contract rapidly with high force."),
        ("Resting heart rate below 60 bpm in a well-trained endurance athlete is called:", ["Athletic Bradycardia", "Tachycardia", "Hypertension", "Arrhythmia"], 0, "Higher stroke volume allows lower resting HR."),
        ("The maximum volume of air exhaled after the deepest possible inhalation is called:", ["Vital Capacity", "Tidal Volume", "Residual Volume", "Minute Ventilation"], 0, "Vital Capacity = TV + IRV + ERV."),
        ("A stretched or torn ligament around a joint is classified as a:", ["Sprain", "Strain", "Contusion", "Abrasion"], 0, "Sprain = ligament injury; Strain = muscle/tendon."),
        ("A stretched or torn muscle or tendon is classified as a:", ["Strain", "Sprain", "Dislocation", "Greenstick fracture"], 0, "Strain affects muscle or tendon."),
        ("What does the 'I' in the PRICE first-aid protocol stand for?", ["Ice", "Injection", "Incision", "Immersion in hot water"], 0, "Protection, Rest, Ice, Compression, Elevation."),
        ("A superficial skin scrape caused by sliding on a rough surface is an:", ["Abrasion", "Laceration", "Contusion", "Comminuted fracture"], 0, "Abrasion scrapes the outer epidermis."),
        ("A bruise caused by a direct blunt blow without breaking the skin is a:", ["Contusion", "Incision", "Sprain", "Abrasion"], 0, "Contusion = internal capillary bleeding under intact skin."),
        ("An incomplete fracture where a child's flexible bone bends and cracks on one side is a:", ["Greenstick Fracture", "Comminuted Fracture", "Compound Fracture", "Impacted Fracture"], 0, "Common in children's pliable bones."),
        ("A fracture in which the broken bone shatters into three or more fragments is called:", ["Comminuted Fracture", "Greenstick Fracture", "Simple Fracture", "Hairline Abrasion"], 0, "Comminuted = splintered into multiple pieces."),
        ("An open fracture where the broken bone pierces through the skin is a:", ["Compound Fracture", "Simple Fracture", "Greenstick Fracture", "Stress Contusion"], 0, "Compound (open) fracture breaks the skin."),
        ("The age-related progressive loss of skeletal muscle mass and strength is termed:", ["Sarcopenia", "Osteoporosis", "Bradycardia", "Hypertrophy"], 0, "Sarcopenia = age-related muscle loss."),
        ("Which physiological factor primarily determines Flexibility?", ["Joint structure and muscle/tendon elasticity", "Resting heart rate", "Haemoglobin level", "ATP-CP stores"], 0, "Joint anatomy and tissue extensibility govern ROM."),
        ("An athlete has HR = 70 bpm and SV = 80 mL/beat. What is the Cardiac Output?", ["5.6 L/min", "4.2 L/min", "7.0 L/min", "8.0 L/min"], 0, "70 × 80 = 5600 mL/min = 5.6 L/min."),
        ("Which immediate first aid is essential for a suspected shoulder dislocation?", ["Immobilize in a sling and seek medical care without forcing reduction", "Pull the arm forcefully back into socket", "Apply hot oil massage", "Ask the player to keep playing"], 0, "Never attempt forceful reduction on field."),
        ("An irregular deep tear in soft tissue caused by a blunt/jagged object is a:", ["Laceration", "Incision", "Abrasion", "Contusion"], 0, "Laceration = jagged tear; Incision = clean sharp cut."),
        ("A clean, straight cut caused by a sharp edge like glass or cleats is an:", ["Incision", "Contusion", "Sprain", "Greenstick"], 0, "Incision has smooth, clean edges."),
        ("Regular aerobic training increases the density of tiny blood vessels around muscle fibres, known as:", ["Capillarisation", "Calcification", "Ossification", "Sarcopenia"], 0, "Capillarisation improves O2 delivery."),
    ]
    for q_t, opts, idx, sol in phys_mcqs:
        qs.append(mcq(q_t, PE_PHYS, opts, idx, sol, topic="Physiology & Injuries"))

    # 8. Biomechanics MCQs (15)
    bio_mcqs = [
        ("Newton's First Law of Motion is also known as the Law of:", ["Inertia", "Acceleration", "Action-Reaction", "Gravitation"], 0, "Body stays at rest or uniform motion unless acted on by external force."),
        ("Which Newton's Law is expressed mathematically as F = m × a?", ["Second Law (Law of Acceleration)", "First Law", "Third Law", "Law of Equilibrium"], 0, "Force equals mass times acceleration."),
        ("A swimmer pushing water backward to propel forward demonstrates Newton's:", ["Third Law (Action-Reaction)", "First Law", "Second Law only", "Law of Levers"], 0, "Equal and opposite reaction force."),
        ("Which lever class has the Fulcrum positioned between the Effort and the Load?", ["Class 1 Lever", "Class 2 Lever", "Class 3 Lever", "Class 4 Lever"], 0, "Class 1: E-F-L (e.g., see-saw, neck extension)."),
        ("Standing on tiptoes (calf raise) is an example of which lever class?", ["Class 2 Lever", "Class 1 Lever", "Class 3 Lever", "No lever"], 0, "Class 2: F-L-E (ball of foot = fulcrum, body weight = load, gastrocnemius = effort)."),
        ("A bicep curl and kicking a football are predominantly examples of:", ["Class 3 Levers", "Class 1 Levers", "Class 2 Levers", "Fixed pulleys"], 0, "Class 3: F-E-L, maximizing speed and range of motion."),
        ("Which lever class ALWAYS has a Mechanical Advantage greater than 1?", ["Class 2 Lever", "Class 3 Lever", "Class 1 only when effort arm < load arm", "None"], 0, "Effort arm > load arm in Class 2."),
        ("To increase stability in wrestling, an athlete should:", ["Widen the Base of Support and lower the Centre of Gravity", "Stand on one toe with arms raised", "Narrow the stance", "Lean outside the base of support"], 0, "Wider BOS and lower COG maximize stability."),
        ("In vacuum (zero air resistance), which launch angle produces maximum horizontal range when release and landing heights are equal?", ["45 degrees", "15 degrees", "75 degrees", "90 degrees"], 0, "45 degrees maximizes R = v^2 sin(2θ)/g."),
        ("Why is the optimal release angle in Shot Put around 40–42 degrees rather than 45 degrees?", ["Because release height is above ground landing height", "Because gravity acts sideways", "Because shot put has backspin", "Because mass is 0 kg"], 0, "Positive release height shifts optimal angle below 45 deg."),
        ("Which aerodynamic effect causes a football with topspin to dip sharply downward?", ["Magnus Effect", "Pascal's Law", "Archimedes' Principle", "Hooke's Law"], 0, "Spin creates perpendicular pressure difference."),
        ("Applying chalk (magnesium carbonate) to hands in gymnastics is done to:", ["Increase friction for a secure grip", "Eliminate all friction", "Lower Centre of Gravity", "Increase air drag"], 0, "Absorbs sweat and raises static friction."),
        ("Waxing skis before a downhill race is done to:", ["Reduce sliding friction on snow", "Increase static friction", "Increase air resistance", "Shift lever class"], 0, "Lowers kinetic friction for higher speed."),
        ("Wearing a streamlined teardrop helmet in cycling primarily reduces:", ["Form / Air Drag", "Static Friction", "Gravitational mass", "Muscle hypertrophy"], 0, "Streamlining minimizes pressure drag."),
        ("When a high jumper uses the Fosbury Flop, the Centre of Gravity:", ["Can pass slightly below the bar while the body clears above", "Rises 1 metre above the head", "Remains stationary on the ground", "Disappears mid-air"], 0, "Arching body lowers COG relative to body segments."),
    ]
    for q_t, opts, idx, sol in bio_mcqs:
        qs.append(mcq(q_t, PE_BIO, opts, idx, sol, topic="Sports Biomechanics"))

    # 9. Psychology MCQs (15)
    psy_mcqs = [
        ("Who classified human personality into Introverts, Extroverts, and Ambiverts?", ["Carl Jung", "William Sheldon", "Sigmund Freud", "B. F. Skinner"], 0, "Carl Jung's typology."),
        ("Which Big Five (OCEAN) personality trait reflects organization, discipline, and persistence?", ["Conscientiousness", "Neuroticism", "Openness", "Extraversion"], 0, "Conscientiousness predicts training adherence."),
        ("Which Big Five trait is associated with emotional instability, anxiety, and mood swings?", ["Neuroticism", "Agreeableness", "Conscientiousness", "Openness"], 0, "High neuroticism correlates with competitive anxiety."),
        ("Playing a sport purely for internal joy, mastery, and personal satisfaction is:", ["Intrinsic Motivation", "Extrinsic Motivation", "Hostile Aggression", "Cognitive Dissonance"], 0, "Intrinsic = internal reward."),
        ("Competing mainly for prize money, trophies, or social fame is an example of:", ["Extrinsic Motivation", "Intrinsic Motivation", "Self-Talk", "Mental Imagery"], 0, "Extrinsic = external rewards."),
        ("A deliberate foul committed out of anger with the primary goal of injuring an opponent is:", ["Hostile Aggression", "Assertive Behaviour", "Instrumental Aggression", "Intrinsic Motivation"], 0, "Hostile aggression aims to harm."),
        ("High-intensity, legal physical effort without any intent to injure is called:", ["Assertive Behaviour", "Hostile Aggression", "Unsportsmanlike Conduct", "Passive Avoidance"], 0, "Assertive play stays within rules with no malice."),
        ("In SMART goal setting, what does the letter 'A' stand for?", ["Achievable (or Attainable)", "Aggressive", "Annual", "Automated"], 0, "Specific, Measurable, Achievable, Relevant, Time-bound."),
        ("Rehearsing a successful free-throw or vault vividly in one's mind using all senses is:", ["Mental Imagery (Visualization)", "Hostile Aggression", "Ballistic Stretching", "Somatotyping"], 0, "Mental imagery activates motor neural pathways."),
        ("According to the Inverted-U Hypothesis, optimal performance occurs at:", ["A moderate/optimal level of arousal", "Zero arousal (sleep)", "Extreme panic", "Maximum anger"], 0, "Too low or too high arousal reduces performance."),
        ("In Sheldon's Somatotype classification, a muscular, athletic build with broad shoulders is:", ["Mesomorph", "Endomorph", "Ectomorph", "Ambivert"], 0, "Mesomorph = muscular athletic build."),
        ("In Sheldon's Somatotypes, a lean, linear build suited to marathon or high jump is:", ["Ectomorph", "Endomorph", "Mesomorph", "Extrovert"], 0, "Ectomorph = slender, linear physique."),
        ("Using positive phrases like 'Smooth rhythm, eyes on target' before a shot is an example of:", ["Self-Talk", "Hostile Aggression", "Extrinsic Bribery", "Sarcopenia"], 0, "Instructional/motivational self-talk regulates focus."),
        ("Which Big Five trait reflects friendliness, cooperation, and team harmony?", ["Agreeableness", "Neuroticism", "Introversion", "Conscientiousness"], 0, "Agreeableness supports team cohesion."),
        ("An athlete who balances both quiet focus and social team interaction is classified by Jung as:", ["Ambivert", "Endomorph", "Sanguine", "Mesomorph"], 0, "Ambivert combines introvert and extrovert traits."),
    ]
    for q_t, opts, idx, sol in psy_mcqs:
        qs.append(mcq(q_t, PE_PSY, opts, idx, sol, topic="Sports Psychology"))

    # 10. Training in Sports MCQs (15)
    trn_mcqs = [
        ("In periodization, what is the longest training cycle typically spanning 9–12 months or an Olympic quadrennial?", ["Macrocycle", "Mesocycle", "Microcycle", "Nanocycle"], 0, "Macrocycle = annual/long-term plan."),
        ("A medium-length training block lasting 3 to 6 weeks is called a:", ["Mesocycle", "Macrocycle", "Microcycle", "Megacycle"], 0, "Mesocycle = 3–6 weeks."),
        ("A short weekly training plan lasting 5 to 10 days is a:", ["Microcycle", "Macrocycle", "Mesocycle", "Decacycle"], 0, "Microcycle = weekly plan."),
        ("Plank hold and wall-sit, where muscle tension develops without visible joint movement, are:", ["Isometric exercises", "Isotonic exercises", "Isokinetic exercises", "Ballistic exercises"], 0, "Iso = same, metric = length."),
        ("Squats and bicep curls, where muscles shorten and lengthen against a constant external weight, are:", ["Isotonic exercises", "Isometric exercises", "Isokinetic exercises", "Static stretches"], 0, "Isotonic = concentric & eccentric movement."),
        ("Which strength method uses specialized machines (e.g., Cybex) to keep movement speed constant throughout the range of motion?", ["Isokinetic training", "Isometric training", "Fartlek training", "Continuous training"], 0, "Isokinetic = constant angular velocity."),
        ("The Swedish word 'Fartlek' literally translates to:", ["Speed Play", "Slow Walk", "Heavy Lift", "Static Hold"], 0, "Fartlek = 'Speed Play'."),
        ("Which endurance method alternates high-intensity bursts with incomplete active recovery periods?", ["Interval Training", "Continuous Training", "Isometric Hold", "Static Stretching"], 0, "Interval training uses timed work-rest ratios."),
        ("Which stretching method uses a partner-assisted 'contract-relax' sequence for maximal flexibility gains?", ["PNF Stretching", "Static Stretching", "Dynamic Stretching", "Passive Ballistic"], 0, "Proprioceptive Neuromuscular Facilitation (PNF)."),
        ("Which coordinative ability helps a gymnast or diver sense and adjust body position in space?", ["Orientation Ability", "Rhythm Ability", "Reaction Ability", "Coupling Ability"], 0, "Orientation = spatial body awareness."),
        ("Which coordinative ability synchronizes movements of different body parts (e.g., arms and legs in butterfly stroke)?", ["Coupling Ability", "Orientation Ability", "Balance Ability", "Adaptation Ability"], 0, "Coupling = combining partial body movements."),
        ("Explosive Strength is the combination of:", ["Strength and Speed", "Strength and Flexibility", "Endurance and Balance", "Agility and Reaction only"], 0, "Power = Force × Velocity (Strength + Speed)."),
        ("Which speed training method involves running over 800 m+ at a uniform near-maximal pace?", ["Pace Runs", "Acceleration Runs", "Isometric Holds", "PNF"], 0, "Pace runs build speed endurance."),
        ("According to the Principle of Overload, adaptation occurs only when training load:", ["Exceeds the athlete's habitual daily demand", "Remains below walking intensity", "Never changes for years", "Eliminates all rest days"], 0, "Suprathreshold stimulus triggers supercompensation."),
        ("What is the Maximum Heart Rate (220 - age) of a 20-year-old athlete?", ["200 bpm", "180 bpm", "220 bpm", "160 bpm"], 0, "220 - 20 = 200 bpm."),
    ]
    for q_t, opts, idx, sol in trn_mcqs:
        qs.append(mcq(q_t, PE_TRN, opts, idx, sol, topic="Sports Training"))

    return qs
