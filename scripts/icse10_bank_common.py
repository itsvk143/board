"""Shared generator & verifier for ICSE Class 10 (2027) question banks."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "src", "data", "questionBanks")


def norm_stem(text: str) -> str:
    t = re.sub(r"\*\*.*?\*\*", " ", text or "")
    t = re.sub(r"[^a-zA-Z0-9\u0900-\u097F]+", " ", t).strip().lower()
    return t


def make_mcq(chapter: str, text: str, options: list, ans: str, sol: str, difficulty: str = "Moderate", rubric: str = "1 mark for the correct option.") -> dict:
    assert len(options) == 4, f"Expected 4 options, got {len(options)} for: {text[:60]}"
    assert ans in options, f"Answer '{ans}' not in options {options} for: {text[:60]}"
    return {
        "chapter": chapter,
        "topic": chapter,
        "difficulty": difficulty,
        "text": text,
        "options": list(options),
        "ans": ans,
        "sol": sol,
        "rubric": rubric,
    }


def make_vsa(chapter: str, text: str, ans: str, sol: str, difficulty: str = "Moderate", rubric: str = "2 marks for accurate explanation / working.") -> dict:
    return {
        "chapter": chapter,
        "topic": chapter,
        "difficulty": difficulty,
        "text": text,
        "ans": ans,
        "sol": sol,
        "rubric": rubric,
    }


def make_case(chapter: str, title: str, text: str, sub_questions: list, marks: int = 10, difficulty: str = "Moderate", rubric: str = "Structured marking per CISCE 2027 sub-parts.") -> dict:
    return {
        "chapter": chapter,
        "topic": chapter,
        "title": title,
        "marks": marks,
        "difficulty": difficulty,
        "text": text,
        "subQuestions": sub_questions,
        "rubric": rubric,
    }


def write_bank_js(filename: str, export_name: str, mcqs: list, vsa: list, case_studies: list):
    assert len(mcqs) >= 600, f"{export_name}: need >= 600 mcqs, got {len(mcqs)}"
    assert len(vsa) >= 120, f"{export_name}: need >= 120 vsa, got {len(vsa)}"
    assert len(case_studies) >= 240, f"{export_name}: need >= 240 caseStudies, got {len(case_studies)}"

    # Verify global uniqueness of normalized texts across all 960 items
    seen = set()
    for idx, q in enumerate(mcqs[:600]):
        n = norm_stem(q["text"])
        assert n not in seen, f"{export_name} duplicate MCQ at {idx}: {q['text'][:80]}"
        seen.add(n)
    for idx, q in enumerate(vsa[:120]):
        n = norm_stem(q["text"])
        assert n not in seen, f"{export_name} duplicate VSA at {idx}: {q['text'][:80]}"
        seen.add(n)
    for idx, q in enumerate(case_studies[:240]):
        n = norm_stem(q["text"])
        assert n not in seen, f"{export_name} duplicate Case at {idx}: {q['text'][:80]}"
        seen.add(n)

    bank = {
        "mcqs": mcqs[:600],
        "ars": [],
        "vsa": vsa[:120],
        "sa": vsa[:40],
        "la": [
            {
                "chapter": c["chapter"],
                "topic": c["topic"],
                "difficulty": c.get("difficulty", "Moderate"),
                "text": c["text"],
                "ans": " | ".join(sq.get("answer", "") for sq in c.get("subQuestions", [])),
                "sol": "\n".join(f"{sq.get('subId', '')} {sq.get('answer', '')}" for sq in c.get("subQuestions", [])),
                "rubric": c.get("rubric", "Structured CISCE marking scheme."),
            }
            for c in case_studies[:40]
        ],
        "caseStudies": case_studies[:240],
    }

    out_path = os.path.join(OUT_DIR, filename)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"// Auto-generated ICSE Class 10 (2027) Question Bank: {export_name}\n")
        f.write(f"export const {export_name} = ")
        json.dump(bank, f, ensure_ascii=False, indent=2)
        f.write(";\n")
    print(f"Wrote {filename}: mcqs={len(bank['mcqs'])}, vsa={len(bank['vsa'])}, caseStudies={len(bank['caseStudies'])}")
