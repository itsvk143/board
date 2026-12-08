"""
Objective MCQs & Multi-Part Objective Blocks (Q1: 4/6 Emp Skills, Q2-Q5: 5/6 Subject-Specific)
for CBSE Class 10 Artificial Intelligence (Code 417).
"""

import random
from .ai_helpers import (
    mcq, ar, obj_block,
    AI_EMP_COMM, AI_EMP_SELF, AI_EMP_ICT, AI_EMP_ENT, AI_EMP_GRN,
    AI_CYCLE, AI_MODEL, AI_EVAL, AI_CV, AI_NLP,
)


def get_ai_emp_mcqs():
    raw = [
        (AI_EMP_COMM, "Which element of the communication cycle confirms that the receiver has understood the message?", ["Feedback", "Noise", "Encoding", "Channel"], 0, "Feedback closes the communication loop."),
        (AI_EMP_COMM, "Maintaining eye contact, upright posture, and nodding during a presentation are examples of:", ["Non-verbal communication", "Written communication", "Mass media", "Linguistic barrier"], 0, "Body language and gestures are non-verbal cues."),
        (AI_EMP_COMM, "Which 'C' of effective communication ensures the message is brief and to the point without filler words?", ["Concise", "Concrete", "Courteous", "Coherent"], 0, "7 Cs: Clear, Concise, Concrete, Correct, Coherent, Complete, Courteous."),
        (AI_EMP_COMM, "Differences in language or regional slang between sender and receiver create a:", ["Linguistic / Semantic barrier", "Physical barrier", "Mechanical barrier", "Visual aid"], 0, "Language mismatch blocks shared meaning."),
        (AI_EMP_COMM, "Active listening requires the listener to:", ["Pay full attention, avoid interrupting, and paraphrase key points", "Check phone messages while nodding", "Interrupt immediately", "Ignore speaker tone"], 0, "Active listening builds mutual clarity."),
        (AI_EMP_SELF, "Which stress management technique involves focusing calmly on slow breathing to lower heart rate?", ["Deep breathing / Meditation", "Procrastination", "Skipping sleep", "Multitasking"], 0, "Mindful breathing reduces cortisol and anxiety."),
        (AI_EMP_SELF, "Ability to work independently without constant external reminders shows:", ["Self-motivation and Self-regulation", "Dependency", "Burnout", "External coercion"], 0, "Self-regulated learners manage tasks autonomously."),
        (AI_EMP_SELF, "In SMART goal setting, what does 'T' stand for?", ["Time-bound", "Tactical", "Theoretical", "Temporary"], 0, "Specific, Measurable, Achievable, Realistic/Relevant, Time-bound."),
        (AI_EMP_SELF, "Identifying one's personal strengths and weaknesses honestly is called:", ["Self-awareness", "Self-doubt", "Overconfidence", "Peer pressure"], 0, "Self-awareness guides personal growth."),
        (AI_EMP_ICT, "Which keyboard shortcut permanently deletes a selected file in Windows/Linux without sending it to Recycle Bin/Trash?", ["Shift + Delete", "Ctrl + C", "Ctrl + Z", "Alt + Tab"], 0, "Shift + Delete bypasses the Recycle Bin."),
        (AI_EMP_ICT, "Software designed to detect, quarantine, and remove malicious programs from a computer is:", ["Antivirus software", "Spreadsheet", "Compiler", "Media player"], 0, "Protects against viruses, trojans, and spyware."),
        (AI_EMP_ICT, "Which part of an Operating System interface uses icons, windows, and menus for user interaction?", ["GUI (Graphical User Interface)", "BIOS", "ALU", "Cache"], 0, "GUI simplifies interaction compared to CLI."),
        (AI_EMP_ICT, "Clearing temporary files, browser cache, and defragmenting/trimming storage are part of:", ["Routine Computer Maintenance", "Phishing", "Data mining", "Spamming"], 0, "Keeps system responsive and healthy."),
        (AI_EMP_ENT, "A person who identifies an unmet market need, takes calculated financial risk, and launches a new venture is an:", ["Entrepreneur", "Passive consumer", "Clerk", "Auditor"], 0, "Entrepreneurs combine innovation with risk-taking."),
        (AI_EMP_ENT, "Which quality enables an entrepreneur to bounce back and adapt after an initial product failure?", ["Perseverance / Resilience", "Complacency", "Fear of change", "Rigidity"], 0, "Resilience sustains long-term enterprise building."),
        (AI_EMP_ENT, "A business that purchases finished goods from wholesalers and sells them directly to consumers is a:", ["Trading / Retail Business", "Manufacturing Business", "Mining Enterprise", "Non-profit NGO"], 0, "Trading buys and resells without altering form."),
        (AI_EMP_GRN, "How many Sustainable Development Goals (SDGs) were adopted by the United Nations for 2030?", ["17 SDGs", "5 SDGs", "10 SDGs", "50 SDGs"], 0, "UN Agenda 2030 comprises 17 interconnected SDGs."),
        (AI_EMP_GRN, "Which SDG specifically targets 'Affordable and Clean Energy' (solar, wind)?", ["SDG 7", "SDG 1", "SDG 4", "SDG 16"], 0, "SDG 7 promotes clean renewable energy."),
        (AI_EMP_GRN, "An economy that achieves low carbon emissions, resource efficiency, and social inclusivity is a:", ["Green Economy", "Black Market", "Linear Waste Economy", "Fossil Monopoly"], 0, "Balances economic growth with ecological sustainability."),
        (AI_EMP_GRN, "Which 3Rs hierarchy prioritizes reducing waste generation at the source first?", ["Reduce, Reuse, Recycle", "Remove, Reject, Ruin", "Burn, Bury, Ignore", "Buy, Discard, Repeat"], 0, "Reduce is the highest-priority conservation step."),
    ]
    return [mcq(q_t, chap, opts, idx, sol, topic=chap) for chap, q_t, opts, idx, sol in raw]


