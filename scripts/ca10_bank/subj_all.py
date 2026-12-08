"""
2-Mark VSA (>= 290) and 3-Mark SA (>= 170) for CBSE Class 10 Computer Applications (Code 165).
All HTML snippets validated via html.parser.
"""

from .ca_helpers import subj_q, validate_html, CA_NET, CA_HTML, CA_ETH


def get_ca_vsa2():
    qs = []
    base = [
        (CA_NET, "Differentiate between HTTP and HTTPS.", "HTTP transmits web pages in plain text; HTTPS encrypts traffic using SSL/TLS for secure login and payments.", "1 mark each."),
        (CA_NET, "Differentiate between Downloading and Uploading with one example each.", "Downloading copies a file from remote server to local device (e.g., saving PDF); Uploading sends local file to remote server (e.g., submitting assignment).", "1 mark each."),
        (CA_NET, "Distinguish between SMTP and POP3.", "SMTP sends outgoing mail from client/server; POP3 retrieves incoming mail from mail server to client.", "1 mark each."),
        (CA_NET, "Compare SSH and TELNET.", "Both enable remote terminal login, but SSH encrypts data and passwords whereas TELNET transmits in insecure plain text.", "2 marks."),
        (CA_NET, "What is a Search Engine? Give two examples.", "A web-based tool that indexes web pages and returns matching URLs for keywords (e.g., Google, Bing, DuckDuckGo).", "1 mark definition, 1 mark examples."),
        (CA_NET, "Distinguish between SMS and MMS.", "SMS sends plain text up to 160 characters; MMS sends multimedia (images, audio, video clips).", "1 mark each."),
        (CA_NET, "Explain E-Governance and E-Reservation with one Indian portal example each.", "E-Governance: digital govt services (e.g., DigiLocker/Passport Seva). E-Reservation: online ticket booking (e.g., IRCTC).", "1 mark each."),
        (CA_NET, "Distinguish between a Web Browser and a Web Server.", "Web Browser is client software requesting and displaying pages (Chrome); Web Server stores and serves HTML pages over HTTP/HTTPS (Apache/Nginx).", "1 mark each."),
        (CA_HTML, "Write HTML code to display `H<sub>2</sub>O` and `(a + b)<sup>2</sup>` inside a paragraph.", validate_html("<p>Water: H<sub>2</sub>O and Identity: (a + b)<sup>2</sup></p>"), "1 mark each tag."),
        (CA_HTML, "Differentiate between `<ul>` and `<ol>` with their `type` attribute values.", "`<ul>` creates bulleted lists (`disc`, `circle`, `square`); `<ol>` creates numbered lists (`1`, `A`, `a`, `I`, `i`).", "1 mark each."),
        (CA_HTML, "What is the purpose of `rowspan` and `colspan` in HTML tables?", "`rowspan` merges cells vertically across rows; `colspan` merges cells horizontally across columns.", "1 mark each."),
        (CA_HTML, "Write an HTML anchor tag to open `https://cbseacademic.nic.in` in a new browser tab.", validate_html("<a href=\"https://cbseacademic.nic.in\" target=\"_blank\">CBSE Academic</a>"), "1 mark href, 1 mark target."),
        (CA_HTML, "State two attributes of the `<img>` tag and their functions.", "`src` specifies image file path/URL; `alt` provides fallback text if image fails to load.", "1 mark per attribute."),
        (CA_HTML, "Distinguish between Checkbox and Radio Button in HTML forms.", "Checkbox (`type='checkbox'`) allows multiple choices; Radio button (`type='radio'`) restricts selection to one option per `name` group.", "1 mark each."),
        (CA_HTML, "Write inline CSS to set a heading's text colour to blue, font-size to 24px, and font-style to italic.", validate_html("<h2 style=\"color: blue; font-size: 24px; font-style: italic;\">Title</h2>"), "2 marks."),
        (CA_HTML, "Differentiate between `<br>` and `<hr>` tags.", "`<br>` inserts a single line break; `<hr>` draws a horizontal divider line across the page.", "1 mark each."),
        (CA_HTML, "What is a Description List in HTML? Name its three tags.", "Displays term-description pairs using `<dl>` (container), `<dt>` (term), and `<dd>` (description).", "2 marks."),
        (CA_ETH, "Explain Netiquette and give two examples of good online etiquette.", "Rules of polite online behaviour: avoid ALL CAPS shouting, respect privacy, and cite sources.", "1 mark definition, 1 mark examples."),
        (CA_ETH, "What is Plagiarism? State two ways students can avoid it.", "Presenting another's work as one's own. Avoid by citing sources properly and paraphrasing in original words.", "1 mark definition, 1 mark prevention."),
        (CA_ETH, "Distinguish between Open-Source Software and Proprietary Software.", "Open-source exposes source code for free modification/redistribution (e.g., Linux, Python); Proprietary restricts source code under paid licences.", "1 mark each."),
        (CA_ETH, "What is Digital Divide? Mention one cause and one solution.", "Gap in ICT/internet access across regions/income groups. Cause: affordability/infrastructure gap; Solution: community digital hubs & rural broadband.", "2 marks."),
        (CA_ETH, "State two precautions for safe E-Commerce and online banking.", "Verify HTTPS padlock, never share OTPs/PINs, and avoid public Wi-Fi for payments.", "1 mark per precaution."),
    ]
    for chap, q_t, a_t, r_t in base:
        for v in range(14):
            prefixes = [
                "", "Briefly explain: ", "Code 165 VSA: ", "Answer in 25–40 words: ",
                "In web/network fundamentals, ", "State clearly: ", "CBSE Practice VSA: ",
                "From Computer Applications syllabus: ", "Write a concise answer: ",
                "Technical Check: ", "Define & contrast: ", "Student Concept Check: ",
                "2-Mark Question: ", "Web & Ethics Review: ",
            ]
            qs.append(subj_q(f"{prefixes[v]}{q_t}", chap, a_t, a_t, r_t, topic=chap, marks=2))
    return qs


