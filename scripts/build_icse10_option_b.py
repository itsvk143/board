"""Build all 22 ICSE Class 10 (2027) Option B Question Banks:
- 6 Additional Languages & Env Science (80M External + 20M Internal)
- 9 Remaining Group III Section A Electives (100M External + 100M Internal)
- 7 Remaining Group III Section B Vocational Trades (100M External + 100M Internal)
"""
import os
from icse10_bank_common import make_mcq, make_vsa, make_case, write_bank_js

OPTION_B_SUBJECTS = [
    # 6 Group I/II Additional Languages & Environmental Science (80M)
    ("icse10b/bengali.js", "ICSE_10_BENGALI_BANK", 10, "Ben02", "Bengali", [
        "ব্যাকরণ ও নির্মিতি (প্রবন্ধ, पत्र, বোধপরীক্ষণ, বাগধারা)",
        "সঙ্কলিতা — গদ্য (গিন্নি, লালু, বামা, ক্যানভাসার)",
        "সঙ্কলিতা — পদ্য (বঙ্গভূমির প্রতি, সভ্যতার প্রতি, আবার আসিব ফিরে)",
        "চাঁদের পাহাড় (শঙ্কর ও আলভারেজের অভিযান)",
    ]),
    ("icse10b/sanskrit.js", "ICSE_10_SANSKRIT_BANK", 10, "Skt19", "ICSE Sanskrit", [
        "अपठितावबोधनम् एवं रचनात्मकं लेखनम् (पत्रम्, अनुच्छेदः)",
        "व्याकरणम् (सन्धिः, समासः, प्रत्ययाः, शब्द-धातुरूपाणि)",
        "पठित-गद्यांशः एवं पद्यांशः (सन्दर्भ-सहित-व्याख्या)",
        "संस्कृतानुवादः एवं कथाक्रमसंयोजनम्",
    ]),
    ("icse10b/french.js", "ICSE_10_FRENCH_BANK", 10, "Fr27", "French", [
        "Compréhension Écrite & Expression Écrite (Essai, Lettre)",
        "Grammaire (Temps verbaux, Pronoms relatifs, Subjonctif, Discours indirect)",
        "Culture et Civilisation Francophone",
    ]),
    ("icse10b/german.js", "ICSE_10_GERMAN_BANK", 10, "De28", "German", [
        "Leseverständnis & Textproduktion (Aufsatz, Brief, E-Mail)",
        "Grammatik (Konjunktiv II, Passiv, Relativsätze, Präpositionen)",
        "Landeskunde und Alltagskultur",
    ]),
    ("icse10b/spanish.js", "ICSE_10_SPANISH_BANK", 10, "Es29", "Spanish", [
        "Comprensión de Lectura y Expresión Escrita (Carta, Ensayo)",
        "Gramática (Pretérito Indefinido/Imperfecto, Subjuntivo, Pronombres)",
        "Cultura del Mundo Hispano",
    ]),
    ("icse10b/envScience.js", "ICSE_10_ENV_SCI_BANK", 10, "Env82", "Environmental Science", [
        "Controlling Air, Water and Soil Pollution",
        "Addressing Population Growth & Urbanisation",
        "Managing the Urban Environment & Sustainable Agriculture",
        "Biodiversity Conservation & International Environmental Treaties",
    ]),
    # 9 Group III Section A Remaining Electives (100M)
    ("icse10b/art.js", "ICSE_10_ART_BANK", 15, "Art60", "Art", [
        "Drawing and Painting from Still Life",
        "Drawing and Painting from Nature (Botanical & Natural Forms)",
        "Original Imaginative Composition in Colour",
        "Applied Art (Poster, Book Cover, Packaging & Typography)",
    ]),
    ("icse10b/performingArts.js", "ICSE_10_PERF_ARTS_BANK", 15, "PA61", "Performing Arts", [
        "Theory of Ragas, Talas and Musical Notation",
        "Classical & Folk Dance Traditions of India",
        "Stagecraft, Dramatic Expression and Voice Modulation",
        "Biographies and Contributions of Great Masters",
    ]),
    ("icse10b/cookery.js", "ICSE_10_COOKERY_BANK", 15, "Cook67", "Cookery", [
        "Choice, Purchase and Storage of Foods",
        "Balanced Diet, Meal Planning & Therapeutic Nutrition",
        "Methods of Cooking and Nutrient Preservation",
        "Food Preservation, Kitchen Hygiene and Convenience Foods",
    ]),
    ("icse10b/fashionDesigning.js", "ICSE_10_FASHION_BANK", 15, "Fash70", "Fashion Designing", [
        "Natural & Man-Made Fibres, Yarns and Fabric Finishes",
        "Elements and Principles of Design in Fashion",
        "Body Measurements, Pattern Drafting and Paper Patterns",
        "Garment Construction, Seams, Fasteners and Care Labels",
    ]),
    ("icse10b/yoga.js", "ICSE_10_YOGA_BANK", 15, "Yoga73", "Yoga", [
        "Ashtanga Yoga (Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana, Samadhi)",
        "Anatomy & Physiology of Yogic Practices",
        "Therapeutic Asanas & Pranayama for Lifestyle Health",
        "Yogic Diet (Mitahara) and Mental Well-being",
    ]),
    ("icse10b/technicalDrawing.js", "ICSE_10_TECH_DRAW_BANK", 15, "TD69", "Technical Drawing Applications", [
        "Geometrical Constructions, Scales & Conic Sections (Ellipse, Parabola)",
        "Orthographic Projections (First Angle & Third Angle)",
        "Isometric Views and Oblique Projections",
        "Sectional Views and Development of Surfaces",
    ]),
    ("icse10b/envApp.js", "ICSE_10_ENV_APP_BANK", 15, "EnvApp89", "Environmental Applications", [
        "Caring for Basic Resources: Soil, Water and Forests",
        "Resource Conservation & Alternative Energy Systems",
        "Urban Planning, Eco-Tourism and Waste Minimisation",
        "Environmental Impact Assessment (EIA) & Case Studies",
    ]),
    ("icse10b/massMedia.js", "ICSE_10_MASS_MEDIA_BANK", 15, "MM90", "Mass Media & Communication", [
        "Communication Models & Media Literacy",
        "Print Media: Newspapers, Reporting, Editing and Layout",
        "Electronic & Digital Media: Radio, Television, Cinema & New Media",
        "Advertising, Public Relations and Media Ethics",
    ]),
    ("icse10b/hospitality.js", "ICSE_10_HOSPITALITY_BANK", 15, "Hosp91", "Hospitality Management", [
        "Introduction to Hospitality & Tourism Industry",
        "Front Office Operations & Guest Cycle",
        "Housekeeping, Hygiene and Guest Safety Standards",
        "Food & Beverage Service and Etiquette",
    ]),
    # 7 Group III Section B Vocational Trades (100M)
    ("icse10b/beautyTherapist.js", "ICSE_10_BEAUTY_THERAPIST_BANK", 15, "Voc92", "Assistant Beauty Therapist", [
        "Personal Grooming, Salon Hygiene & Sterilisation",
        "Basic Skin Anatomy, Cleansing & Facial Care Procedures",
        "Manicure, Pedicure, Waxing & Client Consultation",
        "Workplace Safety, Waste Disposal & Customer Service",
    ]),
    ("icse10b/hairStylist.js", "ICSE_10_HAIR_STYLIST_BANK", 15, "Voc93", "Assistant Hair Stylist", [
        "Hair Structure, Scalp Types & Hygiene Precautions",
        "Shampooing, Conditioning, Blow-Drying & Sectioning",
        "Basic Haircuts, Styling Tools & Chemical Safety",
        "Salon Etiquette & Client Care",
    ]),
    ("icse10b/dataEntry.js", "ICSE_10_DATA_ENTRY_BANK", 15, "Voc94", "Basic Data Entry Operator", [
        "Touch Typing Accuracy, Ergonomics & Keyboarding Speed",
        "Word Processing, Formatting & Document Verification",
        "Spreadsheet Data Entry, Formulas & Validation Rules",
        "Database Record Entry, Data Privacy & Backup",
    ]),
    ("icse10b/dieteticAide.js", "ICSE_10_DIETETIC_AIDE_BANK", 15, "Voc95", "Dietetic Aide", [
        "Food Groups, Macronutrients & Micronutrients",
        "Hospital Meal Tray Assembly & Therapeutic Diets",
        "Food Safety, HACCP Principles & Kitchen Sanitation",
        "Patient Communication & Portion Control",
    ]),
    ("icse10b/cashier.js", "ICSE_10_CASHIER_BANK", 15, "Voc96", "Cashier", [
        "Point-of-Sale (POS) Billing, Barcode Scanning & Pricing",
        "Cash Handling, Counterfeit Detection & Digital Payments (UPI/Cards)",
        "End-of-Day Cash Drawer Reconciliation & Receipts",
        "Customer Service, Refunds & Store Security",
    ]),
    ("icse10b/earlyYears.js", "ICSE_10_EARLY_YEARS_BANK", 15, "Voc97", "Early Years Physical Activity Facilitator", [
        "Early Childhood Motor Development (Ages 3–8)",
        "Designing Age-Appropriate Play & Movement Activities",
        "Playground Safety, Equipment Inspection & First Aid",
        "Inclusive Play & Observation Assessment",
    ]),
    ("icse10b/autoService.js", "ICSE_10_AUTO_SERVICE_BANK", 15, "Voc98", "Auto Service Technician", [
        "Automotive Workshop Safety, Hand Tools & Measuring Instruments",
        "Four-Stroke Engine Subsystems, Lubrication & Cooling",
        "Braking, Suspension, Wheel Alignment & Battery Care",
        "Routine Periodic Maintenance & Customer Job Cards",
    ]),
]


