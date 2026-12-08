"""
Objective MCQs & Multi-Part Objective Blocks (Q1: 4/6 Emp Skills, Q2-Q5: 5/6 Subject-Specific)
for CBSE Class 10 Information Technology (Code 402).
100% LibreOffice Writer, Calc, Base & Workplace Safety.
"""

import random
from .it_helpers import (
    mcq, obj_block,
    IT_EMP_COMM, IT_EMP_SELF, IT_EMP_ICT, IT_EMP_ENT, IT_EMP_GRN,
    IT_WRITER, IT_CALC, IT_BASE, IT_SAFE,
)


def get_it_emp_mcqs():
    raw = [
        (IT_EMP_COMM, "Which component of communication ensures the sender knows the receiver decoded the message accurately?", ["Feedback", "Noise", "Medium", "Encoding"], 0, "Feedback completes the two-way cycle."),
        (IT_EMP_COMM, "Facial expressions, posture, and hand gestures during an interview are examples of:", ["Non-verbal communication", "Written communication", "Visual chart", "Semantic noise"], 0, "Body language is non-verbal."),
        (IT_EMP_COMM, "Which 'C' of effective communication emphasizes including all necessary facts without leaving gaps?", ["Complete", "Concise", "Courteous", "Concrete"], 0, "Complete communication prevents follow-up confusion."),
        (IT_EMP_COMM, "Poor lighting, loud machinery, or weak microphone audio represent a:", ["Physical barrier", "Linguistic barrier", "Cultural barrier", "Feedback loop"], 0, "Environmental disruptions are physical barriers."),
        (IT_EMP_SELF, "Tracking tasks using a priority matrix and setting deadlines improves:", ["Time management", "Procrastination", "Burnout", "Stress"], 0, "Prioritizing reduces last-minute panic."),
        (IT_EMP_SELF, "Which letter in SMART goals requires setting realistic, attainable targets?", ["Achievable", "Specific", "Measurable", "Time-bound"], 0, "SMART = Specific, Measurable, Achievable, Realistic, Time-bound."),
        (IT_EMP_SELF, "Taking regular short walks, deep breathing, and maintaining 7–8 hours of sleep are healthy ways to:", ["Manage stress", "Ignore feedback", "Increase fatigue", "Avoid teamwork"], 0, "Balances physical and mental well-being."),
        (IT_EMP_SELF, "Working diligently without needing constant supervision demonstrates:", ["Self-motivation", "Dependency", "Indifference", "Avoidance"], 0, "Internal drive sustains productivity."),
        (IT_EMP_ICT, "Which key combination copies selected files or text to the clipboard?", ["Ctrl + C", "Ctrl + X", "Ctrl + V", "Ctrl + Z"], 0, "Ctrl+C copies; Ctrl+X cuts; Ctrl+V pastes."),
        (IT_EMP_ICT, "Unwanted bulk promotional emails sent to thousands of inboxes are called:", ["Spam", "Firewall", "Backup", "Driver"], 0, "Spam clutters inboxes and may hide phishing."),
        (IT_EMP_ICT, "Which maintenance utility removes temporary internet files and unnecessary caches to free disk space?", ["Disk Cleanup", "Screen Saver", "Mail Merge", "Calculator"], 0, "Improves storage availability."),
        (IT_EMP_ICT, "A hierarchical structure inside an Operating System used to group related files neatly is a:", ["Folder / Directory", "Pixel", "Primary Key", "Macro"], 0, "Folders organize files logically."),
        (IT_EMP_ENT, "Starting a small bakery after spotting unmet local demand for sugar-free cakes illustrates:", ["Entrepreneurship", "Wage employment", "Phishing", "Ergonomics"], 0, "Identifying opportunity and bearing risk."),
        (IT_EMP_ENT, "An entrepreneur who introduces a new eco-friendly packaging method demonstrates:", ["Innovation", "Imitation only", "Procrastination", "Rigidity"], 0, "Innovation differentiates products and cuts cost."),
        (IT_EMP_GRN, "Using solar panels and rainwater harvesting in an office supports:", ["Sustainable development & Green Skills", "Fossil fuel depletion", "E-waste dumping", "Paper waste"], 0, "Reduces carbon footprint and resource drain."),
        (IT_EMP_GRN, "Which UN Sustainable Development Goal focuses on 'Quality Education'?", ["SDG 4", "SDG 7", "SDG 13", "SDG 1"], 0, "SDG 4 promotes inclusive, equitable quality education."),
    ]
    return [mcq(q_t, chap, opts, idx, sol, topic=chap) for chap, q_t, opts, idx, sol in raw]


