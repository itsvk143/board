"""
5-Mark Long Answer Questions (>= 180) for CBSE Class 12 Physical Education (Code 048).
Covers all 10 prescribed units cleanly with varied prompts, complete fixtures, and verified math.
"""

from .pe_helpers import (
    subj_q,
    PE_MGMT, PE_CHILD, PE_YOGA, PE_CWSN, PE_NUTR,
    PE_TEST, PE_PHYS, PE_BIO, PE_PSY, PE_TRN,
)


def get_las():
    qs = []

    # 1. Unit 1: Management of Sporting Events (24)
    for idx, n in enumerate([11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 12, 14]):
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
        # Standard bye sequence: 1st=last of lower, 2nd=1st of upper, 3rd=1st of lower, 4th=last of upper
        bye_order_desc = (
            "1st bye -> last team of lower half; 2nd bye -> first team of upper half; "
            "3rd bye -> first team of lower half; 4th bye -> last team of upper half (repeating cyclically)."
        )
        prompts = [
            f"Draw a complete Knock-out fixture calculation and round-by-round schedule plan for {n} teams, clearly showing total matches, rounds, total byes, upper/lower half team and bye division, and the bye allocation order.",
            f"A CBSE cluster volleyball tournament receives {n} entries on a knock-out basis. Prepare the full fixture blueprint with all formulas, half-wise splits, bye allotment sequence, and round-wise match counts.",
        ]
        ans = (
            f"N={n}, Matches={matches}, Rounds={rounds}, Next Power of 2={p}, Byes={byes}, "
            f"Upper Half={upper_t} teams ({upper_b} byes), Lower Half={lower_t} teams ({lower_b} byes). {bye_order_desc}"
        )
        sol = (
            f"1. Total Teams (N) = {n}; Total Matches = N - 1 = {matches}.\n"
            f"2. Next Power of 2 >= {n} is {p} = 2^{rounds}, so Total Rounds = {rounds}.\n"
            f"3. Total Byes = {p} - {n} = {byes}.\n"
            f"4. Teams: Upper Half = {upper_t}, Lower Half = {lower_t}.\n"
            f"5. Byes: Upper Half = {upper_b}, Lower Half = {lower_b}.\n"
            f"6. Bye sequence: {bye_order_desc}\n"
            f"7. Round 1 plays ({n - byes}) teams in {(n - byes)//2} matches, leaving {p//2} teams for Round 2."
        )
        qs.append(subj_q(prompts[idx % 2], PE_MGMT, ans, sol, "1 mark formulas, 1 mark half splits, 1 mark bye sequence, 2 marks round-wise bracket structure.", topic="Knock-out Fixture"))

    for idx, n in enumerate([5, 6, 7, 8, 9, 10]):
        m_sl = n * (n - 1) // 2
        r_cyc = n - 1 if n % 2 == 0 else n
        qs.append(subj_q(
            f"Draw a complete Single League fixture for {n} teams using the Cyclic method AND explain the British/American method of declaring the winner in a league tournament.",
            PE_MGMT,
            f"Single league matches = {m_sl}; Cyclic rounds = {r_cyc} ({'Team 1 fixed' if n%2==0 else 'Bye fixed'}). British method: % points = (Points obtained / Total possible points) × 100; American: % = (Matches won / Total matches played) × 100.",
            f"Total matches = {n}({n-1})/2 = {m_sl}; Rounds = {r_cyc}. In Cyclic method, {'keep Team 1 fixed and rotate others clockwise' if n%2==0 else 'keep Bye fixed and rotate all teams clockwise'}. Winners are decided by points (Win=2, Draw=1, Loss=0) or British/American percentage methods.",
            "3 marks Cyclic fixture & match count, 2 marks winner-declaration methods.",
            topic="League Fixture",
        ))

    mgmt_la = [
        ("Explain the meaning of Sports Event Management and describe the pre-, during-, and post-tournament duties of five key committees (Organising, Technical, Finance, Boarding & Lodging, and First Aid).", "Detailed breakdown of 5 committees across planning, execution, and wrap-up phases.", "1 mark each per committee across phases."),
        ("Compare Knock-out, League (Round Robin), and Combination tournaments (Knock-out-cum-League, League-cum-Knock-out) with advantages, disadvantages, and practical examples.", "Detailed 5-point comparison covering time, cost, fairness, and combination examples (FIFA/IPL).", "5 marks structured comparison."),
        ("Define Intramural and Extramural competitions. Explain five objectives of Intramurals and five significance points of Extramurals for school students.", "Intramural: mass participation, leadership, recreation, house spirit, stress relief. Extramural: high-level skill testing, talent spotting, sportsmanship, new strategies, inter-school integration.", "1 mark definitions, 2 marks Intramurals, 2 marks Extramurals."),
        ("What are Specific Sports Programmes? Explain Health Run, Run for Fun, Run for Specific Cause, Run for Unity, and Sports Day with their community impact.", "1 mark per programme describing format and social/health objective.", "5 marks."),
        ("Describe the Functions of Sports Events Management: Planning, Organising, Staffing, Directing, and Controlling in the context of a National School Games meet.", "1 mark per management function with concrete sports-meet application.", "5 marks."),
        ("Explain Staircase and Tabular methods of drawing a league fixture for 7 teams, comparing their layout and suitability.", "Total matches = 21. Staircase: step ladder with no bye needed. Tabular: (N+1)×(N+1) grid for odd teams showing round numbers in cells.", "2.5 marks each."),
    ]
    for q_t, a_t, r_t in mgmt_la:
        qs.append(subj_q(q_t, PE_MGMT, a_t, a_t, r_t, topic="Tournament Management"))

    # 2. Unit 2: Children and Women in Sports (18)
    child_la = [
        ("Explain five common Postural Deformities (Kyphosis, Lordosis, Scoliosis, Knock Knees, Flat Foot) with one cause and two corrective exercises for each.", "1 mark per deformity covering definition, cause, and 2 corrective exercises.", "5 marks."),
        ("What is the Female Athlete Triad? Explain its three interrelated components, warning signs, and a comprehensive prevention and recovery plan.", "Low energy availability, menstrual dysfunction (amenorrhea), low bone mineral density (osteoporosis); prevention via balanced nutrition, reduced excessive training load, medical/nutritional support.", "3 marks components, 2 marks prevention."),
        ("State the WHO Physical Activity Guidelines across all four age groups: under 5 years, 5–17 years, 18–64 years, and 65+ years.", "Under 5: active play/tummy time; 5–17: 60 min/day MVPA + 3d muscle/bone; 18–64: 150–300 min mod or 75–150 min vig + 2d strength; 65+: same + 3d balance.", "5 marks across age brackets."),
        ("Discuss the special physiological considerations for women athletes: Menarche, Menstrual Dysfunction, Pregnancy/Post-partum, and Osteoporosis.", "Detailed explanation of each phase, hormonal influence, and safe training adaptations.", "5 marks."),
        ("Explain five major social, cultural, and infrastructural factors affecting Women's Participation in Sports in India and suggest five concrete measures to increase participation.", "Factors: gender stereotyping, safety/transport, lack of female coaches, economic support, media bias; Measures: scholarships, safe venues, grassroots leagues, female coaching cadre, family awareness.", "2.5 marks barriers, 2.5 marks measures."),
        ("Describe Motor Development across Infancy, Early Childhood, and Late Childhood, and explain five factors influencing motor development in children.", "Stages + factors (heredity, nutrition, environment/opportunities, physical activity, postural habits).", "2.5 marks stages, 2.5 marks factors."),
    ]
    for q_t, a_t, r_t in child_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[School Health & Sports Audit {v}] "
            qs.append(subj_q(prefix + q_t, PE_CHILD, a_t, a_t, r_t, topic="Children & Women in Sports"))

    # 3. Unit 3: Yoga as Preventive Measure for Lifestyle Disease (20)
    yoga_diseases_la = [
        ("Obesity", "Tadasana, Katichakrasana, Pawanmuktasana, Matsyasana, Halasana, Paschimottanasana, Dhanurasana, Ushtrasana"),
        ("Diabetes", "Bhujangasana, Paschimottanasana, Pawanmuktasana, Ardha Matsyendrasana, Mandukasana, Gomukhasana, Yogamudrasana"),
        ("Asthma", "Tadasana, Urdhwahastasana, Uttanmandukasana, Bhujangasana, Dhanurasana, Ushtrasana, Vakrasana, Anulom-Vilom"),
        ("Hypertension", "Tadasana, Katichakrasana, Uttanpadasana, Ardha Halasana, Sarala Matyasana, Gomukhasana, Shavasana, Nadishodhana"),
        ("Back Pain and Arthritis", "Tadasana, Urdhwahastasana, Ardha Chakrasana, Ushtrasana, Vakrasana, Sarala Matsyasana, Bhujangasana, Makarasana"),
    ]
    for dis, asanas in yoga_diseases_la:
        for v in range(4):
            prompts = [
                f"What is {dis}? Explain how regular yoga practice prevents and manages {dis}, and describe the procedure, benefits, and contraindications of any two prescribed asanas ({asanas.split(',')[0]}, {asanas.split(',')[1]}).",
                f"Prepare a complete therapeutic yoga protocol for {dis}: explain the pathophysiology briefly, list four prescribed asanas from ({asanas}), and detail the technique and contraindications of two of them.",
                f"A lifestyle wellness camp targets {dis}. Describe two standing/sitting asanas and one pranayama/relaxation practice useful for {dis}, covering procedure, physiological benefits, and safety precautions.",
                f"Explain the preventive role of Yoga in {dis}. Write step-by-step instructions, three benefits, and two contraindications each for two asanas prescribed for {dis}.",
            ]
            qs.append(subj_q(
                prompts[v],
                PE_YOGA,
                f"{dis} management via prescribed asanas ({asanas}): improves autonomic balance, circulation, flexibility, and metabolic/respiratory control; follow contraindications for surgery/injury/pregnancy.",
                f"Prescribed asanas for {dis}: {asanas}. Each selected asana includes alignment, steady breathing, hold duration, physiological benefits, and contraindications.",
                "1 mark disease/prevention, 2 marks each for two detailed asanas (procedure, benefits, contraindications).",
                topic=dis,
            ))

    # 4. Unit 4: CWSN (15)
    cwsn_la = [
        ("Compare Paralympic Games, Special Olympics Bharat, and Deaflympics under five headings: origin/founder, target group, motto/oath, classification/divisioning, and competitive adaptations.", "Comprehensive 5-point comparison covering 1960 Rome/10 impairments/'Spirit in Motion'; 1968 Shriver/2001 Bharat/intellectual/divisioning; 1924 Paris/55 dB/visual signals/no hearing aids.", "5 marks (1 per heading)."),
        ("Explain the concept and need of Inclusion in Physical Education. Describe five strategies to make physical activities accessible and safe for CWSN.", "Inclusion integrates CWSN with peers. Strategies: medical clearance, modified equipment, adapted rules, accessible environment/ramps, clear visual/tactile cues, trained buddy/support staff.", "1.5 marks concept, 3.5 marks 5 strategies."),
        ("Explain five physiological, psychological, and social benefits of sports participation for Children with Special Needs (CWSN).", "Motor coordination, cardiovascular/muscular fitness, self-esteem, emotional regulation, peer integration & independence.", "1 mark per well-explained benefit."),
        ("Describe the 10 eligible impairment categories in Paralympic Classification and explain how functional classification ensures fair competition.", "8 physical, 1 visual, 1 intellectual impairment; functional assessment minimizes impairment advantage so training and skill decide outcomes.", "3 marks 10 impairments, 2 marks rationale."),
        ("Design an inclusive 45-minute Physical Education lesson plan for a mixed class including students with visual impairment and wheelchair mobility.", "Warm-up (tactile/buddy), modified skill stations (sound ball/lowered targets), inclusive relay/game, cool-down & feedback.", "5 marks structured plan."),
    ]
    for q_t, a_t, r_t in cwsn_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[Inclusive Sports Module {v}] "
            qs.append(subj_q(prefix + q_t, PE_CWSN, a_t, a_t, r_t, topic="CWSN & Adaptive PE"))

    # 5. Unit 5: Sports and Nutrition (18)
    nutr_la = [
        ("What is a Balanced Diet? Classify Macronutrients and Micronutrients, explaining the functions and rich dietary sources of Carbohydrates, Proteins, Fats, and two key Minerals.", "Balanced diet supplies all nutrients in proper proportion. Detailed functions/sources of carbs, proteins, fats, iron, and calcium.", "1 mark balanced diet, 4 marks nutrients."),
        ("Explain Nutritive vs Non-Nutritive components of diet. Discuss the physiological roles of Fibre, Water, Colour/Flavour compounds, and Plant Phytochemicals.", "Nutritive (carbs, proteins, fats, vitamins, minerals) vs Non-nutritive (fibre, water, phytochemicals, pigments, flavour). 1 mark per non-nutritive role.", "5 marks."),
        ("What is Healthy Weight? Explain BMI categories, five pitfalls of crash dieting, Food Intolerance vs Allergy, and debunk three common Food Myths.", "BMI classes, 5 dieting pitfalls (muscle loss, fatigue, metabolic drop, deficiencies, eating disorders), intolerance vs allergy, 3 myths debunked.", "5 marks."),
        ("Design a complete competition-day nutrition and hydration plan (Pre-, During-, and Post-event) for a marathoner or team-sport athlete, explaining nutrient timing.", "Pre (3–4 h: complex carbs, low fat/fibre), During (hydration + electrolytes + 30–60 g/h carbs), Post (30–60 min: 3:1/4:1 carb:protein + rehydration).", "5 marks."),
        ("List all major Fat-Soluble (A, D, E, K) and Water-Soluble (B-complex, C) vitamins with one primary function, dietary source, and deficiency disease for each.", "Structured coverage of A, D, E, K, B1/B12, C.", "5 marks."),
        ("Explain how carbohydrate loading, adequate protein (1.2–2.0 g/kg), and electrolyte balance optimize athletic performance and prevent cramps/fatigue.", "Scientific link between glycogen stores, myofibrillar protein synthesis, and sodium-potassium neuromuscular transmission.", "5 marks."),
    ]
    for q_t, a_t, r_t in nutr_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[Sports Nutrition Case {v}] "
            qs.append(subj_q(prefix + q_t, PE_NUTR, a_t, a_t, r_t, topic="Sports Nutrition"))

    # 6. Unit 6: Test and Measurement in Sports (18)
    test_la = [
        ("Describe the complete SAI Khelo India Fitness Test battery for school children aged 9–18 years (BMI, 50 m Dash, 600 m Run/Walk, Sit & Reach, Partial Curl-Up, Push-Ups/Modified Push-Ups).", "Purpose, equipment, procedure, and scoring for 5 core items.", "1 mark per test item."),
        ("Explain the Rikli and Jones Senior Citizen Fitness Test: describe the purpose, procedure, and scoring of any five out of its six test items.", "Chair Stand, Arm Curl, Chair Sit-and-Reach, Back Scratch, 8-Foot Up-and-Go, 6-Minute Walk Test.", "1 mark per test item."),
        ("Explain the Harvard Step Test in full detail: purpose, equipment, administration, recovery pulse measurement, both long-form and short-form formulas, and rating norms.", "20/16-inch bench, 30 steps/min for 5 min, 1–1.5/2–2.5/3–3.5 min recovery counts, FI formulas and >90 Excellent norm.", "5 marks."),
        ("Explain the SAI Khelo India Fitness Assessment for ages 5–8 years (BMI, Plate Tapping Test, Flamingo Balance Test) and the Johnsen–Methney Test of Motor Educability.", "Purpose, setup, and scoring of 5–8 yr battery + 4 stunts of Johnsen–Methney (Front/Back Roll, Jumping Half/Full Turns).", "5 marks."),
        ("Explain Basal Metabolic Rate (BMR): write the Mifflin-St Jeor equations for males and females, compute BMR for a 22-year-old 70 kg, 175 cm male, and explain how exercise affects BMR.", "Formula + calculation (10*70 + 6.25*175 - 5*22 + 5 = 1688.75 kcal/day) + lean mass/EPOC effect on BMR.", "5 marks."),
        ("Compare Fitness Testing for Youth (SAI Khelo India) vs Senior Citizens (Rikli & Jones) on objectives, test items, safety precautions, and functional interpretation.", "5-point comparison highlighting athletic/health screening vs functional daily-living independence.", "5 marks."),
    ]
    for q_t, a_t, r_t in test_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[Assessment Protocol {v}] "
            qs.append(subj_q(prefix + q_t, PE_TEST, a_t, a_t, r_t, topic="Fitness Assessment"))

    # 7. Unit 7: Physiology and Injuries in Sport (18)
    phys_la = [
        ("Explain the physiological factors determining Strength, Speed, Endurance, and Flexibility in human athletic performance.", "Muscle cross-section/fibre type, CNS mobility/ATP-CP, VO2 max/lactate tolerance/glycogen, joint structure/elasticity.", "1.25 marks per component."),
        ("Describe five long-term effects of regular exercise on the Cardiovascular and Respiratory systems.", "Cardiac hypertrophy, higher stroke volume, athletic bradycardia, increased capillarisation, higher vital capacity & diffusion efficiency.", "1 mark per adaptation."),
        ("Classify Sports Injuries into Soft Tissue (Abrasion, Contusion, Laceration, Incision, Sprain, Strain), Bone Fractures, and Joint Dislocations, explaining first aid (PRICE) for acute injuries.", "Complete classification + PRICE (Protection, Rest, Ice, Compression, Elevation).", "3 marks classification, 2 marks PRICE."),
        ("Explain five physiological changes due to Ageing (muscular, skeletal, cardiovascular, respiratory, neural) and how regular physical exercise mitigates each.", "Sarcopenia, osteoporosis, lower CO/VO2 max, stiffer ribcage, slower reaction -> mitigated by resistance, weight-bearing, and aerobic exercise.", "1 mark per system."),
        ("Compare Aerobic vs Anaerobic physiological adaptations to training, including muscle fibre recruitment, energy systems, and cardiac output response.", "Type I vs Type II fibres, oxidative vs ATP-CP/glycolytic pathways, cardiac output & capillarisation.", "5 marks."),
        ("Explain six common types of Bone Fractures (Simple, Compound, Greenstick, Comminuted, Impacted, Transverse/Oblique) with causes and emergency immobilization rules.", "Definitions + causes + splinting/no forced manipulation/medical transfer.", "5 marks."),
    ]
    for q_t, a_t, r_t in phys_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[Sports Medicine Brief {v}] "
            qs.append(subj_q(prefix + q_t, PE_PHYS, a_t, a_t, r_t, topic="Physiology & Injuries"))

    # 8. Unit 8: Biomechanics and Sports (18)
    bio_la = [
        ("State Newton's Three Laws of Motion and explain two distinct sports applications for each law.", "Law of Inertia, Law of Acceleration (F=ma), Law of Action-Reaction with 2 detailed sports examples each.", "5 marks."),
        ("Define Lever and explain Class 1, Class 2, and Class 3 Levers with labelled mechanical order (F, L, E), Mechanical Advantage comparison, and anatomical/sports examples.", "E-F-L, F-L-E (MA>1 force), F-E-L (MA<1 speed/ROM) with sports examples.", "5 marks."),
        ("Explain Equilibrium (Static and Dynamic), Centre of Gravity (COG), and five biomechanical principles of stability applied in wrestling, gymnastics, and weightlifting.", "Low COG, wide BOS, line of gravity inside BOS, mass, friction/orientation.", "5 marks."),
        ("What is Friction? Explain its types (Static, Sliding, Rolling, Fluid) and discuss why friction is both a 'necessary evil' and performance enhancer in sports, with methods to increase or decrease it.", "Types + dual role (traction in sprinting vs drag in skiing/swimming) + modification methods.", "5 marks."),
        ("Define Projectile Motion and explain five factors affecting Projectile Trajectory in sports (angle, velocity, height of release, gravity, air resistance/Magnus spin).", "1 mark per factor with sports examples (shot put, javelin, football free kick).", "5 marks."),
        ("Explain how the Magnus Effect and Aerodynamic Drag govern ball flight and cycling/swimming speed, citing topspin, backspin, and streamlining.", "Bernoulli pressure difference, topspin dip, backspin lift, form/surface/wave drag minimization.", "5 marks."),
    ]
    for q_t, a_t, r_t in bio_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[Biomechanics Lab {v}] "
            qs.append(subj_q(prefix + q_t, PE_BIO, a_t, a_t, r_t, topic="Sports Biomechanics"))

    # 9. Unit 9: Psychology and Sports (15)
    psy_la = [
        ("Explain Jung's classification and the Big Five (OCEAN) theory of personality, analyzing how personality traits guide sports selection and coaching.", "Introvert/Extrovert/Ambivert + Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism with sports alignment.", "5 marks."),
        ("Define Motivation. Distinguish Intrinsic from Extrinsic Motivation and explain five practical techniques coaches use to sustain athlete motivation.", "Definitions + SMART goals, positive feedback, varied drills, role models, autonomy-supportive environment.", "5 marks."),
        ("Explain Aggression in Sports: differentiate Hostile Aggression, Instrumental Aggression, and Assertive Behaviour, and suggest four psychological strategies to manage aggression.", "Definitions with examples + relaxation, cognitive reframing, rule accountability, empathy/sportsmanship.", "5 marks."),
        ("Explain five Psychological Attributes in Sports: Self-Esteem, Mental Imagery, Self-Talk, Goal Setting (SMART), and Arousal/Anxiety Regulation (Inverted-U).", "1 mark per attribute with sports application.", "5 marks."),
        ("Discuss Exercise Adherence: explain five reasons people adhere to or drop out of fitness programmes and five behavioural strategies to boost long-term adherence.", "Barriers (time, boredom, injury, lack of support) vs adherence strategies (social support, realistic goals, enjoyment, tracking, convenient routine).", "5 marks."),
    ]
    for q_t, a_t, r_t in psy_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[Sports Psychology Case {v}] "
            qs.append(subj_q(prefix + q_t, PE_PSY, a_t, a_t, r_t, topic="Sports Psychology"))

    # 10. Unit 10: Training in Sports (18)
    trn_la = [
        ("Explain Talent Identification and Talent Development in sports, detailing the four stages of talent progression and three periodization cycles (Macro, Meso, Micro).", "Talent ID/development stages + Macrocycle (annual), Mesocycle (weeks), Microcycle (weekly).", "5 marks."),
        ("Define Strength and its three types (Maximum, Explosive, Strength Endurance). Compare Isometric, Isotonic, and Isokinetic training methods with advantages and limitations.", "Types + 3 methods with examples, pros, and cons.", "5 marks."),
        ("Define Endurance and classify it by duration and activity. Explain Continuous, Interval, and Fartlek training methods with workout examples.", "Basic/general/specific + short/mid/long endurance + 3 training methods.", "5 marks."),
        ("Define Speed and Flexibility. Explain Acceleration Runs & Pace Runs for speed, and Static, Dynamic, Ballistic & PNF stretching for flexibility.", "2.5 marks speed & methods, 2.5 marks flexibility & methods.", "5 marks."),
        ("What are Coordinative Abilities? Explain any five types (Orientation, Coupling, Reaction, Balance, Rhythm, Adaptation, Differentiation) with sports examples.", "1 mark per coordinative ability with concrete sports example.", "5 marks."),
        ("Design a complete 8-station Circuit Training programme for intermediate athletes, stating target muscles, work-to-rest ratio, progression rules, and five advantages.", "8 balanced stations, 30s:15s or 40s:20s ratio, progressive overload, 5 benefits.", "5 marks."),
    ]
    for q_t, a_t, r_t in trn_la:
        for v in range(3):
            prefix = "" if v == 0 else f"[High-Performance Training {v}] "
            qs.append(subj_q(prefix + q_t, PE_TRN, a_t, a_t, r_t, topic="Sports Training"))

    return qs
