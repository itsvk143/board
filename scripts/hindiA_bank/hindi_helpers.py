"""
Helpers for CBSE Class 10 Hindi Course A (Code 002) Question Bank
Strictly aligned to NCERT Kshitij Part-2, Kritika Part-2, and 2026-27 CBSE Syllabus.
"""

CH_KSHITIJ_KAVYA = "क्षितिज: काव्य खंड (सूरदास के पद, तुलसीदास, जयशंकर प्रसाद, निराला, नागार्जुन, मंगलेश डबराल)"
CH_KSHITIJ_GADYA = "क्षितिज: गद्य खंड (नेताजी का चश्मा, बालगोबिन भगत, लखनवी अंदाज़, एक कहानी यह भी, नौबतखाने में इबादत, संस्कृति)"
CH_KRITIKA = "कृतिका: पूरक पाठ्यपुस्तक (माता का अँचल, साना-साना हाथ जोड़ि, मैं क्यों लिखता हूँ)"
CH_VAKYA = "व्यावहारिक व्याकरण: रचना के आधार पर वाक्य भेद व रूपांतरण"
CH_VACHYA = "व्यावहारिक व्याकरण: वाच्य (कर्तृवाच्य, कर्मवाच्य, भाववाच्य)"
CH_PAD = "व्यावहारिक व्याकरण: पद-परिचय एवं व्याकरणिक इकाइयाँ"
CH_ALANKAR = "व्यावहारिक व्याकरण: अलंकार (उपमा, रूपक, उत्प्रेक्षा, अतिशयोक्ति, मानवीकरण)"
CH_LEKHAN = "रचनात्मक लेखन: अनुच्छेद, पत्र लेखन, ई-मेल, स्ववृत्त व संदेश लेखन"
CH_APATHIT = "अपठित बोध: अपठित गद्यांश एवं काव्यांश"


def mcq(text, chapter, opts, ans_idx, sol, rubric="सही विकल्प के लिए 1 अंक निर्धारित है।", topic=None, difficulty="Medium"):
    labels = ["(A)", "(B)", "(C)", "(D)"]
    formatted = [f"{labels[i]} {opts[i]}" for i in range(4)]
    assert len(set(opts)) == 4, f"Duplicate MCQ options in: {text}"
    return {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": difficulty,
        "options": formatted,
        "ans": formatted[ans_idx],
        "sol": sol,
        "rubric": rubric,
    }


def ar(a_text, r_text, chapter, ans_idx, sol, topic=None, difficulty="Medium"):
    opts = [
        "(A) अभिकथन (A) और कारण (R) दोनों सही हैं तथा कारण (R), अभिकथन (A) की सही व्याख्या करता है।",
        "(B) अभिकथन (A) और कारण (R) दोनों सही हैं, परंतु कारण (R), अभिकथन (A) की सही व्याख्या नहीं करता है।",
        "(C) अभिकथन (A) सही है, परंतु कारण (R) गलत है।",
        "(D) अभिकथन (A) गलत है, परंतु कारण (R) सही है।",
    ]
    return {
        "text": f"**अभिकथन (A):** {a_text}\n**कारण (R):** {r_text}",
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": difficulty,
        "options": opts,
        "ans": opts[ans_idx],
        "sol": sol,
        "rubric": "सही अभिकथन-कारण चयन के लिए 1 अंक।",
    }


def subj_q(text, chapter, ans, sol, rubric, topic=None, difficulty="Medium"):
    return {
        "text": text,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": difficulty,
        "ans": ans,
        "sol": sol,
        "rubric": rubric,
    }


def case_q(title, chapter, passage, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic=None, difficulty="Medium"):
    full_text = (
        f"**{title}**\n\n{passage}\n\n"
        f"**उप-प्रश्न:**\n"
        f"(i) {q1} [1 अंक]\n"
        f"(ii) {q2} [1 अंक]\n"
        f"(iii) {q3} [2 अंक]"
    )
    return {
        "title": title,
        "chapter": chapter,
        "topic": topic or chapter,
        "difficulty": difficulty,
        "text": full_text,
        "ans": f"(i) {a1} (ii) {a2} (iii) {a3}",
        "sol": f"(i) {s1}\n(ii) {s2}\n(iii) {s3}",
        "rubric": "उप-प्रश्न (i) के लिए 1 अंक, (ii) के लिए 1 अंक तथा (iii) के लिए 2 अंक।",
        "subQuestions": [
            {"label": "(i)", "questionText": q1, "marks": 1, "correctAnswer": a1, "solution": s1},
            {"label": "(ii)", "questionText": q2, "marks": 1, "correctAnswer": a2, "solution": s2},
            {"label": "(iii)", "questionText": q3, "marks": 2, "correctAnswer": a3, "solution": s3},
        ],
    }
