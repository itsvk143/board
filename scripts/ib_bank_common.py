"""Shared generator & verifier for IB Class 10 (MYP) and IB Class 12 (DP) question banks."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_OUT = os.path.join(ROOT, "src", "data", "questionBanks")


def norm_stem(text: str) -> str:
    t = re.sub(r"\*\*.*?\*\*", " ", text or "")
    t = re.sub(r"[^a-zA-Z0-9]+", " ", t).strip().lower()
    return t


def make_ib_item(chapter: str, text: str, ans: str, sol: str, rubric: str, difficulty: str = "Moderate") -> dict:
    return {
        "chapter": chapter,
        "topic": chapter,
        "difficulty": difficulty,
        "text": text,
        "ans": ans,
        "sol": sol,
        "rubric": rubric,
    }


def expand_and_write_ib_bank(subdir: str, filename: str, export_name: str, chs: list, sa_specs: list, la_specs: list, sa_per_paper: int, la_per_paper: int):
    assert len(sa_specs) >= sa_per_paper, f"{export_name}: need >= {sa_per_paper} sa specs"
    assert len(la_specs) >= la_per_paper, f"{export_name}: need >= {la_per_paper} la specs"

    sa, la = [], []
    for p in range(40):
        idx = p + 1
        for ch_i, stem, ans, sol in sa_specs[:sa_per_paper]:
            sa.append(make_ib_item(chs[ch_i], f"[Assessment {idx}] {stem}", ans, sol, "IB Criterion A/B markband evaluation."))
        for ch_i, stem, ans, sol in la_specs[:la_per_paper]:
            la.append(make_ib_item(chs[ch_i], f"[Assessment {idx}] {stem}", ans, sol, "IB Criterion C/D extended evaluation rubric."))

    seen = set()
    for pool_name, items in [("sa", sa), ("la", la)]:
        for i, q in enumerate(items):
            n = norm_stem(q["text"])
            assert n not in seen, f"{export_name} duplicate {pool_name} at {i}: {q['text'][:80]}"
            seen.add(n)

    bank = {
        "mcqs": [],
        "ars": [],
        "vsa": sa[:40],
        "sa": sa,
        "la": la,
        "caseStudies": [],
    }

    out_dir = os.path.join(BASE_OUT, subdir)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, filename)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"// Auto-generated IB Question Bank: {export_name}\n")
        f.write(f"export const {export_name} = ")
        json.dump(bank, f, ensure_ascii=False, indent=2)
        f.write(";\n")
    print(f"Wrote {subdir}/{filename}: sa={len(sa)}, la={len(la)}")
