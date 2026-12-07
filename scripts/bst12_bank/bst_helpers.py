"""
Helpers for CBSE Class 12 Business Studies (Code 054) 2026-27 Question Bank.
Covers all 12 prescribed units (Part A 50M + Part B 30M = 80M) with clean chapter names.
"""

# Part A: Principles and Functions of Management (8 Units)
BST_NAT = "Nature and Significance of Management"
BST_PRIN = "Principles of Management"
BST_ENV = "Business Environment"
BST_PLAN = "Planning"
BST_ORG = "Organising"
BST_STAF = "Staffing"
BST_DIR = "Directing"
BST_CTRL = "Controlling"

# Part B: Business Finance and Marketing (4 Units)
BST_FM = "Financial Management"
BST_FMKT = "Financial Markets"
BST_MKT = "Marketing Management"
BST_CONS = "Consumer Protection"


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