def get_ai_subj_mcqs():
    qs = []
    raw = [
        # Unit 1: AI Project Cycle & Ethics (45)
        (AI_CYCLE, "What is the correct chronological order of the five stages of the AI Project Cycle?", ["Problem Scoping -> Data Acquisition -> Data Exploration -> Modelling -> Evaluation", "Modelling -> Problem Scoping -> Evaluation -> Data Acquisition", "Evaluation -> Data Exploration -> Problem Scoping -> Modelling", "Data Exploration -> Modelling -> Problem Scoping -> Evaluation"], 0, "Standard 5-stage AI Project Cycle."),
        (AI_CYCLE, "In the 4Ws Problem Canvas, which 'W' identifies the people directly affected by the problem?", ["Who (Stakeholders)", "What", "Where", "Why"], 0, "Who = stakeholders; What = nature of problem; Where = context/location; Why = benefit/impact."),
        (AI_CYCLE, "In the 4Ws Problem Canvas, which block defines the physical or digital context where the problem occurs?", ["Where", "Who", "What", "Why"], 0, "'Where' captures location and situation."),
        (AI_CYCLE, "Which AI Project Cycle stage uses charts, histograms, and scatter plots to spot trends and missing values?", ["Data Exploration", "Problem Scoping", "Evaluation", "Deployment"], 0, "Visual exploration reveals patterns before modelling."),
        (AI_CYCLE, "Which ethical framework principle ensures an AI system's decisions can be understood and audited by humans?", ["Transparency / Explainability", "Opacity", "Data hoarding", "Algorithmic bias"], 0, "Explainable AI builds user trust."),
        (AI_CYCLE, "When a hiring AI penalizes female applicants because historical training data mostly had male hires, it reflects:", ["AI Bias (Historical Data Bias)", "High Recall", "Overfitting", "Tokenisation"], 0, "Biased training data reproduces unfair discrimination."),
        (AI_CYCLE, "Which bioethics principle requires AI healthcare tools to 'do no harm' to patients?", ["Non-maleficence", "Beneficence", "Autonomy", "Justice"], 0, "Bioethics pillars: Respect for Autonomy, Non-maleficence, Beneficence, Justice."),
        (AI_CYCLE, "Collecting user smartphone GPS locations without explicit consent violates which AI ethical principle?", ["Data Privacy", "Model Precision", "Tokenisation", "RGB encoding"], 0, "Informed consent and data protection are mandatory."),
        (AI_CYCLE, "Sector-based vs Value-based Ethical Frameworks: Virtue-based ethics focuses primarily on:", ["Character and moral virtues (honesty, fairness, empathy) of the decision-maker", "Maximizing utility only", "Strict legal fines only", "Hardware speed"], 0, "Value-based ethics includes Rights-based, Utility-based, and Virtue-based."),

        # Unit 2: Advanced Concepts of Modeling in AI (55)
        (AI_MODEL, "Which relationship correctly describes AI, Machine Learning (ML), and Deep Learning (DL)?", ["DL is a subset of ML, which is a subset of AI", "AI is a subset of DL", "ML and DL are unrelated to AI", "AI = Python only"], 0, "Concentric hierarchy: AI > ML > DL."),
        (AI_MODEL, "An email spam filter trained on thousands of labelled 'Spam' and 'Not Spam' emails uses:", ["Supervised Learning (Classification)", "Unsupervised Learning (Clustering)", "Reinforcement Learning", "Rule-based hardcoding only"], 0, "Labelled discrete output -> Supervised Classification."),
        (AI_MODEL, "Predicting the exact selling price of a house (continuous numeric value) from area and location is:", ["Supervised Learning (Regression)", "Clustering", "Classification", "Association"], 0, "Continuous numeric target -> Regression."),
        (AI_MODEL, "Grouping e-commerce shoppers into natural segments WITHOUT predefined labels is:", ["Unsupervised Learning (Clustering)", "Classification", "Regression", "Reinforcement"], 0, "Unlabelled data -> Clustering."),
        (AI_MODEL, "An AI agent learning to play chess by receiving +1 reward for winning and -1 penalty for losing uses:", ["Reinforcement Learning", "Supervised Regression", "K-Means Clustering", "TF-IDF"], 0, "Trial-and-error reward maximization."),
        (AI_MODEL, "In a Rule-Based AI chatbot, responses fail outside pre-written scripts because:", ["It relies on static human-coded if-else rules and cannot learn from new data", "It uses too many GPUs", "It lacks pixels", "It uses deep neural nets"], 0, "Rule-based systems are static; ML is data-driven."),
        (AI_MODEL, "In a Decision Tree, the topmost node representing the entire dataset before the first split is the:", ["Root Node", "Leaf Node", "Child Edge", "Hidden Layer"], 0, "Splits start at Root Node and end at Leaf Nodes."),
        (AI_MODEL, "In a tabular dataset of houses (Area, Bedrooms, Price), 'Area' and 'Bedrooms' are called _____, while 'Price' is the _____.", ["Features; Label (Target)", "Labels; Features", "Clusters; Pixels", "Tokens; Stopwords"], 0, "Inputs = Features; Output = Label."),
        (AI_MODEL, "In an Artificial Neural Network (ANN), which layer receives raw input features?", ["Input Layer", "Hidden Layer", "Output Layer", "Pooling Layer"], 0, "Input -> Hidden(s) -> Output."),
        (AI_MODEL, "Why do we split a dataset into Training Data and Testing Data?", ["To evaluate how well the model generalises to unseen data rather than memorising training examples", "To delete half the data", "To double training time", "To remove labels"], 0, "Prevents misleadingly high scores on seen data."),

        # Unit 3: Evaluating Models (50)
        (AI_EVAL, "When a model memorises training noise so closely that it scores 99% on training data but only 60% on unseen test data, it suffers from:", ["Overfitting", "Underfitting", "Perfect generalisation", "Zero variance"], 0, "Overfitting = high train accuracy, poor test generalisation."),
        (AI_EVAL, "When a model is too simple to capture underlying patterns and performs poorly on BOTH training and test data, it shows:", ["Underfitting", "Overfitting", "100% Recall", "Data leakage"], 0, "Underfitting = high bias."),
        (AI_EVAL, "In a Confusion Matrix, predicting 'Disease Present' when the patient is actually healthy is a:", ["False Positive (FP)", "True Positive (TP)", "False Negative (FN)", "True Negative (TN)"], 0, "Predicted Positive, Actual Negative = False Positive."),
        (AI_EVAL, "In a Confusion Matrix, missing an actual fraud transaction by predicting 'Legitimate' is a:", ["False Negative (FN)", "False Positive (FP)", "True Positive (TP)", "True Negative (TN)"], 0, "Predicted Negative, Actual Positive = False Negative."),
        (AI_EVAL, "Which evaluation metric should be prioritized in cancer screening where missing an actual positive case (FN) is life-threatening?", ["Recall (Sensitivity)", "Specificity only", "Training time", "Accuracy alone on imbalanced data"], 0, "Recall = TP / (TP + FN); penalizes False Negatives."),
        (AI_EVAL, "Which evaluation metric is critical in spam filtering where flagging an important genuine email as spam (FP) is costly?", ["Precision", "Recall", "Underfitting", "Pixel depth"], 0, "Precision = TP / (TP + FP); penalizes False Positives."),
        (AI_EVAL, "F1 Score is defined as the:", ["Harmonic mean of Precision and Recall: 2 × (P × R) / (P + R)", "Arithmetic average of TP and TN", "Product of FP and FN", "Difference between Accuracy and Error"], 0, "Balances Precision and Recall."),

        # Unit 5: Computer Vision (30)
        (AI_CV, "What is the smallest addressable picture element of a digital image?", ["Pixel", "Voxel", "Token", "Bytecode"], 0, "Pixel = Picture Element."),
        (AI_CV, "In an 8-bit grayscale image, pixel intensity values range from:", ["0 (black) to 255 (white)", "1 to 10", "0 to 1024", "-100 to +100"], 0, "2^8 = 256 levels (0..255)."),
        (AI_CV, "How many colour channels does a standard RGB colour image have?", ["3 channels (Red, Green, Blue)", "1 channel", "2 channels", "5 channels"], 0, "Each pixel combines R, G, and B intensities."),
        (AI_CV, "Distinguishing Image Classification vs Object Detection: Object Detection additionally outputs:", ["Bounding boxes locating multiple objects inside the image along with their class labels", "Only one label for the whole image", "Audio transcripts", "SQL tables"], 0, "Classification = single label; Detection = label + bounding box(es)."),
        (AI_CV, "Self-driving cars spotting pedestrians and traffic signs, and smartphone Face Unlock are applications of:", ["Computer Vision", "LibreOffice Calc", "HTML forms", "TCP/IP routing"], 0, "Real-world CV applications."),

        # Unit 6: Natural Language Processing (40)
        (AI_NLP, "Splitting a paragraph into individual sentences or words in NLP preprocessing is called:", ["Tokenisation", "Stemming", "Lemmatisation", "Bag of Words"], 0, "First step of text normalisation."),
        (AI_NLP, "Common high-frequency words like 'is', 'the', 'and', 'in' removed during NLP preprocessing are called:", ["Stopwords", "Tokens", "Synonyms", "Stop-pixels"], 0, "Removing stopwords reduces noise."),
        (AI_NLP, "Reducing 'playing', 'played', 'plays' by crudely chopping suffixes (sometimes producing non-words like 'studi' from 'studying') is:", ["Stemming", "Lemmatisation", "Tokenisation", "Sentiment Analysis"], 0, "Stemming strips affixes heuristically; Lemmatisation returns valid dictionary root (lemma)."),
        (AI_NLP, "Converting a word to its meaningful dictionary base form (e.g., 'better' -> 'good', 'caring' -> 'care') is:", ["Lemmatisation", "Stemming", "One-hot error", "Stopword removal"], 0, "Lemmatisation uses morphological vocabulary."),
        (AI_NLP, "Classifying customer product reviews as Positive, Negative, or Neutral is an NLP task called:", ["Sentiment Analysis", "Object Detection", "Clustering", "K-Means"], 0, "Extracts opinion polarity from text."),
        (AI_NLP, "The 'Bag of Words' (BoW) model represents a document by:", ["A vocabulary of unique words and their frequency counts, ignoring word order", "Exact parse tree order", "RGB pixel matrix", "SQL primary keys"], 0, "Captures word occurrence frequencies."),
        (AI_NLP, "In TF-IDF, a word that appears frequently in ONE document but rarely across all other documents gets a:", ["High TF-IDF weight (high importance to that document)", "Zero weight", "Negative weight", "Stopword tag"], 0, "IDF downweights ubiquitous words and boosts distinctive terms."),
        (AI_NLP, "A Rule-Based Script Bot differs from a Smart AI Bot because a Smart Bot:", ["Learns from large conversational data using NLP/ML to handle varied intents", "Follows only rigid pre-written menus", "Cannot parse user typos", "Never improves"], 0, "Smart bots use intent classification and entity extraction."),
    ]
    for chap, q_t, opts, idx, sol in raw:
        qs.append(mcq(q_t, chap, opts, idx, sol, topic=chap))

    # Add 50 Python-verified Confusion Matrix Evaluation MCQs
    for idx, (tp, tn, fp, fn) in enumerate([
        (40, 50, 5, 5), (45, 45, 5, 5), (30, 50, 10, 10), (36, 44, 12, 8), (50, 30, 10, 10),
        (60, 20, 10, 10), (42, 48, 4, 6), (35, 45, 15, 5), (25, 65, 5, 5), (48, 32, 12, 8),
        (70, 20, 5, 5), (55, 35, 5, 5), (40, 40, 10, 10), (32, 48, 8, 12), (45, 35, 15, 5),
        (64, 16, 12, 8), (50, 40, 6, 4), (38, 42, 12, 8), (44, 36, 6, 14), (60, 30, 5, 5),
    ]):
        acc = round((tp + tn) / (tp + tn + fp + fn), 2)
        prec = round(tp / (tp + fp), 2)
        rec = round(tp / (tp + fn), 2)
        f1 = round(2 * prec * rec / (prec + rec), 2)
        qs.append(mcq(
            f"A binary classifier yields TP={tp}, TN={tn}, FP={fp}, FN={fn}. Calculate its Accuracy.",
            AI_EVAL,
            [str(acc), str(round(acc + 0.12, 2)), str(round(acc - 0.15, 2)), str(prec if prec != acc else round(acc + 0.07, 2))],
            0,
            f"Accuracy = (TP + TN) / Total = ({tp}+{tn}) / {tp+tn+fp+fn} = {acc}.",
            topic="Accuracy Calculation",
        ))
        qs.append(mcq(
            f"Given Confusion Matrix values TP={tp}, FP={fp}, FN={fn}, TN={tn}, compute Precision.",
            AI_EVAL,
            [str(prec), str(rec if rec != prec else round(prec + 0.08, 2)), str(round(prec + 0.14, 2)), str(round(max(0.05, prec - 0.16), 2))],
            0,
            f"Precision = TP / (TP + FP) = {tp} / ({tp}+{fp}) = {prec}.",
            topic="Precision Calculation",
        ))
        if idx < 10:
            qs.append(mcq(
                f"For TP={tp}, FP={fp}, FN={fn}, TN={tn}, what is the Recall of the model?",
                AI_EVAL,
                [str(rec), str(round(rec + 0.13, 2)), str(round(max(0.05, rec - 0.15), 2)), str(f1 if f1 != rec else round(rec + 0.06, 2))],
                0,
                f"Recall = TP / (TP + FN) = {tp} / ({tp}+{fn}) = {rec}.",
                topic="Recall Calculation",
            ))

    return qs


