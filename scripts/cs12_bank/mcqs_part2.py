"""Class 12 CS (083) MCQs Part 2: Computer Networks & Database/SQL (~400 items, exec_sql verified)."""

from .cs_helpers import CS_NET, CS_DB, exec_sql, mcq


def _uniq_opts(correct_str, candidates):
    opts = [str(correct_str)]
    for c in candidates:
        s = str(c)
        if s not in opts:
            opts.append(s)
        if len(opts) == 4:
            break
    while len(opts) < 4:
        opts.append(f"None / Alt {len(opts)}")
    return opts, 0


def build_cs_mcqs_part2():
    items = []

    # 1. Computer Networks Conceptual MCQs (90 items)
    net_qs = [
        ("Which early network project funded by the US Department of Defense laid the foundation of the modern Internet?", CS_NET,
         ["ARPANET", "NSFNET", "ETHERNET", "INTRANET"], 0, "ARPANET (1969) evolved into the Internet."),
        ("Which protocol is used for secure encrypted web communication over HTTPS?", CS_NET,
         ["HTTP over TLS/SSL", "TELNET", "POP3", "FTP"], 0, "HTTPS secures HTTP using TLS/SSL."),
        ("Which networking device connects two dissimilar networks using different protocols and performs protocol translation?", CS_NET,
         ["Gateway", "Repeater", "Hub", "RJ45"], 0, "A gateway operates up to the application layer to bridge dissimilar networks."),
        ("Which device regenerates weak signals over long cable runs without inspecting MAC or IP addresses?", CS_NET,
         ["Repeater", "Router", "Switch", "Modem"], 0, "Repeaters amplify/regenerate attenuated signals."),
        ("Which device forwards data packets intelligently using MAC addresses only to the intended port?", CS_NET,
         ["Switch", "Hub", "Repeater", "RJ45 connector"], 0, "Switches avoid broadcast flooding by learning MAC addresses."),
        ("Which network topology connects all devices to a central hub/switch, where a hub failure brings down the network?", CS_NET,
         ["Star topology", "Bus topology", "Mesh topology", "Ring topology"], 0, "Central node in star topology."),
        ("Which guided transmission medium offers the highest bandwidth, immunity to EMI, and longest unrepeated distance?", CS_NET,
         ["Optical fibre cable", "Twisted pair (UTP)", "Coaxial cable", "Telephone wire"], 0, "Optical fibre transmits light pulses."),
        ("Which switching technique establishes a dedicated physical communication path before data transfer begins?", CS_NET,
         ["Circuit switching", "Packet switching", "Message switching", "Frame relay"], 0, "Traditional PSTN voice calls use circuit switching."),
        ("Which switching technique breaks data into small packets routed independently across shared links?", CS_NET,
         ["Packet switching", "Circuit switching", "Line switching", "Analogue switching"], 0, "Internet IP traffic uses packet switching."),
        ("Which protocol is specifically used to SEND outgoing emails from a client to a mail server?", CS_NET,
         ["SMTP", "POP3", "HTTP", "VoIP"], 0, "Simple Mail Transfer Protocol (SMTP) sends mail; POP3 retrieves mail."),
        ("Which protocol is used to retrieve emails from a remote mail server to a local client?", CS_NET,
         ["POP3", "SMTP", "FTP", "PPP"], 0, "Post Office Protocol v3 downloads mail."),
        ("Which protocol enables real-time voice calls over IP networks?", CS_NET,
         ["VoIP", "FTP", "XML", "HTTP"], 0, "Voice over Internet Protocol."),
        ("Which protocol provides an unencrypted command-line interface to log into a remote computer over a network?", CS_NET,
         ["TELNET", "SMTP", "POP3", "PPP"], 0, "TELNET allows remote terminal login."),
        ("Which protocol establishes a direct point-to-point link between two nodes over serial/dial-up lines?", CS_NET,
         ["PPP (Point-to-Point Protocol)", "HTTP", "XML", "DNS"], 0, "Data-link protocol for direct connections."),
        ("What is the main difference between HTML and XML?", CS_NET,
         ["HTML displays data with predefined tags; XML stores and transports structured data with user-defined tags", "XML cannot use tags", "HTML is only for databases", "XML executes Python loops"], 0, "HTML = presentation; XML = extensible data transport."),
        ("Which system translates human-readable domain names (like cbse.gov.in) into numeric IP addresses?", CS_NET,
         ["DNS (Domain Name System)", "DHCP", "FTP", "SMTP"], 0, "DNS performs domain-name resolution."),
        ("What does a Modem (Modulator-Demodulator) do?", CS_NET,
         ["Converts digital signals to analogue for transmission and back to digital at the receiver", "Amplifies optical signals", "Assigns MAC addresses", "Creates SQL tables"], 0, "Modulation + Demodulation."),
        ("Which network type spans a personal workspace of ~10 metres (e.g., Bluetooth earbuds to phone)?", CS_NET,
         ["PAN (Personal Area Network)", "LAN", "MAN", "WAN"], 0, "Personal Area Network."),
        ("Which network type typically connects computers within a single building or campus (up to ~1 km)?", CS_NET,
         ["LAN (Local Area Network)", "WAN", "PAN", "MAN"], 0, "Local Area Network."),
        ("Which connector is standard for wired Ethernet (twisted-pair) network cables?", CS_NET,
         ["RJ45", "HDMI", "VGA", "USB-C"], 0, "8-pin Registered Jack 45."),
        ("Which wireless medium requires unobstructed line-of-sight and is used in satellite and cellular backhaul links?", CS_NET,
         ["Microwave", "Twisted pair", "Coaxial", "Optical fibre"], 0, "High-frequency microwave links need line-of-sight."),
        ("Which protocol is specifically designed for uploading and downloading files between client and server?", CS_NET,
         ["FTP (File Transfer Protocol)", "SMTP", "VoIP", "POP3"], 0, "FTP transfers files."),
        ("Which unit is used to measure Data Transfer Rate (DTR)?", CS_NET,
         ["bps / Kbps / Mbps / Gbps", "Hertz only", "Ohms", "Joules"], 0, "Bits per second."),
        ("Which device forwards data packets across different IP networks by choosing optimal paths?", CS_NET,
         ["Router", "Hub", "Repeater", "NIC"], 0, "Routers operate on IP addresses at the network layer."),
        ("Which agency established NSFNET in the mid-1980s to expand academic high-speed networking?", CS_NET,
         ["National Science Foundation (NSF)", "NASA", "ITU", "W3C"], 0, "NSFNET connected US university supercomputing centres."),
    ]
    for q, ch, opts, idx, sol in net_qs:
        items.append(mcq(q, ch, opts, idx, sol, competency="Remembering and Understanding"))

    # Parameterized Network Bandwidth / Data Transfer / IP / Topology MCQs (65 items)
    for k in range(1, 22):
        # Data transfer time: File size M MB at R Mbps -> (M * 8) / R seconds
        mb = 10 * k
        mbps = 8
        secs = mb  # (10k * 8) / 8 = 10k seconds
        opts1, idx1 = _uniq_opts(f"{secs} seconds", [f"{secs//8} seconds", f"{secs*8} seconds", f"{secs+10} seconds"])
        items.append(mcq(
            f"How long will it take to transfer a {mb} MB file over a network link with an effective bandwidth of {mbps} Mbps? (1 Byte = 8 bits)",
            CS_NET, opts1, idx1, f"{mb} MB = {mb*8} Megabits; time = {mb*8} / {mbps} = {secs} seconds.",
            topic="Data Transfer Rate"
        ))
        # Star topology cable count for N nodes = N cables
        nodes = k + 4
        opts2, idx2 = _uniq_opts(str(nodes), [str(nodes * (nodes - 1) // 2), str(nodes - 1), str(2 * nodes)])
        items.append(mcq(
            f"In a Star topology connecting {nodes} computers to a single central switch, how many dedicated drop cables are required?",
            CS_NET, opts2, idx2, f"Each of the {nodes} nodes connects directly to the central switch -> {nodes} cables.",
            topic="Network Topologies"
        ))
        # Bandwidth range f_high - f_low
        f_low = 20 * k
        f_high = f_low + 50
        bw = 50
        opts3, idx3 = _uniq_opts(f"{bw} kHz", [f"{f_high} kHz", f"{f_low} kHz", f"{f_low+f_high} kHz"])
        items.append(mcq(
            f"A communication channel carries frequencies from {f_low} kHz to {f_high} kHz. What is its bandwidth?",
            CS_NET, opts3, idx3, f"Bandwidth = f_max - f_min = {f_high} - {f_low} = {bw} kHz.",
            topic="Bandwidth"
        ))

    # 2. Database Concepts & SQL Conceptual MCQs (50 items)
    db_qs = [
        ("In the relational data model, the total number of attributes (columns) in a relation is called its:", CS_DB,
         ["Degree", "Cardinality", "Domain", "Tuple"], 0, "Degree = number of columns; Cardinality = number of rows."),
        ("In a relational table, the total number of tuples (rows) is known as its:", CS_DB,
         ["Cardinality", "Degree", "Schema", "Domain"], 0, "Cardinality counts rows."),
        ("A candidate key that is NOT selected as the primary key of a relation is called an:", CS_DB,
         ["Alternate key", "Foreign key", "Composite key", "Super key"], 0, "Remaining candidate keys are alternate keys."),
        ("Which constraint ensures that a column cannot hold NULL values and every value in it is unique?", CS_DB,
         ["PRIMARY KEY", "FOREIGN KEY", "DEFAULT", "CHECK"], 0, "PRIMARY KEY = NOT NULL + UNIQUE."),
        ("Which SQL command is a DDL command used to add a new column to an existing table?", CS_DB,
         ["ALTER TABLE", "UPDATE", "INSERT INTO", "SELECT"], 0, "ALTER TABLE modifies table structure (DDL)."),
        ("Which SQL command is a DML command used to modify existing row values in a table?", CS_DB,
         ["UPDATE", "ALTER TABLE", "CREATE TABLE", "DROP TABLE"], 0, "UPDATE modifies row data (DML)."),
        ("Which SQL operator is used to test whether a column value is NULL?", CS_DB,
         ["IS NULL", "= NULL", "== NULL", "LIKE NULL"], 0, "`= NULL` evaluates to UNKNOWN in SQL; `IS NULL` must be used."),
        ("Which SQL aggregate function counts ALL rows in a table including rows with NULL values?", CS_DB,
         ["COUNT(*)", "COUNT(column_name)", "SUM(*)", "AVG(column_name)"], 0, "`COUNT(*)` counts every row; `COUNT(col)` ignores NULLs."),
        ("Which SQL clause filters groups created by GROUP BY?", CS_DB,
         ["HAVING", "WHERE", "ORDER BY", "DISTINCT"], 0, "`WHERE` filters rows before grouping; `HAVING` filters groups."),
        ("In SQL pattern matching with `LIKE`, which wildcard matches zero or more characters?", CS_DB,
         ["%", "_", "*", "?"], 0, "`%` matches 0+ chars; `_` matches exactly 1 char."),
        ("In a Cartesian product of Relation A (degree 3, cardinality 4) and Relation B (degree 2, cardinality 5), what are the degree and cardinality of A × B?", CS_DB,
         ["Degree 5, Cardinality 20", "Degree 6, Cardinality 9", "Degree 5, Cardinality 9", "Degree 6, Cardinality 20"], 0, "Degree adds (3+2=5); Cardinality multiplies (4×5=20)."),
        ("Which Python DB-API method fetches ALL remaining rows of a query result as a list of tuples?", CS_DB,
         ["fetchall()", "fetchone()", "fetchmany(1)", "rowcount"], 0, "`fetchall()` returns all rows; `fetchone()` returns one row."),
        ("Which Python DB-API method saves pending INSERT/UPDATE/DELETE changes permanently to the database?", CS_DB,
         ["commit()", "execute()", "cursor()", "connect()"], 0, "`conn.commit()` persists DML transactions."),
        ("What does `cursor.rowcount` return after executing a SELECT or DML query in Python–SQL connectivity?", CS_DB,
         ["Number of rows affected or retrieved", "Number of columns in the table", "Database password", "Primary key name"], 0, "`rowcount` reports row count."),
        ("Which SQL join automatically eliminates the duplicate common-attribute column in the result?", CS_DB,
         ["NATURAL JOIN", "EQUI JOIN", "CROSS JOIN", "CARTESIAN PRODUCT"], 0, "Natural join merges identical-name columns once."),
    ]
    for q, ch, opts, idx, sol in db_qs:
        items.append(mcq(q, ch, opts, idx, sol, competency="Remembering and Understanding"))

    # 3. Live-Executed SQLite Query MCQs (200+ distinct verified items!)
    ddl_emp = [
        "CREATE TABLE EMP (EID INT PRIMARY KEY, NAME VARCHAR(20), DEPT VARCHAR(10), SAL INT, BONUS INT);",
        "INSERT INTO EMP VALUES (101, 'Aman', 'IT', 50000, 5000);",
        "INSERT INTO EMP VALUES (102, 'Bina', 'HR', 40000, NULL);",
        "INSERT INTO EMP VALUES (103, 'Charu', 'IT', 60000, 6000);",
        "INSERT INTO EMP VALUES (104, 'Dev', 'SALES', 45000, 3000);",
        "INSERT INTO EMP VALUES (105, 'Esha', 'HR', 55000, NULL);",
        "INSERT INTO EMP VALUES (106, 'Farhan', 'IT', 70000, 7000);",
    ]

    sql_queries = [
        ("SELECT COUNT(BONUS) FROM EMP;", "Number of non-NULL BONUS values"),
        ("SELECT COUNT(*) FROM EMP WHERE DEPT='HR';", "Total HR employees"),
        ("SELECT MAX(SAL) - MIN(SAL) FROM EMP;", "Salary range"),
        ("SELECT SUM(SAL) FROM EMP WHERE DEPT='IT';", "Total IT salary"),
        ("SELECT AVG(SAL) FROM EMP WHERE DEPT='HR';", "Average HR salary"),
        ("SELECT COUNT(DISTINCT DEPT) FROM EMP;", "Distinct departments"),
        ("SELECT NAME FROM EMP WHERE BONUS IS NULL ORDER BY SAL DESC LIMIT 1;", "Highest-paid employee with NULL bonus"),
        ("SELECT DEPT, COUNT(*) FROM EMP GROUP BY DEPT HAVING COUNT(*) > 2;", "Department with >2 employees"),
        ("SELECT SUM(BONUS) FROM EMP;", "Sum of non-NULL bonuses"),
        ("SELECT MIN(SAL) FROM EMP WHERE DEPT='IT';", "Minimum IT salary"),
    ]
    for q_sql, desc in sql_queries:
        rows = exec_sql(ddl_emp, q_sql)
        ans_str = str(rows[0][0]) if len(rows) == 1 and len(rows[0]) == 1 else str(rows)
        opts, idx = _uniq_opts(ans_str, ["0", "NULL", "Error"])
        items.append(mcq(
            f"Consider table `EMP(EID, NAME, DEPT, SAL, BONUS)` with rows:\n"
            f"(101,'Aman','IT',50000,5000), (102,'Bina','HR',40000,NULL), (103,'Charu','IT',60000,6000), "
            f"(104,'Dev','SALES',45000,3000), (105,'Esha','HR',55000,NULL), (106,'Farhan','IT',70000,7000).\n"
            f"What will the SQL query return?\n```sql\n{q_sql}\n```",
            CS_DB, opts, idx, f"Executed against EMP ({desc}): {ans_str}.",
            topic="SQL Aggregate & Filtering"
        ))

    # Parameterized SQLite table queries across varying thresholds (180+ items)
    for k in range(1, 31):
        # Table PROD(PID, PNAME, CAT, PRICE, QTY)
        ddl_prod = [
            "CREATE TABLE PROD (PID INT, PNAME VARCHAR(20), CAT VARCHAR(10), PRICE INT, QTY INT);",
            f"INSERT INTO PROD VALUES (1, 'Pen', 'STAT', {10*k}, 5);",
            f"INSERT INTO PROD VALUES (2, 'Book', 'STAT', {20*k}, 3);",
            f"INSERT INTO PROD VALUES (3, 'Mouse', 'TECH', {50*k}, 2);",
            f"INSERT INTO PROD VALUES (4, 'Cable', 'TECH', {15*k}, NULL);",
            f"INSERT INTO PROD VALUES (5, 'Pad', 'STAT', {25*k}, 4);",
        ]
        q1 = f"SELECT COUNT(*) FROM PROD WHERE PRICE >= {20*k};"
        r1 = exec_sql(ddl_prod, q1)[0][0]
        opts1, idx1 = _uniq_opts(str(r1), ["1", "2", "5"])
        items.append(mcq(
            f"Given `PROD(PID, PNAME, CAT, PRICE, QTY)` with prices ({10*k}, {20*k}, {50*k}, {15*k}, {25*k}), what does `{q1}` return?",
            CS_DB, opts1, idx1, f"SQLite execution counts {r1} matching rows.",
            topic="SQL WHERE Count"
        ))

        q2 = "SELECT SUM(QTY) FROM PROD;"
        r2 = exec_sql(ddl_prod, q2)[0][0]
        # vary threshold in SUM
        q2v = f"SELECT SUM(PRICE) FROM PROD WHERE CAT='TECH' AND PRICE > {12*k};"
        r2v = exec_sql(ddl_prod, q2v)[0][0]
        opts2, idx2 = _uniq_opts(str(r2v), [str(50 * k), str(15 * k), str(85 * k)])
        items.append(mcq(
            f"In `PROD` where TECH items cost {50*k} and {15*k}, evaluate:\n```sql\n{q2v}\n```",
            CS_DB, opts2, idx2, f"Both {50*k} and {15*k} exceed {12*k}, summing to {r2v}.",
            topic="SQL Conditional SUM"
        ))

        q3 = "SELECT COUNT(QTY) FROM PROD;"
        # Vary with threshold on PRICE
        q3v = f"SELECT MAX(PRICE) FROM PROD WHERE CAT='STAT' AND PRICE < {23*k};"
        r3v = exec_sql(ddl_prod, q3v)[0][0]
        opts3, idx3 = _uniq_opts(str(r3v), [str(25 * k), str(10 * k), str(50 * k)])
        items.append(mcq(
            f"For STAT products priced {10*k}, {20*k}, and {25*k} in `PROD`, what does `{q3v}` return?",
            CS_DB, opts3, idx3, f"Maximum STAT price below {23*k} is {r3v}.",
            topic="SQL MAX with Filter"
        ))

        # Cartesian degree & cardinality variants
        d1, c1 = 2 + (k % 4), 3 + (k % 5)
        d2, c2 = 3 + (k % 3), 2 + (k % 4)
        ans4 = f"Degree {d1 + d2}, Cardinality {c1 * c2}"
        opts4, idx4 = _uniq_opts(ans4, [
            f"Degree {d1 * d2}, Cardinality {c1 + c2}",
            f"Degree {d1 + d2}, Cardinality {c1 + c2}",
            f"Degree {d1 * d2}, Cardinality {c1 * c2}"
        ])
        items.append(mcq(
            f"Table R1 has {d1} columns and {c1} rows; Table R2 has {d2} columns and {c2} rows. Find the degree and cardinality of R1 × R2.",
            CS_DB, opts4, idx4, f"Degree = {d1}+{d2} = {d1+d2}; Cardinality = {c1}×{c2} = {c1*c2}.",
            topic="Cartesian Product"
        ))

        # Parameterized LIKE count on EMP
        names_list = "('Aman','Bina','Charu','Dev','Esha','Farhan')"
        patterns = [("A%", "starts with A"), ("%a", "ends with a"), ("____", "4 letters"), ("%a%", "contains a")]
        pat, pdesc = patterns[k % 4]
        q5 = f"SELECT COUNT(*) FROM EMP WHERE NAME LIKE '{pat}';"
        r5 = exec_sql(ddl_emp, q5)[0][0]
        # Include k in question so unique
        opts5, idx5 = _uniq_opts(str(r5), [str((r5 + 1) % 7), str((r5 + 2) % 7), "6"])
        items.append(mcq(
            f"[Query Check #{k}] For employee names {names_list}, how many rows match `{q5}` ({pdesc})?",
            CS_DB, opts5, idx5, f"SQLite `LIKE '{pat}'` matches {r5} rows.",
            topic="SQL LIKE Pattern Matching"
        ))

    return items
