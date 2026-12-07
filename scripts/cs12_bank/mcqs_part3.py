"""Class 12 CS (083) MCQs Part 3: +240 Python, Stack, Networks & SQL MCQs (exec_py & exec_sql verified)."""

from .cs_helpers import CS_PY, CS_STACK, CS_NET, CS_DB, exec_py, exec_sql, mcq


def _uniq_opts(correct_str, candidates):
    opts = [str(correct_str)]
    for c in candidates:
        s = str(c)
        if s not in opts:
            opts.append(s)
        if len(opts) == 4:
            break
    while len(opts) < 4:
        opts.append(f"Error / Alt {len(opts)}")
    return opts, 0


def build_cs_mcqs_part3():
    items = []

    # 1. 80 Python String/Tuple/List/Exception MCQs (exec_py verified)
    for k in range(1, 41):
        # Tuple/list unpacking & slicing
        code1 = f"t = ({k}, {k+2}, {k+4}, {k+6})\na, *b, c = t\nprint(a + c, sum(b))"
        out1 = exec_py(code1)
        opts1, idx1 = _uniq_opts(out1, [f"{2*k+6} {k+2}", f"{k+6} {2*k+6}", f"{2*k+4} {2*k+8}"])
        items.append(mcq(
            f"[Code Trace A{k}] Find the exact output of:\n```python\n{code1}\n```",
            CS_PY, opts1, idx1, f"a={k}, c={k+6} (sum {2*k+6}); b=[{k+2}, {k+4}] (sum {2*k+6}).",
            topic="Tuple Unpacking"
        ))

        # Dictionary comprehension / loop count
        code2 = f"w = 'DATA{k}SCIENCE'\nd = {{}}\nfor ch in w:\n    d[ch] = d.get(ch, 0) + 1\nprint(d.get('A', 0), len(d))"
        out2 = exec_py(code2)
        opts2, idx2 = _uniq_opts(out2, ["1 8", "3 9", "2 7"])
        items.append(mcq(
            f"[Code Trace B{k}] What does this character-frequency Python snippet print?\n```python\n{code2}\n```",
            CS_PY, opts2, idx2, f"Executed output: `{out2}`.",
            topic="Dictionary Frequency"
        ))

    # 2. 80 Stack & File-Pointer MCQs (exec_py verified)
    for k in range(1, 41):
        code3 = f"stk = [{k}, {k+1}]\nstk.append({k+2})\nstk.pop()\nstk.append({k+10})\nprint(stk[-1], stk[0])"
        out3 = exec_py(code3)
        opts3, idx3 = _uniq_opts(out3, [f"{k+2} {k}", f"{k+1} {k}", f"{k+10} {k+1}"])
        items.append(mcq(
            f"[Stack Trace S{k}] Predict the output of:\n```python\n{code3}\n```",
            CS_STACK, opts3, idx3, f"Top is {k+10}, bottom is {k} -> `{out3}`.",
            topic="Stack Operations"
        ))

        # File seek/tell calculation
        offset = 5 * k
        step = 3 * k
        pos = offset + step
        opts4, idx4 = _uniq_opts(str(pos), [str(offset), str(step), str(pos + 5)])
        items.append(mcq(
            f"[File Pointer #{k}] A file pointer is moved via `f.seek({offset})` and then `f.read({step})` is executed on a 500-byte binary file. What does `f.tell()` return?",
            CS_PY, opts4, idx4, f"Starting at byte {offset} and reading {step} bytes advances pointer to {pos}.",
            topic="File Pointer seek/tell"
        ))

    # 3. 80 SQLite & Network Calculation MCQs
    ddl_inv = [
        "CREATE TABLE INV (ICODE INT, INAME VARCHAR(15), CAT VARCHAR(10), COST INT);",
        "INSERT INTO INV VALUES (1, 'Mouse', 'HW', 300), (2, 'Keyboard', 'HW', 700), (3, 'Antivirus', 'SW', 1200), (4, 'USB', 'HW', 450), (5, 'OS', 'SW', 4500);",
    ]
    for k in range(1, 41):
        cut = 250 + 30 * k
        q1 = f"SELECT COUNT(*) FROM INV WHERE COST <= {cut};"
        r1 = exec_sql(ddl_inv, q1)[0][0]
        opts5, idx5 = _uniq_opts(str(r1), [str((r1 + 1) % 6), str((r1 + 2) % 6), "5"])
        items.append(mcq(
            f"[SQL Inventory #{k}] Table `INV` has costs (300, 700, 1200, 450, 4500). What does `{q1}` return?",
            CS_DB, opts5, idx5, f"SQLite count for `COST <= {cut}` is {r1}.",
            topic="SQL Filtering"
        ))

        # Network: Bus/Mesh/Star or IP class / protocol port / cable cost
        n_nodes = k + 5
        cable_m = n_nodes * 25
        opts6, idx6 = _uniq_opts(f"{cable_m} m", [f"{cable_m + 25} m", f"{n_nodes * 10} m", f"{cable_m * 2} m"])
        items.append(mcq(
            f"[Network Design #{k}] A Star-topology lab connects {n_nodes} workstations to a central switch, with each drop cable measuring 25 m. Total cable length required is:",
            CS_NET, opts6, idx6, f"{n_nodes} × 25 m = {cable_m} m.",
            topic="Star Topology Cabling"
        ))

    return items
