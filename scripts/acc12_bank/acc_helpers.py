"""
Helpers for CBSE Class 12 Accountancy (Code 055) 2026-27 Question Bank.
Covers Part A (Partnership 36M + Companies 24M) & Part B (Analysis of Financial Statements 20M).
All calculations verified in Python.
"""

# Part A: Partnership Firms & Companies
ACC_PART_FUND = "Accounting for Partnership: Basic Concepts"
ACC_PART_GOOD = "Goodwill: Nature and Valuation"
ACC_PART_ADM = "Reconstitution of a Partnership Firm - Admission of a Partner"
ACC_PART_RET = "Reconstitution of a Partnership Firm - Retirement and Death of a Partner"
ACC_PART_DIS = "Dissolution of Partnership Firm"
ACC_COMP_SH = "Accounting for Share Capital"
ACC_COMP_DEB = "Issue and Redemption of Debentures"

# Part B: Analysis of Financial Statements
ACC_FS = "Financial Statements of a Company"
ACC_FSA = "Analysis of Financial Statements"
ACC_RATIO = "Accounting Ratios"
ACC_CFS = "Cash Flow Statement"


def mcq(text, chapter, opts, ans_idx, sol, rubric="1 mark for the correct option.", topic=None, competency="Applying"):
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
