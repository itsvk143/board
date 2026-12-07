"""
Helpers for CBSE Class 12 Economics (Code 030) 2026-27 Question Bank.
Covers Macroeconomics (40M) and Indian Economic Development (40M) cleanly.
Zero deleted topics (Poverty strictly excluded); clean chapter names without comma splits.
"""

# Section A: Macroeconomics
ECO_NI = "National Income and Related Aggregates"
ECO_MB = "Money and Banking"
ECO_IE = "Determination of Income and Employment"
ECO_GB = "Government Budget and the Economy"
ECO_BOP = "Balance of Payments"

# Section B: Indian Economic Development
ECO_DEV = "Development Experience (1947-90) and Economic Reforms since 1991"
ECO_HCF = "Human Capital Formation in India"
ECO_RD = "Rural Development"
ECO_EMP = "Employment: Growth, Informalisation and Other Issues"
ECO_SUST = "Environment and Sustainable Development"
ECO_NEIGH = "Comparative Development Experiences of India and its Neighbours"


def mcq(text, chapter, opts, ans_idx, sol, rubric="1 mark for the correct option.", topic=None, competency="Remembering and Understanding"):
    labels = ["(A)", "(B)", "(C)", "(D)"]
    opts_s = [str(o) for o in opts]
    assert len(opts_s) == 4, f"Expected 4 options: {text}"
    assert len(set(opts_s)) == 4, f"Duplicate MCQ options: {text} -> {opts_s}"
    formatted = [f"{labels[i]} {opts_s[i]}" for i in range(4)]
    return {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": "Moderate",
        "competency": competency,
        "sourceClassification": "Competency-Based Original Question",
        "options": formatted,
        "ans": formatted[ans_idx],
        "sol": sol,
        "rubric": rubric,
    }


def ar(a_text, r_text, chapter, ans_idx, sol, topic=None):
    opts = [
        "(A) Both Assertion (A) and Reason (R) are true, and Reason (R) is the correct explanation of Assertion (A).",
        "(B) Both Assertion (A) and Reason (R) are true, but Reason (R) is not the correct explanation of Assertion (A).",
        "(C) Assertion (A) is true, but Reason (R) is false.",
        "(D) Assertion (A) is false, but Reason (R) is true.",
    ]
    return {
        "text": f"**Assertion (A):** {a_text}\n**Reason (R):** {r_text}",
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": "Moderate",
        "competency": "Analysing, Evaluating and Creating",
        "sourceClassification": "Competency-Based Original Question",
        "options": opts,
        "ans": opts[ans_idx],
        "sol": sol,
        "rubric": "1 mark for selecting the correct Assertion-Reason option.",
    }


def subj_q(text, chapter, ans, sol, rubric, topic=None, competency="Applying"):
    return {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": "Moderate",
        "competency": competency,
        "sourceClassification": "Competency-Based Original Question",
        "ans": str(ans),
        "sol": str(sol),
        "rubric": rubric,
    }


def case_q(title, chapter, passage, q1, a1, s1, q2, a2, s2, topic=None):
    full_text = (
        f"**{title}**\n\n{passage}\n\n"
        f"**Answer the following questions:**\n"
        f"(i) {q1} [2 marks]\n"
        f"(ii) {q2} [2 marks]"
    )
    return {
        "title": title,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": "Moderate",
        "competency": "Analysing, Evaluating and Creating",
        "sourceClassification": "Competency-Based Original Question",
        "text": full_text,
        "subQuestions": [
            {"label": "(i)", "marks": 2, "questionText": q1, "correctAnswer": str(a1), "solution": str(s1)},
            {"label": "(ii)", "marks": 2, "questionText": q2, "correctAnswer": str(a2), "solution": str(s2)},
        ],
        "ans": f"(i) {a1} (ii) {a2}",
        "sol": f"(i) {s1}\n(ii) {s2}",
        "rubric": "2 marks for (i) and 2 marks for (ii).",
    }