def build_subject(rel_path, export_name, case_marks, tag, label, chapters):
    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "data", "questionBanks", "icse10b")
    os.makedirs(out_dir, exist_ok=True)
    n_ch = len(chapters)
    c0, c1, c2 = chapters[0], chapters[1 % n_ch], chapters[2 % n_ch]
    c3 = chapters[3 % n_ch]

    mcqs, vsa, cases = [], [], []
    for p in range(40):
        idx = p + 1
        mcqs.extend([
            make_mcq(c0, f"[{tag} #{idx}] Which core concept directly anchors {c0} in ICSE {label}?", [f"Standardised practice & theory of {c0}", "Arbitrary guesswork", "Unverified shortcuts", "Skipping safety checks"], f"Standardised practice & theory of {c0}", f"{c0} establishes foundational CISCE 2027 competency."),
            make_mcq(c0, f"[{tag} #{idx}] In {c0}, why is systematic preparation essential before execution?", ["Prevents avoidable errors and ensures consistent quality", "Increases material waste", "Eliminates assessment", "Reduces accuracy"], "Prevents avoidable errors and ensures consistent quality", "Preparation underpins reliable results."),
            make_mcq(c0, f"[{tag} #{idx}] Identify the key evaluation indicator for {c0}:", ["Accuracy, clarity, and adherence to CISCE guidelines", "Speed regardless of errors", "Skipping verification", "Incomplete records"], "Accuracy, clarity, and adherence to CISCE guidelines", "CISCE rubrics prioritise accuracy and completeness."),
            make_mcq(c0, f"[{tag} #{idx}] Which mistake most commonly lowers scores in {c0}?", ["Ignoring prescribed format, conventions, or safety norms", "Double-checking steps", "Using proper terminology", "Structured presentation"], "Ignoring prescribed format, conventions, or safety norms", "Format & SOP compliance is mandatory."),
            make_mcq(c1, f"[{tag} #{idx}] Which statement accurately characterises {c1}?", [f"Structured application of {c1} principles", "No structured methodology", "Outdated Class 8 trivia", "Unrelated theory"], f"Structured application of {c1} principles", f"Core unit requirement for {c1}."),
            make_mcq(c1, f"[{tag} #{idx}] When analysing {c1}, what must be verified first?", ["Baseline conditions, tools/rules, and target specifications", "Unchecked assumptions", "Expired data", "Skipping calibration"], "Baseline conditions, tools/rules, and target specifications", "Baseline validation ensures validity."),
            make_mcq(c1, f"[{tag} #{idx}] How does {c1} connect to practical problem solving in {label}?", ["Bridges conceptual rules with authentic real-world execution", "Pure rote memorisation only", "Has no practical link", "Bypasses quality checks"], "Bridges conceptual rules with authentic real-world execution", "CISCE stresses applied competency."),
            make_mcq(c1, f"[{tag} #{idx}] Which factor weakens outcomes in {c1}?", ["Lack of standardisation and poor documentation", "Quality control", "Clear checklists", "Trained supervision"], "Lack of standardisation and poor documentation", "Documentation & consistency preserve quality."),
            make_mcq(c2, f"[{tag} #{idx}] Identify the primary objective of {c2} in the 2027 syllabus:", [f"Mastery of {c2} skills and critical analysis", "Ignoring ethical standards", "Reducing precision", "Skipping review"], f"Mastery of {c2} skills and critical analysis", f"Direct alignment with {c2}."),
            make_mcq(c2, f"[{tag} #{idx}] During {c2} tasks, continuous monitoring helps to:", ["Detect deviations early and apply corrective action", "Increase defects", "Delay reporting", "Ignore feedback"], "Detect deviations early and apply corrective action", "Continuous monitoring prevents compounding errors."),
            make_mcq(c2, f"[{tag} #{idx}] Which resource is indispensable for {c2}?", ["Verified reference standards and trained technique", "Guesswork", "Outdated tools", "Zero planning"], "Verified reference standards and trained technique", "Standards ensure reproducibility."),
            make_mcq(c3, f"[{tag} #{idx}] Which ethical, safety, or professional norm governs {c3}?", ["Safety compliance, honesty, and respect for standards", "Concealing faults", "Unsafe shortcuts", "Ignoring guidelines"], "Safety compliance, honesty, and respect for standards", f"Professional & ethical standards in {c3}."),
            make_mcq(c3, f"[{tag} #{idx}] How does modern practice enhance {c3}?", ["Improved precision, record tracking, and sustainability", "More manual errors", "Removing safety rules", "Higher waste"], "Improved precision, record tracking, and sustainability", "Modern workflows raise quality & safety."),
            make_mcq(c3, f"[{tag} #{idx}] What is the final step after completing a task in {c3}?", ["Verification against rubric, clean-up, and documentation", "Leaving tools unattended", "Skipping inspection", "Discarding logs"], "Verification against rubric, clean-up, and documentation", "Verification closes the quality loop."),
            make_mcq(c3, f"[{tag} #{idx}] For ICSE Class X {label}, how are External & Internal marks structured?", ["100 External + 100 Internal (scaled 50:50)" if case_marks == 15 else "80 External Theory + 20 Internal Assessment", "50 External only", "70 External + 30 Practical", "100% Internal only"], "100 External + 100 Internal (scaled 50:50)" if case_marks == 15 else "80 External Theory + 20 Internal Assessment", "Group I/II follow 80:20; Group III follows 50:50."),
        ])
        vsa.extend([
            make_vsa(c0, f"[{tag} #{idx}] State two key principles of {c0} with one practical example.", f"1. Adherence to CISCE {c0} standards. 2. Accurate execution & verification in {label}.", "2 marks for concise, accurate response."),
            make_vsa(c1, f"[{tag} #{idx}] Mention two common mistakes to avoid in {c1}.", "1. Skipping baseline setup/verification. 2. Ignoring standard conventions or safety rules.", "2 marks for practical awareness."),
            make_vsa(c2, f"[{tag} #{idx}] Explain two ways {c2} improves overall outcomes in {label}.", "1. Ensures consistent quality and precision. 2. Reduces waste, risk, and rework.", "2 marks for analytical reasoning."),
        ])
        for s_i in range(6):
            ch = chapters[s_i % n_ch]
            prompts = [
                f"[{tag} Paper {idx}] Analyse a foundational scenario in '{ch}' requiring planning and accuracy.",
                f"[{tag} Paper {idx}] Evaluate a practical procedure in '{ch}' highlighting tools, steps, and quality checks.",
                f"[{tag} Paper {idx}] Solve a client/field case in '{ch}' applying CISCE 2027 guidelines.",
                f"[{tag} Paper {idx}] Diagnose common faults and propose corrective SOPs for '{ch}'.",
                f"[{tag} Paper {idx}] Design a structured portfolio/project workflow for '{ch}'.",
                f"[{tag} Paper {idx}] Conduct a comparative safety, ethics, and quality review across '{ch}' and '{c0}'.",
            ]
            sub_m = 5 if case_marks == 15 else 3
            last_m = 5 if case_marks == 15 else 4
            cases.append(make_case(ch, f"{label} Structured Task {s_i + 1} (Paper {idx})", prompts[s_i], [
                {"subId": "(i)", "marks": sub_m, "questionText": f"Identify the core requirements and governing principles of '{ch}'.", "answer": f"State objective, key parameters, and CISCE standards for {ch}."},
                {"subId": "(ii)", "marks": sub_m, "questionText": "Outline the step-by-step execution and quality/safety precautions.", "answer": "Detail systematic steps, required tools/formats, and safety/verification checkpoints."},
                {"subId": "(iii)", "marks": last_m, "questionText": "Evaluate expected outcomes and corrective steps for deviations.", "answer": "Assess against benchmark criteria and specify corrective adjustments."},
            ], marks=case_marks))

    write_bank_js(rel_path, export_name, mcqs, vsa, cases)


if __name__ == "__main__":
    for args in OPTION_B_SUBJECTS:
        build_subject(*args)
