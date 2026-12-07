"""Short Answer (3-mark) questions for CBSE Class 12 CS (083) — ~135 items (exec_py & exec_sql verified)."""

from .cs_helpers import CS_PY, CS_STACK, CS_NET, CS_DB, exec_py, exec_sql, subj_q


def get_sas():
    items = []

    # 1. Text File Handling, Stack, SQL, Networks (45 curated + 90 parameterized = 135)
    curated = [
        ("Write a Python function `count_vowels_lines()` that reads `'STORY.TXT'` and counts (a) total lines starting with `'T'` or `'t'`, and (b) total vowel characters.", CS_PY,
         "```python\ndef count_vowels_lines():\n    lines_t = vowels = 0\n    with open('STORY.TXT', 'r') as f:\n        for line in f:\n            if line.lstrip().lower().startswith('t'):\n                lines_t += 1\n            for ch in line:\n                if ch in 'aeiouAEIOU':\n                    vowels += 1\n    print('T-lines:', lines_t, 'Vowels:', vowels)\n```",
         "Uses `with open`, line iteration, and character check.", "1 mark file open, 1 mark T-line count, 1 mark vowel count."),
        ("Write a Python function `long_words()` that reads `'NOTES.TXT'` and displays all words having length greater than 5 characters.", CS_PY,
         "```python\ndef long_words():\n    with open('NOTES.TXT', 'r') as f:\n        for word in f.read().split():\n            if len(word) > 5:\n                print(word, end=' ')\n```",
         "`f.read().split()` tokenises whitespace-separated words cleanly.", "1 mark file read, 1 mark split(), 1 mark len > 5 filter."),
        ("Write a Python function `copy_upper()` that reads `'INPUT.TXT'` and writes only uppercase lines (or converts all text to uppercase) into `'OUTPUT.TXT'`.", CS_PY,
         "```python\ndef copy_upper():\n    with open('INPUT.TXT', 'r') as fin, open('OUTPUT.TXT', 'w') as fout:\n        for line in fin:\n            fout.write(line.upper())\n```",
         "Simultaneous context managers for safe read/write.", "1.5 marks read/write open, 1.5 marks conversion & write."),
        ("Write two user-defined functions `Push_Book(BStack, book)` and `Pop_Book(BStack)` where `book` is `[BookID, Title, Price]` and `Push_Book` pushes only books with `Price > 500`.", CS_STACK,
         "```python\ndef Push_Book(BStack, book):\n    if book[2] > 500:\n        BStack.append(book)\n\ndef Pop_Book(BStack):\n    if not BStack:\n        print('Underflow')\n    else:\n        print(BStack.pop())\n```",
         "Conditional push + underflow-safe pop.", "1.5 marks Push_Book, 1.5 marks Pop_Book."),
        ("Write a Python function `Push_Hostel(HStack, dic)` that takes dictionary `dic` (`{Student: RoomNo}`) and pushes names of students whose RoomNo > 200 onto `HStack`, then pops and prints all.", CS_STACK,
         "```python\ndef Push_Hostel(HStack, dic):\n    for name, room in dic.items():\n        if room > 200:\n            HStack.append(name)\n    while HStack:\n        print(HStack.pop(), end=' ')\n```",
         "Dictionary iteration + LIFO pop loop.", "1.5 marks push, 1.5 marks pop loop."),
        ("Write a Python function `add_csv_emp()` using `csv.writer` to append 3 employee records `[EmpID, Name, Salary]` into `'EMP.CSV'` with `newline=''`.", CS_PY,
         "```python\nimport csv\ndef add_csv_emp():\n    with open('EMP.CSV', 'a', newline='') as f:\n        w = csv.writer(f)\n        for _ in range(3):\n            eid = int(input('ID: '))\n            name = input('Name: ')\n            sal = float(input('Salary: '))\n            w.writerow([eid, name, sal])\n```",
         "Appends rows cleanly without extra blank lines.", "1 mark open with newline='', 1 mark csv.writer, 1 mark writerow loop."),
        ("Write a Python function `read_csv_high()` that reads `'ITEMS.CSV'` (`[ItemID, Name, Price]`) using `csv.reader` and prints items with `Price > 1000` (skipping header).", CS_PY,
         "```python\nimport csv\ndef read_csv_high():\n    with open('ITEMS.CSV', 'r') as f:\n        r = csv.reader(f)\n        next(r, None)\n        for row in r:\n            if float(row[2]) > 1000:\n                print(row)\n```",
         "`next(r, None)` skips header; `float(row[2])` converts CSV string.", "1 mark reader+header skip, 1 mark float cast, 1 mark filter."),
        ("Write a Python function `search_bin(roll)` using `pickle` to search `'STUDENT.DAT'` (records `[Roll, Name, Marks]`) and print matching record or `'Not Found'`.", CS_PY,
         "```python\nimport pickle\ndef search_bin(roll):\n    found = False\n    with open('STUDENT.DAT', 'rb') as f:\n        try:\n            while True:\n                rec = pickle.load(f)\n                if rec[0] == roll:\n                    print(rec)\n                    found = True\n        except EOFError:\n            pass\n    if not found:\n        print('Not Found')\n```",
         "Handles `EOFError` cleanly with `try/except`.", "1 mark rb/pickle.load, 1 mark EOFError handling, 1 mark search logic."),
        ("Explain three SQL constraints (`NOT NULL`, `UNIQUE`, `PRIMARY KEY`) with a `CREATE TABLE` example.", CS_DB,
         "`CREATE TABLE COURSE (CID INT PRIMARY KEY, CNAME VARCHAR(30) NOT NULL, CODE VARCHAR(10) UNIQUE);` — `NOT NULL` forbids NULLs; `UNIQUE` forbids duplicate non-NULL values; `PRIMARY KEY` enforces both.",
         "DDL constraint specification.", "1 mark each constraint + example."),
        ("Write SQL commands on `STUDENT(RNO, NAME, STREAM, MARKS)` to: (a) display stream-wise average marks, (b) display streams having > 2 students, (c) list top 3 students by marks.", CS_DB,
         "(a) `SELECT STREAM, AVG(MARKS) FROM STUDENT GROUP BY STREAM;`\n(b) `SELECT STREAM FROM STUDENT GROUP BY STREAM HAVING COUNT(*) > 2;`\n(c) `SELECT * FROM STUDENT ORDER BY MARKS DESC LIMIT 3;`",
         "GROUP BY, HAVING, and ORDER BY LIMIT.", "1 mark each."),
        ("Explain three types of networks (PAN, LAN, WAN) with their typical range and one real-world example each.", CS_NET,
         "PAN (~10 m): Bluetooth headphones-phone. LAN (up to ~1 km): School computer lab Ethernet. WAN (countries/continents): The Internet / bank ATM network.",
         "Geographical scale classification.", "1 mark each."),
        ("Compare Bus, Star, and Tree topologies on cabling, fault tolerance, and central dependency.", CS_NET,
         "Bus: single backbone cable; cheap, but backbone break downs entire network. Star: point-to-point to central switch; easy fault isolation, but central switch is single point of failure. Tree: hierarchical stars; scalable for campuses.",
         "Network topology comparison.", "1 mark each."),
    ]
    for text, chap, ans, sol, rub in curated:
        items.append(subj_q(text, chap, ans, sol, rub))

    # 2. Parameterized + Executed Python & SQLite 3-mark SAs (123 items)
    ddl_sales = [
        "CREATE TABLE SALES (SID INT PRIMARY KEY, ITEM VARCHAR(20), CITY VARCHAR(15), AMT INT, QTY INT);",
        "INSERT INTO SALES VALUES (1, 'Laptop', 'Delhi', 60000, 2);",
        "INSERT INTO SALES VALUES (2, 'Printer', 'Mumbai', 15000, 4);",
        "INSERT INTO SALES VALUES (3, 'Monitor', 'Delhi', 12000, 5);",
        "INSERT INTO SALES VALUES (4, 'Tablet', 'Chennai', 25000, 3);",
        "INSERT INTO SALES VALUES (5, 'Router', 'Mumbai', 4000, 10);",
        "INSERT INTO SALES VALUES (6, 'Scanner', 'Delhi', 8000, NULL);",
    ]
    for k in range(1, 42):
        # A. Live-Executed Multi-Function Python Trace (41 items)
        a, b = k + 1, (k % 4) + 2
        code = (
            f"def transform(lst, p={a}):\n"
            f"    s = []\n"
            f"    for i, val in enumerate(lst):\n"
            f"        if i % 2 == 0:\n"
            f"            s.append(val + p)\n"
            f"        else:\n"
            f"            s.append(val * {b})\n"
            f"    return s\n"
            f"data = [{k}, {k+2}, {k+4}, {k+6}]\n"
            f"res = transform(data)\n"
            f"print(res, sum(res))"
        )
        out = exec_py(code)
        items.append(subj_q(
            f"Trace the execution of the following Python code and write the exact output:\n```python\n{code}\n```",
            CS_PY, out, f"Even indices add {a}, odd indices multiply by {b} -> `{out}`.",
            "2 marks list trace, 1 mark sum."
        ))

        # B. Live-Executed Stack + Exception Trace (41 items)
        code_stk = (
            f"S = []\n"
            f"for x in range({k}, {k + 6}):\n"
            f"    if x % 3 == 0:\n"
            f"        S.append(x)\n"
            f"    elif len(S) > 0:\n"
            f"        S.append(S.pop() + 1)\n"
            f"print(S, len(S))"
        )
        out_stk = exec_py(code_stk)
        items.append(subj_q(
            f"Predict the exact output printed by this Python stack loop:\n```python\n{code_stk}\n```",
            CS_STACK, out_stk, f"Executed trace: `{out_stk}`.",
            "2 marks stack state, 1 mark length."
        ))

        # C. Live-Executed SQLite Multi-Query Output (41 items)
        thresh = 5000 + 250 * k
        q1 = f"SELECT CITY, COUNT(*), SUM(AMT) FROM SALES WHERE AMT >= {thresh} GROUP BY CITY ORDER BY CITY;"
        q2 = f"SELECT ITEM FROM SALES WHERE QTY IS NOT NULL AND AMT < {thresh + 10000} ORDER BY AMT DESC;"
        r1 = exec_sql(ddl_sales, q1)
        r2 = exec_sql(ddl_sales, q2)
        items.append(subj_q(
            f"[SQL Output #{k}] Based on `SALES` [(1,'Laptop','Delhi',60000,2), (2,'Printer','Mumbai',15000,4), (3,'Monitor','Delhi',12000,5), (4,'Tablet','Chennai',25000,3), (5,'Router','Mumbai',4000,10), (6,'Scanner','Delhi',8000,NULL)], write the exact outputs of:\n"
            f"(i) `{q1}`\n(ii) `{q2}`",
            CS_DB, f"(i) {r1}\n(ii) {r2}", f"Both queries executed and verified in SQLite.",
            "1.5 marks each query output."
        ))

    return items