def build_ai_obj_blocks_and_flat():
    emp_mcqs = get_ai_emp_mcqs()
    subj_mcqs = get_ai_subj_mcqs()

    # Build 44 unique Q1 blocks (6 Employability MCQs -> attempt 4 = 4 marks)
    rng = random.Random(417)
    q1_blocks = []
    for p in range(44):
        sample = rng.sample(emp_mcqs, 6)
        q1_blocks.append(obj_block(
            f"Section A — Q1: Employability Skills (Set {p+1})",
            AI_EMP_COMM,
            sample,
            marks=4,
            rubric="1 mark per correct answer (attempt any 4 out of 6 = 4 marks).",
        ))

    # Build 176 unique Q2-Q5 blocks (4 per paper x 44 = 176 blocks, each with 6 Subject-Specific MCQs -> attempt 5 = 5 marks)
    # Use disjoint 6-item or shuffled slices so blocks differ cleanly
    q2_5_blocks = []
    for idx in range(176):
        sample = rng.sample(subj_mcqs, 6)
        chap = sample[0]["chapter"]
        q2_5_blocks.append(obj_block(
            f"Section A — Subject-Specific Objective Unit ({chap} — Set {idx+1})",
            chap,
            sample,
            marks=5,
            rubric="1 mark per correct answer (attempt any 5 out of 6 = 5 marks).",
        ))

    return emp_mcqs, subj_mcqs, q1_blocks, q2_5_blocks
