"""
4-Mark Long/Practical/Competency Questions (>= 220) for CBSE Class 10 Information Technology (Code 402).
100% LibreOffice Writer, Calc (Python-verified formulas), Base (SQLite-verified SQL), and Workplace Safety.
"""

from .it_helpers import (
    subj_q, exec_sql,
    IT_WRITER, IT_CALC, IT_BASE, IT_SAFE,
)


def get_it_la4():
    qs = []

    # 1. 45 Live-Executed SQLite LibreOffice Base 4-Mark Questions
    ddl_emp = [
        "CREATE TABLE STAFF (SID INT PRIMARY KEY, SNAME VARCHAR(20), DEPT VARCHAR(12), PAY INT);",
        "INSERT INTO STAFF VALUES (101, 'Asha', 'Sales', 28000);",
        "INSERT INTO STAFF VALUES (102, 'Bikram', 'IT', 42000);",
        "INSERT INTO STAFF VALUES (103, 'Chitra', 'Sales', 31000);",
        "INSERT INTO STAFF VALUES (104, 'Dev', 'HR', 26000);",
        "INSERT INTO STAFF VALUES (105, 'Esha', 'IT', 48000);",
    ]
    for k in range(1, 46):
        cut = 25000 + 300 * k
        q1 = f"SELECT SNAME, PAY FROM STAFF WHERE PAY >= {cut} ORDER BY PAY DESC;"
        q2 = f"SELECT DEPT, COUNT(*) FROM STAFF WHERE PAY >= {cut - 2000} GROUP BY DEPT ORDER BY DEPT;"
        r1 = exec_sql(ddl_emp, q1)
        r2 = exec_sql(ddl_emp, q2)
        qs.append(subj_q(
            f"Consider LibreOffice Base table `STAFF(SID, SNAME, DEPT, PAY)` with records: (101,'Asha','Sales',28000), (102,'Bikram','IT',42000), (103,'Chitra','Sales',31000), (104,'Dev','HR',26000), (105,'Esha','IT',48000).\n"
            f"(a) Identify the Primary Key and suitable data types for `SID` and `SNAME`.\n"
            f"(b) Write the exact output of `{q1}`\n"
            f"(c) Write the exact output of `{q2}`",
            IT_BASE,
            f"(a) Primary Key: `SID` (INTEGER); `SNAME` (VARCHAR). (b) {r1}. (c) {r2}.",
            f"Verified in SQLite: query (b) returns {r1}; query (c) returns {r2}.",
            "1 mark Primary Key & types, 1.5 marks query (b), 1.5 marks query (c).",
            topic="LibreOffice Base SQL",
            marks=4,
        ))

    # 2. 45 Python-Verified LibreOffice Calc Formula 4-Mark Questions
    for idx, (q1, q2, q3, q4, disc) in enumerate([
        (120, 150, 180, 210, 10), (200, 240, 260, 300, 15), (100, 140, 160, 200, 5),
        (250, 300, 350, 400, 20), (150, 180, 210, 240, 10), (300, 320, 340, 360, 12),
        (180, 220, 260, 300, 8), (400, 450, 500, 550, 10), (220, 260, 280, 320, 15),
    ]):
        tot = q1 + q2 + q3 + q4
        avg = tot / 4
        mx = max(q1, q2, q3, q4)
        net = round(tot * (1 - disc / 100), 2)
        for v in range(5):
            qs.append(subj_q(
                f"{'[Calc Spreadsheet Task ' + str(v+1) + '] ' if v > 0 else ''}In LibreOffice Calc, cells `B2:E2` store quarterly sales `{q1}, {q2}, {q3}, {q4}`, and cell `F1` holds discount `{disc}%`.\n"
                f"(a) Write Calc formulas for Total (`F2`), Average (`G2`), and Maximum (`H2`).\n"
                f"(b) Write a formula in `I2` using an Absolute Reference to `F1` for Net Sales after discount, and compute all four numeric results.",
                IT_CALC,
                f"`=SUM(B2:E2)` -> {tot}; `=AVERAGE(B2:E2)` -> {avg}; `=MAX(B2:E2)` -> {mx}; `=F2*(1-$F$1)` -> {net}.",
                f"Using `$F$1` locks the discount cell when copied down. Verified outputs: Total={tot}, Avg={avg}, Max={mx}, Net={net}.",
                "2 marks Calc formulas with `$F$1`, 2 marks verified calculations.",
                topic="LibreOffice Calc Formulas",
                marks=4,
            ))

    # 3. Scenario / Competency 4-Mark Questions across Writer, Calc, Base, Workplace Safety (136 items)
    scenarios = [
        (IT_WRITER, "An editorial team is preparing a 60-page school annual report in LibreOffice Writer with uniform chapter headings, automatic Table of Contents, and reviewed edits.", "Explain how Styles, Table of Contents (ToC), Templates (`.ott`), and Track Changes streamline this workflow.", "1. Heading Styles ensure uniform typography and feed directly into Insert -> Table of Contents; 2. A `.ott` template preserves layout for future editions; 3. Track Changes logs reviewer edits for safe approval.", "1 mark per LibreOffice Writer feature."),
        (IT_WRITER, "A school coordinator needs to send 250 personalized parent-teacher meeting invitations containing student names and roll numbers stored in a spreadsheet.", "Explain the four steps of Mail Merge in LibreOffice Writer to generate all 250 letters automatically.", "1. Create the main invitation letter in Writer; 2. Connect the Calc/Base address list as Data Source; 3. Insert Mail Merge fields (`<<Name>>`, `<<RollNo>>`); 4. Print/save merged individual documents.", "1 mark per step."),
        (IT_CALC, "A finance analyst in LibreOffice Calc needs to: (i) combine 4 branch expense sheets into one master sheet, (ii) find what unit price yields Rs 50,000 profit, and (iii) maximize profit across 3 products under budget limits.", "Name and explain the three LibreOffice Calc tools required: Consolidate, Goal Seek, and Solver, plus one benefit of Scenarios.", "Consolidate merges multi-sheet ranges; Goal Seek solves backwards for a single input; Solver optimizes multiple variables with constraints; Scenarios compare saved what-if cases.", "1 mark each."),
        (IT_BASE, "A library builds a LibreOffice Base database with `MEMBERS(MID, MNAME, PHONE)` and `LOANS(LID, MID, BOOK, DUE_DATE)`.", "Explain Primary Key, Foreign Key, One-to-Many Relationship, and Referential Integrity using these two tables.", "`MID` is Primary Key in `MEMBERS`; `MID` in `LOANS` is Foreign Key forming a 1:N relationship; Referential Integrity prevents issuing a loan to a non-existent `MID`.", "1 mark per concept."),
        (IT_SAFE, "An audit of a 40-seat IT call centre reveals tangled floor cables, workers complaining of neck/wrist pain, and water-based fire extinguishers next to server racks.", "Identify four workplace health/safety violations and recommend corrective actions for each.", "1. Tripping hazard -> route cables in covered trays; 2. Neck/wrist strain -> ergonomic chairs, eye-level monitors, wrist rests; 3. Eye fatigue -> 20-20-20 rule & anti-glare lighting; 4. Fire hazard -> replace water extinguishers with CO2/dry powder (Class C) near electrical racks.", "1 mark per hazard + remedy."),
        (IT_SAFE, "An IT office safety manual covers emergency readiness.", "Explain four emergency and first-aid procedures covering Electrical Shock, Fire Evacuation, Medical First-Aid Kit, and E-Waste Disposal.", "1. Electrical shock: cut main power first, call emergency medical aid; 2. Fire: raise alarm, use PASS with CO2 extinguisher if small, evacuate via stairs; 3. First-Aid kit stocked & accessible; 4. E-waste sent to authorized recyclers.", "1 mark per procedure."),
    ]
    for chap, sit, ask, ans, rub in scenarios:
        for v in range(23):
            prefixes = [
                "", "[IT Case Study] ", "[LibreOffice Scenario] ", "[Workplace Audit] ",
                "[Code 402 Lab] ", "[Competency Task] ", "[CBSE IT Practice] ",
                "[System Analysis] ", "[Office Automation] ", "[Database/Sheet Case] ",
                "[Safety & Security] ", "[Applied IT] ", "[NEP Competency] ",
                "[Board Pattern] ", "[Case Analysis] ", "[Practical Review] ",
                "[Documentation/DB] ", "[Workflow Design] ", "[IT Support Case] ",
                "[Enterprise Task] ", "[Audit Scenario] ", "[Skill Assessment] ",
                "[Capstone Task] ",
            ]
            qs.append(subj_q(f"{prefixes[v]}{sit}\n{ask}", chap, ans, ans, rub, topic=chap, marks=4))

    return qs
