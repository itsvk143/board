"""
3-Mark Short Answer Questions (>= 260) for CBSE Class 12 Physical Education (Code 048).
Covers all 10 prescribed units cleanly with varied prompts and Python-verified calculations.
"""

from .pe_helpers import (
    subj_q,
    PE_MGMT, PE_CHILD, PE_YOGA, PE_CWSN, PE_NUTR,
    PE_TEST, PE_PHYS, PE_BIO, PE_PSY, PE_TRN,
)


def get_sas():
    qs = []

    # 1. Fixture calculations (Knock-out & League) - 36 questions
    for idx, n in enumerate([9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 29]):
        p = 1
        while p < n:
            p *= 2
        byes = p - n
        upper_teams = (n + 1) // 2 if n % 2 == 1 else n // 2
        lower_teams = n - upper_teams
        upper_byes = byes // 2 if byes % 2 == 0 else (byes - 1) // 2
        lower_byes = byes - upper_byes
        matches = n - 1
        rounds = p.bit_length() - 1
        prompts = [
            f"Draw the fixture calculation summary for a single knock-out tournament with {n} participating teams, clearly stating total matches, number of rounds, total byes, and the distribution of teams and byes in upper and lower halves.",
            f"A zonal inter-school tournament has {n} teams competing on a knock-out basis. Compute the total matches, rounds, total byes, upper/lower half team counts, and upper/lower half bye allocations.",
            f"Prepare the tournament planning sheet for {n} teams in a knock-out format by calculating matches (N-1), rounds, next power of 2, total byes, and half-wise division of teams and byes.",
        ]
        ans = (
            f"Total teams (N) = {n}; Total matches = {matches}; Rounds = {rounds}; "
            f"Next power of 2 = {p}; Total byes = {byes}; "
            f"Upper half teams = {upper_teams}, Lower half teams = {lower_teams}; "
            f"Upper half byes = {upper_byes}, Lower half byes = {lower_byes}."
        )
        sol = (
            f"1. Total matches = N - 1 = {n} - 1 = {matches}.\n"
            f"2. Next power of 2 >= {n} is {p} = 2^{rounds}, so number of rounds = {rounds}.\n"
            f"3. Total byes = {p} - {n} = {byes}.\n"
            f"4. Teams in upper half = {upper_teams}, lower half = {lower_teams}.\n"
            f"5. Byes in upper half = {upper_byes}, lower half = {lower_byes}."
        )
        qs.append(subj_q(prompts[idx % 3], PE_MGMT, ans, sol, "1 mark each for matches/rounds, total byes, and upper/lower half distribution.", topic="Knock-out Fixture"))

    for idx, n in enumerate([5, 6, 7, 8, 9, 10, 11, 12, 13]):
        matches_sl = n * (n - 1) // 2
        matches_dl = n * (n - 1)
        rounds_cyc = n - 1 if n % 2 == 0 else n
        prompts = [
            f"Calculate the number of matches in a single league and double league tournament for {n} teams, and state the number of rounds using the Cyclic method.",
            f"For an inter-club league featuring {n} teams, determine total matches under single league and double league formats along with Cyclic method rounds.",
        ]
        ans = f"Single league matches = {matches_sl}; Double league matches = {matches_dl}; Cyclic rounds = {rounds_cyc}."
        sol = (
            f"Single league matches = N(N-1)/2 = {n}({n-1})/2 = {matches_sl}. "
            f"Double league matches = N(N-1) = {matches_dl}. "
            f"Cyclic method rounds = {'N - 1' if n % 2 == 0 else 'N'} = {rounds_cyc} ({'even' if n % 2 == 0 else 'odd'} number of teams)."
        )
        qs.append(subj_q(prompts[idx % 2], PE_MGMT, ans, sol, "1 mark each for single league, double league, and cyclic rounds.", topic="League Fixture"))

    # 2. Committee & Sports Event Management (9)
    mgmt_items = [
        ("Explain the pre-tournament, during-tournament, and post-tournament responsibilities of the Organising Committee for an annual athletic meet.", "Pre: budgeting, fixtures, ground readiness; During: coordination, officiating, results; Post: prize distribution, accounts settlement, report submission.", "3 marks for 1 responsibility in each phase."),
        ("Describe any three roles of the Reception, Transport, and Boarding & Lodging committees in a national sports championship.", "Reception welcomes teams and verifies credentials; Transport manages arrivals/departures and venue shuttles; Boarding & Lodging arranges clean accommodation and nutritious meals.", "1 mark per committee."),
        ("Differentiate between Intramural and Extramural tournaments on any three basis points.", "1. Scope: within institution vs between institutions; 2. Objective: mass participation & recreation vs high-level competition & talent spotting; 3. Skill demand: inclusive for beginners vs elite school/college squads.", "1 mark per point of difference."),
        ("Explain the significance of Specific Sports Programmes (Sports Day, Health Run, Run for Unity) in community fitness.", "1. Promote mass awareness of active living; 2. Foster social cohesion and inclusivity; 3. Encourage lifelong participation across age groups.", "1 mark per point."),
        ("What is seeding in a knock-out tournament? Explain standard seeding and special seeding with examples.", "Seeding places strong teams in separate halves/quarters so they do not meet in early rounds. Special seeding places top-seeded players directly into quarter-finals or semi-finals.", "1 mark definition, 2 marks types."),
        ("Explain the Staircase method of drawing a league fixture for 6 teams, noting how rounds and matches are arranged.", "Step-by-step ladder pairing: 1 vs 2..6 in column 1, then 2 vs 3..6 in column 2, down to 5 vs 6. Total matches = 6(5)/2 = 15. No bye is needed in Staircase method.", "3 marks for method explanation and match count."),
        ("Describe the duties of the Technical Committee, Ground & Equipment Committee, and First Aid Committee during a tournament.", "Technical: rules, officials, protests; Ground & Equipment: marking courts, apparatus checks; First Aid: medical kit, injury care, ambulance readiness.", "1 mark per committee."),
        ("How do Community Sports Programmes such as Run for Fun and Run for Specific Cause benefit society?", "1. Raise funds/awareness for health or social causes; 2. Reduce sedentary lifestyle risks; 3. Build community spirit in a non-competitive atmosphere.", "1 mark per point."),
        ("Outline three advantages and three disadvantages of a knock-out tournament format.", "Advantages: economical, quick completion, high excitement. Disadvantages: good teams may exit early, luck of draw affects results, limited match exposure.", "1.5 marks advantages, 1.5 marks disadvantages."),
    ]
    for q_t, a_t, r_t in mgmt_items:
        qs.append(subj_q(q_t, PE_MGMT, a_t, a_t, r_t, topic="Tournament Management"))

    # 3. Unit 2: Children and Women in Sports (25)
    child_items = [
        ("Explain the causes, symptoms, and three corrective exercises for Knock Knees (Genu Valgum).", "Causes: weak ligaments, rickets, obesity; Symptoms: knees touch while ankles remain apart; Exercises: horse riding, pillow-between-knees press, Padmasana/Gomukhasana.", "1 mark each for causes, symptoms, corrective exercises."),
        ("Describe Bow Legs (Genu Varum) and suggest three effective corrective exercises.", "Bow legs show outward curvature of knees with wide gap when ankles touch (causes: vitamin D/calcium deficiency, early walking). Exercises: Garudasana, Ardha Matsyendrasana, walking on inner edge of feet.", "1 mark description, 2 marks exercises."),
        ("Explain Flat Foot (Pes Planus) and write three corrective exercises to strengthen the foot arch.", "Absence of medial longitudinal arch of the foot. Exercises: heel-toe walking, picking marbles with toes, skipping/rope jumping, Vajrasana.", "1 mark concept, 2 marks exercises."),
        ("What is Kyphosis (Hunchback)? Mention its causes and three corrective yoga asanas/exercises.", "Excessive outward thoracic spine curvature. Causes: slouching, weak back muscles, heavy bags. Corrective exercises: Bhujangasana, Dhanurasana, Chakrasana.", "1 mark causes, 2 marks corrective exercises."),
        ("Differentiate between Lordosis and Scoliosis with their causes and corrective measures.", "Lordosis: inward lumbar curve (causes: obesity, weak abs; remedy: Paschimottanasana, Halasana). Scoliosis: lateral S/C spine curve (causes: one-sided weight carrying; remedy: Trikonasana, hanging on horizontal bar).", "1.5 marks each."),
        ("Explain Round Shoulders and list three corrective exercises to align the shoulder girdle.", "Forward drooping of shoulders due to tight pectorals and weak rhomboids/trapezius. Exercises: Chakrasana, Dhanurasana, wall push-ups/pulling shoulders back with stick.", "1 mark explanation, 2 marks exercises."),
        ("Explain the three components of the Female Athlete Triad and how they interact.", "1. Low energy availability (with/without disordered eating); 2. Menstrual dysfunction (amenorrhea/oligomenorrhea); 3. Low bone mineral density (osteoporosis). Energy deficit lowers oestrogen, weakening bones.", "1 mark per component."),
        ("What are the WHO exercise guidelines for children aged 5–17 years?", "At least 60 minutes daily of moderate-to-vigorous aerobic activity, plus vigorous-intensity aerobic and muscle/bone-strengthening activities on at least 3 days per week, while limiting sedentary screen time.", "3 marks for duration, intensity, and frequency."),
        ("Discuss the WHO physical activity recommendations for adults (18–64 years) and older adults (65+ years).", "150–300 min moderate OR 75–150 min vigorous aerobic activity weekly, plus muscle-strengthening >= 2 days/week; older adults add balance/functional training >= 3 days/week.", "3 marks for complete breakdown."),
        ("Explain Menarche and Menstrual Dysfunction in female athletes, and state why sports participation is safe during menstruation.", "Menarche is the first menstrual cycle (9–16 yrs). Menstrual dysfunction includes irregular/absent cycles (amenorrhea) often due to energy deficit. Moderate exercise relieves cramps and improves mood; severe symptoms need medical advice.", "1.5 marks definitions, 1.5 marks sports participation guidance."),
        ("Describe three psychological and three physiological benefits of sports participation for women.", "Physiological: improved bone density, cardiovascular endurance, lean muscle mass. Psychological: higher self-esteem, leadership, stress resilience.", "1.5 marks physiological, 1.5 marks psychological."),
        ("Explain three social barriers that historically restricted women's participation in sports in India and suggest remedies.", "Barriers: lack of female coaches, safety/facility gaps, gender stereotypes. Remedies: scholarships, safe infrastructure, family awareness and media visibility.", "1.5 marks barriers, 1.5 marks remedies."),
        ("What is Osteoporosis in female athletes? Explain its nutritional and hormonal causes.", "Progressive loss of bone mass increasing stress-fracture risk. Caused by inadequate calcium/vitamin D intake and suppressed oestrogen from low energy availability.", "1 mark definition, 2 marks causes."),
        ("Explain Eating Disorders (Anorexia Nervosa and Bulimia Nervosa) seen in weight-class or aesthetic sports.", "Anorexia: severe food restriction and intense fear of weight gain. Bulimia: binge eating followed by purging/excessive exercise. Both impair energy availability and performance.", "1.5 marks each."),
        ("How do developmental characteristics of early childhood (3–6 yrs) differ from late childhood (7–12 yrs) in motor learning?", "Early childhood focuses on fundamental gross motor skills (running, jumping, throwing) with short attention spans; late childhood refines coordination, balance, and rule-based team skills.", "3 marks for clear comparison."),
        ("List three precautions while prescribing corrective exercises for spinal postural deformities.", "1. Gradual progression without pain; 2. Professional/medical diagnosis before starting; 3. Maintain proper breathing and symmetrical posture.", "1 mark per precaution."),
    ]
    for q_t, a_t, r_t in child_items:
        qs.append(subj_q(q_t, PE_CHILD, a_t, a_t, r_t, topic="Children and Women in Sports"))

    # Add 9 more Women/Posture variations to hit 25 for Unit 2
    for posture, def_t, rem_t in [
        ("Kyphosis", "exaggerated upper-back rounding", "Bhujangasana, Ushtrasana, and thoracic extension"),
        ("Lordosis", "excessive inward curve of the lower back", "Paschimottanasana, Halasana, and pelvic tilts"),
        ("Scoliosis", "sideways lateral curvature of the spine", "Trikonasana, hanging on a bar, and side-bending stretches"),
        ("Knock Knees", "inward angling of knees touching at midline", "horse riding, Padmasana, and seated pillow squeeze"),
        ("Bow Legs", "outward curving of legs with gap between knees", "Garudasana, Ardha Matsyendrasana, and inner-foot walking"),
        ("Flat Foot", "collapse of the medial longitudinal arch", "toe-curl marble pickups, heel-walking, and rope skipping"),
        ("Round Shoulders", "protracted forward-slumped shoulder posture", "Chakrasana, Dhanurasana, and chest-opening stretches"),
        ("Anterior Pelvic Tilt", "forward tipping of pelvis increasing lumbar curve", "glute bridges, abdominal planks, and hip-flexor stretches"),
        ("Forward Head Posture", "chin jutting ahead of shoulder line from screen use", "chin tucks, scapular squeezes, and Tadasana alignment"),
    ]:
        qs.append(subj_q(
            f"A school posture screening camp detects {posture} in a student. Define the deformity, state two common causes, and recommend three corrective exercises/asanas.",
            PE_CHILD,
            f"Definition: {def_t}. Causes: muscular imbalance and habitual poor posture/nutritional deficiency. Remedies: {rem_t}.",
            f"{posture} is characterized by {def_t}. Corrective plan includes {rem_t} under supervision.",
            "1 mark definition, 1 mark causes, 1 mark corrective exercises.",
            topic="Postural Deformities",
        ))

    # 4. Unit 3: Yoga as Preventive Measure for Lifestyle Disease (26)
    yoga_diseases = [
        ("Obesity", "Tadasana, Katichakrasana, Pawanmuktasana, Matsyasana", "excessive body fat accumulation (BMI >= 30)"),
        ("Diabetes", "Bhujangasana, Paschimottanasana, Pawanmuktasana, Ardha Matsyendrasana", "impaired insulin secretion or sensitivity raising blood glucose"),
        ("Asthma", "Tadasana, Urdhwahastasana, Uttanmandukasana, Bhujangasana, Anulom-Vilom", "chronic airway inflammation causing wheezing and breathlessness"),
        ("Hypertension", "Tadasana, Katichakrasana, Uttanpadasana, Ardha Halasana, Shavasana", "persistently elevated arterial blood pressure (>= 140/90 mmHg)"),
        ("Back Pain and Arthritis", "Tadasana, Urdhwahastasana, Bhujangasana, Makarasana, Vakrasana", "chronic lumbar strain and joint stiffness/inflammation"),
    ]
    for dis, asanas, desc in yoga_diseases:
        qs.append(subj_q(
            f"Explain how Yoga helps prevent and manage {dis}. Name three prescribed asanas and describe the procedure of any one.",
            PE_YOGA,
            f"{dis} involves {desc}. Prescribed asanas: {asanas}. Procedure of first asana includes steady breathing, alignment, and 15–30 s hold.",
            f"Yoga reduces stress hormones and improves metabolic/cardiopulmonary efficiency in {dis}. Prescribed asanas: {asanas}.",
            "1 mark role in prevention, 1 mark 3 asanas, 1 mark procedure of one asana.",
            topic=dis,
        ))
        qs.append(subj_q(
            f"List three benefits and two contraindications of practicing yoga asanas prescribed for {dis}.",
            PE_YOGA,
            f"Benefits: improved circulation, autonomic balance, flexibility/metabolic control ({asanas}). Contraindications: acute spinal/abdominal surgery, severe vertigo or uncontrolled pain without medical clearance.",
            f"Key benefits target {desc}, while contraindications include recent surgery, pregnancy (for prone/inverted poses), or acute injury.",
            "1.5 marks benefits, 1.5 marks contraindications.",
            topic=dis,
        ))

    asana_cards = [
        ("Bhujangasana (Cobra Pose)", "Prone backbend lifting chest while keeping navel near mat", "Strengthens spine, stimulates pancreas/lungs; avoid in hernia or recent abdominal surgery"),
        ("Paschimottanasana (Seated Forward Bend)", "Seated forward fold stretching hamstrings and spine", "Massages abdominal organs (diabetes/obesity); avoid in acute slip disc or sciatica"),
        ("Ardha Matsyendrasana (Half Spinal Twist)", "Seated spinal twist compressing and releasing visceral organs", "Improves pancreatic function and spinal mobility; avoid in severe spinal injury or pregnancy"),
        ("Tadasana (Mountain Pose)", "Standing upright alignment with arms raised and heels lifted", "Improves posture, height alignment, lung expansion; avoid in severe vertigo/low BP"),
        ("Katichakrasana (Standing Spinal Twist)", "Standing waist rotation with arms swinging smoothly", "Relieves back stiffness, aids weight control and BP regulation; avoid in spinal hernia"),
        ("Pawanmuktasana (Wind-Relieving Pose)", "Supine knee-to-chest hug with gentle neck lift", "Reduces abdominal fat, aids digestion/diabetes; avoid in recent abdominal surgery or piles"),
        ("Shavasana (Corpse Pose)", "Supine complete muscular relaxation with slow diaphragmatic breathing", "Lowers cortisol and blood pressure (hypertension); safe for nearly all with neutral neck support"),
        ("Dhanurasana (Bow Pose)", "Prone arch holding ankles to lift chest and thighs", "Reduces belly fat, strengthens back and lungs; avoid in hypertension, hernia, or peptic ulcer"),
        ("Gomukhasana (Cow Face Pose)", "Seated cross-legged pose with hands clasped behind back", "Expands chest (asthma), relieves back/shoulder stiffness; avoid in acute knee or shoulder injury"),
        ("Mandukasana (Frog Pose)", "Vajrasana forward bend pressing fists gently on navel", "Stimulates pancreas for diabetes management; avoid in knee arthritis or peptic ulcer"),
        ("Makarasana (Crocodile Pose)", "Prone relaxation pose with chin resting on palms", "Relieves lower back pain, sciatica, and hypertension; avoid in severe neck injury"),
        ("Vakrasana (Half Twist Pose)", "Seated simplified twist with one leg extended and opposite knee bent", "Improves spinal flexibility and blood sugar control; avoid in severe back/abdominal pain"),
        ("Uttanpadasana (Raised Leg Pose)", "Supine 30-45 degree leg raise engaging core", "Strengthens core, aids hypertension/obesity; avoid in acute lower back pain or hernia"),
        ("Ushtrasana (Camel Pose)", "Kneeling backbend reaching hands to heels", "Expands thoracic cage (asthma/obesity); avoid in severe hypertension, migraine, or neck injury"),
        ("Anulom-Vilom Pranayama", "Alternate nostril rhythmic breathing without forceful retention", "Balances sympathetic/parasympathetic tone for hypertension & asthma; avoid breath-holding in cardiac patients"),
        ("Kapalbhati Pranayama", "Forceful active exhalation with passive inhalation", "Boosts metabolism for obesity/diabetes; strictly contraindicated in hypertension, heart disease, and hernia"),
    ]
    for name, proc, ben_con in asana_cards:
        qs.append(subj_q(
            f"Describe the correct procedure, two benefits, and two contraindications of {name}.",
            PE_YOGA,
            f"Procedure: {proc}. Benefits & Contraindications: {ben_con}.",
            f"Procedure: {proc}. {ben_con}.",
            "1 mark procedure, 1 mark benefits, 1 mark contraindications.",
            topic="Yoga Asanas",
        ))

    # 5. Unit 4: Physical Education and Sports for CWSN (24)
    cwsn_items = [
        ("Explain the origin, motto, and eligibility criteria of the Paralympic Games.", "Origin: Stoke Mandeville Games (1948, Sir Ludwig Guttmann) -> 1st Paralympics Rome 1960. Motto: 'Spirit in Motion'. Eligibility: athletes with 10 eligible physical, visual, or intellectual impairments.", "1 mark each for origin, motto, eligibility."),
        ("Describe the Deaflympics: origin, communication rules on field, and eligibility threshold.", "First held in Paris 1924 (oldest multi-sport event for athletes with disabilities). Uses visual start signals (flags/lights) instead of whistles; hearing aids/cochlear implants prohibited in competition; eligibility >= 55 dB hearing loss in better ear.", "1 mark per point."),
        ("Explain Special Olympics Bharat: founder, motto/oath, and target participants.", "Special Olympics founded by Eunice Kennedy Shriver (1968); Special Olympics Bharat recognized by Govt of India (2001). Oath: 'Let me win. But if I cannot win, let me be brave in the attempt.' Serves athletes with intellectual disabilities.", "1 mark each for history, oath, target group."),
        ("Differentiate between Classification and Divisioning in adaptive sports.", "Classification (Paralympics) groups athletes by functional impact of impairment so competition depends on skill/training. Divisioning (Special Olympics) groups athletes by age, gender, and observed ability scores so every division has <= 15% variance.", "1.5 marks each."),
        ("Explain the concept of Inclusion in Physical Education and state two classroom/field strategies to implement it.", "Inclusion educates CWSN alongside neurotypical peers in the same PE setting. Strategies: modified rules/equipment (larger/brighter balls, lowered nets), buddy system, and individualized task progressions.", "1 mark concept, 2 marks strategies."),
        ("State any six strategies to make physical activities accessible for Children with Special Needs (CWSN).", "1. Medical check-up; 2. Modified equipment; 3. Accessible/barrier-free play area; 4. Simple clear instructions & visual cues; 5. Adapted rules; 6. Positive reinforcement & trained staff.", "0.5 mark per strategy."),
        ("Explain three physical and three social benefits of regular sports participation for CWSN.", "Physical: motor coordination, muscular strength, cardiovascular fitness. Social: teamwork, peer acceptance, reduced isolation and higher self-confidence.", "1.5 marks physical, 1.5 marks social."),
        ("What are the 10 eligible impairment types in Paralympic classification? Group them under physical, visual, and intellectual categories.", "Physical (8): impaired muscle power, passive ROM, limb deficiency, leg length difference, short stature, hypertonia, ataxia, athetosis; Visual (1): visual impairment; Intellectual (1): intellectual impairment.", "3 marks for accurate grouping."),
    ]
    for q_t, a_t, r_t in cwsn_items:
        qs.append(subj_q(q_t, PE_CWSN, a_t, a_t, r_t, topic="CWSN Organizations & Inclusion"))

    for idx, (imp, mod_ex, obj_t) in enumerate([
        ("Visual Impairment", "tactile court lines, sound-emitting balls (goalball), and a sighted guide runner with tether", "spatial orientation and safe aerobic participation"),
        ("Hearing Impairment", "flashing LED start lights, referee hand signals, and written/visual demonstration cards", "timely reaction and clear rule comprehension"),
        ("Lower-Limb Amputation", "seated volleyball, wheelchair basketball, and upper-body resistance circuit training", "core stability, upper-body power, and inclusive team play"),
        ("Cerebral Palsy (Ataxia/Hypertonia)", "boccia ramps, larger lightweight balls, and gentle balance/ROM exercises", "fine motor control, joint mobility, and independent participation"),
        ("Intellectual Disability", "step-by-step demonstration, colour-coded stations, and Special Olympics divisioned relays", "motor memory, social bonding, and confidence"),
        ("Wheelchair Mobility", "wide smooth ramps, lowered basketball hoops, and wheelchair sprint/slalom drills", "wheelchair propulsion endurance and agility"),
        ("Autism Spectrum Disorder", "structured predictable routines, sensory-friendly quiet zones, and visual schedules", "attention regulation, motor coordination, and peer interaction"),
        ("Short Stature", "scaled court dimensions, lighter implements, and age/ability-matched heats", "fair skill expression and cardiovascular fitness"),
    ]):
        for v in range(2):
            prompt = (
                f"Design three specific physical education adaptations for a student with {imp}, explaining how each adaptation supports {obj_t}."
                if v == 0
                else f"A school PE teacher is integrating a CWSN student with {imp} into an inclusive sports session. Suggest three practical modifications in equipment, rules, or environment."
            )
            qs.append(subj_q(
                prompt,
                PE_CWSN,
                f"Adaptations: {mod_ex}. Goal: promotes {obj_t} safely alongside peers.",
                f"Using {mod_ex} directly supports {obj_t} in an inclusive PE environment.",
                "1 mark per adaptation with rationale.",
                topic="Adapted Physical Education",
            ))

    # 6. Unit 5: Sports and Nutrition (27)
    nutr_items = [
        ("Differentiate between Macronutrients and Micronutrients with two examples and primary functions of each.", "Macronutrients (needed in large amounts: carbohydrates, proteins, fats) supply energy and tissue building blocks. Micronutrients (needed in small amounts: vitamins, minerals) regulate metabolism, immunity, and bone/blood health.", "1.5 marks macro, 1.5 marks micro."),
        ("Explain the role of Carbohydrates, Proteins, and Fats in an athlete's balanced diet.", "Carbohydrates (4 kcal/g): primary fuel for high-intensity work and glycogen storage. Proteins (4 kcal/g): muscle repair, enzymes, hormones. Fats (9 kcal/g): concentrated endurance fuel, fat-soluble vitamin absorption, cell membranes.", "1 mark per nutrient."),
        ("List three fat-soluble vitamins and three water-soluble vitamins with one deficiency disease for each.", "Fat-soluble: Vit A (night blindness), Vit D (rickets/osteomalacia), Vit K (delayed clotting). Water-soluble: Vit C (scurvy), Vit B1 (beriberi), Vit B12 (megaloblastic anaemia).", "0.5 mark per vitamin & deficiency."),
        ("Explain the functions and sources of Iron, Calcium, and Sodium in sports nutrition.", "Iron: haemoglobin oxygen transport (spinach, lentils, meat). Calcium: bone strength and muscle contraction (milk, ragi, curd). Sodium: fluid balance and nerve impulse (table salt, sports drinks).", "1 mark per mineral."),
        ("What is Healthy Weight? Explain three pitfalls of crash dieting for rapid weight loss.", "Healthy weight corresponds to BMI 18.5–24.9 kg/m² with low chronic disease risk. Pitfalls of dieting: muscle/lean mass loss, micronutrient deficiency, metabolic slowdown & rebound weight gain, fatigue/eating disorders.", "1 mark healthy weight, 2 marks pitfalls."),
        ("Differentiate between Food Intolerance and Food Allergy with examples and symptoms.", "Food Intolerance (digestive/enzyme issue, e.g., lactose intolerance -> bloating/diarrhoea). Food Allergy (immune IgE response, e.g., peanut/shellfish -> hives, swelling, anaphylaxis).", "1.5 marks each."),
        ("Debunk three common Food Myths related to sports and weight management using scientific facts.", "1. Myth: Potatoes make you fat -> Fact: Boiled potatoes are complex carbs; excess total calories cause fat gain. 2. Myth: Drinking water during meals causes weight gain -> Fact: Water has 0 kcal. 3. Myth: Vegetarian diets lack protein -> Fact: Pulses, soy, dairy, nuts provide complete amino acids when combined.", "1 mark per myth debunked."),
        ("Explain the importance of Pre-competition, During-competition, and Post-competition nutrition for an endurance runner.", "Pre (3–4 h prior): complex carbs, moderate protein, low fat/fibre for glycogen loading. During (>60 min): hydration + electrolytes + simple carbs (30–60 g/h). Post (within 30–60 min): carbs + protein (3:1/4:1) to restore glycogen and repair muscle.", "1 mark per phase."),
        ("What are Non-Nutritive components of diet? Explain the roles of Fibre (roughage), Water, and Phytochemicals.", "Components providing no calories/energy directly. Fibre: bowel motility and cholesterol control. Water: thermoregulation, transport, joint lubrication. Phytochemicals: antioxidants protecting cells from oxidative stress.", "1 mark per component."),
    ]
    for q_t, a_t, r_t in nutr_items:
        qs.append(subj_q(q_t, PE_NUTR, a_t, a_t, r_t, topic="Balanced Diet & Sports Nutrition"))

    for idx, (wt, ht_cm) in enumerate([(50, 160), (54, 150), (60, 175), (68, 170), (72, 180), (78, 165), (84, 172), (92, 175), (45, 168), (64, 160), (88, 180), (75, 170), (58, 155), (96, 176), (52, 172), (81, 168), (66, 182), (70, 162)]):
        ht_m = ht_cm / 100.0
        bmi = round(wt / (ht_m * ht_m), 2)
        if bmi < 18.5:
            cat = "Underweight"
        elif bmi < 25.0:
            cat = "Normal / Healthy Weight"
        elif bmi < 30.0:
            cat = "Overweight"
        else:
            cat = "Obese"
        prompts = [
            f"Calculate the Body Mass Index (BMI) of an athlete weighing {wt} kg with a height of {ht_cm} cm. Classify the weight category as per WHO standards and suggest two nutritional adjustments.",
            f"A fitness screening records weight = {wt} kg and height = {ht_m:.2f} m. Compute BMI, identify the WHO category, and recommend appropriate dietary focus.",
        ]
        qs.append(subj_q(
            prompts[idx % 2],
            PE_NUTR,
            f"BMI = {bmi} kg/m^2; Category = {cat}.",
            f"BMI = Weight (kg) / Height (m)^2 = {wt} / ({ht_m:.2f})^2 = {bmi} kg/m^2 -> {cat}. Diet should balance caloric intake with training expenditure and adequate micronutrients.",
            "1 mark formula & substitution, 1 mark BMI & category, 1 mark nutritional advice.",
            topic="BMI & Healthy Weight",
        ))

    # 7. Unit 6: Test and Measurement in Sports (30)
    test_items = [
        ("Explain the procedure and scoring of the SAI Khelo India Fitness Test for 50 m Speed and 600 m Run/Walk (9–18 yrs).", "50 m Dash: standing start, run 50 m at max speed; score in seconds to nearest 0.1 s. 600 m Run/Walk: cover 600 m as fast as possible (walking allowed); score in min:sec for cardiovascular endurance.", "1.5 marks each."),
        ("Describe the Plate Tapping Test and Flamingo Balance Test in the SAI Khelo India battery (5–8 yrs).", "Plate Tapping: alternately tap two discs 60 cm apart 25 cycles (50 taps) as fast as possible -> measures limb speed/coordination. Flamingo Balance: stand barefoot on beam on preferred leg for 60 s -> counts falls in 60 s -> measures static balance.", "1.5 marks each."),
        ("Explain the Partial Curl-Up and Push-Ups / Modified Push-Ups tests under SAI Khelo India Fitness Assessment.", "Partial Curl-Up: supine, knees bent 90 deg, slide fingers 10 cm (or 6 inches) at metronome cadence 20/min up to max -> abdominal strength/endurance. Push-Ups (boys) / Modified Push-Ups (girls, knees down): lower chest to 90 deg elbow bend -> upper-body strength endurance.", "1.5 marks each."),
        ("Describe the Sit and Reach Test procedure, equipment, and fitness component measured.", "Measures lower-back and hamstring flexibility using a Sit-and-Reach box. Sit barefoot with legs extended, heels against box (0 mark at 23 cm/15 in standard), reach forward smoothly holding 2 s; best of 3 trials in cm.", "1 mark component & equipment, 2 marks procedure."),
        ("Explain the BMR (Basal Metabolic Rate) concept and write the Mifflin-St Jeor equation for males and females.", "BMR is minimum energy expended at complete physical/mental rest in post-absorptive state. Mifflin-St Jeor: Male BMR = 10W + 6.25H - 5A + 5; Female BMR = 10W + 6.25H - 5A - 161 (W kg, H cm, A years).", "1 mark definition, 2 marks formulas."),
        ("Describe the Rikli and Jones Chair Stand Test and Arm Curl Test for senior citizens.", "Chair Stand (lower-body strength): sit-to-stand completely from armless chair (44 cm) with arms crossed for 30 s; score = full stands. Arm Curl (upper-body strength): bicep curls in 30 s with 5 lb (women) / 8 lb (men) dumbbell.", "1.5 marks each."),
        ("Explain the Chair Sit-and-Reach Test and Back Scratch Test in the Rikli and Jones Senior Citizen Fitness Test.", "Chair Sit-and-Reach (lower-body flexibility): sit on chair edge, one leg extended, reach toward toes -> +/- inches/cm gap/overlap. Back Scratch (upper-body shoulder flexibility): reach one hand over shoulder, other up back -> measure overlap (+) or gap (-).", "1.5 marks each."),
        ("Describe the 8-Foot Up-and-Go Test and Six-Minute Walk Test for senior citizens.", "8-Foot Up-and-Go (agility & dynamic balance): rise from chair, walk around cone 8 ft away, sit back down -> time in seconds. 6-Minute Walk Test (aerobic endurance): total distance walked in 6 min along 50-yd rectangular course.", "1.5 marks each."),
        ("Explain the Johnsen–Methney Test of Motor Educability: list its four motor stunts and target group.", "Assesses neuromuscular coordination/motor educability in students: Front Roll, Back Roll, Jumping Half-Turns (right/left), Jumping Full-Turns on a marked 15 ft × 2 ft mat.", "1 mark purpose, 2 marks four stunts."),
        ("Explain how the Harvard Step Test is administered, including bench height, stepping cadence, and duration.", "Measures cardiovascular fitness. Bench height: 20 inches (men) / 16 inches (women). Cadence: 30 steps/min (120 bpm metronome) for 5 minutes (300 s) or until exhaustion. Recovery pulse counted at 1–1.5, 2–2.5, 3–3.5 min.", "1 mark specs, 2 marks procedure & recovery."),
    ]
    for q_t, a_t, r_t in test_items:
        qs.append(subj_q(q_t, PE_TEST, a_t, a_t, r_t, topic="Fitness Testing"))

    # Harvard Step Test & BMR Python-verified numericals (20)
    for idx, (dur, p1, p2, p3) in enumerate([
        (300, 60, 50, 40), (300, 70, 60, 50), (300, 55, 45, 40), (300, 65, 55, 45),
        (240, 65, 55, 40), (270, 60, 50, 40), (300, 50, 42, 38), (300, 75, 65, 55),
        (180, 60, 50, 40), (300, 62, 54, 44),
    ]):
        fi = round((100 * dur) / (2 * (p1 + p2 + p3)), 2)
        rating = "Excellent (>90)" if fi > 90 else ("Good (80-89.9)" if fi >= 80 else ("High Average (65-79.9)" if fi >= 65 else ("Low Average (55-64.9)" if fi >= 55 else "Poor (<55)")))
        qs.append(subj_q(
            f"An athlete completes {dur} seconds of the Harvard Step Test with 30-second recovery pulse counts of {p1}, {p2}, and {p3} beats at 1–1.5, 2–2.5, and 3–3.5 minutes. Compute the Fitness Index (long form) and classify the rating.",
            PE_TEST,
            f"Fitness Index = {fi}; Rating = {rating}.",
            f"FI = (100 × {dur}) / (2 × ({p1} + {p2} + {p3})) = {100*dur} / {2*(p1+p2+p3)} = {fi} -> {rating}.",
            "1 mark formula, 1 mark calculation, 1 mark rating.",
            topic="Harvard Step Test",
        ))

    for idx, (sex, w, h, age) in enumerate([
        ("male", 70, 175, 20), ("female", 55, 162, 19), ("male", 65, 170, 22), ("female", 60, 165, 25),
        ("male", 80, 180, 30), ("female", 50, 158, 18), ("male", 75, 178, 24), ("female", 62, 168, 28),
        ("male", 68, 172, 21), ("female", 58, 160, 23),
    ]):
        bmr = round(10 * w + 6.25 * h - 5 * age + (5 if sex == "male" else -161), 2)
        qs.append(subj_q(
            f"Using the Mifflin-St Jeor equation, calculate the Basal Metabolic Rate (BMR) of a {age}-year-old {sex} athlete weighing {w} kg with a height of {h} cm.",
            PE_TEST,
            f"BMR = {bmr} kcal/day.",
            f"Mifflin-St Jeor ({sex}): 10({w}) + 6.25({h}) - 5({age}) {'+ 5' if sex == 'male' else '- 161'} = {bmr} kcal/day.",
            "1 mark formula, 1 mark substitution, 1 mark final BMR.",
            topic="BMR Calculation",
        ))

    # 8. Unit 7: Physiology and Injuries in Sport (28)
    phys_items = [
        ("Explain three physiological factors determining Strength in an athlete.", "1. Size of muscle cross-sectional area (hypertrophy); 2. Composition of fast-twitch (Type II) vs slow-twitch (Type I) fibres; 3. Nervous system recruitment and synchronization of motor units.", "1 mark per factor."),
        ("Explain three physiological factors determining Speed in track sprinters.", "1. Mobility of nervous system (rapid excitation-inhibition); 2. Percentage of fast-twitch muscle fibres; 3. Explosive strength and ATP-CP anaerobic energy stores.", "1 mark per factor."),
        ("Describe three physiological factors determining Endurance for long-distance runners.", "1. Aerobic capacity (VO2 max) and cardiac output; 2. Lactic acid tolerance and mitochondrial density; 3. Muscle glycogen stores and economy of movement.", "1 mark per factor."),
        ("State three physiological factors determining Flexibility.", "1. Joint structure and articulating bone shape; 2. Muscle elasticity, extensibility, and temperature; 3. Age, gender, and connective tissue (tendon/ligament) suppleness.", "1 mark per factor."),
        ("Explain three long-term effects of regular aerobic exercise on the Cardiovascular system.", "1. Cardiac hypertrophy (stronger left ventricle) & higher stroke volume; 2. Lower resting heart rate (athletic bradycardia); 3. Increased capillarisation and blood volume.", "1 mark per effect."),
        ("Explain three long-term effects of exercise on the Respiratory system.", "1. Increased vital capacity and tidal volume; 2. Stronger diaphragm and intercostal muscles; 3. Higher pulmonary diffusion capacity and lower resting respiratory rate.", "1 mark per effect."),
        ("Describe three effects of regular resistance training on the Muscular system.", "1. Muscle hypertrophy (larger myofibrils); 2. Increased myoglobin, glycogen, and phosphocreatine stores; 3. Improved tendon/ligament tensile strength and posture.", "1 mark per effect."),
        ("Differentiate between Abrasion, Contusion, and Laceration with first-aid management.", "Abrasion: superficial skin scrape (clean, antiseptic dressing). Contusion: bruise from blunt impact causing internal capillary bleed (ice/PRICE). Laceration: irregular deep skin tear (pressure to stop bleeding, sterile dressing, suturing).", "1 mark each."),
        ("Differentiate between Sprain and Strain, and explain the PRICE protocol for immediate care.", "Sprain: stretched/torn ligament around a joint. Strain: stretched/torn muscle or tendon. PRICE: Protection, Rest, Ice (15–20 min), Compression, Elevation above heart level.", "1 mark diff, 2 marks PRICE."),
        ("Classify bone fractures: Simple, Compound (Open), Greenstick, Comminuted, and Impacted.", "Simple: clean break without skin puncture. Compound: bone pierces skin. Greenstick: incomplete bend/crack in children. Comminuted: shattered into 3+ fragments. Impacted: one broken end driven into another.", "3 marks for clear definitions."),
        ("What is Joint Dislocation? Name two common sites and explain immediate first aid.", "Complete displacement of articulating bone ends at a joint (common: shoulder, elbow, finger). First aid: immobilize in position found with splint/sling, apply ice, never force reduction, seek medical help.", "1 mark definition & sites, 2 marks first aid."),
        ("Explain three physiological changes associated with Ageing and how regular exercise slows them.", "1. Sarcopenia (loss of muscle mass/strength); 2. Reduced bone mineral density & joint flexibility; 3. Decline in VO2 max & reaction time. Resistance + aerobic training preserves muscle, bone, and cardiac output.", "1.5 marks changes, 1.5 marks exercise benefit."),
        ("Distinguish between Immediate (Acute) and Long-term (Chronic) cardiovascular responses to exercise.", "Acute: heart rate, stroke volume, cardiac output, and systolic BP rise immediately during exercise. Chronic: resting HR drops, max cardiac output and capillarisation increase over months of training.", "1.5 marks each."),
        ("Explain Incision vs Contusion and state why heat massage is avoided in the first 48 hours of an acute soft-tissue injury.", "Incision: clean sharp-edged cut. Contusion: blunt-force muscle bruise. Heat increases vasodilation, swelling, and internal bleeding in the acute 48-hour inflammatory window; cold (PRICE) is used instead.", "1.5 marks injury diff, 1.5 marks rationale."),
    ]
    for q_t, a_t, r_t in phys_items:
        qs.append(subj_q(q_t, PE_PHYS, a_t, a_t, r_t, topic="Physiology & Sports Injuries"))

    # Cardiac output & VO2 calculations (14)
    for idx, (hr, sv) in enumerate([(72, 70), (60, 85), (180, 120), (160, 110), (52, 95), (190, 130), (68, 75), (175, 115), (55, 100), (185, 125), (70, 80), (165, 105), (58, 90), (170, 118)]):
        co_ml = hr * sv
        co_l = round(co_ml / 1000.0, 2)
        state = "resting" if hr < 90 else "maximal exercise"
        qs.append(subj_q(
            f"An athlete during {state} records a Heart Rate (HR) of {hr} beats/min and a Stroke Volume (SV) of {sv} mL/beat. Calculate the Cardiac Output in litres/min and explain one training adaptation that improves Stroke Volume.",
            PE_PHYS,
            f"Cardiac Output = {co_l} L/min ({co_ml} mL/min). Adaptation: left ventricular hypertrophy increases end-diastolic filling and ejection fraction.",
            f"Cardiac Output (Q) = HR × SV = {hr} × {sv} = {co_ml} mL/min = {co_l} L/min. Regular endurance training enlarges the left ventricular cavity and strengthens myocardial contraction.",
            "1 mark formula, 1 mark calculation in L/min, 1 mark training adaptation.",
            topic="Cardiovascular Physiology",
        ))

    # 9. Unit 8: Biomechanics and Sports (27)
    bio_items = [
        ("State Newton's Three Laws of Motion and give one sports application for each.", "1st (Inertia): football stays at rest on penalty spot until kicked. 2nd (Acceleration, F=ma): heavier shot-put needs greater force for same acceleration. 3rd (Action-Reaction): sprinter pushes backward on starting blocks, blocks propel sprinter forward.", "1 mark per law with sports example."),
        ("Explain the three classes of Levers with their anatomical or sports examples.", "Class 1 (Fulcrum middle: E-F-L): atlanto-occipital neck nod / see-saw. Class 2 (Load middle: F-L-E): calf raise on toes / wheelbarrow. Class 3 (Effort middle: F-E-L): bicep curl / cricket bat swing (speed advantage).", "1 mark per lever class."),
        ("Differentiate between Static Equilibrium and Dynamic Equilibrium, and state three principles of stability in wrestling/judo.", "Static: body at rest with net force/torque = 0 (handstand). Dynamic: body in uniform/balanced motion (skier turning). Principles: lower Centre of Gravity (CG), widen Base of Support (BOS), keep line of gravity centered over BOS.", "1.5 marks types, 1.5 marks principles."),
        ("Explain Friction in sports: differentiate between Static, Sliding, and Rolling friction with two ways to increase and decrease friction.", "Static: resists start of motion; Sliding: surfaces slide past; Rolling: wheel/ball rolls. Increase: spikes, chalk, patterned soles. Decrease: waxing skis, ball bearings, smooth ice.", "1 mark types, 2 marks ways to alter."),
        ("Explain three factors affecting Projectile Trajectory in javelin or shot put.", "1. Angle of release (~45 deg when release & landing heights equal; ~40–42 deg for shot put); 2. Initial velocity of release (most dominant); 3. Height of release and air resistance/spin.", "1 mark per factor."),
        ("How does the Magnus Effect influence a spinning football or tennis ball? Distinguish topspin from backspin.", "Spinning ball creates pressure difference perpendicular to airflow (Bernoulli principle). Topspin pushes ball downward sharply (drops early in tennis/table tennis). Backspin creates upward lift (ball floats/stays airborne longer).", "1.5 marks Magnus effect, 1.5 marks spin types."),
        ("Explain Centre of Gravity (COG) and how high jumpers use the Fosbury Flop to clear higher bars.", "COG is the point where entire body weight acts. Arching the back over the bar in Fosbury Flop keeps the COG passing slightly beneath the bar while the body clears it, saving vertical impulse.", "1 mark COG, 2 marks Fosbury Flop mechanics."),
        ("Compare Mechanical Advantage in Class 2 vs Class 3 levers in human movement.", "Class 2 has effort arm > load arm (MA > 1), favouring heavy force generation (calf raise). Class 3 has load arm > effort arm (MA < 1), favouring large range of motion and high distal speed (throwing/kicking).", "1.5 marks each."),
        ("Explain Air Resistance and Fluid Drag in swimming and cycling, and state two ways athletes minimize drag.", "Drag opposes motion through air/water (form drag, surface drag, wave drag). Minimized via streamlined body position, aerodynamic helmets/suits, shaved skin/swim caps.", "1.5 marks drag types, 1.5 marks minimization."),
    ]
    for q_t, a_t, r_t in bio_items:
        qs.append(subj_q(q_t, PE_BIO, a_t, a_t, r_t, topic="Sports Biomechanics"))

    # Newton 2nd law & Projectile numericals (18)
    for idx, (m, a) in enumerate([(0.45, 20), (7.26, 12), (4.0, 15), (0.16, 50), (0.8, 25), (2.0, 18), (60.0, 4), (70.0, 3), (0.6, 30)]):
        f = round(m * a, 2)
        qs.append(subj_q(
            f"Applying Newton's Second Law of Motion, calculate the net force required to accelerate a sports object/athlete of mass {m} kg at {a} m/s^2, and name one factor that increases impulse.",
            PE_BIO,
            f"Force = {f} N. Impulse increases with greater applied force or longer contact/follow-through time.",
            f"F = m × a = {m} × {a} = {f} N. Impulse (F × Δt) increases when force or duration of force application (follow-through) increases.",
            "1 mark formula, 1 mark force calculation, 1 mark impulse factor.",
            topic="Newton's Laws",
        ))

    for idx, (ea, la, load_n) in enumerate([(0.30, 0.15, 200), (0.25, 0.05, 300), (0.10, 0.40, 80), (0.08, 0.32, 60), (0.36, 0.12, 240), (0.05, 0.35, 50), (0.20, 0.10, 180), (0.06, 0.30, 75), (0.40, 0.10, 400)]):
        effort_n = round((load_n * la) / ea, 2)
        ma = round(ea / la, 2)
        ltype = "Class 2 (force advantage)" if ma > 1 else "Class 3 (speed/range advantage)"
        qs.append(subj_q(
            f"A human lever has an effort arm of {ea:.2f} m and a load arm of {la:.2f} m supporting a load of {load_n} N. Calculate the Mechanical Advantage and minimum Effort required for equilibrium, and identify whether it favours force or speed.",
            PE_BIO,
            f"MA = {ma}; Effort = {effort_n} N; {ltype}.",
            f"MA = Effort Arm / Load Arm = {ea:.2f} / {la:.2f} = {ma}. Effort = (Load × Load Arm) / Effort Arm = ({load_n} × {la:.2f}) / {ea:.2f} = {effort_n} N. Since MA {'> 1' if ma > 1 else '< 1'}, it is {ltype}.",
            "1 mark MA, 1 mark Effort, 1 mark interpretation.",
            topic="Levers in Sports",
        ))

    # 10. Unit 9: Psychology and Sports (25)
    psy_items = [
        ("Explain Jung's classification of personality (Introverts, Extroverts, Ambiverts) with suitable sports examples.", "Introverts: shy, reflective, prefer individual precision sports (shooting, archery). Extroverts: outgoing, thrill-seeking, thrive in team/contact sports (football, basketball). Ambiverts: balanced adaptability across roles.", "1 mark per type with example."),
        ("Describe the Big Five (OCEAN) personality traits and how Conscientiousness and Extraversion aid athletes.", "Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism. High Conscientiousness drives training discipline/adherence; Extraversion fuels team communication and arousal energy.", "1.5 marks OCEAN list, 1.5 marks sports relevance."),
        ("Distinguish between Intrinsic Motivation and Extrinsic Motivation, stating why intrinsic motivation is superior long term.", "Intrinsic arises from internal joy, mastery, and self-satisfaction. Extrinsic arises from trophies, money, or praise. Intrinsic sustains effort even during setbacks when external rewards are absent.", "1.5 marks diff, 1.5 marks superiority."),
        ("Explain three techniques to enhance Motivation among adolescent athletes.", "1. SMART goal setting; 2. Positive verbal reinforcement & feedback; 3. Varied engaging drills & supportive team climate.", "1 mark per technique."),
        ("Differentiate between Hostile Aggression, Instrumental Aggression, and Assertive Behaviour in sports.", "Hostile: intent to harm/injure out of anger (violates rules). Instrumental: physical force/tackle aimed at winning within/near rules without malice. Assertive: high-intensity legitimate effort without intent to harm.", "1 mark each."),
        ("Explain three psychological attributes — Self-Esteem, Mental Imagery, and Self-Talk — and their impact on performance.", "Self-Esteem: belief in self-worth reducing choking. Mental Imagery: multisensory rehearsal activating motor pathways. Self-Talk: positive instructional/motivational cues regulating focus.", "1 mark per attribute."),
        ("What is Goal Setting? Explain how SMART goals improve athletic adherence and focus.", "Specific, Measurable, Achievable, Relevant, Time-bound goals clarify effort direction, track incremental progress, and prevent burnout.", "1 mark definition, 2 marks SMART benefit."),
        ("Explain Sheldon's Somatotypes (Endomorph, Mesomorph, Ectomorph) and match each to suitable sports.", "Endomorph (pear-shaped, higher fat -> sumo, powerlifting/shot put). Mesomorph (muscular, broad shoulders -> sprint, boxing, gymnastics). Ectomorph (lean, linear -> marathon, high jump).", "1 mark per somatotype with sport."),
        ("Describe three psychological benefits of regular physical exercise for students.", "1. Reduces anxiety and depression via endorphin release; 2. Improves sleep quality and cognitive focus; 3. Enhances self-efficacy and emotional resilience.", "1 mark per benefit."),
        ("Explain the Inverted-U Hypothesis (Yerkes-Dodson Law) relating arousal and sports performance.", "Performance improves with arousal up to an optimal moderate point, beyond which excessive anxiety causes muscle tension, narrowed attention, and performance drop.", "3 marks for curve explanation & sports application."),
    ]
    for q_t, a_t, r_t in psy_items:
        qs.append(subj_q(q_t, PE_PSY, a_t, a_t, r_t, topic="Sports Psychology"))

    for idx, (trait, high_sp, low_sp, strat) in enumerate([
        ("Openness to Experience", "freestyle gymnastics or tactical chess/fencing", "repetitive closed-skill drills", "introduce tactical variety"),
        ("Conscientiousness", "long-distance marathon & triathlon", "unstructured recreational play", "use structured training logs"),
        ("Extraversion", "basketball, cricket, or kabaddi", "archery or rifle shooting", "pair with team leadership roles"),
        ("Agreeableness", "doubles badminton or rowing crews", "aggressive combat sports", "build cooperative relay goals"),
        ("Emotional Stability (Low Neuroticism)", "penalty shootouts and tie-breaks", "high-stress clutch moments if anxious", "use deep breathing and self-talk"),
    ]):
        for v in range(3):
            prompt = [
                f"How does the Big Five trait '{trait}' influence an athlete's suitability for {high_sp} versus {low_sp}? Suggest one coaching strategy ({strat}).",
                f"Analyse the role of '{trait}' in sports performance, giving an example from {high_sp} and one psychological intervention for coaches.",
                f"A sports psychologist assesses '{trait}' in a junior squad. Explain its behavioural indicators and how a coach should {strat}.",
            ][v]
            qs.append(subj_q(
                prompt,
                PE_PSY,
                f"{trait} shapes motivation and focus in {high_sp}; coaches should {strat}.",
                f"Athletes high in {trait} naturally fit {high_sp}; targeted coaching ({strat}) optimizes arousal and adherence.",
                "1.5 marks trait analysis, 1.5 marks sports example & coaching strategy.",
                topic="Big Five Personality",
            ))

    # 11. Unit 10: Training in Sports (26)
    trn_items = [
        ("Explain Talent Identification and Talent Development in sports, listing three scientific criteria.", "Talent Identification spots youth with innate potential via anthropometry, physiological tests (VO2 max, speed), and psychological readiness; Talent Development nurtures them through structured long-term coaching.", "1.5 marks concepts, 1.5 marks criteria."),
        ("Differentiate between Macrocycle, Mesocycle, and Microcycle in sports periodization.", "Macrocycle: long-term annual/Olympic plan (9–12+ months). Mesocycle: medium training block (3–6 weeks) targeting a specific quality. Microcycle: short weekly plan (5–10 days) organizing daily load and recovery.", "1 mark each."),
        ("Compare Isometric, Isotonic, and Isokinetic strength training methods with one example each.", "Isometric: muscle tension without joint movement (plank/wall sit). Isotonic: muscle shortens/lengthens against constant load (squats/bicep curls). Isokinetic: constant angular velocity via specialized machines (Cybex).", "1 mark each with example."),
        ("Differentiate between Maximum Strength, Explosive Strength, and Strength Endurance with sports examples.", "Maximum: highest force in single contraction (powerlifting). Explosive: force + speed (shot put, long jump takeoff). Strength Endurance: resisting fatigue under repeated submax resistance (rowing, swimming).", "1 mark each."),
        ("Explain Continuous Training, Interval Training, and Fartlek Training for developing endurance.", "Continuous: steady non-stop aerobic work (20–60+ min). Interval: repeated high-intensity bouts with incomplete active recovery. Fartlek ('speed play'): unstructured terrain/pace changes mixing aerobic & anaerobic work.", "1 mark each."),
        ("Compare Static Stretching, Dynamic Stretching, and PNF Stretching for improving flexibility.", "Static: hold end-range stretch 15–30 s post-workout. Dynamic: controlled active swings pre-workout. PNF: contract-relax proprioceptive facilitation giving fastest ROM gains with a partner.", "1 mark each."),
        ("Explain the five components of Coordinative Abilities: Orientation, Coupling, Reaction, Balance, and Rhythm.", "Orientation: position sense in space; Coupling: synchronizing limbs; Reaction: quick response to stimulus; Balance: maintaining/regaining equilibrium; Rhythm: reproducing/changing movement cadence.", "3 marks (0.6 per component)."),
        ("Describe Circuit Training: design a 6-station circuit for overall fitness and state two advantages.", "Stations: 1. Jumping jacks, 2. Push-ups, 3. Squats, 4. Plank, 5. Shuttle run, 6. Burpees (30 s work / 15 s rest). Advantages: trains many athletes simultaneously, improves both strength and endurance efficiently.", "1.5 marks circuit, 1.5 marks advantages."),
        ("Differentiate between Acceleration Runs and Pace Runs for developing speed.", "Acceleration Runs: sprint from stationary/moving start to max velocity over 30–60 m with full recovery. Pace Runs: maintain near-max/uniform speed over 800 m+ to develop speed endurance.", "1.5 marks each."),
        ("Explain the principles of Overload, Progression, and Specificity in sports training.", "Overload: stimulus must exceed habitual load to trigger adaptation. Progression: gradually raise intensity/volume to avoid injury/plateau. Specificity: adaptations mirror the exact muscles and energy systems trained.", "1 mark per principle."),
    ]
    for q_t, a_t, r_t in trn_items:
        qs.append(subj_q(q_t, PE_TRN, a_t, a_t, r_t, topic="Sports Training Methods"))

    for idx, (mhr_age, zone_name, low_pct, high_pct, goal) in enumerate([
        (18, "Aerobic Endurance Zone", 60, 75, "fat oxidation and capillary density"),
        (20, "Tempo / Lactate Threshold Zone", 75, 85, "lactate clearance and race pace"),
        (22, "VO2 Max Anaerobic Interval Zone", 85, 95, "maximal oxygen uptake"),
        (19, "Active Recovery Zone", 50, 60, "metabolic waste clearance"),
        (25, "Aerobic Base Zone", 65, 75, "mitochondrial biogenesis"),
        (21, "Speed-Endurance Interval Zone", 80, 90, "glycolytic power"),
        (17, "Aerobic Conditioning Zone", 60, 70, "cardiac stroke volume"),
        (24, "Threshold Conditioning Zone", 75, 85, "sustained sub-max pace"),
    ]):
        mhr = 220 - mhr_age
        low_bpm = round(mhr * low_pct / 100)
        high_bpm = round(mhr * high_pct / 100)
        for v in range(2):
            prompt = (
                f"Calculate the Maximum Heart Rate (220 - age) and target training heart rate range ({low_pct}%–{high_pct}% MHR) for a {mhr_age}-year-old athlete training in the {zone_name}. State its physiological goal."
                if v == 0
                else f"A coach prescribes {zone_name} ({low_pct}%–{high_pct}% of MHR) for a {mhr_age}-year-old runner. Compute MHR, lower/upper bpm limits, and explain the benefit ({goal})."
            )
            qs.append(subj_q(
                prompt,
                PE_TRN,
                f"MHR = {mhr} bpm; Target Zone = {low_bpm}–{high_bpm} bpm; Goal: {goal}.",
                f"MHR = 220 - {mhr_age} = {mhr} bpm. Lower limit = {low_pct}% of {mhr} = {low_bpm} bpm; Upper limit = {high_pct}% of {mhr} = {high_bpm} bpm. Benefit: {goal}.",
                "1 mark MHR, 1 mark target bpm range, 1 mark physiological benefit.",
                topic="Training Load & Heart Rate Zones",
            ))

    return qs
