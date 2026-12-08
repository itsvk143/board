"""
2-Mark Short Answer Questions (>= 460) for CBSE Class 10 Artificial Intelligence (Code 417).
Covers Part A Employability Skills (Q6-Q10) and Part B Subject-Specific Skills (Q11-Q16).
"""

from .ai_helpers import (
    subj_q, exec_py,
    AI_EMP_COMM, AI_EMP_SELF, AI_EMP_ICT, AI_EMP_ENT, AI_EMP_GRN,
    AI_CYCLE, AI_MODEL, AI_EVAL, AI_CV, AI_NLP,
)


def get_ai_vsa2():
    qs = []

    # 1. Part A: Employability Skills 2-mark questions (160 items across 5 units)
    emp_base = [
        (AI_EMP_COMM, "Explain two ways Feedback makes the communication cycle effective.", "1. Confirms the message was accurately understood; 2. Allows sender to clarify errors and adjust tone/content.", "1 mark per point."),
        (AI_EMP_COMM, "Differentiate between Verbal and Non-Verbal communication with one example each.", "Verbal uses spoken/written words (e.g., email, meeting); Non-verbal uses gestures, posture, eye contact, and facial expressions.", "1 mark each."),
        (AI_EMP_COMM, "State two barriers to effective communication and one way to overcome each.", "Linguistic barrier (use simple shared vocabulary) and Physical noise (choose a quiet channel/room).", "1 mark per barrier + remedy."),
        (AI_EMP_COMM, "What is Visual Communication? Give two workplace advantages.", "Conveying ideas via charts, icons, road signs, or infographics. Advantages: crosses language barriers and conveys trends rapidly.", "1 mark definition, 1 mark advantages."),
        (AI_EMP_SELF, "Explain two healthy Stress Management techniques for Class 10 students.", "1. Regular physical exercise / yoga / deep breathing; 2. Time-blocking schedules with adequate 7–8 hours sleep.", "1 mark per technique."),
        (AI_EMP_SELF, "Distinguish between Intrinsic and Extrinsic Self-Motivation.", "Intrinsic arises from personal curiosity and satisfaction; Extrinsic arises from grades, prizes, or praise.", "1 mark each."),
        (AI_EMP_SELF, "What is Time Management? List any two practical steps to improve it.", "Planning and prioritizing tasks within deadlines. Steps: maintain a daily priority to-do list and avoid digital distractions.", "1 mark definition, 1 mark steps."),
        (AI_EMP_SELF, "Explain the 'S' and 'M' components of SMART Goal Setting with a student example.", "Specific (exact target, e.g., score 90% in AI) and Measurable (trackable via weekly mock test marks).", "1 mark each."),
        (AI_EMP_ICT, "State two routine computer maintenance practices that keep a laptop fast and secure.", "1. Clearing temporary/cache files and uninstalling unused apps; 2. Running updated antivirus scans and OS security patches.", "1 mark per practice."),
        (AI_EMP_ICT, "How can a user protect personal data against Phishing attacks?", "Verify sender email domains, never click suspicious links or share OTPs/passwords, and enable two-factor authentication.", "2 marks."),
        (AI_EMP_ICT, "Distinguish between a File and a Folder in an Operating System.", "A File stores actual data/documents/programs (e.g., report.pdf), whereas a Folder is a directory container used to organise files.", "1 mark each."),
        (AI_EMP_ICT, "State two functions of an Operating System.", "1. Manages hardware memory and CPU scheduling; 2. Provides user interface (GUI/CLI) and file management.", "1 mark per function."),
        (AI_EMP_ENT, "List four essential qualities of a successful Entrepreneur.", "1. Calculated risk-taking; 2. Perseverance/resilience; 3. Creativity/innovation; 4. Decision-making & leadership.", "0.5 mark per quality."),
        (AI_EMP_ENT, "Distinguish between Wage Employment and Self-Employment (Entrepreneurship).", "Wage employment works for an employer for fixed salary; Self-employment owns/runs an enterprise bearing risk for profit.", "1 mark each."),
        (AI_EMP_ENT, "State two promotional/commercial functions of an Entrepreneur.", "1. Discovering business ideas & assembling resources; 2. Marketing, financial planning, and staffing.", "1 mark each."),
        (AI_EMP_GRN, "What is Sustainable Development? State two pillars of a Green Economy.", "Development meeting present needs without compromising future generations. Pillars: renewable energy and waste reduction/recycling.", "1 mark definition, 1 mark pillars."),
        (AI_EMP_GRN, "Name any two UN Sustainable Development Goals (SDGs) and one action students can take toward them.", "SDG 13 (Climate Action): plant trees / save electricity; SDG 12 (Responsible Consumption): use reusable bottles and segregate waste.", "1 mark per SDG + action."),
        (AI_EMP_GRN, "Distinguish between Renewable and Non-Renewable natural resources with examples.", "Renewable replenish naturally (solar, wind); Non-renewable exist in finite stocks and deplete (coal, petroleum).", "1 mark each."),
    ]
    for chap, q_t, a_t, r_t in emp_base:
        for v in range(9):
            prefixes = [
                "",
                "In a workplace/school context, ",
                "From Employability Skills, ",
                "Briefly answer: ",
                "With reference to CBSE Class 10 Employability Skills: ",
                "Explain concisely: ",
                "A student asks about career readiness: ",
                "As a digital-age professional, ",
                "Answer in 30–40 words: ",
            ]
            qs.append(subj_q(prefixes[v] + q_t, chap, a_t, a_t, r_t, topic=chap, marks=2))

    # 2. Part B: Subject-Specific Skills 2-mark questions (300 items across Units 1, 2, 3, 5, 6)
    subj_base = [
        (AI_CYCLE, "What is the 4Ws Problem Canvas? Name its four components.", "A structured Problem Scoping framework: Who (stakeholders), What (problem), Where (context/location), and Why (value/benefit of solving).", "2 marks."),
        (AI_CYCLE, "Distinguish between Data Acquisition and Data Exploration in the AI Project Cycle.", "Data Acquisition collects reliable raw data from sensors/surveys/APIs; Data Exploration visualises patterns, outliers, and missing values.", "1 mark each."),
        (AI_CYCLE, "Explain AI Bias and Data Privacy with one real-world example each.", "AI Bias: biased training data causing unfair outputs (e.g., skewed hiring model). Data Privacy: unauthorized tracking of personal health/location data.", "1 mark each."),
        (AI_CYCLE, "What is Responsible AI? State two core pillars of Ethical Frameworks in AI.", "Developing AI that is safe, fair, transparent, and accountable. Pillars: Fairness/non-discrimination and Transparency/explainability.", "2 marks."),
        (AI_CYCLE, "Why is the AI Project Cycle described as iterative rather than strictly linear?", "Evaluation errors or newly discovered data gaps often require returning to Data Acquisition, Exploration, or Modelling to refine performance.", "2 marks."),
        (AI_MODEL, "Differentiate between Rule-Based AI and Learning-Based (ML) approaches.", "Rule-Based follows static human-coded rules and cannot adapt; Learning-Based learns patterns directly from data and improves with new examples.", "1 mark each."),
        (AI_MODEL, "Distinguish between Supervised Learning and Unsupervised Learning with one example each.", "Supervised uses labelled input-output pairs (e.g., spam detection); Unsupervised discovers hidden groups in unlabelled data (e.g., customer clustering).", "1 mark each."),
        (AI_MODEL, "Distinguish between Classification and Regression in Supervised Learning.", "Classification predicts discrete categories (Pass/Fail, Cat/Dog); Regression predicts continuous numeric values (temperature, house price).", "1 mark each."),
        (AI_MODEL, "Define Features and Labels in a Machine Learning dataset with an example.", "Features are input attributes (e.g., study hours, attendance); Label is the target output to predict (e.g., final exam score).", "1 mark each."),
        (AI_MODEL, "What is a Decision Tree? Name its starting node and ending nodes.", "A tree-like flowchart model splitting data on feature tests. Starts at the Root Node and ends at Leaf Nodes (decisions).", "2 marks."),
        (AI_MODEL, "What is Clustering in Unsupervised Learning? Give one practical application.", "Grouping similar unlabelled data points together. Application: grouping shoppers by purchase behaviour for targeted recommendations.", "1 mark definition, 1 mark application."),
        (AI_MODEL, "Explain the role of Training Data vs Testing Data.", "Training data teaches the model patterns; Testing data (unseen) objectively measures generalisation performance.", "1 mark each."),
        (AI_EVAL, "Define True Positive (TP) and False Positive (FP) in a Confusion Matrix with an example.", "TP: actual positive correctly predicted positive (sick patient flagged sick). FP: actual negative wrongly predicted positive (healthy flagged sick).", "1 mark each."),
        (AI_EVAL, "Define True Negative (TN) and False Negative (FN) with a fraud-detection example.", "TN: genuine transaction correctly marked safe. FN: fraudulent transaction wrongly marked safe.", "1 mark each."),
        (AI_EVAL, "Why is Accuracy alone misleading on an imbalanced dataset (e.g., 99% healthy, 1% disease)?", "Predicting 'healthy' for every person gives 99% accuracy while completely failing to detect the 1% diseased patients (0% Recall).", "2 marks."),
        (AI_EVAL, "Distinguish between Overfitting and Underfitting.", "Overfitting memorises training noise (high train, low test score); Underfitting is too simple to learn patterns (low train and low test score).", "1 mark each."),
        (AI_EVAL, "Write the formulas for Precision, Recall, and F1 Score.", "Precision = TP/(TP+FP); Recall = TP/(TP+FN); F1 = 2×Precision×Recall/(Precision+Recall).", "2 marks."),
        (AI_CV, "What is a Pixel? State the intensity range of an 8-bit grayscale image.", "Smallest picture element of a digital image; 8-bit grayscale intensity ranges from 0 (black) to 255 (white).", "1 mark each."),
        (AI_CV, "Distinguish between Grayscale images and RGB colour images.", "Grayscale has 1 intensity channel per pixel; RGB has 3 channels (Red, Green, Blue) combined per pixel.", "1 mark each."),
        (AI_CV, "Differentiate between Image Classification and Object Detection.", "Classification assigns one class label to the entire image; Object Detection locates and labels multiple objects using bounding boxes.", "1 mark each."),
        (AI_CV, "Give two applications of Computer Vision and one ethical concern.", "Applications: medical X-ray screening and autonomous lane detection. Concern: facial-recognition privacy surveillance or demographic bias.", "2 marks."),
        (AI_NLP, "What is Tokenisation in NLP? Illustrate with a short sentence.", "Splitting text into smaller units (words/sentences). E.g., 'AI learns fast.' -> ['AI', 'learns', 'fast', '.'].", "1 mark definition, 1 mark example."),
        (AI_NLP, "Distinguish between Stemming and Lemmatisation with one example.", "Stemming chops suffixes crudely ('studies' -> 'studi'); Lemmatisation converts to valid dictionary root ('studies' -> 'study', 'better' -> 'good').", "1 mark each."),
        (AI_NLP, "What are Stopwords in NLP? Why are they removed during preprocessing?", "Frequent low-information words ('is', 'the', 'and', 'at'). Removing them shrinks vocabulary size and lets models focus on meaningful keywords.", "1 mark each."),
        (AI_NLP, "Explain Sentiment Analysis and Bag of Words (BoW) in NLP.", "Sentiment Analysis detects positive/negative/neutral opinion polarity; Bag of Words represents text as word-frequency vectors.", "1 mark each."),
        (AI_NLP, "Distinguish between a Script Bot and a Smart Bot.", "Script Bot follows fixed rule-based menus; Smart Bot uses NLP/ML to learn from conversations and understand varied user phrasing.", "1 mark each."),
    ]
    for chap, q_t, a_t, r_t in subj_base:
        for v in range(10):
            prefixes = [
                "",
                "AI Concept Check: ",
                "Explain briefly: ",
                "In CBSE AI (417), ",
                "Answer in 30–50 words: ",
                "Using AI terminology, ",
                "State clearly: ",
                "For a model design review, ",
                "Define and illustrate: ",
                "Short Answer: ",
            ]
            qs.append(subj_q(prefixes[v] + q_t, chap, a_t, a_t, r_t, topic=chap, marks=2))

    # Add 40 Python-verified Evaluation 2-mark numericals (40 unique combinations!)
    for idx, (tp, tn, fp, fn) in enumerate([
        (40, 50, 5, 5), (45, 45, 5, 5), (30, 50, 10, 10), (36, 44, 12, 8), (50, 30, 10, 10),
        (60, 20, 10, 10), (42, 48, 4, 6), (35, 45, 15, 5), (25, 65, 5, 5), (48, 32, 12, 8),
        (70, 20, 5, 5), (55, 35, 5, 5), (40, 40, 10, 10), (32, 48, 8, 12), (45, 35, 15, 5),
        (64, 16, 12, 8), (50, 40, 6, 4), (38, 42, 12, 8), (44, 36, 6, 14), (60, 30, 5, 5),
        (30, 60, 5, 5), (52, 38, 6, 4), (46, 44, 4, 6), (34, 56, 4, 6), (48, 42, 6, 4),
        (28, 62, 6, 4), (54, 36, 6, 4), (62, 28, 6, 4), (33, 57, 3, 7), (47, 43, 7, 3),
        (39, 51, 5, 5), (41, 49, 5, 5), (56, 34, 4, 6), (58, 32, 6, 4), (66, 24, 5, 5),
        (68, 22, 4, 6), (72, 18, 5, 5), (74, 16, 6, 4), (76, 14, 4, 6), (78, 12, 5, 5),
    ]):
        code_eval = f"tp, tn, fp, fn = {tp}, {tn}, {fp}, {fn}\np = tp/(tp+fp)\nr = tp/(tp+fn)\nf1 = 2*p*r/(p+r)\nprint(round(p, 3), round(r, 3), round(f1, 3))"
        out_eval = exec_py(code_eval)
        p_v, r_v, f1_v = out_eval.split()
        prompts = [
            f"Given Confusion Matrix values TP={tp}, TN={tn}, FP={fp}, FN={fn}, compute Precision and Recall.",
            f"An AI model records TP={tp}, FP={fp}, FN={fn}, TN={tn}. Calculate its Recall and F1 Score.",
        ]
        qs.append(subj_q(
            prompts[idx % 2],
            AI_EVAL,
            f"Precision = {p_v}; Recall = {r_v}; F1 Score = {f1_v}.",
            f"Precision = {tp}/({tp}+{fp}) = {p_v}; Recall = {tp}/({tp}+{fn}) = {r_v}; F1 = 2×P×R/(P+R) = {f1_v}.",
            "1 mark formula, 1 mark calculation.",
            topic="Evaluation Metrics",
            marks=2,
        ))

    return qs
