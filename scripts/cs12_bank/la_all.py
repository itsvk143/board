"""Long Answer (5-mark) questions for CBSE Class 12 CS (083) — ~90 items (Python/SQL verified)."""

from .cs_helpers import CS_PY, CS_STACK, CS_DB, CS_NET, exec_py, exec_sql, subj_q


def get_las():
    items = []

    # 1. 45 Python Binary/CSV/Stack/MySQL-Connectivity LAs
    for k in range(1, 46):
        min_sal = 30000 + 1000 * k
        code_check = (
            f"emp_recs = [(1, 'Riya', {min_sal - 5000}), (2, 'Kabir', {min_sal + 5000}), (3, 'Neha', {min_sal + 12000})]\n"
            f"stk = []\n"
            f"for eid, nm, sal in emp_recs:\n"
            f"    if sal >= {min_sal}:\n"
            f"        stk.append((eid, nm))\n"
            f"print(len(stk), stk.pop())"
        )
        out_check = exec_py(code_check)
        items.append(subj_q(
            f"**Binary File & Stack Integration (Task #{k}):**\n"
            f"A binary file `'STAFF.DAT'` stores pickled tuples `(EmpID, Name, Salary)`.\n"
            f"(a) Write a Python function `push_high_earners()` to read all records from `'STAFF.DAT'` (handling `EOFError`) and push `(EmpID, Name)` of staff earning `Salary >= {min_sal}` onto a stack `S`.\n"
            f"(b) Write `pop_all(S)` to pop and display all stack items or `'Stack Empty'` if empty.\n"
            f"(c) For sample records `[(1,'Riya',{min_sal-5000}), (2,'Kabir',{min_sal+5000}), (3,'Neha',{min_sal+12000})]`, state `(len(S), first popped tuple)`.",
            CS_STACK,
            f"Functions use `pickle.load` + `EOFError` + `S.append`/`S.pop()`; sample result = `{out_check}`.",
            f"Executed Python verification: `{out_check}`.",
            "2.5 marks binary read/push, 1.5 marks pop_all, 1 mark sample trace."
        ))

    # 2. 45 SQL Join + Python-MySQL Connectivity LAs (SQLite-verified)
    ddl_join = [
        "CREATE TABLE DEPT (DCODE VARCHAR(5) PRIMARY KEY, DNAME VARCHAR(20), LOC VARCHAR(15));",
        "CREATE TABLE WORKER (WID INT PRIMARY KEY, WNAME VARCHAR(20), DCODE VARCHAR(5), WAGE INT);",
        "INSERT INTO DEPT VALUES ('D01', 'Production', 'Pune'), ('D02', 'Quality', 'Delhi'), ('D03', 'Logistics', 'Pune');",
        "INSERT INTO WORKER VALUES (10, 'Suresh', 'D01', 1200), (11, 'Meena', 'D02', 1500), (12, 'Rakesh', 'D01', 1100), (13, 'Anita', 'D03', 1400);",
    ]
    for k in range(1, 46):
        w_min = 1000 + 10 * k
        q_join = f"SELECT W.WNAME, D.DNAME, W.WAGE FROM WORKER W, DEPT D WHERE W.DCODE = D.DCODE AND W.WAGE >= {w_min} ORDER BY W.WAGE DESC;"
        r_join = exec_sql(ddl_join, q_join)
        items.append(subj_q(
            f"**SQL Equi-Join & Python–MySQL Connectivity (Problem #{k}):**\n"
            f"Consider tables `DEPT(DCODE, DNAME, LOC)` with `('D01','Production','Pune'), ('D02','Quality','Delhi'), ('D03','Logistics','Pune')` and "
            f"`WORKER(WID, WNAME, DCODE, WAGE)` with `(10,'Suresh','D01',1200), (11,'Meena','D02',1500), (12,'Rakesh','D01',1100), (13,'Anita','D03',1400)`.\n"
            f"(a) Write an SQL query to display `WNAME`, `DNAME`, and `WAGE` for workers earning `WAGE >= {w_min}` in descending order of `WAGE`, and state the exact output.\n"
            f"(b) Write a Python script using `mysql.connector` (`connect`, `cursor`, parameterized `execute` with `%s`, `fetchall`) to fetch workers for a user-entered `DCODE`.",
            CS_DB,
            f"(a) `{q_join}` -> {r_join}; (b) Parameterized `cur.execute('SELECT * FROM WORKER WHERE DCODE = %s', (dcode,))` + `fetchall()`.",
            f"SQLite-verified join output: {r_join}.",
            "2.5 marks SQL join & output, 2.5 marks Python-MySQL connectivity."
        ))

    return items
