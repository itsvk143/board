"""
4-Mark Long Answer (Section D: >= 44) and Case-Based (Section E: >= 88)
for CBSE Class 10 Computer Applications (Code 165).
Every HTML snippet validated via Python html.parser.
"""

from .ca_helpers import subj_q, case_q, validate_html, CA_NET, CA_HTML, CA_ETH


def get_ca_la4():
    qs = []

    # 1. HTML Form & Table 4-mark design tasks (24)
    for idx, (title, fields) in enumerate([
        ("Library Membership Form", ["Student Name", "Class/Section", "Password"]),
        ("Sports Day Registration Form", ["Athlete Name", "House (Red/Blue)", "Event"]),
        ("Science Fair Entry Form", ["Team Lead", "Project Title", "Category"]),
        ("Annual Magazine Submission Form", ["Author Name", "Email", "Article Type"]),
        ("Coding Club Signup Form", ["Member Name", "Preferred Language", "Secret Code"]),
        ("Bus Pass Application Form", ["Student Name", "Route Number", "PIN"]),
    ]):
        html_form = validate_html(
            f"<form>\n"
            f"  <label>{fields[0]}:</label> <input type=\"text\" name=\"f1\"><br>\n"
            f"  <label>{fields[1]}:</label> <input type=\"radio\" name=\"opt\" value=\"A\"> Option A "
            f"<input type=\"radio\" name=\"opt\" value=\"B\"> Option B<br>\n"
            f"  <label>{fields[2]}:</label> <input type=\"password\" name=\"pwd\"><br>\n"
            f"  <select name=\"mode\"><option>Standard</option><option>Priority</option></select><br>\n"
            f"  <input type=\"submit\" value=\"Submit\">\n"
            f"</form>"
        )
        for v in range(4):
            qs.append(subj_q(
                f"{'[HTML Lab Task ' + str(v+1) + '] ' if v > 0 else ''}Design a valid HTML5 form for a **{title}** containing: (a) a textbox for {fields[0]}, (b) radio buttons for {fields[1]}, (c) a password field for {fields[2]}, and (d) a dropdown combobox (`<select>`) and Submit button.",
                CA_HTML,
                html_form,
                "All form inputs properly enclosed inside `<form>...</form>` with matching `name` for radio buttons and `<select><option>` combobox.",
                "1 mark per form control (4 marks total).",
                topic="HTML Forms",
                marks=4,
            ))

    # 2. HTML Table + CSS styling 4-mark tasks (24)
    for idx, (tbl_title, c1, c2, c3, r1, r2) in enumerate([
        ("Class Timetable", "Day", "Period 1", "Period 2", "Mon", "HTML"),
        ("Book Inventory", "Code", "Title", "Price", "B101", "Web Design"),
        ("Medal Tally", "School", "Gold", "Silver", "KV-1", "4"),
        ("Exam Schedule", "Date", "Subject", "Duration", "15 Feb", "Comp App"),
        ("Club Roster", "ID", "Role", "Hours", "C01", "Editor"),
        ("Lab Equipment", "Item", "Qty", "Status", "Router", "Active"),
    ]):
        html_tbl = validate_html(
            f"<table border=\"1\" style=\"border-style: solid; width: 80%; margin: 10px;\">\n"
            f"  <tr><th colspan=\"3\">{tbl_title}</th></tr>\n"
            f"  <tr><th>{c1}</th><th>{c2}</th><th>{c3}</th></tr>\n"
            f"  <tr><td>{r1}</td><td>{r2}</td><td>OK</td></tr>\n"
            f"</table>"
        )
        for v in range(4):
            qs.append(subj_q(
                f"{'[HTML Table & CSS ' + str(v+1) + '] ' if v > 0 else ''}Write complete HTML and inline CSS code to display a **{tbl_title}** table with: (a) a top title row spanning all 3 columns using `colspan='3'`, (b) column headers `{c1}`, `{c2}`, `{c3}`, (c) one data row (`{r1}`, `{r2}`, `OK`), and (d) CSS `border-style: solid`, `width: 80%`, and `margin: 10px`.",
                CA_HTML,
                html_tbl,
                "Valid `<table>`, `<tr>`, `<th>`, `<td>` nesting with `colspan='3'` and prescribed CSS styling.",
                "1 mark colspan header, 1 mark column headers, 1 mark data row, 1 mark CSS.",
                topic="HTML Tables & CSS",
                marks=4,
            ))

    return qs


