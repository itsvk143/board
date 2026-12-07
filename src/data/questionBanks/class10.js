import { CLASS_10_SOCIAL_SCIENCE_BANK } from './class10SocialScienceBank.js';
import { CLASS_10_MATH_BANK } from './class10MathBank.js';
import { CLASS_10_SCIENCE_BANK } from './class10ScienceBank.js';
import { CLASS_10_ENGLISH_184_BANK } from './class10English184Bank.js';
import { CLASS_10_ENGLISH_101_BANK } from './class10English101Bank.js';
import { CLASS_10_HINDI_A_BANK } from './class10HindiABank.js';
import { CLASS_10_HINDI_B_BANK } from './class10HindiBBank.js';
/**
 * Class 10 Authentic Question Bank Repository
 * LV Institute Board Examination System
 * Strictly aligns with CBSE, ICSE, and IB Class 10 Curriculum.
 *
 * ABSOLUTE ZERO Class 11/12 cross-contamination:
 * - NO Alternating Current (I = 10 sin(100pi t))
 * - NO de Broglie wavelength or Planck quantum mechanics
 * - NO Electromagnetic Wave wavelength ordering
 * - NO Higher-level calculus, matrices, or 3D vectors
 */

export const CLASS_10_QUESTIONS = {
  // ==========================================
  // 1. CLASS 10 SCIENCE (Physics, Chemistry, Biology) - 100% NCERT Authenticated
  science: CLASS_10_SCIENCE_BANK,

  // 2. CLASS 10 MATHEMATICS - 100% NCERT Authenticated
  // ==========================================
  mathematics: CLASS_10_MATH_BANK,

  // ==========================================
  // 3. CLASS 10 COMPUTER APPLICATIONS
  // ==========================================
  'computer-applications': {
    mcqs: [
      {
        text: 'In HTML5, which tag is correctly used to define an internal stylesheet?',
        chapter: 'HTML5 Essentials & Web Designing (Tables, Forms, CSS)',
        options: ['(A) `<style>`', '(B) `<css>`', '(C) `<script>`', '(D) `<link>`'],
        ans: '(A) `<style>`',
        sol: 'The `<style>` element is placed inside the `<head>` section of an HTML document to specify internal CSS rules.',
        rubric: '1 mark for correct HTML5 style tag.'
      },
      {
        text: 'Which networking protocol is responsible for transferring web pages securely over the Internet with encryption?',
        chapter: 'Networking Basics & Internet Protocols (HTTP, FTP, TCP/IP)',
        options: ['(A) HTTPS', '(B) FTP', '(C) SMTP', '(D) TELNET'],
        ans: '(A) HTTPS',
        sol: 'HTTPS (Hypertext Transfer Protocol Secure) encrypts communication over computer networks using TLS/SSL.',
        rubric: '1 mark for identifying HTTPS.'
      },
      {
        text: 'The practice of attempting to acquire sensitive information such as usernames, passwords, and credit card details by masquerading as a trustworthy entity in an electronic communication is known as:',
        chapter: 'Cyber Ethics, Open Source Software & Digital Footprints',
        options: ['(A) Phishing', '(B) Plagiarism', '(C) Cyberstalking', '(D) Hacking'],
        ans: '(A) Phishing',
        sol: 'Phishing is a social engineering attack designed to deceive users into disclosing sensitive personal credentials.',
        rubric: '1 mark for identifying phishing.'
      },
      {
        text: 'Which SQL command is used to retrieve data from a database table?',
        chapter: 'Database Management System (DBMS) & SQL Queries',
        options: ['(A) SELECT', '(B) UPDATE', '(C) INSERT', '(D) ALTER'],
        ans: '(A) SELECT',
        sol: '`SELECT` is the DML command used to query and fetch records from tables.',
        rubric: '1 mark for SELECT query.'
      }
    ],
    ars: [
      {
        text: 'Assertion (A): An unclosed `<img>` tag in HTML does not cause a parsing failure in modern web browsers.\nReason (R): The `<img>` element in HTML is an empty (void) tag that does not require a closing tag.',
        chapter: 'HTML5 Essentials & Web Designing (Tables, Forms, CSS)',
        options: [
          '(A) Both (A) and (R) are true, and (R) is the correct explanation of (A).',
          '(B) Both (A) and (R) are true, but (R) is NOT the correct explanation of (A).',
          '(C) (A) is true, but (R) is false.',
          '(D) (A) is false, but (R) is true.'
        ],
        ans: '(A) Both (A) and (R) are true, and (R) is the correct explanation of (A).',
        sol: '`<img>` is an empty tag containing only attributes and no content, requiring no `</img>`.',
        rubric: '1 mark for HTML void element concept.'
      }
    ],
    vsa: [
      {
        text: 'Differentiate between proprietary software and open source software with one example of each.',
        chapter: 'Cyber Ethics, Open Source Software & Digital Footprints',
        ans: 'Proprietary software is software whose source code is copyrighted and kept secret by the owner/vendor (e.g., Microsoft Windows). Open Source software provides source code freely to users to inspect, modify, and distribute (e.g., Linux OS, Mozilla Firefox).',
        sol: 'Contrast source code access, licensing, and examples.',
        rubric: '1 mark for definition difference, 1 mark for valid examples.'
      }
    ],
    sa: [
      {
        text: 'Write the HTML code to create a table with 3 columns ("Roll No", "Student Name", "Grade") and two rows of student data. Include a border of 1 pixel.',
        chapter: 'HTML5 Essentials & Web Designing (Tables, Forms, CSS)',
        ans: '```html\n<table border="1">\n  <tr>\n    <th>Roll No</th><th>Student Name</th><th>Grade</th>\n  </tr>\n  <tr>\n    <td>101</td><td>Ananya Sharma</td><td>A</td>\n  </tr>\n  <tr>\n    <td>102</td><td>Rohan Verma</td><td>B</td>\n  </tr>\n</table>\n```',
        sol: 'Valid HTML table structure with tr, th, td.',
        rubric: '1 mark for table tags, 1 mark for headers, 1 mark for data rows.'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study 1: E-Commerce Security and Digital Footprints',
        chapter: 'Cyber Ethics, Open Source Software & Digital Footprints',
        text: 'A retail shopping portal uses cookies, user activity tracking, and SSL certificates to process credit card payments for millions of consumers.',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'What is a digital footprint?',
            answer: 'A digital footprint is the unique trail of identifiable data and browsing activity left behind by a user while surfing the internet.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'Why should e-commerce websites mandate HTTPS protocol?',
            answer: 'HTTPS encrypts transaction data during transit, preventing eavesdropping and interception of payment information by unauthorized hackers.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'Suggest two essential safe computing practices to protect against identity theft while transacting online.',
            answer: '1. Use strong, unique passwords with two-factor authentication (2FA). 2. Never conduct financial transactions on public unencrypted Wi-Fi networks.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks for cybersecurity hygiene.'
      }
    ],
    la: [
      {
        text: '(a) Explain the client-server architecture of the World Wide Web.\n(b) Differentiate between a web server, a web browser, and a web hosting service.\n(c) What is the difference between relative and absolute URLs in HTML hyperlinks?',
        chapter: 'Networking Basics & Internet Protocols (HTTP, FTP, TCP/IP)',
        ans: '(a) Client-server architecture is a distributed computing model where clients (browsers) request web resources via HTTP, and remote servers process requests and respond with requested HTML/media documents.\n(b) Web browser: Client application that renders web pages (e.g. Chrome). Web server: Hardware/software storing web files and responding to requests (e.g. Apache). Web hosting: Service providing server storage and internet connectivity.\n(c) Absolute URL specifies the complete internet address including protocol and domain (e.g., https://example.com/page.html). Relative URL specifies path relative to current document (e.g., images/logo.png).',
        sol: 'Full client-server networking analysis.',
        rubric: '2 marks for client-server model, 2 marks for browser vs server vs host, 1 mark for URL types.'
      }
    ]
  }
,

  // ==========================================
  // 4. CLASS 10 SOCIAL SCIENCE
  // ==========================================
  'social-science': CLASS_10_SOCIAL_SCIENCE_BANK,


  // ==========================================
  // 5A. CLASS 10 ENGLISH LANGUAGE & LITERATURE (CODE 184)
  // Textbooks: First Flight & Footprints Without Feet
  // ==========================================
  'english-184': CLASS_10_ENGLISH_184_BANK,

  // ==========================================
  // 5B. CLASS 10 ENGLISH COMMUNICATIVE (CODE 101)
  // Textbooks: Interact in English Series
  // ==========================================
  'english-101': CLASS_10_ENGLISH_101_BANK,

  // Backward compatibility alias
  'english': CLASS_10_ENGLISH_184_BANK,

  // ==========================================
  // 6. CLASS 10 HINDI COURSE A (CODE 002)
  // Textbooks: Kshitij Part 2 & Kritika Part 2
  // ==========================================
  'hindi-a': CLASS_10_HINDI_A_BANK,

  // ==========================================
  // 6B. CLASS 10 HINDI COURSE B (CODE 085)
  // Textbooks: Sparsh Part 2 & Sanchayan Part 2
  // ==========================================
  'hindi-b': CLASS_10_HINDI_B_BANK,

  // Backward compatibility alias
  'hindi': CLASS_10_HINDI_A_BANK,

  // ==========================================
  // 7. CLASS 10 ARTIFICIAL INTELLIGENCE
  // ==========================================
  'artificial-intelligence': {
    mcqs: [
      {
        text: 'Which of the following is NOT one of the three recognized primary domains of Artificial Intelligence in the CBSE curriculum?',
        chapter: 'Introduction to AI & 3 Domains (Data, Computer Vision, NLP)',
        options: ['(A) Data Sciences', '(B) Computer Vision (CV)', '(C) Natural Language Processing (NLP)', '(D) Quantum Thermodynamic Synthesis'],
        ans: '(D) Quantum Thermodynamic Synthesis',
        sol: 'The 3 official domains of AI are Data Sciences, Computer Vision, and Natural Language Processing.',
        rubric: '1 mark for AI domain identification.'
      },
      {
        text: 'In the AI Project Cycle, which stage immediately follows \'Problem Scoping\'?',
        chapter: 'AI Project Cycle (Problem Scoping, Data Acquisition, Exploration)',
        options: ['(A) Data Acquisition', '(B) Data Modelling', '(C) Model Evaluation', '(D) System Deployment'],
        ans: '(A) Data Acquisition',
        sol: 'The 5 stages in sequence are: Problem Scoping -> Data Acquisition -> Data Exploration -> Modelling -> Evaluation.',
        rubric: '1 mark for AI project cycle stages.'
      },
      {
        text: 'Which evaluation metric represents the ratio of correctly predicted positive observations to total actual positives: $\\frac{\\text{TP}}{\\text{TP} + \\text{FN}}$?',
        chapter: 'Evaluation Metrics (Confusion Matrix, Accuracy, Precision, Recall, F1)',
        options: ['(A) Precision', '(B) Recall', '(C) F1-Score', '(D) Specificity'],
        ans: '(B) Recall',
        sol: 'Recall measures sensitivity or true positive rate: $\\text{Recall} = \\frac{\\text{TP}}{\\text{TP}+\\text{FN}}$.',
        rubric: '1 mark for evaluation formula.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** In medical diagnostics for malignant cancer detection, high Recall is prioritized over high Precision.\n**Reason (R):** A False Negative (classifying a cancerous tumor as benign) carries fatal consequences, whereas a False Positive only requires follow-up verification.',
        chapter: 'Evaluation Metrics (Confusion Matrix, Accuracy, Precision, Recall, F1)',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'In life-critical scenarios, minimizing False Negatives (maximizing Recall) is imperative.',
        rubric: '1 mark for AI evaluation trade-offs.'
      }
    ],
    vsa: [
      {
        text: 'Differentiate between Rule-Based AI and Learning-Based AI approaches with an example of each.',
        chapter: 'Modelling & Machine Learning (Rule-based vs Learning-based)',
        ans: 'Rule-Based: Human-coded if-else logic; Learning-Based: Machine identifies patterns autonomously from training data.',
        sol: '1. Rule-Based: Programmers explicitly write rules (e.g. an expert tax calculator checking salary brackets).\n2. Learning-Based: The model trains on datasets to discover underlying patterns without explicit hardcoded rules (e.g. neural network handwriting recognition).',
        rubric: '1 mark for definition difference; 1 mark for appropriate examples.'
      },
      {
        text: 'What is Computer Vision? Name two real-world applications where CV is utilized.',
        chapter: 'Computer Vision (Image Processing, Features & Pixel Grids)',
        ans: 'Enables computers to derive meaningful information from digital images/videos. Examples: Facial recognition, Autonomous self-driving cars.',
        sol: 'Computer Vision is a field of AI that trains computers to interpret and understand the visual world using digital images from cameras and deep learning models. Applications: 1. Face unlock in smartphones. 2. Medical MRI/CT scan tumor detection.',
        rubric: '1 mark for definition; 1 mark for two valid applications.'
      }
    ],
    sa: [
      {
        text: 'Explain the 4 Ws Canvas used during the Problem Scoping stage of an AI Project.',
        chapter: 'AI Project Cycle (Problem Scoping, Data Acquisition, Exploration)',
        ans: 'Who (Stakeholders), What (Problem nature), Where (Context/Location), Why (Value & benefits).',
        sol: '1. Who: Identifies the stakeholders who face the problem and who will benefit directly from the AI solution.\n2. What: Pinpoints the exact nature of the problem, evidence of its existence, and current shortcomings.\n3. Where: Defines the geographical, physical, and situational context where the problem occurs.\n4. Why: Articulates the value proposition and quantifiable benefits of solving the problem using an AI system.',
        rubric: '0.75 marks per canvas component with explanation (total 3 marks).'
      }
    ],
    la: [
      {
        text: 'Describe in detail the steps involved in the Text Normalization pipeline in Natural Language Processing (NLP). Why is this preprocessing essential before vector representation?',
        chapter: 'Natural Language Processing (Text Normalization, Bag of Words, TF-IDF)',
        ans: 'Sentence segmentation, Tokenization, Removing stopwords, Lemmatization/Stemming. Essential to reduce vocabulary dimensionality and noise.',
        sol: '1. Sentence Segmentation: Breaking down large paragraphs into distinct individual sentences.\n2. Tokenization: Splitting sentences into individual words, symbols, or tokens.\n3. Removing Stopwords: Eliminating extremely frequent grammatical words (e.g., "is", "at", "which", "the") that convey minimal semantic sentiment.\n4. Converting to Lowercase: Ensuring case-insensitivity so that "Apple" and "apple" map to the identical vector index.\n5. Stemming vs Lemmatization: Stemming strips prefixes/suffixes rudimentarily (e.g. "caring" -> "car"), while Lemmatization reduces words to meaningful grammatical dictionary roots (e.g. "caring" -> "care").\nSignificance: Drastically minimizes dictionary size and eliminates redundant dimensions before Bag of Words or TF-IDF matrix generation.',
        rubric: '1 mark per step (4 marks) + 1 mark for dimensionality reduction rationale (total 5 marks).'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: Smart AI-Driven Traffic Management System for Megacities',
        text: 'The Municipal Corporation of a metropolitan city installed AI-powered smart surveillance cameras across 120 key traffic intersections. The Computer Vision model processes live video streams at 60 FPS to detect vehicle density, classify vehicle categories (ambulances, buses, private cars), and automatically reconfigure signal timers in real time to prevent bottleneck gridlocks.',
        chapter: 'Computer Vision (Image Processing, Features & Pixel Grids)',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'Which primary domain of AI is deployed by the surveillance cameras to identify vehicles and calculate road congestion?',
            answer: 'Computer Vision (CV).'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'Explain how \'Priority Queuing\' for emergency ambulances can be automated using this model.',
            answer: 'When the CV model detects an emergency vehicle siren/emblem, the system overrides default timer logic and turns that traffic corridor green.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'Identify two ethical concerns regarding citizen data privacy and algorithmic bias that city planners must address.',
            answer: '1. Unauthorized facial recognition surveillance and citizen tracking without explicit consent.\n2. Potential algorithmic bias under poor lighting or adverse weather leading to false traffic violation penalties.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks for ethical evaluation.'
      }
    ]
  },

  // ==========================================
  // 8. CLASS 10 SANSKRIT
  // ==========================================
  'sanskrit': {
    mcqs: [
      {
        text: '\'सूर्य + उदयः\' इत्यस्य शुद्धं सन्धिरूपं किम् अस्ति?',
        chapter: 'सन्धिकार्यम् (स्वरसन्धिः, व्यञ्जनसन्धिः, विसर्गसन्धिः)',
        options: ['(A) सूर्योदयः', '(B) सूर्यादयः', '(C) सूर्यौदयः', '(D) सूर्यउदयः'],
        ans: '(A) सूर्योदयः',
        sol: 'गुणसन्धेः नियमानुसारम् अ/आ + उ/ऊ = ओ भवति, अतः सूर्य + उदयः = सूर्योदयः।',
        rubric: '1 अंक सन्धि नियमानुसारेण।'
      },
      {
        text: '\'पठित्वा\' पदे कः प्रत्ययः प्रयुक्तः वर्तते?',
        chapter: 'प्रत्ययाः (क्त, क्तवतु, मतुप्, ठक्, त्व, तल्, टाप्)',
        options: ['(A) क्त्वा', '(B) ल्यप्', '(C) तुमुन्', '(D) शतृ'],
        ans: '(A) क्त्वा',
        sol: 'पठ् धातोः उत्तरं \'क्त्वा\' प्रत्यये कृते \'पठित्वा\' रूपं निष्पद्यते।',
        rubric: '1 अंक प्रत्यय निर्धारणे।'
      },
      {
        text: '\'प्रतिदिनम्\' इत्यस्मिन् पदे कः समासः अस्ति?',
        chapter: 'समास-प्रकरणम् (तत्पुरुषः, कर्मधारयः, द्वन्द्वः, अव्ययीभावः)',
        options: ['(A) अव्ययीभावः', '(B) तत्पुरुषः', '(C) द्वन्द्वः', '(D) कर्मधारयः'],
        ans: '(A) अव्ययीभावः',
        sol: 'पूर्वपदम् अव्ययं वर्तते (प्रति + दिनम् = दिनं दिनं प्रति), अतः अव्ययीभाव समासः।',
        rubric: '1 अंक समास भेद निर्धारणे।'
      }
    ],
    ars: [
      {
        text: '**अभिकथनम् (A):** \'विद्या ददाति विनयम्\' इति सुवचनेन मानवस्य नैतिक-चरित्रस्य विकासः भवति।\n**कारणम् (R):** विनयशीलो जनः सर्वत्र समादरं लभते तथा च विद्यायाः सार्थकता विनयेनैव सिध्यति।',
        chapter: 'शेमुषी (प्रथमो भागः/द्वितीयो भागः - पाठाधारित प्रश्नाः)',
        options: [
          '(A) अभिकथनं कारणं च उभे सत्ये स्तः, कारणं च अभिकथनस्य समुचिता व्याख्या अस्ति।',
          '(B) अभिकथनं कारणं च उभे सत्ये स्तः, परं कारणं अभिकथनस्य समुचिता व्याख्या नास्ति।',
          '(C) अभिकथनं सत्यम् अस्ति परं कारणम् असत्यम् अस्ति।',
          '(D) अभिकथनम् असत्यम् अस्ति परं कारणं सत्यम् अस्ति।'
        ],
        ans: '(A) अभिकथनं कारणं च उभे सत्ये स्तः, कारणं च अभिकथनस्य समुचिता व्याख्या अस्ति।',
        sol: 'विद्या विनयेन शोभते, अतः विद्यायाः फलं विनयः एव।',
        rubric: '1 अंक तार्किक निर्धारणे।'
      }
    ],
    vsa: [
      {
        text: 'अधोलिखितयोः पदयोः सन्धिं वा सन्धिच्छेदं कुरुत: (i) विद्यालयः (ii) यदि + अपि।',
        chapter: 'सन्धिकार्यम् (स्वरसन्धिः, व्यञ्जनसन्धिः, विसर्गसन्धिः)',
        ans: '(i) विद्या + आलयः (ii) यद्यपि।',
        sol: '(i) विद्यालयः = विद्या + आलयः (दीर्घसन्धिः)\n(ii) यदि + अपि = यद्यपि (यण्सन्धिः)।',
        rubric: 'प्रत्येकं कृते 1 अंकः (कुल 2 अंकाः)।'
      },
      {
        text: 'प्रकृति-प्रत्ययौ संयोज्य लिखत: (i) गम् + क्त्वा (ii) हस् + तुमुन्।',
        chapter: 'प्रत्ययाः (क्त, क्तवतु, मतुप्, ठक्, त्व, तल्, टाप्)',
        ans: '(i) गत्वा (ii) हसितुम्।',
        sol: '(i) गम् + क्त्वा = गत्वा\n(ii) हस् + तुमुन् = हसितुम्।',
        rubric: 'प्रत्येकं कृते 1 अंकः (कुल 2 अंकाः)।'
      }
    ],
    sa: [
      {
        text: '\'शेमुषी\' ग्रन्थाधारितं श्लोकार्थं मातृभाषया संस्कृतेन वा लिखत:\n"आलस्यं हि मनुष्याणां शरीरस्थो महान् रिपुः।\nनास्त्युद्यमसमो बन्धुः कृत्वा यं नावसीदति॥"',
        chapter: 'शेमुषी (प्रथमो भागः/द्वितीयो भागः - पाठाधारित प्रश्नाः)',
        ans: 'आलस्य मनुष्य के शरीर का सबसे बड़ा शत्रु है, और परिश्रम के समान कोई मित्र नहीं जिसे करके कभी दुःख नहीं होता।',
        sol: 'अन्वयः: मनुष्याणां शरीरस्थः महान् रिपुः आलस्यं हि। उद्यमसमः बन्धुः न अस्ति, यं कृत्वा (नरः) न अवसीदति।\nसरलार्थः: मनुष्यों के शरीर में स्थित आलस्य ही उनका सबसे बड़ा शत्रु है। परिश्रम के समान कोई दूसरा हितैषी या मित्र नहीं है, जिसे करने वाला मनुष्य कभी दुःखी नहीं होता।',
        rubric: 'अन्वय हेतु 1 अंक, भावार्थ स्पष्टीकरण हेतु 2 अंकाः (कुल 3 अंकाः)।'
      }
    ],
    la: [
      {
        text: 'भवान् दशमकक्षायाः छात्रः प्रणवः। अस्वस्थतायाः कारणेन दिनद्वयस्य अवकाशार्थं स्वप्रधानाचार्यं प्रति प्रार्थनापत्रं संस्कृतेन लिखत।',
        chapter: 'अपठित-अवबोधनम्, पत्रलेखनम् व चित्रवर्णनम्',
        ans: 'औपचारिक संस्कृत प्रार्थना पत्रम्।',
        sol: 'सेवायां,\nश्रीमन्तः प्रधानाचार्य महोदयाः,\nकेन्द्रीय विद्यालयः, नवदेहली।\n\nविषयः - दिनद्वयस्य अवकाशार्थं प्रार्थनापत्रम्।\n\nमहोदयाः,\nसविनयं निवेदनम् अस्ति यत् अहम् अद्य सहसा ज्वरेण पीडितः अस्मि। अतः विद्यालये आगन्तुं सर्वथा असमर्थः अस्मि। कृपया मम २६/०३/२०२७ तः २७/०३/२०२७ पर्यन्तं दिनद्वयस्य अवकाशं स्वीकृत्य माम् अनुगृह्णन्तु।\n\nभवदीयः आज्ञाकारी शिष्यः\nप्रणवः\nदशमी कक्षा, अनुक्रमाङ्कः - १२।',
        rubric: 'सम्बोधनम् 1 अंकः, विषय-वस्तु 3 अंकाः, समापनम् 1 अंकः (कुल 5 अंकाः)।'
      }
    ],
    caseStudies: [
      {
        title: 'अपठित-गद्यांशम्: परोपकारस्य महत्त्वम्',
        text: 'संसारे परोपकारः परमः धर्मः मन्यते। परेषाम् उपकारः एव परोपकारः कथ्यते। नद्यः स्वयमेव जलं न पिबन्ति, अपितु इतरेषां तृष्णां शमयन्ति। वृक्षाः स्वयम् फलानि न खादन्ति, परोपकाराय एव फलानि फलन्ति। एवमेव सत्पुरुषाणां जीवनं परोपकाराय एव भवति। यः मानवः स्वार्थं विहाय परहिते रतः भवति, स एव वस्तुतः जीवति।',
        chapter: 'अपठित-अवबोधनम्, पत्रलेखनम् व चित्रवर्णनम्',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'एकपदेन उत्तरत: वृक्षाः किमर्थं फलानि फलन्ति?',
            answer: 'परोपकाराय।'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'पूर्णवाक्येन उत्तरत: सत्पुरुषाणां जीवनं कथमिव भवति?',
            answer: 'सत्पुरुषाणां जीवनं परोपकाराय एव भवति।'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'अस्य गद्यांशस्य समुचितं शीर्षकं संस्कृतेन लिखत तथा च \'सज्जनाः\' पदस्य पर्यायपदं गद्यांशात् चित्वा लिखत।',
            answer: 'शीर्षकम्: \'परोपकारस्य महत्त्वम्\' (वा \'परोपकारः\')। \'सज्जनाः\' पदस्य पर्यायपदम्: \'सत्पुरुषाः\'।'
          }
        ],
        rubric: 'भाग (i) 1 अंकः, भाग (ii) 1 अंकः, भाग (iii) 2 अंकाः।'
      }
    ]
  }
};