def get_it_subj_mcqs():
    raw = [
        # LibreOffice Writer (20)
        (IT_WRITER, "In LibreOffice Writer, which Style category controls page margins, headers, footers, and orientation?", ["Page Styles", "Character Styles", "Frame Styles", "List Styles"], 0, "Page Styles govern page layout."),
        (IT_WRITER, "Which LibreOffice Writer feature copies formatting rapidly to multiple non-adjacent text selections?", ["Fill Format Mode", "Goal Seek", "Mail Merge", "Subtotals"], 0, "Paint-bucket Fill Format tool in Styles deck."),
        (IT_WRITER, "What is the default file extension for a LibreOffice Writer document template?", [".ott", ".odt", ".ods", ".odb"], 0, "`.odt` = text document; `.ott` = text template."),
        (IT_WRITER, "Which LibreOffice Writer feature automatically builds a clickable chapter listing from Heading 1–3 styles?", ["Table of Contents (ToC)", "Track Changes", "Wrap Text", "Anchoring"], 0, "Insert -> Table of Contents and Index."),
        (IT_WRITER, "In LibreOffice Writer, which feature lets multiple reviewers highlight insertions and deletions for approval?", ["Track Changes", "Mail Merge", "Crop Image", "Page Break"], 0, "Edit -> Track Changes -> Record."),
        (IT_WRITER, "Which image arrangement option in LibreOffice Writer places text smoothly around all sides of a graphic?", ["Optimal Page Wrap / Page Wrap", "In Background", "Anchor to Character", "Flatten"], 0, "Text wrapping controls how text flows around images."),
        (IT_WRITER, "Which LibreOffice Writer feature merges a standard invitation letter with an address list to generate personalized letters?", ["Mail Merge", "Table of Contents", "Goal Seek", "Consolidate"], 0, "Combines main document with data source."),
        (IT_WRITER, "What is the shortcut key to open the Styles sidebar in LibreOffice Writer?", ["F11", "F5", "Ctrl + S", "Alt + F4"], 0, "F11 toggles Styles and Formatting."),
        (IT_WRITER, "Which graphic filter in LibreOffice Writer converts a colour photo into a two-tone sketch or grayscale?", ["Image Filter toolbar (e.g., Charcoal Sketch / Grayscale)", "AutoSum", "Primary Key", "Macro Recorder"], 0, "Built-in Writer image filters."),
        (IT_WRITER, "In LibreOffice Writer, 'Anchoring' an image determines:", ["The reference point (Page, Paragraph, or Character) to which the image stays attached", "Image file compression", "Font colour", "Print margin only"], 0, "Controls image positioning when text moves."),

        # LibreOffice Calc (24)
        (IT_CALC, "What is the file extension of a LibreOffice Calc spreadsheet?", [".ods", ".odt", ".odb", ".odp"], 0, "OpenDocument Spreadsheet (`.ods`)."),
        (IT_CALC, "Which cell reference remains fixed (`$A$1`) when a formula is copied across rows or columns in Calc?", ["Absolute Reference", "Relative Reference", "Circular Reference", "Dynamic Link"], 0, "`$` locks column and/or row."),
        (IT_CALC, "Which LibreOffice Calc What-If Analysis tool calculates the exact input value needed to achieve a desired formula target?", ["Goal Seek", "Consolidate", "Subtotal", "Filter"], 0, "Tools -> Goal Seek solves backwards for one variable."),
        (IT_CALC, "Which Calc tool finds optimal values across MULTIPLE variable cells subject to constraints?", ["Solver", "Goal Seek", "AutoFilter", "Freeze Rows"], 0, "Solver extends Goal Seek to multi-variable optimization."),
        (IT_CALC, "Which Calc feature combines numeric data from multiple worksheets (e.g., Q1–Q4 sheets) into one summary sheet?", ["Data -> Consolidate", "Track Changes", "Mail Merge", "Form Wizard"], 0, "Aggregates ranges across sheets using Sum/Average."),
        (IT_CALC, "Which Calc feature automatically groups sorted rows and inserts SUM/AVERAGE summaries per category?", ["Data -> Subtotals", "Goal Seek", "Conditional Formatting", "Scenario"], 0, "Subtotals computes group-wise aggregates."),
        (IT_CALC, "If cell A1=10, A2=20, A3=30 in Calc, what does `=SUM(A1:A3)/COUNT(A1:A3)` return?", ["20", "60", "3", "10"], 0, "60 / 3 = 20."),
        (IT_CALC, "In LibreOffice Calc, which feature records a sequence of repetitive keystrokes/steps for one-click replay?", ["Macro (Tools -> Macros -> Record Macro)", "Scenario", "Hyperlink", "Page Style"], 0, "Automates repetitive spreadsheet tasks."),
        (IT_CALC, "Which Calc feature allows multiple team members to edit the same spreadsheet simultaneously and review edits?", ["Tools -> Share Spreadsheet & Track Changes", "Goal Seek", "Subtotals", "Consolidate"], 0, "Supports collaborative editing."),
        (IT_CALC, "A cell reference written as `A$5` in LibreOffice Calc is a:", ["Mixed Reference (column A relative, row 5 absolute)", "Purely Relative Reference", "Purely Absolute Reference", "3D External Reference"], 0, "Only row 5 is locked with `$`."),

        # LibreOffice Base (26)
        (IT_BASE, "What is the file extension of a LibreOffice Base database file?", [".odb", ".ods", ".odt", ".sql"], 0, "OpenDocument Database (`.odb`)."),
        (IT_BASE, "Which key uniquely identifies every record (row) in a LibreOffice Base table and cannot contain NULL?", ["Primary Key", "Foreign Key", "Alternate Column", "Composite Label"], 0, "Enforces entity integrity."),
        (IT_BASE, "Which key in a child table links to the Primary Key of a parent table to enforce Referential Integrity?", ["Foreign Key", "Primary Key", "Candidate Key", "Super Key"], 0, "Maintains valid cross-table relationships."),
        (IT_BASE, "In LibreOffice Base, a row in a table is called a _____, and a column is called a _____.", ["Record (Tuple); Field (Attribute)", "Field; Record", "Form; Report", "Query; Macro"], 0, "Rows = records; Columns = fields."),
        (IT_BASE, "Which LibreOffice Base object provides a user-friendly screen layout for entering, viewing, and editing table records?", ["Form", "Report", "Table", "Query"], 0, "Forms simplify data entry; Reports format printable summaries."),
        (IT_BASE, "Which LibreOffice Base object formats query or table data into a clean printable summary?", ["Report", "Form", "Primary Key", "Relationship"], 0, "Reports generate formatted output for printing/PDF."),
        (IT_BASE, "Which SQL command retrieves specific rows and columns from a LibreOffice Base table?", ["SELECT", "UPDATE", "DELETE", "INSERT"], 0, "SELECT is DQL for data retrieval."),
        (IT_BASE, "Which SQL clause filters rows based on a condition in a SELECT query?", ["WHERE", "ORDER BY", "GROUP BY", "FROM"], 0, "WHERE filters individual rows."),
        (IT_BASE, "Which LibreOffice Base data type stores variable-length alphanumeric text such as student names or addresses?", ["Text [VARCHAR]", "Integer [INTEGER]", "Date [DATE]", "Yes/No [BOOLEAN]"], 0, "VARCHAR stores variable-length text."),
        (IT_BASE, "In a school database where one Class Teacher supervises many Students, what type of relationship exists between Teacher and Student?", ["One-to-Many (1:N)", "One-to-One (1:1)", "Many-to-Many (M:N)", "None"], 0, "One teacher -> many students."),

        # Workplace Health, Safety & Security (20)
        (IT_SAFE, "Adjusting chair height so forearms are parallel to the keyboard and monitor top is at eye level is part of:", ["Ergonomics", "Phishing", "Data Consolidation", "Referential Integrity"], 0, "Ergonomics prevents musculoskeletal strain and eye fatigue."),
        (IT_SAFE, "Which acronym summarizes the four steps for operating a portable Fire Extinguisher?", ["PASS (Pull, Aim, Squeeze, Sweep)", "PRICE", "SMART", "DBMS"], 0, "Pull pin, Aim at base, Squeeze lever, Sweep side to side."),
        (IT_SAFE, "Which class of fire involves energized electrical equipment like server racks and computers (requiring CO2/dry powder, NEVER water)?", ["Class C / Electrical Fire", "Class A (Wood/Paper)", "Class K (Cooking oil)", "Class D (Metals)"], 0, "Never spray water on live electrical fires."),
        (IT_SAFE, "Taking a 20-second break every 20 minutes to look 20 feet away (20-20-20 rule) prevents:", ["Computer Vision Syndrome / Eye Strain", "Carpal Tunnel only", "Fire hazards", "SQL injection"], 0, "Relaxes eye focusing muscles."),
        (IT_SAFE, "Carpal Tunnel Syndrome from prolonged improper wrist posture while typing is a:", ["Musculoskeletal / Repetitive Strain Injury (RSI)", "Electrical shock", "Chemical burn", "Biological hazard"], 0, "Prevented with neutral wrist alignment and wrist rests."),
        (IT_SAFE, "Keeping walkways free of loose power cables and wet floors prevents:", ["Slip, Trip, and Fall hazards", "Phishing attacks", "SQL errors", "Data redundancy"], 0, "Basic physical workplace safety."),
        (IT_SAFE, "Which emergency action comes FIRST if a colleague suffers an electric shock from a faulty socket?", ["Switch off the main power supply before touching the victim", "Pour water on the socket", "Pull the victim bare-handed with live power on", "Ignore it"], 0, "Disconnect power source first to avoid secondary electrocution."),
        (IT_SAFE, "Proper disposal of obsolete monitors, batteries, and circuit boards through certified recyclers manages:", ["E-Waste (Electronic Waste)", "Organic compost", "Medical waste", "Paper waste"], 0, "Prevents toxic heavy-metal (lead/mercury) leaching."),
    ]
    return [mcq(q_t, chap, opts, idx, sol, topic=chap) for chap, q_t, opts, idx, sol in raw]


def build_it_obj_blocks_and_flat():
    emp_mcqs = get_it_emp_mcqs()
    subj_mcqs = get_it_subj_mcqs()
    rng = random.Random(402)

    q1_blocks = []
    for p in range(44):
        sample = rng.sample(emp_mcqs, 6)
        q1_blocks.append(obj_block(
            f"Section A — Q1: Employability Skills (Set {p+1})",
            IT_EMP_COMM,
            sample,
            marks=4,
            rubric="1 mark per correct answer (attempt any 4 out of 6 = 4 marks).",
        ))

    q2_5_blocks = []
    for idx in range(176):
        sample = rng.sample(subj_mcqs, 6)
        chap = sample[0]["chapter"]
        q2_5_blocks.append(obj_block(
            f"Section A — Subject-Specific Objective Unit ({chap} — Set {idx+1})",
            chap,
            sample,
            marks=5,
            rubric="1 mark per correct answer (attempt any 5 out of 6 = 5 marks).",
        ))

    return emp_mcqs, subj_mcqs, q1_blocks, q2_5_blocks