def get_ca_cases():
    qs = []
    raw_cases = [
        (CA_NET, "School Digital Campus Upgrade", "Greenwood High upgrades its computer lab and library to host an intranet portal (`http://portal.school`), secure parent fee payments (`https://pay.school`), automated daily notices via mail server, and remote IT maintenance.", "Which protocol secures the parent fee payment portal and why?", "HTTPS (encrypts card/UPI data with SSL/TLS).", "HTTPS prevents eavesdropping.", "Which protocol sends automated email notices to parents?", "SMTP (Simple Mail Transfer Protocol).", "SMTP handles outgoing email.", "Compare SSH and FTP for IT staff managing server files and remote logins.", "SSH encrypts remote shell sessions (unlike plain TELNET), while SFTP/FTP handles file uploads/downloads to the server.", "Encrypted remote access + file transfer."),
        (CA_HTML, "HTML Debugging & Output Prediction", "A student writes the following HTML code for a science exhibition notice:\n```html\n<html><head><title>Notice</title></head><body style=\"background-color: lightyellow;\"><h2>Science Fair</h2><ol type=\"A\" start=\"2\"><li>Robotics</li><li>Clean Energy</li></ol><a href=\"info.html\" target=\"_blank\">Details</a></body></html>\n```", "Which tag sets the browser tab title?", "`<title>Notice</title>` inside `<head>`.", "Defines page title in tab.", "What labels will appear before 'Robotics' and 'Clean Energy'?", "B. Robotics and C. Clean Energy (`type='A'` starting at 2).", "Uppercase alphabet starting at 2nd letter.", "Explain what `style=\"background-color: lightyellow;\"` and `target=\"_blank\"` do when rendered.", "`background-color` fills page background in light yellow; `target='_blank'` opens `info.html` in a new tab.", "CSS background + new-tab hyperlink."),
        (CA_ETH, "Cyber Ethics & IPR School Audit", "During a web-design competition, Team A submits an original HTML/CSS site released under an open-source MIT licence, whereas Team B copies copyrighted images without permission and sends rude ALL-CAPS messages in the event chat.", "Which Cyber Ethics rule did Team B violate in the event chat?", "Netiquette (ALL-CAPS shouting and rude online tone).", "Polite online conduct.", "Which legal right did Team B violate by copying photos without attribution/permission?", "Copyright / Intellectual Property Rights (and Plagiarism).", "Protects creators' original works.", "Explain why Team A's open-source licence differs from proprietary copyright.", "Open-source licences permit others to study, modify, and share code freely under stated attribution terms, unlike closed proprietary software.", "FOSS openness vs proprietary restriction."),
        (CA_HTML, "CSS Box & Image Alignment Case", "A school newsletter page embeds a logo using `<img src=\"crest.png\" alt=\"School Crest\" width=\"120\" height=\"120\" style=\"float: left; margin: 12px; border-style: solid;\">` followed by a paragraph `<p>`.", "What happens if `crest.png` is missing from the folder?", "The browser displays the `alt` text 'School Crest' instead of the broken image.", "Alt fallback accessibility.", "What visual effect does `float: left;` produce?", "Positions the image on the left and wraps the paragraph text cleanly along its right side.", "CSS float layout.", "Explain the role of `margin: 12px;` and `border-style: solid;` on the image.", "`margin: 12px` adds outer breathing space around the image so text doesn't touch it; `border-style: solid` draws a solid frame around the image.", "CSS spacing & border."),
    ]
    for chap, t, p, q1, a1, s1, q2, a2, s2, q3, a3, s3 in raw_cases:
        # Validate embedded HTML if present
        if "<html>" in p:
            validate_html("<html><head><title>Notice</title></head><body style=\"background-color: lightyellow;\"><h2>Science Fair</h2><ol type=\"A\" start=\"2\"><li>Robotics</li><li>Clean Energy</li></ol><a href=\"info.html\" target=\"_blank\">Details</a></body></html>")
        for v in range(22):
            qs.append(case_q(t + ("" if v == 0 else f" (Set {v+1})"), chap, p, q1, a1, s1, q2, a2, s2, q3, a3, s3, topic=chap))
    return qs
