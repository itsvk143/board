"""Case-Based (4-mark) questions for CBSE Class 12 CS (083) — ~170 items (Network Topology + SQL/File/Python)."""

from .cs_helpers import CS_NET, CS_DB, CS_PY, exec_py, exec_sql, case_q


def get_case_studies():
    items = []

    # 1. 45 Network Topology / Cable / Device / Protocol Case Studies (classic CBSE CS 4-mark Q!)
    orgs = [
        ("Apex University Campus, Pune", "Admin", "Academic", "Library", "Hostel", 80, 35, 25, 20, 60, 140, 90, "Delhi"),
        ("TechNova Software Park, Bengaluru", "HR", "Engineering", "Finance", "Testing", 40, 120, 30, 55, 75, 180, 95, "Mumbai"),
        ("MediCare Hospital Complex, Chennai", "Reception", "Diagnostics", "Pharmacy", "ICU", 30, 50, 20, 45, 55, 130, 85, "Hyderabad"),
        ("GreenField Agro Research, Ludhiana", "Admin", "BioLab", "SeedBank", "Training", 25, 45, 15, 30, 65, 150, 70, "Chandigarh"),
        ("SkyLine Logistics Hub, Ahmedabad", "Dispatch", "Accounts", "Warehouse", "IT", 50, 20, 35, 40, 85, 210, 110, "Surat"),
        ("Surya Publishing House, Jaipur", "Editorial", "Printing", "Sales", "Design", 45, 60, 30, 25, 50, 120, 80, "New Delhi"),
        ("Oceanic Maritime Academy, Kochi", "Command", "Simulators", "Library", "Mess", 35, 70, 25, 15, 90, 175, 65, "Visakhapatnam"),
        ("Himalayan Pharma Ltd., Baddi", "Admin", "R&D", "Packaging", "QC", 30, 65, 40, 35, 70, 160, 95, "Delhi"),
        ("Bharat FinTech Centre, Noida", "Ops", "Analytics", "Security", "Support", 60, 95, 40, 50, 45, 115, 75, "Mumbai"),
        ("Vidya Sagar School Complex, Bhopal", "Principal", "SeniorWing", "Labs", "Sports", 20, 80, 45, 15, 80, 190, 60, "Indore"),
        ("Indus Textiles Mill, Surat", "Office", "Spinning", "Weaving", "Export", 35, 55, 50, 25, 95, 220, 85, "Ahmedabad"),
        ("Metro Rail Control, Nagpur", "Control", "Signalling", "Depot", "Ticketing", 45, 75, 30, 40, 60, 135, 90, "Pune"),
        ("Narmada Hydro Power, Jabalpur", "Admin", "Turbine", "Substation", "Security", 30, 40, 25, 20, 110, 240, 95, "Bhopal"),
        ("Kaveri Dairy Co-op, Mysuru", "Accounts", "Processing", "ColdStore", "Dispatch", 25, 50, 20, 30, 75, 145, 80, "Bengaluru"),
        ("Eastern Port Authority, Kolkata", "Customs", "Cargo", "ITCell", "Harbour", 55, 65, 45, 30, 85, 165, 105, "Bhubaneswar"),
    ]
    # 15 orgs × 3 scenario variants = 45 unique Network case studies!
    for round_i in range(3):
        for idx, (org, b1, b2, b3, b4, c1, c2, c3, c4, d12, d23, d34, remote) in enumerate(orgs, 1):
            max_comp_block = b2 if c2 >= max(c1, c3, c4) else (b1 if c1 >= max(c3, c4) else b3)
            max_c = max(c1, c2, c3, c4)
            # Add round offset to distances
            d12_r = d12 + round_i * 15
            d23_r = d23 + round_i * 20
            d34_r = d34 + round_i * 10
            needs_rep = []
            if d12_r > 100:
                needs_rep.append(f"{b1}–{b2} ({d12_r} m)")
            if d23_r > 100:
                needs_rep.append(f"{b2}–{b3} ({d23_r} m)")
            if d34_r > 100:
                needs_rep.append(f"{b3}–{b4} ({d34_r} m)")
            rep_ans = f"Yes, between {', '.join(needs_rep)} because distance > 100 m." if needs_rep else "No repeater needed (all spans <= 100 m)."
            proto_q = ["video conferencing / voice calls across blocks", "secure web portal access for employees", "sending automated email alerts"][round_i]
            proto_a = ["VoIP", "HTTPS", "SMTP"][round_i]

            passage = (
                f"**{org} (Network Design Case #{round_i*15 + idx})**\n"
                f"{org} is setting up its campus network across four blocks: {b1} ({c1} computers), {b2} ({c2} computers), "
                f"{b3} ({c3} computers), and {b4} ({c4} computers). Inter-block distances: {b1}–{b2} = {d12_r} m, "
                f"{b2}–{b3} = {d23_r} m, {b3}–{b4} = {d34_r} m. A regional office is located in {remote} (~900 km away)."
            )
            items.append(case_q(
                f"Network Architecture Plan — {org} (Set {round_i+1})", CS_NET, passage,
                f"Which block should house the main server? Justify.", f"{max_comp_block} (houses the maximum number of computers: {max_c}, following the 80-20 traffic rule).", "Server placement minimises inter-block backbone traffic.",
                f"Suggest the best wired medium for high-speed campus LAN and state whether a repeater is required.", f"Twisted pair (Cat6) / Optical fibre for backbone. Repeater status: {rep_ans}", "Cat6 attenuates beyond ~100 m.",
                f"Name the networking device to connect computers inside each block, and identify the protocol needed for {proto_q}.",
                f"Switch (unicast MAC forwarding inside each block) and {proto_a} (for {proto_q}); WAN link connects to {remote}.",
                "Switch + application protocol."
            ))

    # 2. 33 Live-Executed SQLite School Database Case Studies + 32 Employee Payroll Database Case Studies
    ddl_base = [
        "CREATE TABLE STU (ADMNO INT PRIMARY KEY, NAME VARCHAR(20), STREAM VARCHAR(12), FEES INT, GRADE CHAR(1));",
        "INSERT INTO STU VALUES (101, 'Aarav', 'Science', 4500, 'A');",
        "INSERT INTO STU VALUES (102, 'Bhavna', 'Commerce', 3800, 'B');",
        "INSERT INTO STU VALUES (103, 'Chirag', 'Science', 4500, 'A');",
        "INSERT INTO STU VALUES (104, 'Divya', 'Humanities', 3200, NULL);",
        "INSERT INTO STU VALUES (105, 'Eshan', 'Commerce', 3800, 'A');",
        "INSERT INTO STU VALUES (106, 'Farah', 'Science', 5000, 'B');",
    ]
    for k in range(1, 34):
        fee_cut = 3500 + 30 * k
        q1 = f"SELECT COUNT(*) FROM STU WHERE FEES >= {fee_cut};"
        q2 = "SELECT COUNT(GRADE) FROM STU;"
        q3a = f"SELECT STREAM, AVG(FEES) FROM STU WHERE FEES >= {fee_cut - 500} GROUP BY STREAM ORDER BY STREAM;"
        r1 = exec_sql(ddl_base, q1)[0][0]
        r2 = exec_sql(ddl_base, q2)[0][0]
        r3 = exec_sql(ddl_base, q3a)
        passage = (
            f"**School Database Analysis (Case #{k}):**\n"
            f"Table `STU(ADMNO, NAME, STREAM, FEES, GRADE)` stores: (101,'Aarav','Science',4500,'A'), (102,'Bhavna','Commerce',3800,'B'), "
            f"(103,'Chirag','Science',4500,'A'), (104,'Divya','Humanities',3200,NULL), (105,'Eshan','Commerce',3800,'A'), (106,'Farah','Science',5000,'B')."
        )
        items.append(case_q(
            f"Relational Database & SQL Case Study #{k}", CS_DB, passage,
            f"What is the output of `{q1}`?", str(r1), f"SQLite count = {r1}.",
            f"What is the output of `{q2}` and why?", f"{r2} (because `COUNT(GRADE)` ignores the NULL value in row 104).", "Aggregate NULL-handling.",
            f"Write the output of `{q3a}` and state the degree and cardinality of table `STU`.",
            f"Output: {r3}; Degree = 5 (columns), Cardinality = 6 (rows).",
            "Verified in SQLite."
        ))

    ddl_emp = [
        "CREATE TABLE EMP (ECODE INT PRIMARY KEY, ENAME VARCHAR(20), DEPT VARCHAR(12), SALARY INT, BONUS INT);",
        "INSERT INTO EMP VALUES (201, 'Karan', 'IT', 62000, 5000);",
        "INSERT INTO EMP VALUES (202, 'Meera', 'HR', 48000, NULL);",
        "INSERT INTO EMP VALUES (203, 'Nikhil', 'IT', 71000, 6000);",
        "INSERT INTO EMP VALUES (204, 'Pooja', 'Sales', 54000, 4000);",
        "INSERT INTO EMP VALUES (205, 'Rohan', 'HR', 51000, 3000);",
    ]
    for k in range(1, 33):
        sal_cut = 47000 + 500 * k
        q1 = f"SELECT COUNT(*) FROM EMP WHERE SALARY >= {sal_cut};"
        q2 = "SELECT COUNT(BONUS) FROM EMP;"
        q3a = f"SELECT DEPT, MAX(SALARY) FROM EMP WHERE SALARY >= {sal_cut - 3000} GROUP BY DEPT ORDER BY DEPT;"
        r1 = exec_sql(ddl_emp, q1)[0][0]
        r2 = exec_sql(ddl_emp, q2)[0][0]
        r3 = exec_sql(ddl_emp, q3a)
        passage = (
            f"**Corporate Payroll Query Lab (Set #{k}):**\n"
            f"Relation `EMP(ECODE, ENAME, DEPT, SALARY, BONUS)` holds: (201,'Karan','IT',62000,5000), (202,'Meera','HR',48000,NULL), "
            f"(203,'Nikhil','IT',71000,6000), (204,'Pooja','Sales',54000,4000), (205,'Rohan','HR',51000,3000)."
        )
        items.append(case_q(
            f"Enterprise SQL Payroll Case #{k}", CS_DB, passage,
            f"Evaluate `{q1}`.", str(r1), f"SQLite returned {r1}.",
            f"Evaluate `{q2}` and explain why row 202 is excluded.", f"{r2} (`COUNT(column)` skips NULL bonus of Meera).", "SQL NULL semantics.",
            f"Show the result of `{q3a}` and identify the Primary Key of `EMP`.",
            f"Output: {r3}; Primary Key = `ECODE` (unique, non-NULL).",
            "Verified in SQLite."
        ))

    # 3. 30 Live-Executed Python CSV Cases + 30 Binary Pickle File Handling Cases
    for k in range(1, 31):
        threshold = 50 + k
        code_sim = (
            f"records = [['R01', 'Asha', {45 + k}], ['R02', 'Bala', {65 + k}], ['R03', 'Cyrus', {80 + k}]]\n"
            f"passed = [r[1] for r in records if r[2] >= {threshold}]\n"
            f"print(passed, len(passed))"
        )
        out_sim = exec_py(code_sim)
        passage = (
            f"**CSV & File Processing Scenario #{k}:**\n"
            f"A teacher maintains student scores in `'MARKS.CSV'` with rows `['R01','Asha',{45+k}]`, `['R02','Bala',{65+k}]`, `['R03','Cyrus',{80+k}]` (pass mark = {threshold})."
        )
        items.append(case_q(
            f"CSV & Exception-Safe File Processing Case #{k}", CS_PY, passage,
            "Which module and function reads rows from `'MARKS.CSV'` as lists of strings?", "`csv` module and `csv.reader(file)`.", "Standard CSV reading.",
            "Why must `row[2]` be converted with `int(row[2])` before comparing with " + str(threshold) + "?", "Because `csv.reader()` returns all fields as strings.", "Type conversion requirement.",
            f"Write Python code to display names of students scoring >= {threshold} (using `try/except FileNotFoundError`) and state the exact output for the sample rows.",
            f"Output: `{out_sim}` (reads via `csv.reader`, checks `int(row[2]) >= {threshold}`).",
            f"Verified via Python execution -> {out_sim}."
        ))

    for k in range(1, 31):
        min_price = 250 + 15 * k
        code_bin = (
            f"books = [(1, 'Python', {200 + 10*k}), (2, 'SQL', {350 + 15*k}), (3, 'Networks', {500 + 20*k})]\n"
            f"res = [b[1] for b in books if b[2] > {min_price}]\n"
            f"print(res, len(res))"
        )
        out_bin = exec_py(code_bin)
        passage = (
            f"**Binary Pickle File Case Study #{k}:**\n"
            f"A library stores serialized tuples `(BID, TITLE, PRICE)` inside `'BOOKS.DAT'` using `pickle`: `(1,'Python',{200+10*k})`, `(2,'SQL',{350+15*k})`, `(3,'Networks',{500+20*k})`."
        )
        items.append(case_q(
            f"Binary File Serialization (Pickle) Case #{k}", CS_PY, passage,
            "Which file mode is required to read serialized objects from `'BOOKS.DAT'`?", "`'rb'` (read binary mode).", "Binary file mode.",
            "Which `pickle` function deserializes one object at a time inside a `try/except EOFError` loop?", "`pickle.load(file_obj)`.", "EOFError signals end of binary stream.",
            f"Write a Python function `show_costly()` to print titles with price > {min_price} and state the exact output for the stored tuples.",
            f"Output: `{out_bin}` (reads via `pickle.load` until `EOFError`, filters `rec[2] > {min_price}`).",
            f"Verified via Python execution -> {out_bin}."
        ))

    return items
