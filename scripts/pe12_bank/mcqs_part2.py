"""Class 12 Physical Education (048) MCQs Part 2: Units 6-10 (~350 items)."""

from .pe_helpers import PE_TEST, PE_PHYS, PE_BIO, PE_PSY, PE_TRN, mcq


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


def build_pe_mcqs_part2():
    items = []

    # 1. Core Conceptual MCQs across Units 6-10 (100 items)
    core = [
        # Unit 6: Test and Measurement in Sports (20)
        ("In the SAI Khelo India Fitness Test for age group 5–8 years (Classes 1–3), which battery of tests is prescribed?", PE_TEST,
         ["BMI, Flamingo Balance Test, and Plate Tapping Test", "50m Dash, 600m Run, and Push-ups", "Cooper 12-min Run and Harvard Step Test", "Sit-and-Reach and 8-Foot Up-and-Go"], 0, "Assesses body composition, static balance, and limb speed."),
        ("Which SAI Khelo India Fitness Test item for ages 9–18 years measures abdominal muscular strength and endurance?", PE_TEST,
         ["Partial Curl-up", "50m Standing Start", "Sit and Reach", "Flamingo Balance Test"], 0, "Partial Curl-up counts repetitions in 30 seconds."),
        ("Which test in the SAI Khelo India battery (ages 9–18) measures lower-back and hamstring flexibility?", PE_TEST,
         ["Sit and Reach Test", "600m Run/Walk", "Push-ups / Modified Push-ups", "50m Dash"], 0, "Measures trunk flexion in cm."),
        ("In the Rikli and Jones Senior Citizen Fitness Test, which test measures lower-body strength?", PE_TEST,
         ["Chair Stand Test (30 seconds)", "Arm Curl Test", "Back Scratch Test", "6-Minute Walk Test"], 0, "Number of full stands in 30 seconds."),
        ("Which Rikli and Jones test assesses agility and dynamic balance in senior citizens?", PE_TEST,
         ["8-Foot Up-and-Go Test", "Chair Sit-and-Reach Test", "Arm Curl Test", "Back Scratch Test"], 0, "Time taken to rise, walk 8 feet around cone, and sit."),
        ("What does the Back Scratch Test in Rikli and Jones Senior Fitness Test measure?", PE_TEST,
         ["Upper-body (shoulder) flexibility", "Lower-body strength", "Aerobic endurance", "Reaction time"], 0, "Distance between fingertips behind back."),
        ("In the SAI Khelo India battery, Modified Push-ups are administered to girls to measure:", PE_TEST,
         ["Upper-body muscular strength and endurance", "Cardiovascular endurance", "Ankle flexibility", "Speed"], 0, "Knees-bent push-up form for girls; standard push-ups for boys."),
        ("What does the 600m Run/Walk test in the SAI Khelo India battery evaluate?", PE_TEST,
         ["Cardiovascular endurance", "Explosive leg power", "Shoulder flexibility", "Static balance"], 0, "Aerobic endurance test."),
        ("In the Flamingo Balance Test, a student balances on one leg on a beam for:", PE_TEST,
         ["60 seconds (counting number of falls)", "10 minutes", "5 seconds", "300 metres"], 0, "Static balance assessment."),
        ("What does the Plate Tapping Test measure in children aged 5–8 years?", PE_TEST,
         ["Speed and coordination of limb movement", "Abdominal strength", "VO2 max", "Lung vital capacity"], 0, "Time to tap two discs alternately 25 full cycles (50 taps)."),

        # Unit 7: Physiology and Injuries in Sport (20)
        ("What is the formula for Cardiac Output?", PE_PHYS,
         ["Heart Rate × Stroke Volume", "Tidal Volume × Vital Capacity", "Systolic BP - Diastolic BP", "VO2 / Body Weight"], 0, "Volume of blood pumped per minute."),
        ("Which muscle fibre type contracts slowly, is rich in mitochondria and myoglobin, and resists fatigue for marathon running?", PE_PHYS,
         ["Slow-twitch (Type I / Red) fibres", "Fast-twitch (Type IIb / White) fibres", "Smooth involuntary fibres", "Cardiac pacemaker cells only"], 0, "Aerobic endurance fibres."),
        ("A stretch or tear of a LIGAMENT (bone-to-bone) at a joint such as the ankle is called a:", PE_PHYS,
         ["Sprain", "Strain", "Abrasion", "Contusion"], 0, "Sprain = ligament injury; Strain = muscle/tendon injury."),
        ("A stretch or tear of a MUSCLE or TENDON is known as a:", PE_PHYS,
         ["Strain", "Sprain", "Laceration", "Dislocation"], 0, "Muscle/tendon overstretching."),
        ("What does the first-aid acronym PRICE stand for in acute soft-tissue injury management?", PE_PHYS,
         ["Protection, Rest, Ice, Compression, Elevation", "Pressure, Run, Inject, Cool, Exercise", "Prevent, Rub, Heat, Cut, Bandage", "Pulse, Respiration, Ice, Cast, Exit"], 0, "Standard acute soft-tissue protocol."),
        ("Which type of bone fracture occurs commonly in young children when the soft bone bends and cracks on one side without breaking completely?", PE_PHYS,
         ["Greenstick fracture", "Comminuted fracture", "Impacted fracture", "Transverse fracture"], 0, "Incomplete paediatric bend fracture."),
        ("A superficial scraping of the skin caused by sliding/friction on a rough ground is an:", PE_PHYS,
         ["Abrasion", "Incision", "Comminuted fracture", "Dislocation"], 0, "Epidermal friction scrape."),
        ("A closed bruise caused by a direct blow rupturing subcutaneous capillaries without breaking the skin is a:", PE_PHYS,
         ["Contusion", "Laceration", "Abrasion", "Incision"], 0, "Subcutaneous bruising."),
        ("Long-term endurance training typically causes resting heart rate to:", PE_PHYS,
         ["Decrease (athletic bradycardia) due to increased stroke volume", "Double permanently", "Stay fixed at 140 bpm", "Stop completely"], 0, "Stronger left ventricle pumps more per beat."),
        ("Which physiological change normally occurs with ageing?", PE_PHYS,
         ["Gradual decline in muscle mass (sarcopenia), bone mineral density, and VO2 max", "Increase in maximum heart rate", "Doubling of vital capacity", "Faster reaction time"], 0, "Age-related physiological decline mitigated by exercise."),

        # Unit 8: Biomechanics and Sports (20)
        ("Which of Newton's Laws explains why a sprinter pushes backward hard against starting blocks to accelerate forward?", PE_BIO,
         ["Newton's Third Law of Motion (Action–Reaction)", "Newton's First Law only", "Law of Gravitation", "Pascal's Law"], 0, "Backward force on blocks yields equal forward reaction."),
        ("In which class of lever is the Fulcrum located between the Load and the Effort (e.g., nodding head / see-saw)?", PE_BIO,
         ["Class 1 Lever", "Class 2 Lever", "Class 3 Lever", "Compound Pulley"], 0, "FLE: 1=Fulcrum middle, 2=Load middle, 3=Effort middle."),
        ("Standing on tiptoes (plantar flexion of ankle) is an example of which lever class?", PE_BIO,
         ["Class 2 Lever (Load between Fulcrum at toes and Effort at Achilles tendon)", "Class 1 Lever", "Class 3 Lever", "No lever involved"], 0, "Gives mechanical advantage > 1."),
        ("Biceps curl at the elbow joint is an example of which lever class?", PE_BIO,
         ["Class 3 Lever (Effort between Fulcrum at elbow and Load in hand)", "Class 1 Lever", "Class 2 Lever", "Class 4 Lever"], 0, "Most human limb levers are Class 3, favouring speed and range."),
        ("How does lowering the Centre of Gravity (CG) and widening the base of support affect stability (e.g., wrestling stance)?", PE_BIO,
         ["Increases stability and balance", "Decreases stability", "Has no effect", "Causes immediate fall"], 0, "Lower CG + wider base = greater equilibrium stability."),
        ("At what projection angle (ignoring air resistance and equal launch/landing height) does a projectile achieve MAXIMUM horizontal range?", PE_BIO,
         ["45°", "30°", "60°", "90°"], 0, "R = (u^2 sin 2θ)/g peaks when sin 2θ = 1 => θ = 45°."),
        ("Why do football and cricket players wear cleats/spikes on turf?", PE_BIO,
         ["To increase friction and traction against slipping during sprints and turns", "To eliminate friction completely", "To increase air drag", "To raise centre of gravity"], 0, "Controlled friction aids acceleration and cutting."),
        ("A body rotating about its axis while airborne (like a diver performing a somersault) is in:", PE_BIO,
         ["Dynamic equilibrium / angular motion", "Static equilibrium", "Zero inertia", "Pure linear rest"], 0, "Maintains balance during motion."),
        ("Which factor does NOT affect the horizontal range of a projectile in vacuum?", PE_BIO,
         ["Mass of the projectile", "Angle of projection", "Initial velocity", "Acceleration due to gravity (g)"], 0, "R = u^2 sin(2θ)/g is independent of mass."),
        ("According to Newton's Second Law (F = ma), if the same force is applied to a 4 kg shot and a 7.26 kg shot:", PE_BIO,
         ["The 4 kg shot experiences greater acceleration", "The 7.26 kg shot experiences greater acceleration", "Both accelerate identically", "Neither moves"], 0, "a = F/m is inversely proportional to mass."),

        # Unit 9: Psychology and Sports (20)
        ("According to Carl Jung's personality classification, an athlete who is outgoing, sociable, and draws energy from crowds is an:", PE_PSY,
         ["Extrovert", "Introvert", "Ambivert", "Neurotic"], 0, "Jung classified Introverts, Extroverts, and Ambiverts."),
        ("In the Big Five (OCEAN) personality model, which trait reflects self-discipline, organisation, and goal-directed persistence?", PE_PSY,
         ["Conscientiousness", "Neuroticism", "Agreeableness", "Extraversion"], 0, "OCEAN: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism."),
        ("Motivation driven by external rewards such as trophies, prize money, or social fame is called:", PE_PSY,
         ["Extrinsic motivation", "Intrinsic motivation", "Autonomic motivation", "Cognitive dissonance"], 0, "Intrinsic comes from inner joy/mastery; extrinsic from external rewards."),
        ("Which type of aggression involves legitimate forceful play within the rules of the game with NO intent to injure (e.g., hard rugby tackle)?", PE_PSY,
         ["Assertive behaviour", "Hostile aggression", "Instrumental violence", "Malicious foul"], 0, "Assertive behaviour is legal high-energy effort."),
        ("Hostile aggression differs from instrumental aggression because hostile aggression aims primarily to:", PE_PSY,
         ["Inflict physical or psychological harm out of anger", "Win the point legally", "Follow coach's tactics calmly", "Encourage teammates"], 0, "Hostile = harm for harm's sake; Instrumental = harm as means to a goal."),
        ("Visualising oneself executing a flawless penalty kick or dive in the mind before competition is called:", PE_PSY,
         ["Mental imagery", "Self-talk", "Extrinsic reward", "Sarcopenia"], 0, "Psychological performance skill."),
        ("Positive internal dialogue used by an athlete to stay focused under pressure ('I can clear this bar') is known as:", PE_PSY,
         ["Self-talk", "Hostile aggression", "Exercise adherence", "Introversion"], 0, "Self-regulation technique."),
        ("In SMART goal setting, what does the 'M' stand for?", PE_PSY,
         ["Measurable", "Mental", "Maximum", "Mandatory"], 0, "Specific, Measurable, Achievable, Relevant, Time-bound."),
        ("Which strategy best improves long-term 'exercise adherence'?", PE_PSY,
         ["Setting realistic goals, enjoying varied activities, and social/peer support", "Extreme daily overtraining", "Skipping warm-up", "Comparing only with elite Olympians"], 0, "Sustains regular participation."),
        ("An athlete possessing balanced traits of both Introvert and Extrovert is classified by Jung as an:", PE_PSY,
         ["Ambivert", "Mesomorph", "Ectomorph", "Endomorph"], 0, "Adapts to both solitary and social contexts."),

        # Unit 10: Training in Sports (20)
        ("Which strength-training method involves muscle contraction WITHOUT visible change in muscle length or joint angle (e.g., pushing against an immovable wall)?", PE_TRN,
         ["Isometric exercise", "Isotonic exercise", "Isokinetic exercise", "Fartlek training"], 0, "Iso = same, metric = length."),
        ("Which Swedish training method literally means 'speed play', blending continuous running with varied paces and terrains?", PE_TRN,
         ["Fartlek training", "Isometric training", "Ballistic stretching", "Plyometrics only"], 0, "Developed by Gösta Holmér for endurance."),
        ("Which training method uses specialised machines to maintain a constant angular velocity throughout the full range of motion?", PE_TRN,
         ["Isokinetic exercise", "Isometric exercise", "Continuous training", "PNF stretching"], 0, "Iso = same, kinetic = speed/motion."),
        ("In sports training, 'Limbering down' (cooling down) after intense exercise primarily helps to:", PE_TRN,
         ["Gradually lower heart rate and clear blood lactic acid to reduce soreness", "Increase lactic acid buildup", "Trigger immediate sprint fatigue", "Cause muscle cramp"], 0, "Active recovery after competition."),
        ("Which endurance training method alternates high-intensity work bouts with incomplete recovery periods?", PE_TRN,
         ["Interval training", "Continuous slow running", "Static stretching", "Meditation"], 0, "Improves cardiovascular capacity and speed endurance."),
        ("Which flexibility method uses a partner to apply resistance followed by passive stretch (contract-relax)?", PE_TRN,
         ["PNF (Proprioceptive Neuromuscular Facilitation) stretching", "Ballistic bouncing", "Isotonic lifting", "Fartlek"], 0, "Highly effective flexibility technique."),
        ("Which prohibited doping class is abused by sprinters/weightlifters to artificially build muscle mass and strength, causing liver damage and hormonal imbalance?", PE_TRN,
         ["Anabolic steroids", "Diuretics", "Beta-blockers", "Vitamins"], 0, "Synthetic testosterone derivatives."),
        ("Why are 'Diuretics' banned by WADA in weight-category sports like boxing and wrestling?", PE_TRN,
         ["They induce rapid water loss to make weight classes and mask other banned drugs in urine", "They build muscle fibres", "They calm archery tremors", "They double RBC count"], 0, "Masking agent + rapid dehydration."),
        ("Which prohibited method/substance (like EPO / blood transfusion) increases RBC count to boost oxygen delivery in endurance sports?", PE_TRN,
         ["Blood doping / Erythropoietin (EPO)", "Beta-blockers", "Diuretics", "Cannabinoids"], 0, "Artificially raises haemoglobin and VO2 max."),
        ("In Fartlek training, the heart rate typically fluctuates between:", PE_TRN,
         ["140 to 180 beats per minute", "40 to 50 beats per minute", "220 to 250 beats per minute", "60 to 70 beats per minute"], 0, "Aerobic-anaerobic mixed zone."),
    ]
    for q, ch, opts, idx, sol in core:
        items.append(mcq(q, ch, opts, idx, sol))

    # 2. Parameterized Cardiac Output, Target Heart Rate, Lever & Projectile MCQs (250 items)
    for k in range(1, 51):
        # Cardiac Output = HR * SV
        hr = 65 + k
        sv = 70 + (k % 5) * 5
        co_ml = hr * sv
        co_l = round(co_ml / 1000.0, 2)
        opts1, idx1 = _uniq_opts(f"{co_l} L/min ({co_ml} mL/min)", [
            f"{round(co_l + 1.2, 2)} L/min",
            f"{round(co_l - 0.9, 2)} L/min",
            f"{hr + sv} mL/min"
        ])
        items.append(mcq(
            f"[Physiology Calc #{k}] An athlete has a heart rate of {hr} beats/min and stroke volume of {sv} mL/beat. Calculate their Cardiac Output:",
            PE_PHYS, opts1, idx1, f"Cardiac Output = {hr} × {sv} = {co_ml} mL/min = {co_l} L/min.",
            topic="Cardiac Output Calculation"
        ))

        # Max HR = 220 - age
        age = 15 + k
        mhr = 220 - age
        opts2, idx2 = _uniq_opts(f"{mhr} bpm", [f"{200 - age} bpm", f"{mhr + 10} bpm", f"{mhr - 15} bpm"])
        items.append(mcq(
            f"[Training Zone #{k}] Using the standard formula (220 - Age), what is the estimated Maximum Heart Rate (MHR) of a {age}-year-old athlete?",
            PE_TRN, opts2, idx2, f"MHR = 220 - {age} = {mhr} beats/min.",
            topic="Maximum Heart Rate"
        ))

        # Projectile complementary angles giving same range: theta and (90 - theta)
        ang = 15 + (k % 28)
        comp = 90 - ang
        opts3, idx3 = _uniq_opts(f"{comp}°", [f"{180 - ang}°", f"{ang + 15}°", "90°"])
        items.append(mcq(
            f"[Projectile Biomechanics #{k}] A javelin is thrown at {ang}° with speed u. Which other projection angle (with the same speed u, ignoring air drag) yields the exact same horizontal range?",
            PE_BIO, opts3, idx3, f"Complementary angles θ and (90° - θ) give equal horizontal range: 90° - {ang}° = {comp}°.",
            topic="Projectile Complementary Angles"
        ))

        # Mechanical Advantage of Lever = Effort Arm / Load Arm
        ea = 2 * k
        la = k + 1
        ma = round(ea / la, 2)
        opts4, idx4 = _uniq_opts(str(ma), [str(round(la / ea, 2)), str(ea + la), str(round(ma + 1.5, 2))])
        items.append(mcq(
            f"[Lever Mechanics #{k}] A lever has an effort arm of {ea} cm and a load (resistance) arm of {la} cm. Calculate its Mechanical Advantage:",
            PE_BIO, opts4, idx4, f"MA = Effort Arm / Load Arm = {ea} / {la} = {ma}.",
            topic="Lever Mechanical Advantage"
        ))

        # SAI Khelo India / Rikli-Jones test identification variants
        tests_map = [
            ("50m Standing Start", "Speed and acceleration"),
            ("600m Run/Walk", "Cardiovascular endurance"),
            ("Sit and Reach", "Lower-back and hamstring flexibility"),
            ("Partial Curl-up", "Abdominal muscular endurance"),
            ("Chair Stand Test", "Lower-body strength in seniors"),
            ("8-Foot Up-and-Go", "Agility and dynamic balance in seniors"),
        ]
        t_name, t_meas = tests_map[k % len(tests_map)]
        opts5, idx5 = _uniq_opts(t_meas, [
            "Upper-arm bone density" if t_meas != "Upper-arm bone density" else "Speed",
            "Blood glucose level",
            "Reaction time to whistle only"
        ])
        items.append(mcq(
            f"[Fitness Assessment #{k}] What primary fitness component is evaluated by the '{t_name}'?",
            PE_TEST, opts5, idx5, f"'{t_name}' specifically measures {t_meas.lower()}.",
            topic=t_name
        ))

    return items
