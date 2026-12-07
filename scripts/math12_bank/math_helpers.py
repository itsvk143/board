"""
Helpers for CBSE Class 12 Mathematics (Code 041) 2026-27 Question Bank.
Strictly aligned to the 13 prescribed NCERT chapters; zero deleted topics
(no Binary Operations, Rolle's/LMVT, Tangents/Normals, Limit of a Sum, Planes, Binomial Distribution, Scalar Triple Product).
"""

M_REL = "Relations and Functions"
M_ITF = "Inverse Trigonometric Functions"
M_MAT = "Matrices"
M_DET = "Determinants"
M_CD = "Continuity and Differentiability"
M_AOD = "Applications of Derivatives"
M_INT = "Integrals"
M_AOI = "Applications of Integrals"
M_DE = "Differential Equations"
M_VEC = "Vector Algebra"
M_3D = "Three-Dimensional Geometry"
M_LPP = "Linear Programming"
M_PROB = "Probability"


def mcq(
    text,
    chapter,
    opts,
    ans_idx,
    sol,
    rubric="1 mark for the correct option.",
    topic=None,
    difficulty="Moderate",
    competency="Remembering and Understanding",
    source="Competency-Based Original Question",
):
    labels = ["(A)", "(B)", "(C)", "(D)"]
    opts_str = [str(o) for o in opts]
    assert len(opts_str) == 4, f"Expected 4 options in: {text}"
    assert len(set(opts_str)) == 4, f"Duplicate MCQ options in: {text} -> {opts_str}"
    formatted = [f"{labels[i]} {opts_str[i]}" for i in range(4)]
    return {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": difficulty,
        "competency": competency,
        "sourceClassification": source,
        "options": formatted,
        "ans": formatted[ans_idx],
        "sol": sol,
        "rubric": rubric,
    }


def ar(
    a_text,
    r_text,
    chapter,
    ans_idx,
    sol,
    topic=None,
    difficulty="Moderate",
    competency="Analysing, Evaluating and Creating",
    source="Competency-Based Original Question",
):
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
        "difficulty": difficulty,
        "competency": competency,
        "sourceClassification": source,
        "options": opts,
        "ans": opts[ans_idx],
        "sol": sol,
        "rubric": "1 mark for selecting the correct Assertion–Reason option.",
    }


def subj_q(
    text,
    chapter,
    ans,
    sol,
    rubric,
    topic=None,
    difficulty="Moderate",
    competency="Applying",
    source="Competency-Based Original Question",
):
    return {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": difficulty,
        "competency": competency,
        "sourceClassification": source,
        "ans": str(ans),
        "sol": str(sol),
        "rubric": rubric,
    }


def case_q(
    title,
    chapter,
    passage,
    q1,
    a1,
    s1,
    q2,
    a2,
    s2,
    q3,
    a3,
    s3,
    topic=None,
    difficulty="Moderate",
    competency="Analysing, Evaluating and Creating",
    source="Competency-Based Original Question",
):
    full_text = (
        f"**{title}**\n\n{passage}\n\n"
        f"**Answer the following questions:**\n"
        f"(i) {q1} [1 mark]\n"
        f"(ii) {q2} [1 mark]\n"
        f"(iii) {q3} [2 marks]"
    )
    return {
        "title": title,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": difficulty,
        "competency": competency,
        "sourceClassification": source,
        "text": full_text,
        "subQuestions": [
            {"label": "(i)", "marks": 1, "questionText": q1, "correctAnswer": str(a1), "solution": str(s1)},
            {"label": "(ii)", "marks": 1, "questionText": q2, "correctAnswer": str(a2), "solution": str(s2)},
            {"label": "(iii)", "marks": 2, "questionText": q3, "correctAnswer": str(a3), "solution": str(s3)},
        ],
        "ans": f"(i) {a1} (ii) {a2} (iii) {a3}",
        "sol": f"(i) {s1}\n(ii) {s2}\n(iii) {s3}",
        "rubric": "1 mark for (i), 1 mark for (ii), and 2 marks for (iii).",
    }
