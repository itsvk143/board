"""
Helpers for CBSE Class 12 Computer Science (Code 083) 2026-27 Question Bank.
Includes live Python-3 execution (exec_py) and SQLite execution (exec_sql)
so every code-output and SQL-output question is machine-verified before export.
Units:
- Unit 1 (40M): Python Functions, Exception Handling, File Handling (Text/Binary/CSV), Stack (List)
- Unit 2 (10M): Computer Networks
- Unit 3 (20M): Database Concepts, SQL & Python-SQL Connectivity
Zero Cyber Ethics & Society; zero Queue.
"""

import io
import sqlite3
import contextlib

CS_PY = "Python Functions & File Handling"
CS_STACK = "Data Structures (Stack Implementation)"
CS_NET = "Computer Networks & Protocols"
CS_DB = "Database Concepts & SQL Queries"


def exec_py(code_str):
    """Execute Python snippet in isolated namespace and return exact stripped stdout."""
    buf = io.StringIO()
    ns = {}
    with contextlib.redirect_stdout(buf):
        exec(code_str, ns)
    return buf.getvalue().strip()


def exec_sql(ddl_statements, query):
    """Execute SQLite DDL/DML + SELECT query and return rows as list of tuples."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    for stmt in ddl_statements:
        cur.execute(stmt)
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return rows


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
        "rubric": "1 mark for selecting the correct Assertion–Reason option.",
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


def case_q(title, chapter, passage, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic=None):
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
        "difficulty": "Moderate",
        "competency": "Analysing, Evaluating and Creating",
        "sourceClassification": "Competency-Based Original Question",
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
