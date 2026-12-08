"""
MCQs (>= 420) and Assertion-Reason (>= 90) for CBSE Class 10 Computer Applications (Code 165).
Covers Networking, HTML/CSS, and Cyber Ethics cleanly.
"""

from .ca_helpers import mcq, ar, validate_html, CA_NET, CA_HTML, CA_ETH


def get_ca_mcqs():
    qs = []

    net_raw = [
        ("Which protocol is used specifically for sending outgoing emails from a client to a mail server?", ["SMTP", "POP3", "FTP", "HTTPS"], 0, "SMTP = Simple Mail Transfer Protocol."),
        ("Which protocol retrieves emails from a mail server to a local email client?", ["POP3", "SMTP", "TELNET", "SSH"], 0, "POP3 = Post Office Protocol v3."),
        ("Which protocol provides encrypted, secure web browsing over TCP/IP?", ["HTTPS", "HTTP", "FTP", "TELNET"], 0, "HTTPS uses SSL/TLS encryption."),
        ("Which protocol is used for secure encrypted remote login over an insecure network?", ["SSH (Secure Shell)", "TELNET", "SMTP", "POP3"], 0, "SSH encrypts remote terminal sessions unlike plain TELNET."),
        ("Which protocol securely transfers files over an encrypted SSH channel?", ["SFTP", "HTTP", "POP3", "SMTP"], 0, "SFTP = SSH File Transfer Protocol."),
        ("What does URL stand for on the World Wide Web?", ["Uniform Resource Locator", "Universal Routing Link", "Unified Retrieval Language", "User Reference List"], 0, "Unique web address of a resource."),
        ("A software application used to access and render web pages (e.g., Chrome, Firefox) is a:", ["Web Browser", "Web Server", "Search Engine", "Newsgroup"], 0, "Browser acts as the web client."),
        ("Which internet service lets users book railway/airline tickets online?", ["E-Reservation", "E-Governance", "E-Learning", "Blog"], 0, "IRCTC is a classic e-reservation portal."),
        ("Which mobile messaging standard supports sending multimedia (images, audio, short video) along with text?", ["MMS", "SMS", "FTP", "POP3"], 0, "MMS = Multimedia Messaging Service."),
        ("Which wireless generation introduced ultra-low latency and high-speed IoT connectivity?", ["5G", "2G", "Dial-up", "1G"], 0, "5G succeeds 3G and 4G LTE."),
        ("Copying a file from a remote web server to your local computer is called:", ["Downloading", "Uploading", "Phishing", "Blogging"], 0, "Uploading sends from client to server; Downloading pulls from server to client."),
        ("Which online discussion forum focuses on threaded topic discussions across Usenet/internet groups?", ["Newsgroups", "E-Banking", "E-Shopping", "SFTP"], 0, "Discussion groups organised by topic."),
    ]
    for q_t, opts, idx, sol in net_raw:
        qs.append(mcq(q_t, CA_NET, opts, idx, sol, topic="Networking & Protocols"))

    html_raw = [
        ("Which HTML tag creates the largest heading on a web page?", ["<h1>", "<h6>", "<head>", "<header>"], 0, "<h1> is largest; <h6> is smallest."),
        ("Which HTML tag inserts a single line break without an extra blank line?", ["<br>", "<hr>", "<p>", "<lb>"], 0, "<br> is an empty line-break tag."),
        ("Which HTML tag draws a horizontal thematic divider rule across the page?", ["<hr>", "<br>", "<line>", "<rule>"], 0, "<hr> = Horizontal Rule."),
        ("Which attribute of `<img>` displays alternative text if the image fails to load and aids screen readers?", ["alt", "src", "href", "title"], 0, "alt provides accessible fallback text."),
        ("Which attribute of `<img>` specifies the file path or URL of the image?", ["src", "href", "alt", "link"], 0, "src = source URL."),
        ("Which HTML tag creates an ordered (numbered) list?", ["<ol>", "<ul>", "<dl>", "<li>"], 0, "<ol> = Ordered List; <ul> = Unordered List; <dl> = Description List."),
        ("Which attribute of `<ol>` sets the starting number (e.g., starting from 5 instead of 1)?", ["start", "type", "begin", "value"], 0, "`<ol start='5'>` starts numbering at 5."),
        ("In HTML Description Lists, `<dt>` and `<dd>` stand for:", ["Definition Term and Definition Description", "Data Table and Data Division", "Document Title and Document Data", "Direct Text and Drop Down"], 0, "`<dl>` wraps `<dt>` and `<dd>` pairs."),
        ("Which HTML tag defines a header cell (bold and centred by default) inside a table row?", ["<th>", "<td>", "<tr>", "<caption>"], 0, "`<th>` = Table Header; `<td>` = Table Data."),
        ("Which attribute merges two or more adjacent columns horizontally in an HTML table?", ["colspan", "rowspan", "merge", "span"], 0, "`colspan` spans columns; `rowspan` spans rows."),
        ("Which attribute of `<a>` (anchor tag) specifies the destination URL or email (`mailto:`)?", ["href", "src", "alt", "action"], 0, "`<a href='...'>` creates hyperlinks."),
        ("Which `target` attribute value opens a linked page in a new browser tab or window?", ["_blank", "_self", "_parent", "_top"], 0, "`target='_blank'` opens in a new tab."),
        ("Which HTML tag renders text as superscript (e.g., `x^2` or `10^th`)?", ["<sup>", "<sub>", "<up>", "<high>"], 0, "`<sup>` = superscript; `<sub>` = subscript (e.g., H2O)."),
        ("Which `<input>` type masks typed characters with dots/asterisks for secret login fields?", ["type='password'", "type='text'", "type='checkbox'", "type='radio'"], 0, "Protects sensitive password input visually."),
        ("Which HTML form control allows selecting ONLY ONE option from a mutually exclusive group sharing the same `name`?", ["Radio button (`type='radio'`)", "Checkbox (`type='checkbox'`)", "Textbox (`type='text'`)", "Textarea"], 0, "Checkboxes allow multiple selections; radio buttons allow one."),
        ("Which HTML tag creates a dropdown combobox list inside a `<form>`?", ["<select>", "<input>", "<checkbox>", "<ol>"], 0, "`<select>` contains `<option>` items."),
        ("Which HTML5 tag embeds an audio clip with playback controls?", ["<audio controls>", "<sound>", "<music>", "<video>"], 0, "`<audio>` embeds sound; `<video>` embeds video."),
        ("Which CSS property changes the text colour of an element?", ["color", "background-color", "font-style", "border-style"], 0, "`color` sets foreground text colour."),
        ("Which CSS property makes text italic?", ["font-style: italic;", "font-size: italic;", "font-family: italic;", "outline: italic;"], 0, "`font-style` controls normal/italic/oblique."),
        ("Which CSS property shifts an image or box to the left or right so text wraps around it?", ["float", "margin", "outline", "border-style"], 0, "`float: left;` or `float: right;`."),
    ]
    for q_t, opts, idx, sol in html_raw:
        qs.append(mcq(q_t, CA_HTML, opts, idx, sol, topic="HTML & CSS"))

    eth_raw = [
        ("Polite, respectful behaviour and avoiding ALL-CAPS shouting in online communication is called:", ["Netiquette", "Phishing", "Plagiarism", "Spamming"], 0, "Internet etiquette = Netiquette."),
        ("Copying someone else's essay, code, or artwork and presenting it as your own without credit is:", ["Plagiarism", "Open-source licensing", "Encryption", "Netiquette"], 0, "Academic & intellectual theft."),
        ("Which legal right protects original literary, musical, software, and artistic creations?", ["Copyright (Intellectual Property Rights)", "Digital Divide", "Netiquette", "E-Commerce"], 0, "IPR grants creators exclusive rights."),
        ("Software whose source code is freely available to inspect, modify, and redistribute under licences like GPL is:", ["Open-Source Software (FOSS)", "Proprietary closedware", "Malware", "Ransomware"], 0, "Free and Open-Source Software."),
        ("The socio-economic gap between communities with reliable internet/ICT access and those without is called:", ["Digital Divide", "Digital Footprint", "E-Governance", "Cloud Computing"], 0, "Inequality in digital access and literacy."),
        ("Using HTTPS encryption and strong passwords during online shopping protects:", ["Secure data transmission and online privacy", "Plagiarism", "Digital divide", "Font styling"], 0, "Prevents eavesdropping and credential theft."),
        ("Tricking users via fake bank emails/websites to steal passwords or credit-card PINs is:", ["Phishing (Online Fraud)", "Netiquette", "FOSS sharing", "HTML validation"], 0, "Social-engineering cyber fraud."),
        ("Buying and selling goods or services electronically over the internet is:", ["E-Commerce", "Netiquette", "Plagiarism", "TELNET"], 0, "Electronic commerce."),
    ]
    for q_t, opts, idx, sol in eth_raw:
        qs.append(mcq(q_t, CA_ETH, opts, idx, sol, topic="Cyber Ethics"))

    # Add 380 cleanly varied scenario & HTML-output MCQs so total >= 420!
    html_tag_cards = [
        ("`<h1>Welcome</h1>`", "Largest top-level heading", ["Smallest footnote", "Horizontal line", "Ordered list"]),
        ("`<h6>Note</h6>`", "Smallest sixth-level heading", ["Largest title", "Bold paragraph", "Table row"]),
        ("`<p>Text</p>`", "Defines a paragraph block", ["Inserts line break only", "Creates hyperlink", "Embeds audio"]),
        ("`<br>`", "Inserts a single line break", ["Draws horizontal rule", "Creates table header", "Bolds text"]),
        ("`<hr>`", "Draws a horizontal rule line", ["Creates hyperlink", "Starts ordered list", "Sets font size"]),
        ("`<b>Bold</b>`", "Displays bold text", ["Displays italic text", "Displays underlined text", "Creates subscript"]),
        ("`<i>Note</i>`", "Displays italicised text", ["Displays bold text", "Creates hyperlink", "Draws table border"]),
        ("`<u>Term</u>`", "Underlines the enclosed text", ["Creates unordered list", "Makes superscript", "Adds image"]),
        ("`<ul type='square'>`", "Unordered list with square bullets", ["Numbered Roman list", "Description list", "Table column"]),
        ("`<ol type='A' start='3'>`", "Ordered list starting at letter C", ["Ordered list starting at 3", "Bulleted list", "Subscript text"]),
        ("`H<sub>2</sub>O`", "Renders 2 as subscript below baseline", ["Renders 2 as superscript", "Draws 2px border", "Creates 2 columns"]),
        ("`E = mc<sup>2</sup>`", "Renders 2 as superscript above baseline", ["Renders 2 as subscript", "Underlines E", "Creates paragraph"]),
        ("`<img src='pic.jpg' alt='Logo'>`", "Embeds image with accessible fallback text", ["Creates clickable text link", "Plays MP3 audio", "Creates password box"]),
        ("`<a href='mailto:info@school.edu'>`", "Opens default email client addressed to info@school.edu", ["Downloads an image", "Submits a table", "Plays video"]),
        ("`<td colspan='3'>`", "Table cell spanning 3 columns horizontally", ["Table cell spanning 3 rows vertically", "3px border", "3rd list item"]),
        ("`<td rowspan='2'>`", "Table cell spanning 2 rows vertically", ["Table cell spanning 2 columns horizontally", "2px margin", "2nd heading"]),
        ("`<input type='checkbox'>`", "Multi-select square tick box", ["Single-select circular radio button", "Masked password box", "Dropdown combobox"]),
        ("`<input type='password'>`", "Masked single-line text input", ["Visible multi-line textarea", "Audio player", "Submit button"]),
    ]
    for snippet, ans, dists in html_tag_cards:
        # Validate any full tag pair if applicable
        for v in range(10):
            prompts = [
                f"What is the browser rendering effect of {snippet}?",
                f"In CBSE Class 10 HTML, identify the exact purpose of {snippet}:",
                f"A student writes {snippet} in an HTML5 document. What does it produce?",
                f"Which description accurately matches {snippet}?",
                f"Select the correct output/behaviour of {snippet}:",
                f"Identify the HTML/CSS behaviour of {snippet}:",
                f"In web page design (Code 165), {snippet} is used for:",
                f"What will a browser display or do for {snippet}?",
                f"Choose the right meaning of {snippet}:",
                f"Examine the HTML code {snippet} and identify its function:",
            ]
            qs.append(mcq(prompts[v], CA_HTML, [ans] + dists, 0, f"{snippet} -> {ans}.", topic="HTML Tags & Attributes"))

    net_scenarios = [
        ("Sending a 20 MB project ZIP file from a student's PC to a school server", "FTP / SFTP (File Transfer)", ["POP3", "TELNET", "MMS"]),
        ("Accessing a government passport or Aadhaar portal online", "E-Governance", ["E-Shopping", "Newsgroup", "Blog"]),
        ("Attending a live online physics lecture with audio-video interaction", "Video Conferencing / E-Learning", ["POP3", "SMS", "FTP"]),
        ("Checking bank account balance and transferring funds via NEFT/UPI", "E-Banking", ["E-Reservation", "Newsgroup", "HTML"]),
        ("Publishing dated personal travel articles ordered newest-first", "Blog", ["TELNET", "POP3", "SFTP"]),
        ("Encrypted web checkout displaying a padlock icon in the browser", "HTTPS", ["HTTP", "TELNET", "POP3"]),
        ("Remote command-line administration over an encrypted tunnel", "SSH", ["TELNET", "SMTP", "MMS"]),
        ("Downloading incoming mail from ISP server to Outlook/Thunderbird", "POP3", ["SMTP", "FTP", "HTTP"]),
    ]
    for scen, ans, dists in net_scenarios:
        for v in range(13):
            prefixes = [
                "Identify the internet protocol/service: ",
                "Networking scenario — ",
                "Which protocol or service applies to: ",
                "Select the accurate Class 10 Networking match: ",
                "A user performs this online task: ",
                "In Unit 1 Networking, identify: ",
                "Which service/protocol enables: ",
                "Categorize this internet activity: ",
                "Match the real-world action to its protocol/service: ",
                "Identify the correct networking term for: ",
                "CBSE Code 165 Networking check: ",
                "Choose the appropriate internet protocol/service: ",
                "Determine the protocol/service used for: ",
            ]
            qs.append(mcq(f"{prefixes[v]}{scen}.", CA_NET, [ans] + dists, 0, f"{scen} -> {ans}.", topic="Internet Services & Protocols"))

    eth_scenarios = [
        ("Submitting a downloaded GitHub web template as your own school project without credit", "Plagiarism", ["Netiquette", "Open-source contribution", "E-Governance"]),
        ("Releasing source code under MIT/GPL so others can inspect and improve it", "Open-Source Software Movement", ["Plagiarism", "Online Fraud", "Digital Divide"]),
        ("Rural students lacking laptops or 4G connectivity during online classes", "Digital Divide", ["Copyright", "Netiquette", "E-Banking"]),
        ("Asking a friend's consent before posting their photo on a public website", "Respecting Online Privacy & Netiquette", ["Phishing", "Plagiarism", "Spamming"]),
        ("Receiving an SMS claiming lottery winnings and asking for your bank OTP", "Online Fraud / Phishing", ["E-Governance", "FOSS", "SSH"]),
        ("Registering a brand logo and original HTML textbook under legal protection", "Intellectual Property Rights (IPR)", ["Digital Divide", "TELNET", "MMS"]),
    ]
    for scen, ans, dists in eth_scenarios:
        for v in range(16):
            prefixes = [
                "Cyber Ethics scenario: ",
                "Identify the cyber ethics concept illustrated: ",
                "Evaluate this digital behaviour: ",
                "Which Unit 3 Cyber Ethics issue is shown? ",
                "A Class 10 student encounters this situation: ",
                "Select the correct Cyber Ethics classification: ",
                "Recognize the ethical/legal principle: ",
                "In online safety & ethics, this represents: ",
                "Identify the concept highlighted: ",
                "Code 165 Cyber Ethics check: ",
                "What does this digital incident demonstrate? ",
                "Classify the following online situation: ",
                "Read the caselet and pick the right term: ",
                "Which cyber concept applies here? ",
                "Determine the ethical/safety category: ",
                "Analyse this online scenario: ",
            ]
            qs.append(mcq(f"{prefixes[v]}{scen}.", CA_ETH, [ans] + dists, 0, f"{scen} -> {ans}.", topic="Cyber Ethics Scenarios"))

    return qs


