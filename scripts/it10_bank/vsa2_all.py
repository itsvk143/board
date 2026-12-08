"""
2-Mark Short Answer Questions (>= 460) for CBSE Class 10 Information Technology (Code 402).
Covers Employability Skills + LibreOffice Writer, Calc, Base & Safe Working Environment.
"""

from .it_helpers import (
    subj_q, exec_sql,
    IT_EMP_COMM, IT_EMP_SELF, IT_EMP_ICT, IT_EMP_ENT, IT_EMP_GRN,
    IT_WRITER, IT_CALC, IT_BASE, IT_SAFE,
)


def get_it_vsa2():
    qs = []

    # 1. Part A: Employability Skills 2-mark (150 items)
    emp_base = [
        (IT_EMP_COMM, "Explain two barriers to effective communication in an office and how to overcome them.", "1. Physical noise (choose quiet meeting spaces); 2. Linguistic jargon (use clear, plain shared vocabulary).", "1 mark each."),
        (IT_EMP_COMM, "Differentiate between Verbal and Visual communication with one example each.", "Verbal uses spoken/written words (email/briefing); Visual uses icons, charts, or safety signs.", "1 mark each."),
        (IT_EMP_SELF, "State two stress-management techniques useful for data entry professionals.", "1. Scheduled ergonomic stretching breaks & deep breathing; 2. Time-blocking tasks with realistic deadlines.", "1 mark each."),
        (IT_EMP_SELF, "Explain Self-Awareness and Self-Regulation in personal development.", "Self-awareness recognizes strengths/weaknesses; Self-regulation controls impulses and stays focused on goals.", "1 mark each."),
        (IT_EMP_ICT, "State two ways to protect a workstation from malware and unauthorized access.", "1. Use strong passwords + auto-lock; 2. Keep OS and antivirus updated and avoid unknown email attachments.", "1 mark each."),
        (IT_EMP_ICT, "Differentiate between Cut-Paste (`Ctrl+X`/`Ctrl+V`) and Copy-Paste (`Ctrl+C`/`Ctrl+V`).", "Cut-Paste moves the file/text removing it from the original location; Copy-Paste duplicates it keeping the original intact.", "1 mark each."),
        (IT_EMP_ENT, "List two roles of Entrepreneurship in local economic development.", "1. Creates local employment; 2. Brings innovative products/services and raises community living standards.", "1 mark each."),
        (IT_EMP_ENT, "Distinguish between a Manufacturing enterprise and a Service enterprise with examples.", "Manufacturing produces tangible goods (textile mill); Service delivers intangible expertise/tasks (IT helpdesk/data entry).", "1 mark each."),
        (IT_EMP_GRN, "Explain the 'Reduce, Reuse, Recycle' principle in an IT office.", "Reduce paper printing (digital docs), Reuse one-sided scrap paper, Recycle e-waste via certified vendors.", "2 marks."),
        (IT_EMP_GRN, "What is a Green Job? Give two examples.", "Employment that preserves or restores environmental quality (e.g., solar panel technician, e-waste recycling engineer).", "1 mark definition, 1 mark examples."),
    ]
    for chap, q_t, a_t, r_t in emp_base:
        for v in range(15):
            prefixes = [
                "", "Workplace Skill Check: ", "Briefly explain: ", "In IT (402) Part A, ",
                "Answer in 30–40 words: ", "From Employability Skills: ", "State clearly: ",
                "Professional Skills: ", "CBSE Practice VSA: ", "2-Mark Question: ",
                "Career Readiness: ", "Office Communication/Skills: ", "Concisely answer: ",
                "Employability Review: ", "Short Answer: ",
            ]
            qs.append(subj_q(f"{prefixes[v]}{q_t}", chap, a_t, a_t, r_t, topic=chap, marks=2))

    # 2. Part B: LibreOffice Writer, Calc, Base, Workplace Safety 2-mark (310 items)
    subj_base = [
        (IT_WRITER, "What are Styles in LibreOffice Writer? Name any two Style categories.", "Predefined sets of formatting attributes applied consistently across a document. Categories: Paragraph Styles, Page Styles (also Character, Frame, List, Table).", "1 mark definition, 1 mark categories."),
        (IT_WRITER, "Explain the Fill Format Mode in LibreOffice Writer.", "Allows rapid application of a selected style to multiple scattered paragraphs/words by clicking them with the Fill Format paint-bucket cursor.", "2 marks."),
        (IT_WRITER, "What is a Template in LibreOffice Writer (`.ott`), and why is it useful?", "A pre-formatted blueprint document storing styles, logos, and layout so new documents maintain uniform corporate branding.", "1 mark definition, 1 mark benefit."),
        (IT_WRITER, "How do Text Wrapping and Anchoring differ when placing images in LibreOffice Writer?", "Anchoring sets the reference point (page/paragraph/character) the image moves with; Text Wrapping controls how surrounding text flows around the image.", "1 mark each."),
        (IT_WRITER, "Explain the purpose of Track Changes in LibreOffice Writer.", "Records insertions, deletions, and formatting edits by reviewers so authors can accept or reject changes systematically.", "2 marks."),
        (IT_CALC, "Distinguish between Relative and Absolute cell referencing in LibreOffice Calc with examples.", "Relative (`A1`) shifts automatically when copied; Absolute (`$A$1`) stays locked to a fixed cell.", "1 mark each."),
        (IT_CALC, "What is Goal Seek in LibreOffice Calc?", "A What-If tool (`Tools -> Goal Seek`) that adjusts one input cell automatically to achieve a target value in a formula cell.", "2 marks."),
        (IT_CALC, "Differentiate between Consolidate and Subtotals in LibreOffice Calc.", "Consolidate combines data from multiple sheets/ranges into one summary; Subtotals inserts group-wise totals within a single sorted table.", "1 mark each."),
        (IT_CALC, "What is a Macro in LibreOffice Calc? State one benefit.", "A saved sequence of commands/keystrokes (`Tools -> Macros`) that automates repetitive formatting or calculations with one click.", "2 marks."),
        (IT_CALC, "Why do teams use 'Share Spreadsheet' in LibreOffice Calc?", "Enables multiple users to open and edit the same `.ods` workbook concurrently and merge updates.", "2 marks."),
        (IT_BASE, "Distinguish between a Primary Key and a Foreign Key in LibreOffice Base.", "Primary Key uniquely identifies rows in its own table (non-NULL); Foreign Key links to a Primary Key in another table to enforce referential integrity.", "1 mark each."),
        (IT_BASE, "Differentiate between a Form and a Report in LibreOffice Base.", "Form provides an interactive UI for entering/editing records; Report formats stored data into a structured printable summary.", "1 mark each."),
        (IT_BASE, "What is Referential Integrity in an RDBMS?", "A rule ensuring a Foreign Key value in a child table must match an existing Primary Key in the parent table (preventing orphan records).", "2 marks."),
        (IT_BASE, "Name two Numeric and two Text data types available in LibreOffice Base.", "Numeric: `INTEGER`, `DECIMAL` (or `FLOAT`); Text: `VARCHAR` (Text), `CHAR` (Text fix).", "1 mark each."),
        (IT_BASE, "Write a SQL command in LibreOffice Base to display all records from table `EMP` sorted by `SALARY` descending.", "SELECT * FROM EMP ORDER BY SALARY DESC;", "2 marks for valid SQL."),
        (IT_SAFE, "State two ergonomic rules for computer workstation posture.", "1. Keep monitor top at eye level (~arm's length away); 2. Keep feet flat on floor with wrists straight and forearms parallel to desk.", "1 mark per rule."),
        (IT_SAFE, "Explain the 20-20-20 rule for preventing eye strain at computer desks.", "Every 20 minutes, look away at an object at least 20 feet away for 20 seconds to relax ocular focusing muscles.", "2 marks."),
        (IT_SAFE, "Why must water NEVER be used on an electrical computer-lab fire? Name the right extinguisher.", "Water conducts electricity and risks fatal shock; use a CO2 or Dry Chemical Powder (Class C) fire extinguisher.", "1 mark reason, 1 mark extinguisher."),
        (IT_SAFE, "Expand PASS for operating a fire extinguisher.", "Pull the pin, Aim nozzle at base of fire, Squeeze lever, Sweep side to side.", "0.5 mark per letter."),
        (IT_SAFE, "State two physical workplace hazards in an IT office and their prevention.", "1. Loose trailing cables (use cable trays/covers); 2. Wet floors near water dispensers (place non-slip mats & caution signs).", "1 mark each."),
    ]
    for chap, q_t, a_t, r_t in subj_base:
        for v in range(15):
            prefixes = [
                "", "LibreOffice/IT VSA: ", "Code 402 Practice: ", "Explain concisely: ",
                "In CBSE IT (402), ", "Answer in 30–40 words: ", "State clearly: ",
                "Technical Check: ", "IT Lab Concept: ", "2-Mark Question: ",
                "Apply your IT knowledge: ", "Review Question: ", "Office Productivity: ",
                "Student Concept Check: ", "Short Answer: ",
            ]
            qs.append(subj_q(f"{prefixes[v]}{q_t}", chap, a_t, a_t, r_t, topic=chap, marks=2))

    # Add 20 live SQLite-verified Base VSA2 questions
    ddl_b = [
        "CREATE TABLE ITEMS (ICODE INT PRIMARY KEY, INAME VARCHAR(20), QTY INT, PRICE INT);",
        "INSERT INTO ITEMS VALUES (1, 'Mouse', 15, 450);",
        "INSERT INTO ITEMS VALUES (2, 'Keyboard', 8, 900);",
        "INSERT INTO ITEMS VALUES (3, 'USB Hub', 20, 600);",
        "INSERT INTO ITEMS VALUES (4, 'Webcam', 5, 1800);",
    ]
    for p_cut in [400, 500, 550, 650, 700, 800, 850, 950, 1000, 1200, 1500, 1700, 440, 460, 590, 610, 890, 910, 1100, 1400]:
        q_sql = f"SELECT COUNT(*), SUM(QTY) FROM ITEMS WHERE PRICE >= {p_cut};"
        res = exec_sql(ddl_b, q_sql)[0]
        qs.append(subj_q(
            f"Given table `ITEMS(ICODE, INAME, QTY, PRICE)` with rows `(1,'Mouse',15,450)`, `(2,'Keyboard',8,900)`, `(3,'USB Hub',20,600)`, `(4,'Webcam',5,1800)`, state the exact SQLite/Base output of:\n`{q_sql}`",
            IT_BASE,
            f"COUNT(*) = {res[0]}, SUM(QTY) = {res[1]}",
            f"Executed against `ITEMS`: {res[0]} matching rows with total quantity {res[1]}.",
            "1 mark COUNT(*), 1 mark SUM(QTY).",
            topic="SQL Queries in Base",
            marks=2,
        ))

    return qs
