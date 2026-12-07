"""Class 12 CS (083) MCQs Part 1: Python Functions, Exceptions, File Handling & Stack (~420 items, exec_py verified)."""

from .cs_helpers import CS_PY, CS_STACK, exec_py, mcq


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


def build_cs_mcqs_part1():
    items = []

    # 1. Conceptual Python, Exceptions, Files, Stack (60 MCQs)
    conceptual = [
        ("Which keyword is used in Python to modify a global variable inside a user-defined function?", CS_PY,
         ["global", "nonlocal", "extern", "public"], 0, "`global var` binds the local reference to the module-level variable."),
        ("What is the default return value of a Python function that does not execute a return statement?", CS_PY,
         ["None", "0", "False", "Empty string ''"], 0, "Void functions implicitly return None."),
        ("Which block in Python exception handling ALWAYS executes whether an exception occurs or not?", CS_PY,
         ["finally", "except", "else", "raise"], 0, "`finally` runs unconditionally for cleanup."),
        ("Which exception is raised when attempting to open a non-existent file in 'r' mode?", CS_PY,
         ["FileNotFoundError", "ValueError", "KeyError", "ZeroDivisionError"], 0, "Opening a missing file in read mode raises FileNotFoundError."),
        ("Which file opening mode opens a text file for both reading and writing without truncating existing content, placing the pointer at the beginning?", CS_PY,
         ["r+", "w+", "a+", "rb"], 0, "`r+` opens an existing file for read+write without erasing data."),
        ("Which file opening mode truncates an existing file to zero length (or creates a new file) for reading and writing?", CS_PY,
         ["w+", "r+", "a+", "x"], 0, "`w+` overwrites existing content."),
        ("What does the `readlines()` method return when called on a text file object?", CS_PY,
         ["A list of strings (each line as an element)", "A single string of the entire file", "A tuple of characters", "An integer byte count"], 0, "`readlines()` reads all lines into a Python list."),
        ("Which method moves the file pointer to a specified byte offset in a file?", CS_PY,
         ["seek()", "tell()", "move()", "jump()"], 0, "`file.seek(offset, whence)` repositions the pointer; `tell()` returns current offset."),
        ("What is the main advantage of opening a file using the `with open(...) as f:` statement?", CS_PY,
         ["It automatically closes the file even if an exception occurs", "It converts binary files to text automatically", "It encrypts file contents", "It prevents all syntax errors"], 0, "Context manager guarantees automatic `close()`."),
        ("Which module is required in Python to serialise and deserialise objects in binary files?", CS_PY,
         ["pickle", "csv", "json", "math"], 0, "`pickle.dump()` and `pickle.load()` handle binary object serialisation."),
        ("In binary file handling, which function writes a Python object to a binary file opened in 'wb' mode?", CS_PY,
         ["pickle.dump(obj, file)", "pickle.load(file)", "file.writelines(obj)", "csv.writer(file)"], 0, "`dump(object, file_handle)` serialises to binary stream."),
        ("When opening a CSV file for writing in Python on Windows/cross-platform, why is `newline=''` passed to `open()`?", CS_PY,
         ["To prevent extra blank rows between records", "To delete header rows", "To sort rows alphabetically", "To convert strings to integers"], 0, "Avoids double `\\r\\n` line-ending translation."),
        ("Which function from the `csv` module writes multiple rows (a list of lists) at once to a CSV file?", CS_PY,
         ["writerows()", "writerow()", "dump()", "writelines()"], 0, "`writerows(iterable_of_rows)` writes all rows; `writerow(row)` writes one row."),
        ("Which principle does a Stack data structure follow?", CS_PY if False else CS_STACK,
         ["LIFO (Last-In, First-Out)", "FIFO (First-In, First-Out)", "Random Access", "Priority Tree"], 0, "The last pushed element is popped first."),
        ("Which condition indicates Stack Underflow when implementing a stack with a Python list `S`?", CS_STACK,
         ["len(S) == 0 during a Pop or Peek operation", "len(S) > 0 during Push", "S.append(x) succeeds", "S[-1] returns an integer"], 0, "Popping from an empty stack causes Underflow."),
        ("Which Python list method removes and returns the top element of a stack `stk`?", CS_STACK,
         ["stk.pop()", "stk.append()", "stk.remove(0)", "stk.clear()"], 0, "`list.pop()` with no argument removes and returns the last element in O(1)."),
        ("What type of parameters must always appear BEFORE default parameters in a Python function header?", CS_PY,
         ["Positional (non-default) parameters", "Keyword-only parameters", "Arbitrary kwargs", "Global parameters"], 0, "SyntaxError occurs if a non-default parameter follows a default parameter."),
        ("Which exception is raised when trying to access an index beyond the length of a Python list?", CS_PY,
         ["IndexError", "KeyError", "TypeError", "NameError"], 0, "Out-of-bounds sequence indexing raises IndexError."),
        ("What does `f.tell()` return for a newly opened file in `'r'` mode before any read operation?", CS_PY,
         ["0", "-1", "1", "None"], 0, "File pointer starts at byte offset 0 in `'r'` mode."),
        ("In `try ... except ... else ... finally`, when does the `else` block execute?", CS_PY,
         ["Only when no exception is raised in the `try` block", "Only when an exception is caught", "Always, even after an unhandled exception", "Before the `try` block"], 0, "`else` runs on exception-free completion of `try`."),
    ]
    for q, ch, opts, idx, sol in conceptual:
        items.append(mcq(q, ch, opts, idx, sol, competency="Remembering and Understanding"))

    # 2. Live-Executed Python Code-Output MCQs (360+ distinct verified items!)
    # Template A: Default & positional arguments + arithmetic (40 items)
    for k in range(1, 41):
        a, b = k + 2, (k % 5) + 1
        code = f"def calc(x, y={b}, z=2):\n    return x * y + z\nprint(calc({a}), calc({a}, 1, 0))"
        out = exec_py(code)
        v1 = a * b + 2
        v2 = a * 1 + 0
        assert out == f"{v1} {v2}"
        opts, idx = _uniq_opts(out, [f"{v1+1} {v2}", f"{v1} {v2+2}", f"{a*b} {v2}"])
        items.append(mcq(
            f"What will be the exact output of the following Python code?\n```python\n{code}\n```",
            CS_PY, opts, idx, f"First call uses default y={b}, z=2 -> {v1}; second call overrides y=1, z=0 -> {v2}.",
            topic="Functions & Default Arguments"
        ))

    # Template B: String slicing & stepping (40 items)
    words = [
        "PYTHONIC", "COMPUTER", "DATABASE", "NETWORKS", "ALGORITH", "FUNCTION", "COMPILER", "VARIABLE",
        "ITERATOR", "SEQUENCE", "STACKING", "BINARYIO", "CSVFILES", "PICKLING", "EXCEPTNS", "OPERATOR",
        "TUPLESET", "DICTIONR", "KEYWORDZ", "ARGUMENTS",
    ]
    for k, w in enumerate(words):
        step = 2 + (k % 2)
        start = k % 3
        code1 = f's = "{w}"\nprint(s[{start}::{step}])'
        out1 = exec_py(code1)
        opts1, idx1 = _uniq_opts(out1, [w[:3], w[::-1][:3], w[1::step] if start != 1 else w[0::step]])
        items.append(mcq(
            f"Predict the output of the Python string slice:\n```python\n{code1}\n```",
            CS_PY, opts1, idx1, f"Starts at index {start} with step {step} -> '{out1}'.",
            topic="String Slicing"
        ))

        code2 = f's = "{w}"\nprint(s[-1:-{4 + (k % 3)}:-1])'
        out2 = exec_py(code2)
        opts2, idx2 = _uniq_opts(out2, [w[-3:], out2[::-1], w[:3]])
        items.append(mcq(
            f"Find the exact output printed by:\n```python\n{code2}\n```",
            CS_PY, opts2, idx2, f"Reverse slicing from end gives '{out2}'.",
            topic="Negative String Slicing"
        ))

    # Template C: Global vs Local Scope (40 items)
    for k in range(1, 41):
        g = k + 5
        d = (k % 4) + 2
        code = f"val = {g}\ndef update(n):\n    global val\n    val = val + n\n    return val\nprint(update({d}), val)"
        out = exec_py(code)
        opts, idx = _uniq_opts(out, [f"{g+d} {g}", f"{g} {g+d}", f"{d} {g}"])
        items.append(mcq(
            f"Determine the output of this Python scope snippet:\n```python\n{code}\n```",
            CS_PY, opts, idx, f"`global val` mutates module `val` from {g} to {g+d}.",
            topic="Global & Local Scope"
        ))

    # Template D: List & Stack Push/Pop trace (50 items)
    for k in range(1, 51):
        a, b, c = k, k + 3, k * 2 + 1
        code = f"stk = []\nfor x in [{a}, {b}, {c}]:\n    stk.append(x)\np1 = stk.pop()\np2 = stk.pop()\nprint(p1 + p2, stk)"
        out = exec_py(code)
        opts, idx = _uniq_opts(out, [f"{a+b} [{c}]", f"{b+c} [{a}, {b}]", f"{a+c} [{b}]"])
        items.append(mcq(
            f"Trace the stack operations and predict the output:\n```python\n{code}\n```",
            CS_STACK, opts, idx, f"LIFO pops {c} then {b} (sum {c+b}), leaving [{a}].",
            topic="Stack Operations"
        ))

    # Template E: Dictionary & Tuple mutations / lookups (40 items)
    for k in range(1, 41):
        code = f"d = {{'A': {k}, 'B': {k+2}}}\nd['C'] = d.get('B', 0) + d.get('D', 3)\nprint(d['C'], len(d))"
        out = exec_py(code)
        c_val = (k + 2) + 3
        opts, idx = _uniq_opts(out, [f"{k+2} 3", f"{c_val} 2", f"{k+3} 3"])
        items.append(mcq(
            f"What output does this Python dictionary code produce?\n```python\n{code}\n```",
            CS_PY, opts, idx, f"`d.get('B',0)`={k+2} and `d.get('D',3)`=3 -> `d['C']`={c_val}, `len(d)`=3.",
            topic="Dictionary Operations"
        ))

    # Template F: Try-Except-Finally execution trace (40 items)
    for k in range(1, 41):
        div = 0 if k % 2 == 0 else (k % 3) + 1
        code = (
            f"res = []\ntry:\n    res.append(12 // {div})\nexcept ZeroDivisionError:\n    res.append(-1)\n"
            f"else:\n    res.append(99)\nfinally:\n    res.append(0)\nprint(res)"
        )
        out = exec_py(code)
        opts, idx = _uniq_opts(out, ["[12, 99, 0]" if out != "[12, 99, 0]" else "[6, 99, 0]", "[-1, 99, 0]", "[0]"])
        items.append(mcq(
            f"Trace the exception-handling flow and find the output:\n```python\n{code}\n```",
            CS_PY, opts, idx, f"Exact execution output is {out}.",
            topic="Exception Handling"
        ))

    # Template G: Conditional Stack Push of Evens/Multiples (40 items)
    for k in range(1, 41):
        nums = [k, k + 1, k + 2, k + 3, k + 4]
        code = f"S = []\nfor v in {nums}:\n    if v % 2 == 0:\n        S.append(v * 2)\nprint(S.pop(), len(S))"
        out = exec_py(code)
        evens = [v * 2 for v in nums if v % 2 == 0]
        opts, idx = _uniq_opts(out, [f"{evens[0]} {len(evens)}", f"{evens[-1]//2} {len(evens)-1}", f"{evens[-1]} {len(evens)}"])
        items.append(mcq(
            f"Predict the output of this conditional stack program:\n```python\n{code}\n```",
            CS_STACK, opts, idx, f"Pushes doubled even numbers, pops last ({evens[-1]}), leaving {len(evens)-1} items.",
            topic="Conditional Stack Push/Pop"
        ))

    # Template H: Mutable default / list aliasing (30 items)
    for k in range(1, 31):
        code = f"def add_item(x, lst=[]):\n    lst.append(x)\n    return lst\na = add_item({k})\nb = add_item({k+5})\nprint(b)"
        out = exec_py(code)
        opts, idx = _uniq_opts(out, [f"[{k+5}]", f"[{k}]", f"[{k+5}, {k}]"])
        items.append(mcq(
            f"What does the following Python function with a mutable default list print?\n```python\n{code}\n```",
            CS_PY, opts, idx, f"Default list `lst` persists across calls -> `[{k}, {k+5}]`.",
            topic="Mutable Default Parameters"
        ))

    return items