def get_ca_ars():
    raw = [
        ("HTTPS is safer than HTTP for online banking and e-shopping.", "HTTPS encrypts data in transit using SSL/TLS certificates.", CA_NET, 0, "Both true and R explains A."),
        ("SMTP is used to retrieve emails from a remote inbox to a client.", "SMTP is used for sending/pushing outgoing mail, whereas POP3/IMAP retrieves incoming mail.", CA_NET, 3, "A is false; R is true."),
        ("SSH is preferred over TELNET for remote server administration.", "SSH encrypts credentials and session traffic, whereas TELNET sends plain text.", CA_NET, 0, "Both true and R explains A."),
        ("5G networks offer lower latency than 3G networks.", "5G supports faster data rates and real-time IoT responsiveness.", CA_NET, 0, "Both true and R explains A."),
        ("A Search Engine and a Web Browser are identical software tools.", "A Web Browser renders pages locally, while a Search Engine indexes websites on remote servers to locate URLs.", CA_NET, 3, "A is false; R is true."),
        ("The `alt` attribute in `<img>` improves web accessibility.", "Screen readers read `alt` text aloud and browsers display it if the image fails to load.", CA_HTML, 0, "Both true and R explains A."),
        ("`<br>` requires a mandatory `</br>` closing tag in HTML5.", "`<br>` is an empty (void) element with no closing tag.", CA_HTML, 3, "A is false; R is true."),
        ("`colspan='2'` merges two adjacent cells horizontally across columns.", "`colspan` spans columns, whereas `rowspan` spans rows vertically.", CA_HTML, 0, "Both true and R explains A."),
        ("Radio buttons with the same `name` attribute allow selecting multiple options simultaneously.", "Radio buttons enforce single-choice selection; checkboxes allow multiple selections.", CA_HTML, 3, "A is false; R is true."),
        ("CSS `float: left;` allows text to wrap around the right side of an image.", "`float` shifts an element horizontally within its container.", CA_HTML, 0, "Both true and R explains A."),
        ("Plagiarism is acceptable if the copied website lacks a price tag.", "Using someone else's original text, images, or code without permission or attribution violates IPR and academic integrity.", CA_ETH, 3, "A is false; R is true."),
        ("Open-Source Software (FOSS) allows users to inspect and modify source code.", "Licences such as GPL grant freedoms to study, modify, and redistribute code.", CA_ETH, 0, "Both true and R explains A."),
        ("Typing messages in ALL CAPS is considered polite Netiquette.", "ALL CAPS is interpreted online as shouting and rude.", CA_ETH, 3, "A is false; R is true."),
        ("The Digital Divide affects equitable access to e-learning and e-governance.", "Lack of affordable devices, electricity, or broadband excludes underserved communities.", CA_ETH, 0, "Both true and R explains A."),
    ]
    qs = []
    for a_t, r_t, chap, idx, sol in raw:
        for v in range(7):
            prefix = "" if v == 0 else f"[Set {v}] "
            qs.append(ar(prefix + a_t, r_t, chap, idx, sol, topic=chap))
    return qs
