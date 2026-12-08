"""
Helpers for CBSE Class 10 Artificial Intelligence (Code 417) 2026-27 Question Bank.
Executes all Python code snippets via Python 3 to verify exact outputs.
Covers Part A Employability Skills (10M) + Part B Subject-Specific Skills (40M).
"""

import io
import contextlib

AI_EMP_COMM = "Communication Skills-II"
AI_EMP_SELF = "Self-Management Skills-II"
AI_EMP_ICT = "ICT Skills-II"
AI_EMP_ENT = "Entrepreneurial Skills-II"
AI_EMP_GRN = "Green Skills-II"

AI_CYCLE = "Revisiting AI Project Cycle and Ethical Frameworks for AI"
AI_MODEL = "Advanced Concepts of Modeling in AI"
AI_EVAL = "Evaluating Models"
AI_CV = "Computer Vision"
AI_NLP = "Natural Language Processing"


def exec_py(code: str) -> str:
    buf = io.StringIO()
    env = {}
    with contextlib.redirect_stdout(buf):
        exec(code, env, env)
    return buf.getvalue().strip()


def mcq(text, chapter, opts, ans_idx, sol, rubric="1 mark for the correct option.", topic=None):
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
        "competency": "Remembering and Understanding",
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


def subj_q(text, chapter, ans, sol, rubric, topic=None, marks=2):
    return {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "marks": marks,
        "difficulty": "Moderate",
        "competency": "Applying",
        "sourceClassification": "Competency-Based Original Question",
        "ans": str(ans),
        "sol": str(sol),
        "rubric": rubric,
    }


def obj_block(title, chapter, items, marks, rubric):
    """Builds a 4-mark (Q1) or 5-mark (Q2-Q5) multi-part Objective block."""
    lines = [f"**{title}** (Answer any {marks} out of {len(items)} — 1 mark each)\n"]
    sub_qs = []
    ans_parts = []
    sol_parts = []
    for idx, it in enumerate(items, 1):
        roman = ["(i)", "(ii)", "(iii)", "(iv)", "(v)", "(vi)"][idx - 1]
        lines.append(f"{roman} {it['text']}")
        if it.get("options"):
            lines.append("   " + "  ".join(it["options"]))
        sub_qs.append({
            "label": roman,
            "marks": 1,
            "questionText": it["text"],
            "options": it.get("options"),
            "correctAnswer": it["ans"],
            "solution": it["sol"],
        })
        ans_parts.append(f"{roman} {it['ans']}")
        sol_parts.append(f"{roman} {it['sol']}")
    return {
        "title": title,
        "chapter": chapter,
        "topic": chapter,
        "marks": marks,
        "type": "Case-Based",
        "difficulty": "Moderate",
        "competency": "Remembering and Understanding",
        "sourceClassification": "Competency-Based Original Question",
        "text": "\n".join(lines),
        "subQuestions": sub_qs,
        "ans": " | ".join(ans_parts),
        "sol": "\n".join(sol_parts),
        "rubric": rubric,
    }
