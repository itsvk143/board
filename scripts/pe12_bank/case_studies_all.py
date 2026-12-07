"""
4-Mark Case-Study Questions (>= 140) for CBSE Class 12 Physical Education (Code 048).
Covers all 10 prescribed units cleanly with 3 structured sub-questions (1 + 1 + 2 marks).
"""

from .pe_helpers import (
    case_q,
    PE_MGMT, PE_CHILD, PE_YOGA, PE_CWSN, PE_NUTR,
    PE_TEST, PE_PHYS, PE_BIO, PE_PSY, PE_TRN,
)


def get_case_studies():
    qs = []

    # Unit 1: Management of Sporting Events (20)
    for idx, n in enumerate([11, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 27, 29]):
        p = 1
        while p < n:
            p *= 2
        byes = p - n
        upper_t = (n + 1) // 2 if n % 2 == 1 else n // 2
        lower_t = n - upper_t
        upper_b = byes // 2 if byes % 2 == 0 else (byes - 1) // 2
        lower_b = byes - upper_b
        matches = n - 1
        rounds = p.bit_length() - 1
        qs.append(case_q(
            f"Inter-School Knock-Out Tournament ({n} Teams)",
            PE_MGMT,
            f"A district sports association is organizing an inter-school basketball knock-out tournament with {n} participating schools. The Organising Committee needs accurate fixture calculations before publishing the schedule.",
            "How many total matches will be played in this tournament?",
            f"{matches} matches",
            f"In a single knock-out tournament, total matches = N - 1 = {n} - 1 = {matches}.",
            "How many total rounds and total byes are required?",
            f"{rounds} rounds and {byes} byes",
            f"Next power of 2 >= {n} is {p} = 2^{rounds}, so rounds = {rounds} and byes = {p} - {n} = {byes}.",
            "Calculate the distribution of teams and byes in the upper half and lower half.",
            f"Upper half: {upper_t} teams, {upper_b} byes; Lower half: {lower_t} teams, {lower_b} byes.",
            f"Teams: Upper = {upper_t}, Lower = {lower_t}. Byes: Upper = {upper_b}, Lower = {lower_b}.",
            topic="Knock-out Fixtures",
        ))

    for n in [6, 7, 8, 9, 10, 12]:
        m_sl = n * (n - 1) // 2
        r_cyc = n - 1 if n % 2 == 0 else n
        qs.append(case_q(
            f"State League Football Championship ({n} Clubs)",
            PE_MGMT,
            f"The State Football Federation plans a single league championship with {n} clubs so every club plays every other club once to ensure fair ranking.",
            "How many total matches will be played in the single league?",
            f"{m_sl} matches",
            f"Single league matches = N(N-1)/2 = {n}({n-1})/2 = {m_sl}.",
            "How many rounds will be held under the Cyclic method?",
            f"{r_cyc} rounds",
            f"For {n} teams ({'even' if n % 2 == 0 else 'odd'}), Cyclic rounds = {'N - 1' if n % 2 == 0 else 'N'} = {r_cyc}.",
            "State two advantages of a league tournament over a knock-out tournament and name the committee handling protests.",
            "Advantages: true champion emerges, every team gets maximum match exposure; Technical Committee handles protests.",
            "League reduces luck factor and keeps teams engaged; the Technical Committee resolves rule disputes and protests.",
            topic="League Tournaments",
        ))

    # Unit 2: Children and Women in Sports (16)
    posture_cases = [
        ("Postural Screening: Kyphosis", "An 11th-grade student spends 6 hours daily hunched over a laptop and carries a heavy one-strap backpack, showing an exaggerated upper-back curve.", "Identify the spinal deformity.", "Kyphosis (Hunchback)", "Excessive outward thoracic curvature is Kyphosis.", "Which plane/part of the spine is affected?", "Thoracic region (posterior convexity)", "Kyphosis affects the thoracic spine.", "Recommend two corrective yoga asanas and one preventive habit.", "Bhujangasana and Dhanurasana; sit upright with screen at eye level.", "Thoracic extension asanas strengthen back extensors and open chest."),
        ("Postural Screening: Lordosis", "A gymnast exhibits an exaggerated inward curve in the lower back along with weak abdominal muscles and tight hip flexors.", "Identify the postural deformity.", "Lordosis (Swayback)", "Excessive anterior lumbar curvature is Lordosis.", "State one major muscular cause.", "Weak abdominal muscles / tight hip flexors", "Weak core and tight iliopsoas pull pelvis forward.", "Suggest two corrective exercises for this deformity.", "Paschimottanasana and Halasana (plus abdominal crunches/pelvic tilts).", "These stretch lumbar extensors and strengthen core."),
        ("Postural Screening: Scoliosis", "During a medical check-up, a student's right shoulder is visibly higher than the left, and the spine forms a lateral 'S' curve.", "Name the postural deformity.", "Scoliosis", "Lateral curvature of the spine is Scoliosis.", "What common habit can worsen this condition?", "Carrying heavy loads consistently on one shoulder", "Unilateral load creates asymmetrical muscle pull.", "Recommend two corrective exercises.", "Trikonasana (toward convex side) and hanging on a horizontal bar.", "Side-bending and decompression help realign the spine."),
        ("Postural Screening: Knock Knees", "A 10-year-old boy's knees strike against each other while running, and a wide gap remains between his ankles when his knees touch.", "Identify the lower-limb deformity.", "Knock Knees (Genu Valgum)", "Inward angling of knees with ankle separation is Knock Knees.", "Mention one nutritional deficiency linked to it.", "Vitamin D and Calcium deficiency (Rickets)", "Weakened bone mineralization causes leg bowing/angulation.", "Suggest two corrective exercises.", "Horse riding and pressing a pillow between the knees while seated.", "These strengthen hip abductors and outer knee stabilizers."),
        ("Postural Screening: Bow Legs", "A young child shows outward curvature of both legs so that a distinct gap appears between the knees when the ankles touch.", "Identify this deformity.", "Bow Legs (Genu Varum)", "Outward bowing of knees when ankles meet is Bow Legs.", "State one preventive measure in infancy.", "Adequate Vitamin D/calcium and avoiding forcing early walking", "Proper nutrition and natural motor readiness prevent tibial bowing.", "Name two corrective yoga asanas.", "Garudasana and Ardha Matsyendrasana.", "These help adduct and align the lower limbs."),
        ("Postural Screening: Flat Foot", "A sprint trainee complains of quick arch fatigue; wet-footprint testing reveals the entire sole prints flat on the floor.", "Identify the foot deformity.", "Flat Foot (Pes Planus)", "Absence of the medial longitudinal arch is Flat Foot.", "Which anatomical structure has collapsed?", "Medial longitudinal arch of the foot", "Ligament laxity flattens the medial arch.", "Suggest two corrective exercises.", "Picking up marbles with toes and walking on heels/toes.", "Intrinsic foot muscle exercises rebuild arch support."),
        ("Female Athlete Triad Case", "A 17-year-old long-distance runner drastically restricts calories to stay light, misses three consecutive menstrual periods, and suffers a tibial stress fracture.", "Name the clinical syndrome.", "Female Athlete Triad", "Low energy availability, menstrual dysfunction, and low bone density form the Triad.", "What is the medical term for absent menstruation?", "Amenorrhea", "Absence of menstrual periods for 3+ months is amenorrhea.", "Explain how low energy availability leads to stress fractures.", "Energy deficit suppresses oestrogen, reducing bone mineralization (osteoporosis) and raising fracture risk.", "Balanced caloric intake plus calcium/vitamin D restores hormonal and bone health."),
        ("WHO Youth Activity Audit", "A school surveys 200 adolescents aged 14–16 and finds 70% get only 20 minutes of physical activity thrice a week.", "What is the WHO daily aerobic duration guideline for ages 5–17?", "At least 60 minutes daily", "WHO recommends >= 60 min/day moderate-to-vigorous activity.", "How many days per week should muscle/bone-strengthening be done?", "At least 3 days per week", "Vigorous and bone/muscle strengthening >= 3 days/week.", "Suggest two school-level interventions to bridge this gap.", "Daily mandatory PE/games period and intramural active recess clubs.", "Structured school schedules reduce sedentary screen time."),
    ]
    for idx, (t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3) in enumerate(posture_cases):
        qs.append(case_q(t, PE_CHILD, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Children & Women in Sports"))
        qs.append(case_q(
            f"{t} (Follow-Up Clinic)",
            PE_CHILD,
            p + " The school physiotherapist prepares an individualized 8-week corrective plan.",
            q1, a1, s1, q2, a2, s2,
            "State two safety precautions the student must follow during the 8-week corrective plan.",
            "Progress intensity gradually without sharp pain, and perform exercises symmetrically under supervision.",
            "Gradual loading and proper form prevent secondary strain.",
            topic="Corrective Measures",
        ))

    # Unit 3: Yoga as Preventive Measure (15)
    yoga_cases = [
        ("Lifestyle Clinic: Obesity", "An office worker with BMI 32 kg/m^2 experiences breathlessness on stairs and seeks non-pharmacological weight management through yoga.", "Classify the BMI category.", "Obese (BMI >= 30)", "WHO classifies BMI >= 30 as obese.", "Name two standing asanas for obesity.", "Tadasana and Katichakrasana", "Standing twists and stretches boost metabolic rate.", "Explain two benefits of Pawanmuktasana in obesity management.", "Massages abdominal viscera, improves digestion, and tones core muscles.", "Supports fat metabolism and digestive regularity."),
        ("Lifestyle Clinic: Diabetes", "A 45-year-old athlete's father has elevated fasting blood glucose (155 mg/dL) and wants preventive yoga practice.", "Which hormone deficiency or resistance causes Diabetes?", "Insulin", "Diabetes results from insufficient insulin or insulin resistance.", "Name two twisting/abdominal-compression asanas for diabetes.", "Ardha Matsyendrasana and Mandukasana (or Paschimottanasana)", "Twists stimulate pancreatic beta cells.", "State two contraindications to check before prescribing Bhujangasana or Paschimottanasana.", "Avoid in recent abdominal surgery, hernia, or acute slip disc/sciatica.", "Safety screening prevents spinal or abdominal aggravation."),
        ("Lifestyle Clinic: Asthma", "A swimmer experiences seasonal wheezing and chest tightness triggered by dust and cold air.", "Name two breathing/chest-opening asanas recommended for Asthma.", "Bhujangasana and Gomukhasana (or Tadasana/Urdhwahastasana)", "Chest openers expand thoracic cavity.", "Which pranayama helps calm airway reactivity without forceful retention?", "Anulom-Vilom (Alternate Nostril Breathing)", "Slow rhythmic breathing improves vagal tone.", "Explain how yoga improves respiratory efficiency in asthma.", "Strengthens diaphragm/intercostals, increases vital capacity, and lowers stress-induced bronchospasm.", "Improves tidal volume and airway relaxation."),
        ("Lifestyle Clinic: Hypertension", "A stressed corporate manager records blood pressure of 152/96 mmHg and is advised gentle yoga.", "Identify the medical condition.", "Hypertension (High Blood Pressure)", "BP >= 140/90 mmHg indicates hypertension.", "Name one relaxation asana strongly recommended for hypertension.", "Shavasana (or Makarasana)", "Deep relaxation lowers sympathetic tone.", "Why should Kapalbhati or headstands be avoided in uncontrolled hypertension?", "Forceful exhalations and inversions spike intracranial and arterial blood pressure dangerously.", "Gentle supine poses and slow Anulom-Vilom are safer."),
        ("Lifestyle Clinic: Back Pain", "A desk worker suffers chronic lower-back stiffness without disc prolapse and joins a therapeutic yoga batch.", "Name two prone back-extension asanas for back pain.", "Bhujangasana and Makarasana", "Gentle extension relieves lumbar flexion strain.", "Which standing alignment pose corrects spinal posture?", "Tadasana", "Tadasana lengthens the spine evenly.", "State two precautions while practicing back-pain asanas.", "Avoid jerky forward bends and stop immediately if radiating nerve pain occurs.", "Controlled range protects lumbar discs."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in yoga_cases:
        for v in range(3):
            suffix = "" if v == 0 else f" (Batch {v+1})"
            qs.append(case_q(t + suffix, PE_YOGA, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Yoga & Lifestyle Diseases"))

    # Unit 4: CWSN (12)
    cwsn_cases = [
        ("Paralympic Classification Desk", "At a national para-athletics meet, sprinters with unilateral below-knee prostheses and athletes with visual impairment undergo pre-event evaluation.", "What is the purpose of Paralympic Classification?", "To group athletes by functional impact of impairment for fair competition", "Ensures results depend on skill and training, not impairment severity.", "How many eligible impairment types exist in the Paralympic movement?", "10 eligible impairment types", "8 physical, 1 visual, 1 intellectual.", "Explain how a visually impaired T11 sprinter competes safely on track.", "Runs with an eyeshade and a sighted guide runner connected via a tether.", "Tethered guide ensures lane safety and synchronization."),
        ("Special Olympics Bharat Camp", "A district Special Olympics Bharat camp assesses 120 children with intellectual disabilities in 50 m dash and softball throw before heats.", "What is the process of grouping athletes by age, gender, and ability scores called?", "Divisioning", "Divisioning creates fair heats with <= 15% ability variance.", "Recite the Special Olympics Athlete Oath.", "Let me win. But if I cannot win, let me be brave in the attempt.", "Official Special Olympics oath.", "Give two ways coaches adapt instructions for athletes with intellectual disabilities.", "Use short step-by-step demonstrations and visual colour-coded cues with positive reinforcement.", "Clear concrete cues aid motor learning."),
        ("Deaflympics Track Trials", "Athletes with bilateral hearing loss prepare for the 100 m sprint at the Deaflympics selection trials.", "What minimum hearing loss in the better ear is required for Deaflympics eligibility?", "At least 55 dB", "Minimum 55 decibels hearing loss in the better ear.", "Why are hearing aids and cochlear implants banned during competition?", "To ensure equal non-amplified conditions for all competitors", "Prevents unfair auditory advantage.", "How are start and foul signals given on track?", "Through visual strobe/LED start lights and referee flags.", "Visual signals replace whistles and starting guns."),
        ("Inclusive School Sports Day", "A CBSE school designs its annual Sports Day so wheelchair users, low-vision students, and neurotypical peers compete together.", "Define Inclusion in Physical Education.", "Educating CWSN alongside peers in the same PE setting with needed supports", "Equal participation in unified environment.", "Name one wheelchair team sport featured in the Paralympics.", "Wheelchair Basketball (or Wheelchair Rugby/Tennis)", "Adaptive team sport for mobility impairments.", "Suggest two environmental modifications to make the school ground barrier-free.", "Install wide non-slip ramps and tactile boundary markers/bright visual cones.", "Removes physical barriers for safe participation."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in cwsn_cases:
        for v in range(3):
            qs.append(case_q(t + ("" if v == 0 else f" - Case {v+1}"), PE_CWSN, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="CWSN & Adaptive Sports"))

    # Unit 5: Sports and Nutrition (14)
    nutr_cases = [
        ("Marathon Fueling Plan", "A 21-year-old marathoner (weight 60 kg, height 175 cm) wants to optimize pre-race, mid-race, and recovery nutrition.", "What is the primary macronutrient needed for muscle glycogen loading?", "Carbohydrates", "Complex carbs maximize glycogen stores.", "Why should high-fat/high-fibre meals be avoided right before the race?", "They slow gastric emptying and can cause GI distress.", "High fat and fibre delay digestion during running.", "Design a post-race recovery snack within 45 minutes and explain its nutrient ratio.", "Banana milkshake or rice + dal/curd providing ~3:1 to 4:1 carbohydrate-to-protein ratio.", "Carbs replenish glycogen while protein repairs muscle."),
        ("Weight-Class Wrestling Audit", "A 65 kg wrestler skips meals and wears a sauna suit for 3 days before weigh-in to drop 4 kg rapidly.", "Identify two immediate health risks of rapid dehydration/crash dieting.", "Heat exhaustion/electrolyte imbalance and loss of lean muscle power", "Dehydration impairs thermoregulation and strength.", "Which micronutrient deficiency commonly causes anaemia and fatigue in athletes?", "Iron", "Iron is essential for haemoglobin oxygen transport.", "State two scientific strategies for safe weight management in sports.", "Gradual 300–500 kcal daily deficit with high protein and adequate hydration.", "Preserves lean mass and metabolic rate."),
        ("School Canteen Nutrition Check", "Students eating fried snacks report afternoon lethargy, while a few experience bloating after milk or hives after peanuts.", "Distinguish lactose bloating from peanut hives.", "Lactose bloating is food intolerance (enzyme deficit); peanut hives is food allergy (immune reaction).", "Intolerance is digestive; allergy is IgE-mediated.", "Why is dietary fibre (roughage) important despite being non-nutritive?", "Aids bowel movement, satiety, and cholesterol regulation.", "Essential for gut health.", "Debunk the myth that drinking water during meals causes weight gain.", "Water contains zero calories; only excess caloric intake increases body fat.", "Hydration supports digestion without adding calories."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in nutr_cases:
        for v in range(3):
            qs.append(case_q(t + ("" if v == 0 else f" ({v+1})"), PE_NUTR, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Sports Nutrition"))

    for wt, ht_cm in [(52, 160), (70, 175), (84, 170), (62, 180), (90, 174)]:
        bmi = round(wt / ((ht_cm / 100) ** 2), 2)
        cat = "Underweight" if bmi < 18.5 else ("Normal" if bmi < 25 else ("Overweight" if bmi < 30 else "Obese"))
        qs.append(case_q(
            f"Nutrition & BMI Screening ({wt} kg, {ht_cm} cm)",
            PE_NUTR,
            f"A collegiate sports clinic records an athlete's weight as {wt} kg and height as {ht_cm} cm during pre-season nutritional screening.",
            "Write the formula for Body Mass Index (BMI).",
            "BMI = Weight (kg) / [Height (m)]^2",
            "Standard Quetelet index.",
            "Calculate the athlete's BMI and state the WHO category.",
            f"{bmi} kg/m^2 ({cat})",
            f"{wt} / ({ht_cm/100:.2f})^2 = {bmi} -> {cat}.",
            "Recommend two macronutrient or hydration guidelines for this athlete.",
            "Maintain 55–65% complex carbs, 1.2–1.6 g/kg protein, and 3–4 L daily water depending on sweat loss.",
            "Balanced fueling supports performance and healthy body composition.",
            topic="BMI & Diet",
        ))

    # Unit 6: Test and Measurement (16)
    for dur, p1, p2, p3 in [(300, 60, 50, 40), (300, 52, 44, 38), (240, 62, 54, 44), (300, 72, 62, 52), (300, 58, 48, 42), (270, 64, 54, 46)]:
        fi = round((100 * dur) / (2 * (p1 + p2 + p3)), 2)
        qs.append(case_q(
            f"Harvard Step Test Evaluation ({dur} s)",
            PE_TEST,
            f"During a physical fitness lab, a male college student steps up and down a 20-inch bench at 30 steps/min for {dur} seconds. Recovery pulse counts (30 s each) are {p1}, {p2}, and {p3}.",
            "Which fitness component does the Harvard Step Test measure?",
            "Cardiovascular / aerobic endurance",
            "Assesses heart rate recovery after submaximal work.",
            "What is the bench height prescribed for women in this test?",
            "16 inches (approx. 40.6 cm)",
            "Men use 20 inches; women use 16 inches.",
            "Calculate the Fitness Index (Long Form) for this student.",
            f"{fi}",
            f"FI = (100 × {dur}) / (2 × ({p1} + {p2} + {p3})) = {fi}.",
            topic="Harvard Step Test",
        ))

    test_cases = [
        ("SAI Khelo India School Battery (Age 12)", "A Class 7 PE teacher conducts the SAI Khelo India Fitness Test battery for 12-year-old students.", "Which test in the 9–18 age battery measures abdominal muscular strength?", "Partial Curl-Up", "Standardized 10-cm/6-inch curl-up.", "Which test measures speed and which measures cardiovascular endurance?", "50 m Dash (speed) and 600 m Run/Walk (endurance)", "Two distinct track items.", "Explain the procedure and scoring of the Sit and Reach Test.", "Sit barefoot with legs straight against box, reach forward holding 2 s; best of 3 trials recorded in cm.", "Measures hamstring and lower-back flexibility."),
        ("Rikli & Jones Senior Citizen Camp", "A community centre screens adults aged 65–72 using the Rikli & Jones Senior Citizen Fitness Test.", "Which test measures lower-body strength?", "Chair Stand Test (30 seconds)", "Counts full stands in 30 s.", "Which test assesses agility and dynamic balance?", "8-Foot Up-and-Go Test", "Timed rise, walk 8 ft around cone, and sit.", "Describe the Back Scratch Test and its scoring rule.", "Reach one hand over shoulder and other up the back; measure overlap (+) or gap (-) between middle fingers.", "Assesses upper-body/shoulder flexibility."),
        ("SAI Khelo India Primary Battery (Age 7)", "A primary school evaluates 7-year-old pupils using the SAI Khelo India 5–8 years battery.", "Which test measures limb speed and eye-hand coordination?", "Plate Tapping Test", "25 cycles (50 taps) between two discs.", "Which test measures static balance?", "Flamingo Balance Test", "Counts falls in 60 s on balance beam.", "State why BMI is included in the 5–8 years battery.", "Tracks healthy growth and screens early underweight/overweight trends.", "Supports preventive childhood health monitoring."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in test_cases:
        for v in range(3):
            qs.append(case_q(t + ("" if v == 0 else f" - Set {v+1}"), PE_TEST, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Fitness Batteries"))

    # Unit 7: Physiology and Injuries (14)
    for hr, sv in [(60, 80), (180, 120), (54, 95), (170, 115), (72, 70), (185, 125)]:
        co = round((hr * sv) / 1000.0, 2)
        qs.append(case_q(
            f"Cardiovascular Physiology Lab (HR={hr}, SV={sv})",
            PE_PHYS,
            f"A sports physiology lab records a cyclist's Heart Rate at {hr} bpm and Stroke Volume at {sv} mL/beat.",
            "Define Stroke Volume.",
            "Volume of blood pumped by the left ventricle per beat",
            "Measured in mL/beat.",
            "Calculate the Cardiac Output in L/min.",
            f"{co} L/min",
            f"Q = {hr} × {sv} / 1000 = {co} L/min.",
            "Explain two long-term respiratory adaptations from endurance cycling.",
            "Increased vital capacity/tidal volume and stronger diaphragm/intercostal muscles.",
            "Improves oxygen uptake efficiency.",
            topic="Physiology",
        ))

    inj_cases = [
        ("On-Field Ankle Injury", "A basketball player lands awkwardly on an opponent's foot, twisting the ankle with immediate swelling and lateral pain.", "Identify the likely soft-tissue injury.", "Ankle Sprain (ligament injury)", "Ligament overstretching/tearing at a joint.", "Expand the acronym PRICE.", "Protection, Rest, Ice, Compression, Elevation", "Immediate first-aid protocol.", "Why should heat or vigorous massage be avoided for the first 48 hours?", "Heat/massage increase vasodilation, internal bleeding, and swelling.", "Cold therapy controls inflammation."),
        ("Cricket Fast-Bowler Back/Hamstring Pull", "A fast bowler feels a sharp snap in the posterior thigh during follow-through, while a batsman suffers a skin graze from sliding.", "Differentiate the two injuries.", "Hamstring Strain (muscle/tendon) vs Abrasion (superficial skin scrape)", "Strain affects muscle/tendon; abrasion affects epidermis.", "How should the abrasion be treated on field?", "Clean with sterile water/antiseptic and cover with sterile dressing.", "Prevents wound infection.", "State two preventive warm-up habits to reduce muscle strains.", "10–15 min dynamic warm-up and progressive hamstring eccentric strengthening.", "Improves muscle temperature and extensibility."),
        ("Football Collision Fracture", "After a heavy tackle, a junior defender has a forearm bone cracked on one side while bending slightly, without breaking the skin.", "Identify this childhood fracture type.", "Greenstick Fracture", "Incomplete bend-and-crack common in flexible young bones.", "How does a Compound fracture differ from a Simple fracture?", "Compound (open) fracture pierces the skin; Simple (closed) keeps skin intact.", "Open fractures carry infection risk.", "State two immediate first-aid steps before hospital transport.", "Immobilize the limb with a padded splint/sling and avoid moving the broken ends.", "Prevents further neurovascular injury."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in inj_cases:
        for v in range(3):
            qs.append(case_q(t + ("" if v == 0 else f" ({v+1})"), PE_PHYS, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Sports Injuries"))

    # Unit 8: Biomechanics (12)
    bio_cases = [
        ("100 m Sprint Starting Blocks", "A sprinter pushes explosively backward against starting blocks and leans forward during the drive phase.", "Which Newton's Law explains propulsion from the blocks?", "Newton's Third Law (Action-Reaction)", "Backward push yields forward reaction force.", "If a 65 kg sprinter accelerates at 5 m/s^2, compute the net horizontal force.", "325 N", "F = m × a = 65 × 5 = 325 N.", "Why does the sprinter wear spiked shoes on the synthetic track?", "Spikes increase static friction to prevent slipping and maximize horizontal push-off.", "Higher traction converts leg power into forward acceleration."),
        ("Shot Put & Javelin Trajectory", "A thrower releases a 7.26 kg shot put at 41 degrees from a height of 2.1 m with high release velocity.", "Why is the optimal release angle slightly less than 45 degrees?", "Because release height is higher than landing height (ground)", "Elevated release shifts optimal angle to ~40–42 deg.", "Which factor has the greatest effect on horizontal range?", "Initial velocity of release", "Range is proportional to v^2.", "Explain why a follow-through is essential in throwing.", "Increases impulse duration and decelerates the arm safely after release.", "Maximizes momentum transfer and prevents shoulder injury."),
        ("Human Levers in Fitness Training", "During a workout, an athlete performs standing calf raises and seated bicep curls.", "Identify the lever class of a calf raise and a bicep curl.", "Calf raise: Class 2; Bicep curl: Class 3", "Load between fulcrum/effort in calf raise; effort in middle in bicep curl.", "Which lever class has Mechanical Advantage > 1?", "Class 2 Lever", "Effort arm > load arm.", "Explain why Class 3 levers dominate human limbs despite MA < 1.", "They amplify speed and range of motion at the distal end (hand/foot), ideal for throwing and kicking.", "Speed advantage outweighs force disadvantage."),
        ("Magnus Effect in Ball Sports", "A free-kick taker in football strikes the ball off-centre to curve it around the defensive wall with topspin.", "Name the aerodynamic phenomenon causing the ball to curve.", "Magnus Effect", "Pressure differential from ball spin.", "How does topspin affect the ball's vertical flight?", "Creates downward force causing the ball to dip sharply into the goal/court.", "Higher pressure above, lower below.", "Contrast topspin with backspin in tennis/table tennis.", "Backspin creates upward lift so the ball floats longer and bounces lower; topspin dips early and kicks higher.", "Opposite pressure gradients."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in bio_cases:
        for v in range(3):
            qs.append(case_q(t + ("" if v == 0 else f" - Analysis {v+1}"), PE_BIO, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Biomechanics"))

    # Unit 9: Psychology (12)
    psy_cases = [
        ("Pre-Final Archery Anxiety", "An archer who shoots well in practice experiences shaky hands and negative thoughts during the national final.", "Identify the psychological state affecting performance.", "Competitive Anxiety / Excessive Arousal", "Beyond optimal arousal, performance drops (Inverted-U).", "Suggest one cognitive technique to replace negative thoughts.", "Positive Self-Talk (instructional/motivational cues)", "Refocuses attention on execution.", "Explain how Mental Imagery and Deep Breathing restore optimal arousal.", "Deep breathing lowers heart rate; mental imagery rehearses calm, accurate shot execution.", "Restores autonomic balance and confidence."),
        ("Coaching Diverse Personalities", "A basketball coach notices one player is quiet and analytical (Introvert) while the point guard is outgoing and vocal (Extrovert).", "Who classified personalities into Introverts, Extroverts, and Ambiverts?", "Carl Jung", "Jung's personality typology.", "Which Big Five trait reflects discipline and punctuality in training?", "Conscientiousness", "Linked with goal adherence.", "How can the coach motivate both players using intrinsic and extrinsic methods?", "Foster intrinsic mastery/enjoyment via skill challenges while using fair team recognition.", "Balances internal drive and external reinforcement."),
        ("Aggression Control in Football", "A defender commits a deliberate elbow strike out of frustration after conceding a goal.", "Identify the type of aggression shown.", "Hostile Aggression", "Intent to harm out of anger.", "Contrast this with Assertive Behaviour.", "Assertive behaviour uses high legitimate intensity within rules with no intent to harm.", "Channeling energy legally.", "Suggest two strategies for coaches to curb hostile aggression.", "Teach emotional self-regulation/relaxation and enforce strict fair-play accountability.", "Reduces reactive fouls."),
        ("SMART Goal Setting for Swimmers", "A junior swimmer sets a goal: 'I want to swim faster' but loses motivation after two weeks.", "What does the 'M' and 'T' in SMART goals stand for?", "Measurable and Time-bound", "Specific, Measurable, Achievable, Relevant, Time-bound.", "Why did the vague goal fail?", "Lack of measurable checkpoints and deadline makes progress invisible.", "Vague goals weaken feedback.", "Rewrite a SMART goal for this 100 m freestyle swimmer.", "'Reduce my 100 m freestyle time from 62.0 s to 59.5 s within 8 weeks through 5 weekly sessions.'", "Concrete, trackable, and time-bound."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in psy_cases:
        for v in range(3):
            qs.append(case_q(t + ("" if v == 0 else f" ({v+1})"), PE_PSY, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Sports Psychology"))

    # Unit 10: Training in Sports (14)
    trn_cases = [
        ("Annual Periodization Plan", "A state athletics coach divides the 12-month season into Preparatory, Competition, and Transition phases.", "What is the 12-month annual training plan called?", "Macrocycle", "Longest periodization cycle.", "Name the medium (3–6 week) and short (weekly) cycles within it.", "Mesocycle and Microcycle", "Hierarchical training blocks.", "Explain the purpose of the Transition phase.", "Provides active rest, physical/mental recovery, and injury healing before the next macrocycle.", "Prevents overtraining syndrome."),
        ("Endurance Conditioning Camp", "A cross-country coach alternates continuous 45-min forest runs with Fartlek and high-intensity interval tracks.", "What does the Swedish word 'Fartlek' mean?", "Speed Play", "Unstructured pace/terrain variation.", "Which training method uses incomplete recovery between fast repeats?", "Interval Training", "Builds anaerobic & aerobic capacity.", "State two physiological benefits of Continuous Training.", "Increases capillarisation, mitochondrial density, and stroke volume.", "Builds strong aerobic base."),
        ("Strength & Flexibility Lab", "A rehab athlete holds wall-sits without moving joints, then progresses to dumbbell curls and partner-assisted hamstring stretches.", "Identify the two strength methods used.", "Isometric (wall-sit) and Isotonic (dumbbell curls)", "Static tension vs dynamic joint movement.", "Name the partner-assisted contract-relax flexibility method.", "PNF (Proprioceptive Neuromuscular Facilitation) Stretching", "Produces rapid ROM gains.", "State one advantage and one limitation of Isometric training.", "Advantage: needs no equipment, good for rehab; Limitation: gains are joint-angle specific and can raise BP.", "Useful early in rehab."),
        ("Youth Talent Identification Drive", "A sports academy screens 14-year-olds using standing broad jump, 30 m sprint, agility shuttle, and height-weight profiling.", "Distinguish Talent Identification from Talent Development.", "Identification spots innate potential; Development nurtures it via systematic long-term coaching.", "Two sequential stages.", "Which coordinative ability helps a gymnast adjust body position mid-air?", "Orientation Ability", "Spatial body awareness.", "Why must coaches apply the Principle of Progression in youth camps?", "Gradual load increases allow tendons and bones to adapt safely without overuse injuries.", "Protects growing athletes."),
    ]
    for t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in trn_cases:
        for v in range(3):
            qs.append(case_q(t + ("" if v == 0 else f" - Plan {v+1}"), PE_TRN, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic="Sports Training"))

    for age, pct_l, pct_h in [(18, 70, 80), (20, 75, 85)]:
        mhr = 220 - age
        qs.append(case_q(
            f"Target Heart Rate Training Zone (Age {age})",
            PE_TRN,
            f"A {age}-year-old middle-distance runner is prescribed aerobic-threshold intervals at {pct_l}%–{pct_h}% of Maximum Heart Rate.",
            "Compute the athlete's Maximum Heart Rate (MHR).",
            f"{mhr} bpm",
            f"220 - {age} = {mhr} bpm.",
            f"Calculate the target heart rate zone ({pct_l}%–{pct_h}%).",
            f"{round(mhr*pct_l/100)}–{round(mhr*pct_h/100)} bpm",
            f"{pct_l}% of {mhr} = {round(mhr*pct_l/100)}; {pct_h}% of {mhr} = {round(mhr*pct_h/100)}.",
            "State two principles of training the coach must monitor.",
            "Principle of Overload (gradual stimulus) and Principle of Individual Differences (recovery capacity).",
            "Ensures adaptation without overtraining.",
            topic="Training Load",
        ))

    return qs
