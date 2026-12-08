"""Shared generator & verifier for ISC Class 12 (CISCE 2027) question banks."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "src", "data", "questionBanks", "isc12")


def norm_stem(text: str) -> str:
    t = re.sub(r"\*\*.*?\*\*", " ", text or "")
    t = re.sub(r"[^a-zA-Z0-9]+", " ", t).strip().lower()
    return t


def make_mcq(chapter: str, text: str, options: list, ans: str, sol: str, difficulty: str = "Moderate") -> dict:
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
        "rubric": "1 mark for the correct option.",
    }


def make_subj(chapter: str, text: str, ans: str, sol: str, marks_label: str = "2 marks", difficulty: str = "Moderate") -> dict:
    return {
        "chapter": chapter,
        "topic": chapter,
        "difficulty": difficulty,
        "text": text,
        "ans": ans,
        "sol": sol,
        "rubric": f"{marks_label} per CISCE ISC 2027 marking scheme.",
    }


def write_isc12_bank(filename: str, export_name: str, mcqs: list, vsa: list, sa: list, la: list):
    os.makedirs(OUT_DIR, exist_ok=True)
    assert len(mcqs) >= 560, f"{export_name}: need >= 560 mcqs, got {len(mcqs)}"
    assert len(vsa) >= 200, f"{export_name}: need >= 200 vsa, got {len(vsa)}"
    assert len(sa) >= 280, f"{export_name}: need >= 280 sa, got {len(sa)}"
    assert len(la) >= 120, f"{export_name}: need >= 120 la, got {len(la)}"

    seen = set()
    for pool_name, items in [("mcq", mcqs[:560]), ("vsa", vsa[:200]), ("sa", sa[:280]), ("la", la[:120])]:
        for idx, q in enumerate(items):
            n = norm_stem(q["text"])
            assert n not in seen, f"{export_name} duplicate {pool_name} at {idx}: {q['text'][:80]}"
            seen.add(n)

    bank = {
        "mcqs": mcqs[:560],
        "ars": [],
        "vsa": vsa[:200],
        "sa": sa[:280],
        "la": la[:120],
        "caseStudies": [],
    }

    out_path = os.path.join(OUT_DIR, filename)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"// Auto-generated ISC Class 12 (CISCE 2027) Question Bank: {export_name}\n")
        f.write(f"export const {export_name} = ")
        json.dump(bank, f, ensure_ascii=False, indent=2)
        f.write(";\n")
    print(f"Wrote isc12/{filename}: mcqs={len(bank['mcqs'])}, vsa={len(bank['vsa'])}, sa={len(bank['sa'])}, la={len(bank['la'])}")
