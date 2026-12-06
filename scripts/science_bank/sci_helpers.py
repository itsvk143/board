"""
Helpers for CBSE Class 10 Science (Code 086) Question Bank Expansion
Strictly aligned with 2026-27 Rationalized NCERT 13-chapter syllabus.
"""

BRANCH_MAP = {
    "Chemical Reactions and Equations": "Chemistry",
    "Acids, Bases and Salts": "Chemistry",
    "Metals and Non-metals": "Chemistry",
    "Carbon and Its Compounds": "Chemistry",
    "Life Processes": "Biology",
    "Control and Coordination": "Biology",
    "How Do Organisms Reproduce?": "Biology",
    "Heredity": "Biology",
    "Our Environment": "Biology",
    "Light - Reflection and Refraction": "Physics",
    "Human Eye and Colourful World": "Physics",
    "Electricity": "Physics",
    "Magnetic Effects of Electric Current": "Physics",
}

def mcq(text, chapter, opts, ans_idx, sol, rubric="1 mark for correct option.", topic=None, difficulty="Medium"):
    labels = ["(A)", "(B)", "(C)", "(D)"]
    formatted = [f"{labels[i]} {opts[i]}" for i in range(4)]
    assert len(set(opts)) == 4, f"Duplicate MCQ options in: {text}"
    return {
        "text": text,
        "chapter": chapter,
        "branch": BRANCH_MAP.get(chapter, "Science"),
        "topic": topic or chapter,
        "difficulty": difficulty,
        "options": formatted,
        "ans": formatted[ans_idx],
        "sol": sol,
        "rubric": rubric,
    }

def ar(a_text, r_text, chapter, ans_idx, sol, topic=None, difficulty="Medium"):
    opts = [
        "(A) Both Assertion (A) and Reason (R) are true and Reason (R) is the correct explanation of Assertion (A).",
        "(B) Both Assertion (A) and Reason (R) are true but Reason (R) is not the correct explanation of Assertion (A).",
        "(C) Assertion (A) is true but Reason (R) is false.",
        "(D) Assertion (A) is false but Reason (R) is true.",
    ]
    return {
        "text": f"**Assertion (A):** {a_text}\n**Reason (R):** {r_text}",
        "chapter": chapter,
        "branch": BRANCH_MAP.get(chapter, "Science"),
        "topic": topic or chapter,
        "difficulty": difficulty,
        "options": opts,
        "ans": opts[ans_idx],
        "sol": sol,
        "rubric": "1 mark for correct Assertion-Reason selection.",
    }

def subj_q(text, chapter, ans, sol, rubric, topic=None, difficulty="Medium"):
    return {
        "text": text,
        "chapter": chapter,
        "branch": BRANCH_MAP.get(chapter, "Science"),
        "topic": topic or chapter,
        "difficulty": difficulty,
        "ans": ans,
        "sol": sol,
        "rubric": rubric,
    }

def case_q(title, chapter, passage, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic=None, difficulty="Medium"):
    full_text = (
        f"**{title}**\n\n{passage}\n\n"
        f"**Sub-questions:**\n"
        f"(i) {q1} [1M]\n"
        f"(ii) {q2} [1M]\n"
        f"(iii) {q3} [2M]"
    )
    return {
        "title": title,
        "chapter": chapter,
        "branch": BRANCH_MAP.get(chapter, "Science"),
        "topic": topic or chapter,
        "difficulty": difficulty,
        "text": full_text,
        "ans": f"(i) {a1} (ii) {a2} (iii) {a3}",
        "sol": f"(i) {s1}\n(ii) {s2}\n(iii) {s3}",
        "rubric": "1 mark for (i), 1 mark for (ii), 2 marks for (iii).",
        "subQuestions": [
            {"label": "(i)", "questionText": q1, "marks": 1, "correctAnswer": a1, "solution": s1},
            {"label": "(ii)", "questionText": q2, "marks": 1, "correctAnswer": a2, "solution": s2},
            {"label": "(iii)", "questionText": q3, "marks": 2, "correctAnswer": a3, "solution": s3},
        ],
    }
