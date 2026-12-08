"""
Helpers for CBSE Class 10 Computer Applications (Code 165) 2026-27 Question Bank.
Covers ONLY Unit 1 Networking (15M), Unit 2 HTML & CSS (25M), Unit 3 Cyber Ethics (10M).
Validates HTML5 tag nesting and structure via Python html.parser.
"""

from html.parser import HTMLParser

CA_NET = "Networking"
CA_HTML = "HTML and CSS"
CA_ETH = "Cyber Ethics"


class _TagValidator(HTMLParser):
    VOID_TAGS = {"br", "hr", "img", "input", "meta", "link", "source"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t not in self.VOID_TAGS:
            self.stack.append(t)

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in self.VOID_TAGS:
            return
        if not self.stack:
            self.errors.append(f"Unexpected closing </{t}>")
        elif self.stack[-1] != t:
            self.errors.append(f"Mismatched closing </{t}> expected </{self.stack[-1]}>")
        else:
            self.stack.pop()


def validate_html(html_str: str):
    p = _TagValidator()
    p.feed(html_str)
    p.close()
    assert not p.errors and not p.stack, f"Invalid HTML: errors={p.errors}, unclosed={p.stack}\n{html_str}"
    return html_str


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
        "marks": 4,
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