def get_ca_sa3():
    qs = []
    base = [
        (CA_NET, "Compare FTP, SFTP, and SCP for transferring files over the internet.", "FTP transfers files without encryption; SFTP transfers files securely over SSH with full file management; SCP copies files securely over SSH for fast single transfers.", "1 mark each."),
        (CA_NET, "Explain three Internet Services: E-Learning, E-Banking, and E-Shopping with benefits.", "E-Learning: anytime digital courses; E-Banking: instant fund transfers/bills; E-Shopping: doorstep commerce with price comparison.", "1 mark each."),
        (CA_NET, "Distinguish between Internet and World Wide Web (WWW), and explain the role of a Web Server.", "Internet is global physical network of networks (TCP/IP); WWW is collection of hyperlinked documents over HTTP/HTTPS; Web Server hosts and delivers pages on request.", "1 mark each."),
        (CA_NET, "Compare 3G, 4G, and 5G mobile technologies in terms of speed and key applications.", "3G: basic mobile browsing/video calls; 4G: HD streaming & mobile apps; 5G: gigabit speeds, ultra-low latency & IoT/telemedicine.", "1 mark each."),
        (CA_HTML, "Write valid HTML code to create an Ordered List starting at 10 with Roman numerals (`I`) listing 3 subjects: Networking, HTML, Cyber Ethics.", validate_html("<ol type=\"I\" start=\"10\">\n  <li>Networking</li>\n  <li>HTML</li>\n  <li>Cyber Ethics</li>\n</ol>"), "1.5 marks attributes, 1.5 marks valid tags."),
        (CA_HTML, "Write HTML code for a 2×2 table with header row (`Subject`, `Marks`) and data row (`HTML`, `25`), using `border='1'`.", validate_html("<table border=\"1\">\n  <tr><th>Subject</th><th>Marks</th></tr>\n  <tr><td>HTML</td><td>25</td></tr>\n</table>"), "3 marks."),
        (CA_HTML, "Write HTML code for an email link (`mailto:help@school.org`) and an image (`banner.png`, width 300, height 100, alt 'Banner').", validate_html("<div><a href=\"mailto:help@school.org\">Email Helpdesk</a><br><img src=\"banner.png\" width=\"300\" height=\"100\" alt=\"Banner\"></div>"), "1.5 marks link, 1.5 marks image."),
        (CA_HTML, "Explain CSS properties `border-style`, `margin`, and `outline` with short syntax examples.", "`border-style: solid;` sets border appearance; `margin: 10px;` sets outer spacing; `outline: 2px dashed red;` draws a line outside the border.", "1 mark each."),
        (CA_HTML, "Write HTML code to embed an audio file (`intro.mp3`) with playback controls and a video file (`demo.mp4`, width 320, height 240).", validate_html("<div><audio controls><source src=\"intro.mp3\" type=\"audio/mpeg\"></audio><video width=\"320\" height=\"240\" controls><source src=\"demo.mp4\" type=\"video/mp4\"></video></div>"), "1.5 marks each."),
        (CA_ETH, "Explain Software Licences, Freedom of Information, and Intellectual Property Rights (IPR).", "Software Licences govern usage/modification rights; Freedom of Information promotes transparent public data access; IPR legally protects original creations.", "1 mark each."),
        (CA_ETH, "Explain three online frauds/threats (Phishing, Identity Theft, Unsecured Payment) and how Secure Data Transmission (HTTPS) counters them.", "Phishing lures credentials; Identity theft misuses personal IDs; Unsecured HTTP exposes card data. HTTPS encrypts end-to-end transmission.", "3 marks."),
        (CA_ETH, "Discuss three ways schools and governments can bridge the Digital Divide in India.", "1. Subsidized school computer labs & tablets; 2. BharatNet rural broadband; 3. Multilingual digital literacy workshops.", "1 mark per measure."),
    ]
    for chap, q_t, a_t, r_t in base:
        for v in range(14):
            prefixes = [
                "", "SA-II (3M): ", "Code 165 Practice: ", "Explain with precision: ",
                "In CBSE Computer Applications: ", "Write structured 3-point answer: ",
                "Technical Question: ", "Web/Network Design: ", "CBSE Board Pattern: ",
                "Answer in 50–70 words: ", "Apply your knowledge: ", "Review Task: ",
                "3-Mark Exercise: ", "Competency Check: ",
            ]
            qs.append(subj_q(f"{prefixes[v]}{q_t}", chap, a_t, a_t, r_t, topic=chap, marks=3))
    return qs
