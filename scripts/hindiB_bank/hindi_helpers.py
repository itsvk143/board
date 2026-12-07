"""
Helpers for CBSE Class 10 Hindi Course B (Code 085) Question Bank
Strictly aligned to NCERT Sparsh Part-2, Sanchayan Part-2, and 2026-27 CBSE Syllabus.
"""

CH_SPARSH_PADYA = "स्पर्श: पद्य खंड (कबीर की साखी, मीरा के पद, मैथिलीशरण गुप्त - मनुष्यता, पर्वत प्रदेश में पावस, तोप, कर चले हम फ़िदा, आत्मत्राण)"
CH_SPARSH_GADYA = "स्पर्श: गद्य खंड (बड़े भाई साहब, डायरी का एक पन्ना, तंतारा-वामीरो कथा, तीसरी कसम के शिल्पकार, अब कहाँ दूसरे के दुख से, पतझर में टूटी पत्तियाँ, कारतूस)"
CH_SANCHAYAN = "संचयन: पूरक पाठ्यपुस्तक (हरिहर काका, सपनों के-से दिन, टोपी शुक्ला)"
CH_PADBANDH = "व्यावहारिक व्याकरण: पदबंध (संज्ञा, सर्वनाम, विशेषण, क्रिया, क्रियाविशेषण पदबंध)"
CH_VAKYA = "व्यावहारिक व्याकरण: रचना के आधार पर वाक्य रूपांतरण"
CH_SAMAS = "व्यावहारिक व्याकरण: समास (समस्त पद एवं विग्रह)"
CH_MUHAVARE = "व्यावहारिक व्याकरण: मुहावरे (अर्थ व वाक्य प्रयोग)"
CH_LEKHAN = "रचनात्मक लेखन: अनुच्छेद, औपचारिक पत्र, सूचना लेखन, विज्ञापन व लघुकथा"
CH_APATHIT = "अपठित बोध: अपठित गद्यांश"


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
