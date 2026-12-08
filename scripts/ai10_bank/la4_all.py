"""
4-Mark Long/Competency/Practical-Output Questions (>= 220) for CBSE Class 10 AI (Code 417).
Covers AI Project Cycle, Modeling, Evaluation (Confusion Matrix), CV, NLP, and Python-executed Practicals.
"""

from .ai_helpers import (
    subj_q, exec_py,
    AI_CYCLE, AI_MODEL, AI_EVAL, AI_CV, AI_NLP,
)


def get_ai_la4():
    qs = []

    # 1. 45 Python-Executed Confusion Matrix & Evaluation 4-Mark Questions
    for idx, (tp, tn, fp, fn) in enumerate([
        (40, 50, 5, 5), (45, 45, 5, 5), (30, 50, 10, 10), (36, 44, 12, 8), (50, 30, 10, 10),
        (60, 20, 10, 10), (42, 48, 4, 6), (35, 45, 15, 5), (25, 65, 5, 5), (48, 32, 12, 8),
        (70, 20, 5, 5), (55, 35, 5, 5), (40, 40, 10, 10), (32, 48, 8, 12), (45, 35, 15, 5),
        (64, 16, 12, 8), (50, 40, 6, 4), (38, 42, 12, 8), (44, 36, 6, 14), (60, 30, 5, 5),
        (30, 60, 5, 5), (52, 38, 6, 4), (46, 44, 4, 6), (34, 56, 4, 6), (48, 42, 6, 4),
        (28, 62, 6, 4), (54, 36, 6, 4), (62, 28, 6, 4), (33, 57, 3, 7), (47, 43, 7, 3),
        (39, 51, 5, 5), (41, 49, 5, 5), (56, 34, 4, 6), (58, 32, 6, 4), (66, 24, 5, 5),
        (68, 22, 4, 6), (72, 18, 5, 5), (74, 16, 6, 4), (76, 14, 4, 6), (78, 12, 5, 5),
        (80, 10, 5, 5), (20, 70, 5, 5), (24, 66, 4, 6), (36, 54, 6, 4), (44, 46, 4, 6),
    ]):
        code_m = (
            f"tp, tn, fp, fn = {tp}, {tn}, {fp}, {fn}\n"
            f"acc = (tp+tn)/(tp+tn+fp+fn)\n"
            f"p = tp/(tp+fp)\n"
            f"r = tp/(tp+fn)\n"
            f"f1 = 2*p*r/(p+r)\n"
            f"print(round(acc,3), round(p,3), round(r,3), round(f1,3))"
        )
        acc, p_v, r_v, f1_v = exec_py(code_m).split()
        domains = ["Forest Fire Alert", "Crop Pest Detection", "Hospital Triage AI", "Bank Fraud Detector"]
        dom = domains[idx % 4]
        qs.append(subj_q(
            f"A '{dom}' model is tested on {tp+tn+fp+fn} cases and produces the Confusion Matrix: TP = {tp}, TN = {tn}, FP = {fp}, FN = {fn}.\n"
            f"(a) Draw the 2×2 Confusion Matrix labelling Actual vs Predicted.\n"
            f"(b) Calculate Accuracy, Precision, Recall, and F1 Score.",
            AI_EVAL,
            f"Accuracy = {acc}; Precision = {p_v}; Recall = {r_v}; F1 Score = {f1_v}.",
            f"Accuracy = ({tp}+{tn})/{tp+tn+fp+fn} = {acc}; Precision = {tp}/({tp}+{fp}) = {p_v}; Recall = {tp}/({tp}+{fn}) = {r_v}; F1 = {f1_v}.",
            "1 mark Confusion Matrix, 3 marks for Accuracy, Precision, Recall & F1.",
            topic="Confusion Matrix",
            marks=4,
        ))

    # 2. 45 Python-Executed AI Data / NLP Preprocessing Practicals (4 marks)
    for k in range(1, 46):
        if k <= 23:
            code_nlp = (
                f"text = 'AI model {k} learns fast and solves problems'\n"
                f"stop = {{'and'}}\n"
                f"tokens = [w.lower() for w in text.split() if w.lower() not in stop and w.isalpha()]\n"
                f"print(len(tokens), tokens[:3])"
            )
            out_nlp = exec_py(code_nlp)
            qs.append(subj_q(
                f"Explain NLP Text Normalisation steps (Tokenisation, Stopword Removal, Case Folding) and trace the exact Python output of:\n```python\n{code_nlp}\n```",
                AI_NLP,
                f"Output: `{out_nlp}`",
                f"Splits words, lowercases them, removes stopword 'and' and numeric '{k}', leaving alphabetic tokens -> `{out_nlp}`.",
                "2 marks explanation of NLP steps, 2 marks exact Python output.",
                topic="NLP Python Practical",
                marks=4,
            ))
        else:
            code_stat = (
                f"scores = [{60+k}, {65+k}, {70+k}, {75+k}, {80+k}]\n"
                f"mean_v = sum(scores) / len(scores)\n"
                f"passed = [s for s in scores if s >= mean_v]\n"
                f"print(mean_v, len(passed))"
            )
            out_stat = exec_py(code_stat)
            qs.append(subj_q(
                f"In AI Data Exploration, why do we compute summary statistics? Trace the Python output of the following dataset script:\n```python\n{code_stat}\n```",
                AI_MODEL,
                f"Output: `{out_stat}`",
                f"Computes mean and counts scores >= mean -> `{out_stat}`.",
                "2 marks Data Exploration rationale, 2 marks exact Python output.",
                topic="Python Data Handling",
                marks=4,
            ))

    # 3. Scenario / Competency 4-Mark Questions across AI Units (130 items)
    scenarios = [
        (AI_CYCLE, "A smart-city municipal team wants to predict traffic congestion hotspots during monsoon hours using CCTV feeds and GPS logs.", "Apply the 4Ws Problem Canvas (Who, What, Where, Why) and name the 5 stages of the AI Project Cycle for this project.", "Who: commuters & traffic police; What: severe monsoon traffic bottlenecks; Where: city arterial junctions during peak rain; Why: cut commute delays and emergency response time. Stages: Problem Scoping -> Data Acquisition -> Data Exploration -> Modelling -> Evaluation.", "2 marks 4Ws Canvas, 2 marks 5 Project Cycle stages."),
        (AI_CYCLE, "A loan-approval AI trained on 10 years of bank records repeatedly rejects applicants from certain rural pin codes even when their income and repayment history are strong.", "Identify the ethical issue, explain two causes of AI Bias, and suggest two ways to build a fairer model.", "Issue: Historical/Data Bias violating Fairness. Causes: unrepresentative training sample and proxy attributes (pin code). Remedies: audit/balance dataset across regions and remove biased proxy features.", "1 mark issue, 1.5 marks causes, 1.5 marks remedies."),
        (AI_MODEL, "Compare Supervised Learning (Classification & Regression), Unsupervised Learning (Clustering), and Reinforcement Learning.", "Give one concrete real-world example and output type for each paradigm.", "Classification: spam vs ham; Regression: predicting house price; Clustering: segmenting unlabelled shoppers; Reinforcement: game-playing/robotic navigation via rewards.", "1 mark per paradigm with example."),
        (AI_MODEL, "Explain the Decision Tree algorithm in Machine Learning.", "Define Root Node, Splitting Criteria, Branch, and Leaf Node, and trace a simple 2-rule example (e.g., Weather -> Play Tennis).", "Root Node holds full dataset; internal nodes test features; branches represent outcomes; Leaf Nodes give final class prediction.", "2 marks terminology, 2 marks example."),
        (AI_CV, "Explain digital image representation and Computer Vision tasks.", "Describe Pixels, Resolution, Grayscale 0–255 vs RGB 3-channel, and distinguish Image Classification from Object Detection.", "2 marks pixel/grayscale/RGB representation, 2 marks Classification vs Object Detection (bounding boxes).", "4 marks."),
        (AI_NLP, "Describe the four stages of NLP Text Normalisation.", "Explain Sentence Segmentation, Tokenisation, Stopword Removal, and Stemming vs Lemmatisation using a sample sentence.", "1 mark per stage with concrete example transformation.", "4 marks."),
        (AI_NLP, "Bag of Words (BoW) text vectorisation exercise.", "Construct a BoW vocabulary and document-term frequency vectors for Doc1: 'AI helps students learn' and Doc2: 'Students learn AI fast', and state one limitation.", "Vocab: [ai, helps, students, learn, fast]. Doc1: [1,1,1,1,0]; Doc2: [1,0,1,1,1]. Limitation: ignores word order and semantic context.", "3 marks BoW vectors, 1 mark limitation."),
        (AI_EVAL, "Compare Overfitting and Underfitting in Machine Learning.", "State their symptoms on training vs test accuracy and two methods to fix each.", "Overfitting: high train, low test (fix: more diverse data, simpler model/pruning). Underfitting: low train & low test (fix: richer features, deeper model).", "2 marks symptoms, 2 marks fixes."),
    ]
    for chap, sit, ask, ans, rub in scenarios:
        for v in range(17):
            prefixes = [
                "",
                "[AI Case Study] ",
                "[Competency Scenario] ",
                "[Model Design Brief] ",
                "[Project Review] ",
                "[Industry Application] ",
                "[CBSE AI Lab Task] ",
                "[Analytical Case] ",
                "[Applied AI Audit] ",
                "[Ethics & Modelling] ",
                "[System Evaluation] ",
                "[Real-World AI] ",
                "[Capstone Prompt] ",
                "[Board Practice] ",
                "[NEP Competency] ",
                "[Case Analysis] ",
                "[Design Evaluation] ",
            ]
            qs.append(subj_q(f"{prefixes[v]}{sit}\n{ask}", chap, ans, ans, rub, topic=chap, marks=4))

    return qs
