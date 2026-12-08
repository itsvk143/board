"""
Helpers for CBSE Class 10 Sanskrit (Code 122) 2026-27 Question Bank.
Pure Unicode Devanagari; aligns with 18-Q / 80-mark 4-section CBSE Sanskrit (122) SQP.
Prescribed textbook: शेमुषी भाग-2 (संशोधित संस्करण). Distinct from Sanskrit Communicative (119).
"""

SKT_APATHITA = "अपठितावबोधनम्"
SKT_RACHANA = "रचनात्मकं कार्यम्"
SKT_VYAKARANA = "अनुप्रयुक्तव्याकरणम्"
SKT_SHEMUSHI = "पठितावबोधनम् (शेमुषी भाग-2)"


def skt_q(text, chapter, marks, q_type, ans, sol, rubric, topic=None, sub_qs=None, options=None):
    obj = {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "marks": marks,
        "type": q_type,
        "difficulty": "Moderate",
        "competency": "Analysing, Evaluating and Creating" if marks >= 4 else "Applying",
        "sourceClassification": "Competency-Based Original Question",
        "ans": str(ans),
        "sol": str(sol),
        "rubric": rubric,
    }
    if sub_qs:
        obj["subQuestions"] = sub_qs
    if options:
        obj["options"] = options
    return obj


def validate_devanagari(text: str):
    # Ensure genuine Devanagari Unicode characters are present and no replacement chars
    assert "\ufffd" not in text, f"Corrupted Unicode in: {text[:60]}"
    assert any("\u0900" <= ch <= "\u097f" for ch in text), f"Missing Devanagari script in: {text[:60]}"
    return text
