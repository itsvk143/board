"""
Helpers for CBSE Class 12 English Core (Code 301) 2026-27 Question Bank.
Aligned to the 13-question / 80-mark official SQP:
- Section A: Reading Skills (Q1 12M unseen passage + Q2 10M case-based factual passage = 22M)
- Section B: Creative Writing Skills (Q3 Notice 4M + Q4 Invitation/Reply 4M + Q5 Letter 5M + Q6 Article/Report 5M = 18M)
- Section C: Literature (Q7 Flamingo Poetry RTC 6M + Q8 Vistas RTC 4M + Q9 Flamingo Prose RTC 6M
  + Q10 Flamingo SA 5x2=10M + Q11 Vistas SA 2x2=4M + Q12 Flamingo LA 5M + Q13 Vistas LA 5M = 40M)
Strictly excludes deleted chapters (An Elementary School Classroom in a Slum, Should Wizard Hit Mommy?, Evans Tries an O-Level).
"""

E_READ = "Reading Comprehension & Advanced Prose"
E_NOTICE = "Notice, Invitations & Formal Responses"
E_LETTER = "Official Letter Writing & Job Applications"
E_ARTICLE = "Article & Analytical Report Composition"
E_FLAMINGO = "Flamingo: Prose & Poetry Analysis"
E_VISTAS = "Vistas: Supplementary Reader Studies"


def item_q(
    text,
    chapter,
    ans,
    sol,
    rubric,
    marks,
    qtype="Subjective",
    topic=None,
    options=None,
    sub_questions=None,
    difficulty="Moderate",
    competency="Applying",
    source="Competency-Based Original Question",
):
    obj = {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "marks": marks,
        "type": qtype,
        "difficulty": difficulty,
        "competency": competency,
        "sourceClassification": source,
        "ans": ans,
        "sol": sol,
        "rubric": rubric,
    }
    if options:
        obj["options"] = options
    if sub_questions:
        obj["subQuestions"] = sub_questions
    return obj
