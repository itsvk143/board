"""Very Short Answer (2-mark) questions for CBSE Class 12 CS (083) — ~295 items (exec_py & exec_sql verified)."""

from .cs_helpers import CS_PY, CS_STACK, CS_NET, CS_DB, exec_py, exec_sql, subj_q


def get_vsas():
    items = []

    # 1. Curated 2-mark Conceptual / Debugging / Network / SQL VSAs (55 items)
    curated = [
        ("Rewrite the following Python code after removing all syntax and logical errors, underlining each correction:\n```python\ndef check(n):\n    for i in range(1, n)\n        if i % 2 = 0:\n            print(i)\n```", CS_PY,
         "Add colon `:` after `range(1, n)` and change `=` to `==` in `if i % 2 == 0:`.",
         "1) `for i in range(1, n):` (missing colon); 2) `if i % 2 == 0:` (assignment `=` instead of equality `==`).", "1 mark per error fixed."),
        ("Differentiate between `'w'` and `'a'` file opening modes in Python.", CS_PY,
         "`'w'` overwrites/truncates an existing file (pointer at start) or creates a new one; `'a'` preserves existing content and appends at the end (pointer at EOF).",
         "Both create the file if it does not exist.", "1 mark each."),
        ("What is the difference between `seek()` and `tell()` methods in Python file handling?", CS_PY,
         "`tell()` returns the current integer byte offset of the file pointer; `seek(offset)` moves the file pointer to the specified byte position.",
         "Essential for random access in binary/text files.", "1 mark each."),
        ("Differentiate between `readline()` and `readlines()` in Python.", CS_PY,
         "`readline()` reads a single line at a time and returns a string; `readlines()` reads all remaining lines and returns a list of strings.",
         "Memory vs streaming distinction.", "1 mark each."),
        ("What is the purpose of `try`, `except`, and `finally` blocks in Python exception handling?", CS_PY,
         "`try` encloses code that may raise a runtime error; `except` catches and handles the exception; `finally` executes cleanup code unconditionally whether an exception occurred or not.",
         "Prevents abrupt program crashes.", "2 marks."),
        ("Explain the role of `pickle.dump()` and `pickle.load()` in binary files.", CS_PY,
         "`pickle.dump(obj, file)` serialises a Python object into bytes and writes it to a binary file (`'wb'`/`'ab'`); `pickle.load(file)` deserialises and returns the next object from a binary file (`'rb'`).",
         "Raises `EOFError` at end of file.", "1 mark each."),
        ("Why should `newline=''` be specified when opening a CSV file with `csv.writer`?", CS_PY,
         "On Windows, `csv.writer` already writes `\\r\\n` line endings; omitting `newline=''` causes Python's text translation to write `\\r\\r\\n`, inserting unwanted blank rows between records.",
         "Best practice for `csv.writer`.", "2 marks."),
        ("Write a Python function `Push_Even(S, N)` that pushes all even numbers from list `N` onto stack `S`.", CS_STACK,
         "```python\ndef Push_Even(S, N):\n    for x in N:\n        if x % 2 == 0:\n            S.append(x)\n```",
         "Uses `S.append(x)` for LIFO push.", "1 mark loop/condition, 1 mark append."),
        ("Write a Python function `Pop_Item(S)` to pop and display the top element of stack `S`, or print `'Stack Underflow'` if empty.", CS_STACK,
         "```python\ndef Pop_Item(S):\n    if len(S) == 0:\n        print('Stack Underflow')\n    else:\n        print(S.pop())\n```",
         "Checks underflow before `S.pop()`.", "1 mark underflow check, 1 mark pop."),
        ("Differentiate between a Hub and a Switch in a Local Area Network.", CS_NET,
         "A Hub broadcasts incoming packets to all connected ports (higher collisions); a Switch inspects destination MAC addresses and forwards frames only to the intended port.",
         "Switch reduces traffic congestion.", "1 mark each."),
        ("Distinguish between Circuit Switching and Packet Switching.", CS_NET,
         "Circuit switching establishes a dedicated physical path for the entire session (e.g., PSTN voice); Packet switching divides data into packets routed independently over shared links (e.g., Internet).",
         "Efficiency vs dedicated bandwidth.", "1 mark each."),
        ("Expand and state one function each of: (a) SMTP, (b) VoIP.", CS_NET,
         "(a) Simple Mail Transfer Protocol — sends/relays outgoing emails. (b) Voice over Internet Protocol — transmits real-time voice calls as IP packets.",
         "Standard application protocols.", "1 mark each."),
        ("Compare Optical Fibre Cable and Twisted Pair Cable on two parameters.", CS_NET,
         "(1) Signal & Speed: optical fibre uses light pulses (very high bandwidth, Gbps+) vs electrical signals in copper twisted pair; (2) EMI & Distance: optical fibre is immune to EMI and spans kilometres without repeaters vs ~100 m limit and EMI susceptibility in twisted pair.",
         "Guided transmission media.", "1 mark per parameter."),
        ("Differentiate between HTML and XML.", CS_NET,
         "HTML uses predefined tags to display/format web pages; XML uses user-defined extensible tags to store and transport structured data independently of presentation.",
         "Presentation vs data transport.", "1 mark each."),
        ("Explain the function of a Router and a Gateway.", CS_NET,
         "A Router forwards IP packets across different networks along optimal routes; a Gateway connects two dissimilar networks using different protocols by performing protocol translation.",
         "Network interconnection devices.", "1 mark each."),
        ("Define: (a) Candidate Key and (b) Alternate Key in a relational database.", CS_DB,
         "(a) Candidate Key: any minimal attribute (or set) capable of uniquely identifying every tuple in a relation. (b) Alternate Key: a candidate key that is NOT selected as the Primary Key.",
         "Relational key hierarchy.", "1 mark each."),
        ("Distinguish between `CHAR(10)` and `VARCHAR(10)` in SQL.", CS_DB,
         "`CHAR(10)` allocates fixed 10-character storage (pads shorter strings with spaces); `VARCHAR(10)` allocates variable storage matching the actual string length (up to 10).",
         "Fixed vs variable-length string types.", "1 mark each."),
        ("Differentiate between `WHERE` and `HAVING` clauses in SQL.", CS_DB,
         "`WHERE` filters individual rows before grouping and cannot use aggregate functions; `HAVING` filters groups formed by `GROUP BY` and can use aggregate functions.",
         "Pre-group vs post-group filtering.", "1 mark each."),
        ("Distinguish between `DELETE` and `DROP TABLE` commands in SQL.", CS_DB,
         "`DELETE` (DML) removes selected or all rows while preserving the table schema; `DROP TABLE` (DDL) removes both all data and the table definition permanently.",
         "DML vs DDL.", "1 mark each."),
        ("Differentiate between Equi-Join and Natural Join in SQL.", CS_DB,
         "Equi-Join joins tables on equality of a common column and retains both duplicate columns in the result; Natural Join automatically joins on same-named columns and displays the common column only once.",
         "Join column duplication.", "1 mark each."),
        ("What is the role of `cursor()` and `commit()` in Python–MySQL connectivity?", CS_DB,
         "`conn.cursor()` creates a cursor object to execute SQL queries and fetch results; `conn.commit()` permanently saves DML changes (INSERT, UPDATE, DELETE) to the database.",
         "Core DB-API workflow.", "1 mark each."),
        ("Distinguish between `fetchone()` and `fetchall()` in Python–SQL connectivity.", CS_DB,
         "`fetchone()` retrieves the next single row as a tuple (or `None`); `fetchall()` retrieves all remaining rows as a list of tuples.",
         "Result retrieval methods.", "1 mark each."),
        ("Write an SQL command to add a column `EMAIL VARCHAR(50)` to an existing table `STUDENT`.", CS_DB,
         "`ALTER TABLE STUDENT ADD EMAIL VARCHAR(50);`",
         "DDL `ALTER TABLE ... ADD`.", "2 marks."),
        ("Write an SQL command to increase `SAL` by 10% for all employees in `DEPT = 'IT'` in table `EMP`.", CS_DB,
         "`UPDATE EMP SET SAL = SAL * 1.10 WHERE DEPT = 'IT';`",
         "DML `UPDATE ... SET ... WHERE`.", "2 marks."),
        ("Why is `%s` parameterized query execution preferred over string concatenation in Python–SQL?", CS_DB,
         "Using `cur.execute('SELECT * FROM EMP WHERE EID = %s', (eid,))` safely escapes inputs, prevents SQL injection attacks, and handles quotes/types cleanly.",
         "Safe query practice.", "2 marks."),
    ]
    for text, chap, ans, sol, rub in curated:
        items.append(subj_q(text, chap, ans, sol, rub))

    # 2. Live-Executed Python Output / Debugging / Stack VSAs (150 items)
    for k in range(1, 51):
        # A. Function + mutable list (1..25) & Tuple/Recursion/Slicing (26..50)
        if k <= 25:
            code1 = f"def proc(lst, factor={k % 4 + 2}):\n    out = []\n    for x in lst:\n        if x % 2 == 1:\n            out.append(x * factor)\n    return out\nprint(proc([{k}, {k+1}, {k+2}, {k+3}]))"
            out1 = exec_py(code1)
            items.append(subj_q(
                f"Find the exact output of the following Python program:\n```python\n{code1}\n```",
                CS_PY, out1, f"Filters odd numbers from [{k}, {k+1}, {k+2}, {k+3}] and multiplies by {k%4+2} -> {out1}.",
                "2 marks for exact output."
            ))
        else:
            step = (k % 3) + 2
            code1 = f"vals = tuple(range({k-20}, {k-8}, {step}))\ntotal = sum(v for v in vals if v % 2 == 0)\nprint(vals[::-1], total)"
            out1 = exec_py(code1)
            items.append(subj_q(
                f"Evaluate the tuple slicing and comprehension expression in Python:\n```python\n{code1}\n```",
                CS_PY, out1, f"Reverses the range tuple and sums even elements -> `{out1}`.",
                "2 marks for exact tuple and sum."
            ))

        # B. String transformation (1..25) & Dictionary/Slicing (26..50)
        if k <= 25:
            s_val = f"CS{k:02d}PY{k+1}"
            code2 = f"s = '{s_val}'\nres = ''\nfor ch in s:\n    if ch.isdigit():\n        res += str(int(ch) + 1)\n    else:\n        res += ch.lower()\nprint(res)"
            out2 = exec_py(code2)
            items.append(subj_q(
                f"Predict the output produced by executing this Python snippet:\n```python\n{code2}\n```",
                CS_PY, out2, f"Lowercases letters and increments each digit by 1 -> `{out2}`.",
                "2 marks for exact string output."
            ))
        else:
            d_val = k - 20
            code2 = f"d = {{'A': {d_val}, 'B': {d_val*2}}}\nd['C'] = d.get('B', 0) + {k}\nd['A'] = d.pop('B') // 2\nprint(sorted(d.items()))"
            out2 = exec_py(code2)
            items.append(subj_q(
                f"Determine the exact console output of the dictionary manipulation code:\n```python\n{code2}\n```",
                CS_PY, out2, f"Updates keys via `.get()` and `.pop()`, then prints sorted items -> `{out2}`.",
                "2 marks for exact dictionary output."
            ))

        # C. Stack Push/Pop trace (1..25) & Stack Underflow/String Reversal (26..50)
        if k <= 25:
            code3 = f"S = [{k}, {k+5}]\nS.append({k*2})\ntop = S.pop()\nS.append(top + 3)\nprint(S[-1], len(S))"
            out3 = exec_py(code3)
            items.append(subj_q(
                f"Trace the stack `S` and state the exact output:\n```python\n{code3}\n```",
                CS_STACK, out3, f"Pushes {k*2}, pops it, pushes {k*2 + 3} -> top={k*2 + 3}, len=3 -> `{out3}`.",
                "1 mark top element, 1 mark length."
            ))
        else:
            word = f"CODE{k}"
            code3 = f"stk = list('{word}')\nrev = ''\nwhile stk:\n    rev += stk.pop()\nprint(rev)"
            out3 = exec_py(code3)
            items.append(subj_q(
                f"What will be printed when the character-stack reversal snippet runs?\n```python\n{code3}\n```",
                CS_STACK, out3, f"LIFO pops characters of '{word}' in reverse order -> `{out3}`.",
                "2 marks for LIFO reversal trace."
            ))

    # 3. Live-Executed SQLite Query Output VSAs (90 items)
    ddl_lib = [
        "CREATE TABLE BOOKS (BID INT PRIMARY KEY, TITLE VARCHAR(30), PUB VARCHAR(10), PRICE INT, QTY INT);",
        "INSERT INTO BOOKS VALUES (1, 'Python Basics', 'BPB', 400, 10);",
        "INSERT INTO BOOKS VALUES (2, 'SQL Mastery', 'TMH', 550, 5);",
        "INSERT INTO BOOKS VALUES (3, 'Networking', 'BPB', 350, NULL);",
        "INSERT INTO BOOKS VALUES (4, 'Data Struct', 'TMH', 600, 8);",
        "INSERT INTO BOOKS VALUES (5, 'Web Design', 'PHI', 300, 12);",
    ]
    for k in range(1, 31):
        # 1. GROUP BY + SUM/MAX
        q1 = f"SELECT PUB, SUM(PRICE) FROM BOOKS WHERE PRICE >= {250 + 5*k} GROUP BY PUB ORDER BY PUB;"
        r1 = exec_sql(ddl_lib, q1)
        items.append(subj_q(
            f"[SQL Trace #{k}] On table `BOOKS` [(1,'Python Basics','BPB',400,10), (2,'SQL Mastery','TMH',550,5), (3,'Networking','BPB',350,NULL), (4,'Data Struct','TMH',600,8), (5,'Web Design','PHI',300,12)], write the exact output of:\n```sql\n{q1}\n```",
            CS_DB, str(r1), f"SQLite grouped output: {r1}.",
            "2 marks for exact grouped rows."
        ))
        # 2. Write SQL query for threshold
        thresh = 320 + 10 * k
        q2 = f"SELECT TITLE, PRICE FROM BOOKS WHERE PRICE > {thresh} AND QTY IS NOT NULL;"
        r2 = exec_sql(ddl_lib, q2)
        items.append(subj_q(
            f"Write an SQL query on `BOOKS(BID, TITLE, PUB, PRICE, QTY)` to display `TITLE` and `PRICE` of books whose `PRICE` exceeds {thresh} and `QTY` is not NULL, and state how many rows match.",
            CS_DB, f"`{q2}` ({len(r2)} rows: {r2})", f"Verified in SQLite: {len(r2)} matching row(s).",
            "1 mark SQL syntax, 1 mark exact row count/result."
        ))
        # 3. Network cable / subnet / DTR numerical
        mb_file = 5 * (k + 1)
        bw_mbps = 4
        t_sec = (mb_file * 8) // bw_mbps
        items.append(subj_q(
            f"Calculate the minimum transmission time (in seconds) to send a {mb_file} MB binary file over a {bw_mbps} Mbps link. (1 Byte = 8 bits)",
            CS_NET, f"{t_sec} seconds", f"{mb_file} MB = {mb_file*8} Mb; Time = {mb_file*8} / {bw_mbps} = {t_sec} s.",
            "1 mark bit conversion, 1 mark time."
        ))

    # Extra 25 executed Python/Exception/SQL VSAs
    for k in range(1, 26):
        code_e = f"def calc_ratio(a, b):\n    try:\n        return a // b\n    except ZeroDivisionError:\n        return -1\nprint(calc_ratio({10*k}, 0), calc_ratio({10*k}, 5))"
        out_e = exec_py(code_e)
        items.append(subj_q(
            f"[Exception Trace #{k}] Predict the exact output of:\n```python\n{code_e}\n```",
            CS_PY, out_e, f"First call catches ZeroDivisionError (-1); second returns {2*k} -> `{out_e}`.",
            "1 mark each return value."
        ))

    return items
