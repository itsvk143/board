/**
 * Lightweight Static Subject, Board, Class & Chapter Catalog
 * Zero question banks or paper content imported here.
 */

export const BOARDS = ['CBSE', 'ICSE', 'ISC', 'IB'];
export const CLASSES = ['10', '12'];

export function getClassesForBoard(board) {
  if (board === 'ICSE') return ['10'];
  if (board === 'ISC') return ['12'];
  return CLASSES;
}

export const SUBJECTS_BY_CLASS = {
  '10': [
    { id: 'mathematics', name: 'Mathematics', icon: '📐' },
    { id: 'science', name: 'Science', icon: '🔬' },
    { id: 'social-science', name: 'Social Science', icon: '🌍' },
    { id: 'english-184', name: 'English Language & Lit', code: '184', icon: '📖', textbooks: 'First Flight & Footprints' },
    { id: 'english-101', name: 'English Communicative', code: '101', icon: '🗣️', textbooks: 'Interact in English' },
    { id: 'hindi-a', name: 'Hindi Course A', code: '002', icon: '✍️', textbooks: 'Kshitij & Kritika' },
    { id: 'hindi-b', name: 'Hindi Course B', code: '085', icon: '📖', textbooks: 'Sparsh & Sanchayan' },
    { id: 'computer-applications', name: 'Computer Applications', code: '165', icon: '💻' },
    { id: 'information-technology', name: 'Information Technology', code: '402', icon: '🖥️' },
    { id: 'artificial-intelligence', name: 'Artificial Intelligence', code: '417', icon: '🤖' },
    { id: 'sanskrit', name: 'Sanskrit', code: '122', icon: '📜' },
  ],
  '12': [
    { id: 'physics', name: 'Physics', icon: '⚡' },
    { id: 'chemistry', name: 'Chemistry', icon: '🧪' },
    { id: 'mathematics', name: 'Mathematics', icon: '∫' },
    { id: 'biology', name: 'Biology', icon: '🧬' },
    { id: 'computer-science', name: 'Computer Science', icon: '💻' },
    { id: 'english', name: 'English Core', icon: '📖' },
    { id: 'economics', name: 'Economics', icon: '📈' },
    { id: 'accountancy', name: 'Accountancy', icon: '📑' },
    { id: 'business-studies', name: 'Business Studies', icon: '💼' },
    { id: 'physical-education', name: 'Physical Education', icon: '🏃' },
    { id: 'political-science', name: 'Political Science', icon: '🏛️' },
    { id: 'history', name: 'History', icon: '🏺' },
  ],
};

export const ICSE_10_SUBJECTS = [
  // Group I — Compulsory Subjects (80 External + 20 Internal)
  { id: 'icse-english-1', name: 'English Language (Paper 1)', code: '01-1', group: 'Group I', externalMarks: 80, internalMarks: 20, icon: '📝', textbooks: 'CISCE English Language Paper 1' },
  { id: 'icse-english-2', name: 'Literature in English (Paper 2)', code: '01-2', group: 'Group I', externalMarks: 80, internalMarks: 20, icon: '🎭', textbooks: 'Julius Caesar (Acts III–V) & Treasure Chest' },
  { id: 'icse-hindi', name: 'Hindi (Second Language)', code: '05', group: 'Group I', externalMarks: 80, internalMarks: 20, icon: '✍️', textbooks: 'Sahitya Sagar & Ekanki Sanchay' },
  { id: 'icse-history-civics', name: 'History & Civics (HCG Paper 1)', code: '50-1', group: 'Group I', externalMarks: 80, internalMarks: 20, icon: '🏛️', textbooks: 'CISCE History & Civics' },
  { id: 'icse-geography', name: 'Geography (HCG Paper 2)', code: '50-2', group: 'Group I', externalMarks: 80, internalMarks: 20, icon: '🗺️', textbooks: 'Survey of India Topo Maps & Geography of India' },
  // Group II — Elective Subjects (80 External + 20 Internal)
  { id: 'icse-mathematics', name: 'Mathematics', code: '51', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '📐', textbooks: 'CISCE Class X Mathematics' },
  { id: 'icse-physics', name: 'Physics (Science Paper 1)', code: '52-1', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '⚡', textbooks: 'CISCE Class X Physics' },
  { id: 'icse-chemistry', name: 'Chemistry (Science Paper 2)', code: '52-2', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '🧪', textbooks: 'CISCE Class X Chemistry' },
  { id: 'icse-biology', name: 'Biology (Science Paper 3)', code: '52-3', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '🧬', textbooks: 'CISCE Class X Biology' },
  { id: 'icse-economics', name: 'Economics', code: '64', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '📈', textbooks: 'CISCE Class X Economics' },
  { id: 'icse-commercial-studies', name: 'Commercial Studies', code: '63', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '💼', textbooks: 'CISCE Class X Commercial Studies' },
  // Group III — Section A & Section B Flagships (100 External + 100 Internal, scaled 50:50)
  { id: 'icse-computer-applications', name: 'Computer Applications (Java)', code: '86', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '☕', textbooks: 'Object-Oriented Programming in Java (BlueJ)' },
  { id: 'icse-robotics-ai', name: 'Robotics & Artificial Intelligence', code: '66', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '🤖', textbooks: 'CISCE Robotics & AI (Sensors, Tinkercad, Python)' },
  { id: 'icse-economic-applications', name: 'Economic Applications', code: '87', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '💹', textbooks: 'CISCE Class X Economic Applications' },
  { id: 'icse-commercial-applications', name: 'Commercial Applications', code: '88', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🏪', textbooks: 'CISCE Class X Commercial Applications' },
  { id: 'icse-physical-education', name: 'Physical Education', code: '72', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🏃', textbooks: 'CISCE Class X Physical Education' },
  { id: 'icse-home-science', name: 'Home Science', code: '68', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🏠', textbooks: 'CISCE Class X Home Science' },
  // Option B — Additional Languages & Group II Environmental Science (80 External + 20 Internal)
  { id: 'icse-bengali', name: 'Bengali (Second Language)', code: '02', group: 'Group I', externalMarks: 80, internalMarks: 20, icon: '✍️', textbooks: 'CISCE Sankalita & Chander Pahar' },
  { id: 'icse-sanskrit', name: 'Sanskrit (Classical / 2nd Lang)', code: '19', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '📜', textbooks: 'CISCE ICSE Sanskrit Grammar & Prose/Poetry' },
  { id: 'icse-french', name: 'French (Modern Foreign Lang)', code: '27', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '🇫🇷', textbooks: 'CISCE ICSE French Grammar, Comprehension & Composition' },
  { id: 'icse-german', name: 'German (Modern Foreign Lang)', code: '28', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '🇩🇪', textbooks: 'CISCE ICSE German Grammar, Comprehension & Composition' },
  { id: 'icse-spanish', name: 'Spanish (Modern Foreign Lang)', code: '29', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '🇪🇸', textbooks: 'CISCE ICSE Spanish Grammar, Comprehension & Composition' },
  { id: 'icse-environmental-science', name: 'Environmental Science', code: '82', group: 'Group II', externalMarks: 80, internalMarks: 20, icon: '🌱', textbooks: 'CISCE Class X Environmental Science' },
  // Option B — Remaining Group III Section A Electives (100 External + 100 Internal, scaled 50:50)
  { id: 'icse-art', name: 'Art', code: '60', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🎨', textbooks: 'CISCE Art Papers 1–4 (Still Life, Nature, Composition, Applied Art)' },
  { id: 'icse-performing-arts', name: 'Performing Arts', code: '61', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🎶', textbooks: 'CISCE Performing Arts (Vocal/Instrumental/Dance/Drama)' },
  { id: 'icse-cookery', name: 'Cookery', code: '67', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🍳', textbooks: 'CISCE Class X Cookery (Nutrition, Meal Planning & Food Prep)' },
  { id: 'icse-fashion-designing', name: 'Fashion Designing', code: '70', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '👗', textbooks: 'CISCE Class X Fashion Designing (Fibres, Pattern Drafting & Garments)' },
  { id: 'icse-yoga', name: 'Yoga', code: '73', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🧘', textbooks: 'CISCE Class X Yoga (Asanas, Pranayama, Anatomy & Patanjali)' },
  { id: 'icse-technical-drawing', name: 'Technical Drawing Applications', code: '69', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '📏', textbooks: 'CISCE Technical Drawing Applications (Orthographic, Isometric, Sections)' },
  { id: 'icse-environmental-applications', name: 'Environmental Applications', code: '89', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '♻️', textbooks: 'CISCE Class X Environmental Applications' },
  { id: 'icse-mass-media', name: 'Mass Media & Communication', code: '90', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '📺', textbooks: 'CISCE Class X Mass Media & Communication' },
  { id: 'icse-hospitality-management', name: 'Hospitality Management', code: '91', group: 'Group III (Section A)', externalMarks: 100, internalMarks: 100, icon: '🏨', textbooks: 'CISCE Class X Hospitality Management' },
  // Option B — Remaining 7 Group III Section B Vocational Trades (100 External + 100 Internal, scaled 50:50)
  { id: 'icse-assistant-beauty-therapist', name: 'Assistant Beauty Therapist', code: '92', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '💆', textbooks: 'CISCE Vocational Syllabus: Assistant Beauty Therapist' },
  { id: 'icse-assistant-hair-stylist', name: 'Assistant Hair Stylist', code: '93', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '💇', textbooks: 'CISCE Vocational Syllabus: Assistant Hair Stylist' },
  { id: 'icse-basic-data-entry', name: 'Basic Data Entry Operator', code: '94', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '⌨️', textbooks: 'CISCE Vocational Syllabus: Basic Data Entry Operator' },
  { id: 'icse-dietetic-aide', name: 'Dietetic Aide', code: '95', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '🥗', textbooks: 'CISCE Vocational Syllabus: Dietetic Aide' },
  { id: 'icse-cashier', name: 'Cashier', code: '96', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '🧾', textbooks: 'CISCE Vocational Syllabus: Cashier (POS & Reconciliation)' },
  { id: 'icse-early-years-facilitator', name: 'Early Years Physical Activity Facilitator', code: '97', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '🤸', textbooks: 'CISCE Vocational Syllabus: Early Years Physical Activity Facilitator' },
  { id: 'icse-auto-service-technician', name: 'Auto Service Technician', code: '98', group: 'Group III (Section B - Vocational)', externalMarks: 100, internalMarks: 100, icon: '🔧', textbooks: 'CISCE Vocational Syllabus: Auto Service Technician' },
];

export const ISC_12_SUBJECTS = [
  { id: 'isc-english-1', name: 'English Language (Paper 1)', code: '801', externalMarks: 80, internalMarks: 20, icon: '📝', textbooks: 'CISCE ISC English Language Paper 1 (Composition, Directed Writing, Proposal, Grammar, Comprehension)' },
  { id: 'isc-english-2', name: 'Literature in English (Paper 2)', code: '801', externalMarks: 80, internalMarks: 20, icon: '🎭', textbooks: 'Macbeth (Acts III–V), Prism (Short Stories) & Rhapsody (Poems)' },
  { id: 'isc-physics', name: 'Physics', code: '861', externalMarks: 70, internalMarks: 30, icon: '⚡', textbooks: 'CISCE ISC Class XII Physics (70M Theory + 30M Practical/Project)' },
  { id: 'isc-chemistry', name: 'Chemistry', code: '862', externalMarks: 70, internalMarks: 30, icon: '🧪', textbooks: 'CISCE ISC Class XII Chemistry (70M Theory + 30M Practical/Project)' },
  { id: 'isc-biology', name: 'Biology', code: '863', externalMarks: 70, internalMarks: 30, icon: '🧬', textbooks: 'CISCE ISC Class XII Biology (70M Theory + 30M Practical/Project)' },
  { id: 'isc-mathematics', name: 'Mathematics', code: '860', externalMarks: 80, internalMarks: 20, icon: '∫', textbooks: 'CISCE ISC Class XII Mathematics (Sec A 65M + Sec B/C 15M; Project 20M)' },
  { id: 'isc-computer-science', name: 'Computer Science', code: '868', externalMarks: 70, internalMarks: 30, icon: '☕', textbooks: 'CISCE ISC Computer Science (Java OOP, Boolean Algebra, Propositional Logic & Data Structures)' },
  { id: 'isc-economics', name: 'Economics', code: '856', externalMarks: 80, internalMarks: 20, icon: '📈', textbooks: 'CISCE ISC Class XII Economics (Microeconomic Theory & Macroeconomics)' },
  { id: 'isc-accountancy', name: 'Accountancy', code: '858', externalMarks: 80, internalMarks: 20, icon: '📑', textbooks: 'CISCE ISC Class XII Accountancy (Partnership, Companies, Financial Analysis)' },
  { id: 'isc-commerce', name: 'Commerce', code: '857', externalMarks: 80, internalMarks: 20, icon: '💼', textbooks: 'CISCE ISC Class XII Commerce (Business Environment, Financing, Management, Marketing)' },
  { id: 'isc-history', name: 'History', code: '851', externalMarks: 80, internalMarks: 20, icon: '🏺', textbooks: 'CISCE ISC Class XII History (Indian History & World History: Cold War, Decolonisation, Middle East)' },
  { id: 'isc-political-science', name: 'Political Science', code: '852', externalMarks: 80, internalMarks: 20, icon: '🏛️', textbooks: 'CISCE ISC Class XII Political Science (Forms of Govt, Constitution, Judiciary, Local Self-Govt)' },
  { id: 'isc-physical-education', name: 'Physical Education', code: '875', externalMarks: 70, internalMarks: 30, icon: '🏃', textbooks: 'CISCE ISC Class XII Physical Education (70M Theory + 30M Practical)' },
];

export const IB_10_SUBJECTS = [
  { id: 'ib-myp-lang-lit', name: 'MYP Language & Literature', code: 'MYP-LL', externalMarks: 80, internalMarks: 20, icon: '📖', textbooks: 'IB MYP Year 5 eAssessment (Criteria A–D: Analysing, Organising, Producing Text, Using Language)' },
  { id: 'ib-myp-lang-acq', name: 'MYP Language Acquisition', code: 'MYP-LA', externalMarks: 80, internalMarks: 20, icon: '🗣️', textbooks: 'IB MYP Year 5 Language Acquisition (Emergent / Capable / Proficient)' },
  { id: 'ib-myp-ins', name: 'MYP Individuals & Societies', code: 'MYP-IS', externalMarks: 80, internalMarks: 20, icon: '🌍', textbooks: 'IB MYP Integrated Humanities (History, Geography, Economics & Global Contexts)' },
  { id: 'ib-myp-sciences', name: 'MYP Integrated Sciences', code: 'MYP-SCI', externalMarks: 80, internalMarks: 20, icon: '🔬', textbooks: 'IB MYP Year 5 Integrated Physics, Chemistry & Biology (Criteria A–D)' },
  { id: 'ib-myp-math-std', name: 'MYP Mathematics (Std & Ext)', code: 'MYP-MATH', externalMarks: 80, internalMarks: 20, icon: '📐', textbooks: 'IB MYP Year 5 Mathematics (Number, Algebra, Geometry, Trigonometry, Statistics)' },
  { id: 'ib-myp-design', name: 'MYP Design & Computing', code: 'MYP-DES', externalMarks: 80, internalMarks: 20, icon: '💻', textbooks: 'IB MYP Design Cycle (Inquiring, Developing Ideas, Creating Solution, Evaluating)' },
  { id: 'ib-myp-id', name: 'MYP Interdisciplinary (IDU)', code: 'MYP-IDU', externalMarks: 80, internalMarks: 20, icon: '🔗', textbooks: 'IB MYP Year 5 Interdisciplinary Unit eAssessment (Evaluating, Synthesising, Reflecting)' },
];

export const IB_12_SUBJECTS = [
  { id: 'ib-dp-physics', name: 'Physics (HL / SL)', code: 'DP-PHY', externalMarks: 80, internalMarks: 20, icon: '⚡', textbooks: 'IB DP Physics 2027 (Space, Time & Motion, Particulate Nature, Wave Behaviour, Fields, Nuclear/Quantum)' },
  { id: 'ib-dp-chemistry', name: 'Chemistry (HL / SL)', code: 'DP-CHEM', externalMarks: 80, internalMarks: 20, icon: '🧪', textbooks: 'IB DP Chemistry 2027 (Models of Particulate Nature, Bonding, Classification, Energetics, Kinetics, Equilibrium)' },
  { id: 'ib-dp-biology', name: 'Biology (HL / SL)', code: 'DP-BIO', externalMarks: 80, internalMarks: 20, icon: '🧬', textbooks: 'IB DP Biology 2027 (Unity & Diversity, Form & Function, Interaction & Interdependence, Continuity & Change)' },
  { id: 'ib-dp-math-aa', name: 'Mathematics: Analysis & Approaches', code: 'DP-MAA', externalMarks: 80, internalMarks: 20, icon: '∫', textbooks: 'IB DP Mathematics AA HL/SL (Number & Algebra, Functions, Geometry & Trig, Statistics, Calculus)' },
  { id: 'ib-dp-math-ai', name: 'Mathematics: Applications & Interpretation', code: 'DP-MAI', externalMarks: 80, internalMarks: 20, icon: '📊', textbooks: 'IB DP Mathematics AI HL/SL (Financial Modelling, Voronoi, Graph Theory, Distributions, Calculus)' },
  { id: 'ib-dp-cs', name: 'Computer Science (HL / SL)', code: 'DP-CS', externalMarks: 80, internalMarks: 20, icon: '💻', textbooks: 'IB DP Computer Science (System Fundamentals, Organisation, Networks, Computational Thinking, OOP & Abstract Data)' },
  { id: 'ib-dp-lang-lit', name: 'English A: Language & Literature', code: 'DP-ENG', externalMarks: 80, internalMarks: 20, icon: '📝', textbooks: 'IB DP Paper 1 Guided Textual Analysis & Paper 2 Comparative Literary Essay' },
  { id: 'ib-dp-economics', name: 'Economics (HL / SL)', code: 'DP-ECO', externalMarks: 80, internalMarks: 20, icon: '📈', textbooks: 'IB DP Economics (Microeconomics, Macroeconomics, Global Economy & Real-World Evaluation)' },
  { id: 'ib-dp-business', name: 'Business Management (HL / SL)', code: 'DP-BM', externalMarks: 80, internalMarks: 20, icon: '💼', textbooks: 'IB DP Business Management (HR, Finance & Accounts, Marketing, Operations & Strategy Toolkits)' },
  { id: 'ib-dp-history', name: 'History (HL / SL)', code: 'DP-HIST', externalMarks: 80, internalMarks: 20, icon: '🏺', textbooks: 'IB DP History (Move to Global War, Authoritarian States, Cold War & OPCVL Source Analysis)' },
];

export function getSubjectsForBoardClass(board, classLevel) {
  const cKey = String(classLevel) === '12' ? '12' : '10';
  if (board === 'ICSE') {
    return cKey === '10' ? ICSE_10_SUBJECTS : [];
  }
  if (board === 'ISC') {
    return cKey === '12' ? ISC_12_SUBJECTS : [];
  }
  if (board === 'IB') {
    return cKey === '10' ? IB_10_SUBJECTS : IB_12_SUBJECTS;
  }
  return SUBJECTS_BY_CLASS[cKey] || [];
}

export const YEARS = ['2027', '2026', '2025', '2024', '2023', '2022', '2021', '2020'];
export const DIFFICULTIES = ['Easy', 'Medium', 'Hard'];
export const TIERS = [
  { id: 'all', label: 'All 40 Papers' },
  { id: 'practice', label: '20 Original Practice Papers', badge: 'Practice Paper' },
  { id: 'model', label: '10 Model / Sample Papers', badge: 'Model / Blueprint' },
  { id: 'pyq', label: '10 Previous-Year Archives', badge: 'Official Archive / PYQ' },
];

export const CHAPTERS_BY_CLASS_SUBJECT = {
  '10': {
    'mathematics': [
      'Real Numbers',
      'Polynomials',
      'Pair of Linear Equations in Two Variables',
      'Quadratic Equations',
      'Arithmetic Progressions',
      'Triangles',
      'Coordinate Geometry',
      'Introduction to Trigonometry',
      'Some Applications of Trigonometry',
      'Circles',
      'Areas Related to Circles',
      'Surface Areas and Volumes',
      'Statistics',
      'Probability'
    ],
    'science': [
      'Chemical Reactions and Equations',
      'Acids, Bases and Salts',
      'Metals and Non-metals',
      'Carbon and Its Compounds',
      'Life Processes',
      'Control and Coordination',
      'How Do Organisms Reproduce?',
      'Heredity and Evolution',
      'Light - Reflection and Refraction',
      'Human Eye and Colourful World',
      'Electricity',
      'Magnetic Effects of Electric Current',
      'Our Environment'
    ],
    'social-science': [
      'Rise of Nationalism in Europe',
      'Nationalism in India',
      'The Making of a Global World',
      'The Age of Industrialisation',
      'Print Culture and the Modern World',
      'Resources and Development',
      'Forest and Wildlife Resources',
      'Water Resources',
      'Agriculture',
      'Minerals and Energy Resources',
      'Manufacturing Industries',
      'Lifelines of National Economy',
      'Power Sharing',
      'Federalism',
      'Gender, Religion and Caste',
      'Political Parties',
      'Outcomes of Democracy',
      'Development',
      'Sectors of the Indian Economy',
      'Money and Credit',
      'Globalisation and the Indian Economy'
    ],
    'english-184': [
      'Reading Skills: Discursive & Factual Case Passages',
      'Applied Grammar: Tenses, Modals, Concord & Reported Speech',
      'Writing Skills: Formal Letters (Editor, Complaint, Inquiry, Order)',
      'Writing Skills: Analytical Paragraph from Cues & Data',
      'First Flight (Prose): Lencho, Mandela, Anne Frank, Glimpses, Mijbil, Valli, Benares, Proposal',
      'First Flight (Poetry): Frost, Norris, Klein, Rich, Sandburg, Nash & Yeats Poems',
      'Footprints Without Feet: Herriot, Ruskin Bond, Arthur, Canning, Wells, Ebright, Loisel, Bholi'
    ],
    'english-101': [
      'Reading Skills: Literary, Factual & Discursive Passages',
      'Writing Skills: Notice, Message, Article & Factual Description',
      'Writing Skills: Formal & Informal Letters',
      'Applied Grammar: Gap Filling, Editing, Omission & Sentence Reordering',
      'Literature Reader (Fiction): Two Gentlemen of Verona, Mrs Packletide, The Letter, Shady Plot, Patol Babu, Virtually True',
      'Literature Reader (Poetry): Frog & Nightingale, Mirror, Not Marble, Ozymandias, Ancient Mariner, Snake',
      'Literature Reader (Drama): The Dear Departed & Julius Caesar'
    ],
    'english': [
      'Reading Skills: Discursive & Factual Case Passages',
      'Applied Grammar: Tenses, Modals, Concord & Reported Speech',
      'Writing Skills: Formal Letters (Editor, Complaint, Inquiry, Order)',
      'Writing Skills: Analytical Paragraph from Cues & Data',
      'First Flight (Prose): Lencho, Mandela, Anne Frank, Glimpses, Mijbil, Valli, Benares, Proposal',
      'First Flight (Poetry): Frost, Norris, Klein, Rich, Sandburg, Nash & Yeats Poems',
      'Footprints Without Feet: Herriot, Ruskin Bond, Arthur, Canning, Wells, Ebright, Loisel, Bholi'
    ],
    'hindi-a': [
      'क्षितिज: काव्य खंड (सूरदास के पद, तुलसीदास, जयशंकर प्रसाद, निराला, नागार्जुन, मंगलेश डबराल)',
      'क्षितिज: गद्य खंड (नेताजी का चश्मा, बालगोबिन भगत, लखनवी अंदाज़, एक कहानी यह भी, नौबतखाने में इबादत, संस्कृति)',
      'कृतिका: पूरक पाठ्यपुस्तक (माता का अँचल, साना-साना हाथ जोड़ि, मैं क्यों लिखता हूँ)',
      'व्यावहारिक व्याकरण: रचना के आधार पर वाक्य भेद व रूपांतरण',
      'व्यावहारिक व्याकरण: वाच्य (कर्तृवाच्य, कर्मवाच्य, भाववाच्य)',
      'व्यावहारिक व्याकरण: पद-परिचय एवं व्याकरणिक इकाइयाँ',
      'व्यावहारिक व्याकरण: अलंकार (उपमा, रूपक, उत्प्रेक्षा, अतिशयोक्ति, मानवीकरण)',
      'अपठित बोध: अपठित गद्यांश एवं काव्यांश',
      'रचनात्मक लेखन: अनुच्छेद, पत्र लेखन, ई-मेल, स्ववृत्त व संदेश लेखन'
    ],
    'hindi-b': [
      'स्पर्श: पद्य खंड (कबीर की साखी, मीरा के पद, मैथिलीशरण गुप्त - मनुष्यता, पर्वत प्रदेश में पावस, तोप, कर चले हम फ़िदा, आत्मत्राण)',
      'स्पर्श: गद्य खंड (बड़े भाई साहब, डायरी का एक पन्ना, तंतारा-वामीरो कथा, तीसरी कसम के शिल्पकार, अब कहाँ दूसरे के दुख से, पतझर में टूटी पत्तियाँ, कारतूस)',
      'संचयन: पूरक पाठ्यपुस्तक (हरिहर काका, सपनों के-से दिन, टोपी शुक्ला)',
      'व्यावहारिक व्याकरण: पदबंध (संज्ञा, सर्वनाम, विशेषण, क्रिया, क्रियाविशेषण पदबंध)',
      'व्यावहारिक व्याकरण: रचना के आधार पर वाक्य रूपांतरण',
      'व्यावहारिक व्याकरण: समास (समस्त पद एवं विग्रह)',
      'व्यावहारिक व्याकरण: मुहावरे (अर्थ व वाक्य प्रयोग)',
      'रचनात्मक लेखन: अनुच्छेद, औपचारिक पत्र, सूचना लेखन, विज्ञापन व लघुकथा',
      'अपठित बोध: अपठित गद्यांश'
    ],
    'hindi': [
      'क्षितिज: काव्य खंड (सूरदास के पद, तुलसीदास, जयशंकर प्रसाद, निराला, नागार्जुन, मंगलेश डबराल)',
      'क्षितिज: गद्य खंड (नेताजी का चश्मा, बालगोबिन भगत, लखनवी अंदाज़, एक कहानी यह भी, नौबतखाने में इबादत, संस्कृति)',
      'कृतिका: पूरक पाठ्यपुस्तक (माता का अँचल, साना-साना हाथ जोड़ि, मैं क्यों लिखता हूँ)',
      'व्यावहारिक व्याकरण: रचना के आधार पर वाक्य भेद व रूपांतरण'
    ],
    'computer-applications': [
      'Networking Basics & Internet Protocols (HTTP, FTP, TCP/IP)',
      'HTML5 Essentials & Web Designing (Tables, Forms, CSS)',
      'Cyber Ethics, Open Source Software & Digital Footprints',
      'Python Programming & Problem Solving (Loops, Conditionals, Lists)',
      'Database Management System (DBMS) & SQL Queries',
      'Office Automation Tools & Safe Computing Practices'
    ],
    'artificial-intelligence': [
      'Introduction to AI & 3 Domains (Data, Computer Vision, NLP)',
      'AI Project Cycle (Problem Scoping, Data Acquisition, Exploration)',
      'Modelling & Machine Learning (Rule-based vs Learning-based)',
      'Evaluation Metrics (Confusion Matrix, Accuracy, Precision, Recall, F1)',
      'Computer Vision (Image Processing, Features & Pixel Grids)',
      'Natural Language Processing (Text Normalization, Bag of Words, TF-IDF)',
      'Ethics, Bias & Sustainable Development Goals (SDGs) in AI'
    ],
    'sanskrit': [
      'शेमुषी (प्रथमो भागः/द्वितीयो भागः - पाठाधारित प्रश्नाः)',
      'सन्धिकार्यम् (स्वरसन्धिः, व्यञ्जनसन्धिः, विसर्गसन्धिः)',
      'समास-प्रकरणम् (तत्पुरुषः, कर्मधारयः, द्वन्द्वः, अव्ययीभावः)',
      'प्रत्ययाः (क्त, क्तवतु, मतुप्, ठक्, त्व, तल्, टाप्)',
      'शब्दरूपाणि व धातुरूपाणि (सर्वलकारेषु रूपाणि)',
      'अपठित-अवबोधनम्, पत्रलेखनम् व चित्रवर्णनम्'
    ],
    // ICSE Class 10 (2027) Official CISCE Chapter Lists
    'icse-english-1': [
      'Composition (Descriptive, Narrative, Argumentative, Story & Picture)',
      'Letter Writing (Formal & Informal)',
      'Notice and Email Writing',
      'Unseen Comprehension & Precis (Summary Writing)',
      'Functional Grammar (Tenses, Prepositions, Synthesis & Transformation)'
    ],
    'icse-english-2': [
      'Drama: Julius Caesar (Act III)',
      'Drama: Julius Caesar (Act IV)',
      'Drama: Julius Caesar (Act V)',
      'Prose (Treasure Chest): With the Photographer & The Elevator',
      'Prose (Treasure Chest): The Girl Who Can & The Pedestrian',
      'Prose (Treasure Chest): The Last Lesson',
      'Poetry (Treasure Chest): Haunted Houses & The Glove and the Lions',
      'Poetry (Treasure Chest): When Great Trees Fall & A Considerable Speck',
      'Poetry (Treasure Chest): The Power of Music'
    ],
    'icse-hindi': [
      'व्याकरण एवं रचना (प्रस्ताव, पत्र, अपठित गद्यांश, मुहावरे, वाक्य परिवर्तन)',
      'साहित्य सागर — गद्य (बात अठन्नी की, काकी, महायज्ञ का पुरस्कार, नेताजी का चश्मा)',
      'साहित्य सागर — पद्य (साखी, गिरिधर की कुंडलियाँ, स्वर्ग बना सकते हैं, विनय के पद)',
      'एकांकी संचय (संस्कार और भावना, बहू की विदा, मातृभूमि का मान, महाभारत की एक साँझ)'
    ],
    'icse-history-civics': [
      'The Union Legislature (Lok Sabha & Rajya Sabha)',
      'The Union Executive (President, Prime Minister & Council of Ministers)',
      'The Judiciary (Supreme Court, High Courts & Subordinate Courts)',
      'The Indian National Movement (1857–1917): First War, Early & Assertive Nationalists',
      'Mass Phase of the National Movement (1915–1947): Gandhi, INA & Independence',
      'The Contemporary World: First & Second World Wars, Rise of Dictatorships',
      'United Nations (Agencies & Objectives) and Non-Aligned Movement (NAM)'
    ],
    'icse-geography': [
      'Interpretation of Topographical Maps (Grid Reference, Scale, Contours, Drainage)',
      'Map of India (Mountains, Rivers, Soils, Winds, Cities & Minerals)',
      'Climate of India (Monsoons & Seasons)',
      'Soil Resources and Natural Vegetation of India',
      'Water Resources and Irrigation',
      'Mineral & Energy Resources (Conventional & Non-Conventional)',
      'Agriculture in India (Food Crops & Cash Crops)',
      'Manufacturing Industries (Agro-Based & Mineral-Based)',
      'Transport and Waste Management'
    ],
    'icse-mathematics': [
      'Goods and Services Tax (GST), Banking (Recurring Deposit) & Shares and Dividends',
      'Linear Inequations & Quadratic Equations in One Variable',
      'Ratio and Proportion, Factorisation (Remainder & Factor Theorems)',
      'Matrices & Arithmetic and Geometric Progressions (AP & GP)',
      'Coordinate Geometry (Reflection, Section & Mid-Point Formula, Equation of a Line)',
      'Geometry: Similarity, Loci & Circles (Angle, Cyclic & Tangent Properties)',
      'Mensuration: Cylinder, Cone and Sphere',
      'Trigonometry (Identities, Heights and Distances)',
      'Statistics (Histograms, Ogives, Mean, Median, Mode) & Probability'
    ],
    'icse-physics': [
      'Force, Work, Power and Energy (Moments, Equilibrium, Machines & Conservation)',
      'Light: Refraction at Plane Surfaces, Total Internal Reflection & Lenses',
      'Spectrum and Electromagnetic Spectrum',
      'Sound: Echoes, Natural, Damped & Forced Vibrations, Resonance',
      'Current Electricity and Household Circuits',
      'Electromagnetism (Magnetic Effect, DC Motor, Electromagnetic Induction & Transformer)',
      'Calorimetry (Specific Heat Capacity & Latent Heat)',
      'Modern Physics: Radioactivity & Nuclear Energy'
    ],
    'icse-chemistry': [
      'Periodic Table, Periodic Properties and Variations of Properties',
      'Chemical Bonding (Electrovalent, Covalent & Coordinate)',
      'Acids, Bases and Salts & Analytical Chemistry (NaOH & NH4OH Tests)',
      'Mole Concept and Stoichiometry (Gay-Lussac Law, Avogadro Law, Empirical Formula)',
      'Electrolysis (Preferential Discharge, Electroplating & Refining)',
      'Metallurgy (Extraction of Aluminium & Alloys)',
      'Study of Compounds: HCl, Ammonia (NH3), Nitric Acid (HNO3) & Sulphuric Acid (H2SO4)',
      'Organic Chemistry (IUPAC Nomenclature, Alkanes, Alkenes, Alkynes, Alcohols & Carboxylic Acids)'
    ],
    'icse-biology': [
      'Basic Biology: Cell Cycle, Mitosis, Meiosis, Chromosomes & Genetics',
      'Plant Physiology: Absorption by Roots, Transpiration & Photosynthesis',
      'Chemical Coordination in Plants (Plant Hormones)',
      'Human Anatomy: Circulatory System & Excretory System',
      'Human Anatomy: Nervous System, Sense Organs & Endocrine System',
      'Human Reproductive System',
      'Population Growth, Human Evolution & Pollution Control'
    ],
    'icse-economics': [
      'The Productive Mechanism (Factors of Production: Land, Labour, Capital, Entrepreneur)',
      'Theory of Demand and Elasticity of Demand',
      'Theory of Supply and Market Structures',
      'Meaning and Functions of Money & Inflation',
      'Commercial Banks and Central Bank (RBI)',
      'Public Finance (Public Revenue, Taxes, Public Expenditure & Debt)',
      'Consumer Awareness and Rights'
    ],
    'icse-commercial-studies': [
      'Stakeholders in Commercial Organisations',
      'Marketing and Sales (Product, Pricing, Advertising & Consumer Protection)',
      'Finance and Accounting (Capital & Revenue, Final Accounts, Costs & Budgeting)',
      'Human Resources (Recruitment, Selection, Training & Industrial Relations)',
      'Logistics (Transportation, Warehousing & Insurance)',
      'Banking, E-Commerce & Government Initiatives'
    ],
    'icse-computer-applications': [
      'Revision of Class IX Java Syllabus (OOP Principles, Tokens, Conditionals & Loops)',
      'Class as the Basis of All Computation (Objects, Access Specifiers & Composite Types)',
      'User-Defined Methods (Pure/Impure, Call by Value/Reference & Overloading)',
      'Constructors (Default, Parameterized & Constructor Overloading)',
      'Library Classes (Wrapper Classes, Autoboxing, Unboxing & Math Methods)',
      'Encapsulation and Scope of Variables',
      'Arrays (Single-Dimensional, Linear/Binary Search, Bubble/Selection Sort)',
      'String Handling (String Class Methods & Manipulation)'
    ],
    'icse-robotics-ai': [
      'Introduction to Robotics & Evolution of Robots',
      'Robotic Subsystems: Mechanical, Electrical (Sensors: IR, Ultrasonic) & Actuators',
      'Microcontrollers, Tinkercad Simulation & Embedded Control',
      'Introduction to Artificial Intelligence & Machine Learning Foundations',
      'Python Programming for Robotics & AI (Lists, Loops, Functions & Libraries)',
      'AI Project Cycle, Data Visualization & Ethics in Robotics/AI'
    ],
    'icse-economic-applications': [
      'Demand and Supply: Basic Concepts & Elasticity',
      'Factors of Production (Land, Labour, Capital, Entrepreneur)',
      'Alternative Market Structures (Perfect Competition, Monopoly, Monopolistic, Oligopoly)',
      'The State and Economic Development (Public Sector & Privatisation)',
      'Money and Banking (Commercial Banks & Central Bank)'
    ],
    'icse-commercial-applications': [
      'Understanding the Basics of Markets and Marketing Mix (4 Ps)',
      'Advertising, Sales Promotion and Brand Building',
      'Accounting Books and Financial Statements (Receipts & Payments, Income & Expenditure)',
      'Banking Transactions and Non-Banking Financial Institutions',
      'Human Resource Management, Public Relations & Environmental Ethics'
    ],
    'icse-physical-education': [
      'Human Growth and Development',
      'Physical Education, Physical Fitness and Body Types',
      'Sports Training (Principles, Warm-up, Conditioning & Cooling Down)',
      'Safety in Sports and First Aid for Common Sports Injuries',
      'Rules, Skills and Terminology of Major Games (Cricket, Football, Basketball, Badminton)'
    ],
    'icse-home-science': [
      'Budgeting, Savings and Consumer Education',
      'Human Growth and Development (Middle Childhood & Adolescence)',
      'Meal Planning and Balanced Nutrition for Different Age Groups',
      'Food Preservation, Storage and Kitchen Hygiene',
      'Textiles, Fabric Selection, Laundering and Stain Removal'
    ],
    'icse-bengali': [
      'ব্যাকরণ ও নির্মিতি (প্রবন্ধ, पत्र, বোধপরীক্ষণ, বাগধারা)',
      'সঙ্কলিতা — গদ্য (গিন্নি, লালু, বামা, ক্যানভাসার)',
      'সঙ্কলিতা — পদ্য (বঙ্গভূমির প্রতি, সভ্যতার প্রতি, আবার আসিব ফিরে)',
      'চাঁদের পাহাড় (শঙ্কর ও আলভারেজের অভিযান)'
    ],
    'icse-sanskrit': [
      'अपठितावबोधनम् एवं रचनात्मकं लेखनम् (पत्रम्, अनुच्छेदः)',
      'व्याकरणम् (सन्धिः, समासः, प्रत्ययाः, शब्द-धातुरूपाणि)',
      'पठित-गद्यांशः एवं पद्यांशः (सन्दर्भ-सहित-व्याख्या)',
      'संस्कृतानुवादः एवं कथाक्रमसंयोजनम्'
    ],
    'icse-french': [
      'Compréhension Écrite & Expression Écrite (Essai, Lettre)',
      'Grammaire (Temps verbaux, Pronoms relatifs, Subjonctif, Discours indirect)',
      'Culture et Civilisation Francophone'
    ],
    'icse-german': [
      'Leseverständnis & Textproduktion (Aufsatz, Brief, E-Mail)',
      'Grammatik (Konjunktiv II, Passiv, Relativsätze, Präpositionen)',
      'Landeskunde und Alltagskultur'
    ],
    'icse-spanish': [
      'Comprensión de Lectura y Expresión Escrita (Carta, Ensayo)',
      'Gramática (Pretérito Indefinido/Imperfecto, Subjuntivo, Pronombres)',
      'Cultura del Mundo Hispano'
    ],
    'icse-environmental-science': [
      'Controlling Air, Water and Soil Pollution',
      'Addressing Population Growth & Urbanisation',
      'Managing the Urban Environment & Sustainable Agriculture',
      'Biodiversity Conservation & International Environmental Treaties'
    ],
    'icse-art': [
      'Drawing and Painting from Still Life',
      'Drawing and Painting from Nature (Botanical & Natural Forms)',
      'Original Imaginative Composition in Colour',
      'Applied Art (Poster, Book Cover, Packaging & Typography)'
    ],
    'icse-performing-arts': [
      'Theory of Ragas, Talas and Musical Notation',
      'Classical & Folk Dance Traditions of India',
      'Stagecraft, Dramatic Expression and Voice Modulation',
      'Biographies and Contributions of Great Masters'
    ],
    'icse-cookery': [
      'Choice, Purchase and Storage of Foods',
      'Balanced Diet, Meal Planning & Therapeutic Nutrition',
      'Methods of Cooking and Nutrient Preservation',
      'Food Preservation, Kitchen Hygiene and Convenience Foods'
    ],
    'icse-fashion-designing': [
      'Natural & Man-Made Fibres, Yarns and Fabric Finishes',
      'Elements and Principles of Design in Fashion',
      'Body Measurements, Pattern Drafting and Paper Patterns',
      'Garment Construction, Seams, Fasteners and Care Labels'
    ],
    'icse-yoga': [
      'Ashtanga Yoga (Yama, Niyama, Asana, Pranayama, Pratyahara, Dharana, Dhyana, Samadhi)',
      'Anatomy & Physiology of Yogic Practices',
      'Therapeutic Asanas & Pranayama for Lifestyle Health',
      'Yogic Diet (Mitahara) and Mental Well-being'
    ],
    'icse-technical-drawing': [
      'Geometrical Constructions, Scales & Conic Sections (Ellipse, Parabola)',
      'Orthographic Projections (First Angle & Third Angle)',
      'Isometric Views and Oblique Projections',
      'Sectional Views and Development of Surfaces'
    ],
    'icse-environmental-applications': [
      'Caring for Basic Resources: Soil, Water and Forests',
      'Resource Conservation & Alternative Energy Systems',
      'Urban Planning, Eco-Tourism and Waste Minimisation',
      'Environmental Impact Assessment (EIA) & Case Studies'
    ],
    'icse-mass-media': [
      'Communication Models & Media Literacy',
      'Print Media: Newspapers, Reporting, Editing and Layout',
      'Electronic & Digital Media: Radio, Television, Cinema & New Media',
      'Advertising, Public Relations and Media Ethics'
    ],
    'icse-hospitality-management': [
      'Introduction to Hospitality & Tourism Industry',
      'Front Office Operations & Guest Cycle',
      'Housekeeping, Hygiene and Guest Safety Standards',
      'Food & Beverage Service and Etiquette'
    ],
    'icse-assistant-beauty-therapist': [
      'Personal Grooming, Salon Hygiene & Sterilisation',
      'Basic Skin Anatomy, Cleansing & Facial Care Procedures',
      'Manicure, Pedicure, Waxing & Client Consultation',
      'Workplace Safety, Waste Disposal & Customer Service'
    ],
    'icse-assistant-hair-stylist': [
      'Hair Structure, Scalp Types & Hygiene Precautions',
      'Shampooing, Conditioning, Blow-Drying & Sectioning',
      'Basic Haircuts, Styling Tools & Chemical Safety',
      'Salon Etiquette & Client Care'
    ],
    'icse-basic-data-entry': [
      'Touch Typing Accuracy, Ergonomics & Keyboarding Speed',
      'Word Processing, Formatting & Document Verification',
      'Spreadsheet Data Entry, Formulas & Validation Rules',
      'Database Record Entry, Data Privacy & Backup'
    ],
    'icse-dietetic-aide': [
      'Food Groups, Macronutrients & Micronutrients',
      'Hospital Meal Tray Assembly & Therapeutic Diets',
      'Food Safety, HACCP Principles & Kitchen Sanitation',
      'Patient Communication & Portion Control'
    ],
    'icse-cashier': [
      'Point-of-Sale (POS) Billing, Barcode Scanning & Pricing',
      'Cash Handling, Counterfeit Detection & Digital Payments (UPI/Cards)',
      'End-of-Day Cash Drawer Reconciliation & Receipts',
      'Customer Service, Refunds & Store Security'
    ],
    'icse-early-years-facilitator': [
      'Early Childhood Motor Development (Ages 3–8)',
      'Designing Age-Appropriate Play & Movement Activities',
      'Playground Safety, Equipment Inspection & First Aid',
      'Inclusive Play & Observation Assessment'
    ],
    'icse-auto-service-technician': [
      'Automotive Workshop Safety, Hand Tools & Measuring Instruments',
      'Four-Stroke Engine Subsystems, Lubrication & Cooling',
      'Braking, Suspension, Wheel Alignment & Battery Care',
      'Routine Periodic Maintenance & Customer Job Cards'
    ],
    // IB MYP Year 5 (Class 10) Chapters
    'ib-myp-lang-lit': [
      'Criterion A: Analysing Unseen Literary & Non-Literary Texts',
      'Criterion B: Organising Comparative Commentary',
      'Criterion C: Producing Text & Creative Adaptation',
      'Criterion D: Using Language, Register & Stylistic Devices'
    ],
    'ib-myp-lang-acq': [
      'Identities & Culture: Reading Comprehension',
      'Personal & Social Relationships: Multimodal Texts',
      'Global Issues & Environment: Interactive Writing',
      'Grammar, Idiomatic Register & Cultural Conventions'
    ],
    'ib-myp-ins': [
      'Criterion A: Knowing and Understanding Humanities Concepts',
      'Criterion B: Investigating Historical & Geographical Questions',
      'Criterion C: Communicating Evidence & Source Evaluation (OPCVL)',
      'Criterion D: Thinking Critically on Globalisation, Trade & Sustainability'
    ],
    'ib-myp-sciences': [
      'Criterion A: Atomic Structure, Stoichiometry & Energetics',
      'Criterion A: Mechanics, Waves, Electricity & Energy Systems',
      'Criterion A: Cell Biology, Genetics, Ecology & Human Physiology',
      'Criteria B & C: Inquiring, Designing & Processing Experimental Data',
      'Criterion D: Reflecting on the Impacts of Science'
    ],
    'ib-myp-math-std': [
      'Number & Algebra (Surds, Quadratics, Functions & Sequences)',
      'Geometry & Trigonometry (Circle Theorems, Sine/Cosine Rules & Bearings)',
      'Statistics & Probability (Bivariate Data, Cumulative Frequency & Tree Diagrams)',
      'Criterion B & D: Investigating Patterns & Real-Life Modelling'
    ],
    'ib-myp-design': [
      'Criterion A: Inquiring and Analysing User Needs',
      'Criterion B: Developing Ideas & Design Specifications',
      'Criterion C: Creating Algorithms, Prototypes & Digital Solutions',
      'Criterion D: Evaluating Testing Results & Social Impact'
    ],
    'ib-myp-id': [
      'Criterion A: Evaluating Disciplinary Perspectives',
      'Criterion B: Synthesising Multi-Disciplinary Evidence',
      'Criterion C: Reflecting on Interdisciplinary Global Action'
    ]
  },
  '12': {
    'mathematics': [
      'Relations and Functions',
      'Inverse Trigonometric Functions',
      'Matrices',
      'Determinants',
      'Continuity and Differentiability',
      'Applications of Derivatives',
      'Integrals',
      'Applications of Integrals',
      'Differential Equations',
      'Vector Algebra',
      'Three-Dimensional Geometry',
      'Linear Programming',
      'Probability'
    ],
    'physics': [
      'Electric Charges and Fields',
      'Electrostatic Potential and Capacitance',
      'Current Electricity',
      'Moving Charges and Magnetism',
      'Magnetism and Matter',
      'Electromagnetic Induction',
      'Alternating Current',
      'Electromagnetic Waves',
      'Ray Optics and Optical Instruments',
      'Wave Optics',
      'Dual Nature of Radiation and Matter',
      'Atoms',
      'Nuclei',
      'Semiconductor Electronics'
    ],
    'chemistry': [
      'Solutions',
      'Electrochemistry',
      'Chemical Kinetics',
      'd- and f-Block Elements',
      'Coordination Compounds',
      'Haloalkanes and Haloarenes',
      'Alcohols, Phenols and Ethers',
      'Aldehydes, Ketones and Carboxylic Acids',
      'Amines',
      'Biomolecules'
    ],
    'biology': [
      'Sexual Reproduction in Flowering Plants',
      'Human Reproduction',
      'Reproductive Health',
      'Principles of Inheritance and Variation',
      'Molecular Basis of Inheritance',
      'Evolution',
      'Human Health and Disease',
      'Microbes in Human Welfare',
      'Biotechnology: Principles and Processes',
      'Biotechnology and its Applications',
      'Organisms and Populations',
      'Ecosystem',
      'Biodiversity and Conservation'
    ],
    'computer-science': [
      'Python Functions & File Handling',
      'Data Structures (Stack Implementation)',
      'Computer Networks & Protocols',
      'Database Concepts & SQL Queries',
      'Cyber Ethics & Society'
    ],
    'english': [
      'Reading Comprehension & Advanced Prose',
      'Flamingo: Prose & Poetry Analysis',
      'Vistas: Supplementary Reader Studies',
      'Notice, Invitations & Formal Responses',
      'Official Letter Writing & Job Applications',
      'Article & Analytical Report Composition'
    ],
    'economics': [
      'National Income and Related Aggregates',
      'Money and Banking (Credit Creation, Central Bank)',
      'Determination of Income and Employment (AD-AS & Multiplier)',
      'Government Budget and the Economy (Fiscal Deficits)',
      'Balance of Payments and Foreign Exchange Rate',
      'Indian Economic Development (1947-1990 & 1991 Reforms)',
      'Current Challenges: Poverty, Human Capital & Rural Development',
      'Sustainable Economic Development & Comparative Experience'
    ],
    'accountancy': [
      'Accounting for Partnership Firms: Fundamentals & Goodwill',
      'Reconstitution: Admission of a Partner',
      'Reconstitution: Retirement and Death of a Partner',
      'Dissolution of Partnership Firm',
      'Accounting for Share Capital (Issue & Forfeiture)',
      'Accounting for Debentures (Issue & Terms of Redemption)',
      'Financial Statement Analysis & Accounting Ratios',
      'Cash Flow Statement (AS-3 Revised)'
    ],
    'business-studies': [
      'Nature and Significance of Management',
      'Principles of Management (Fayol & Taylor)',
      'Business Environment & Economic Policy Changes',
      'Planning and Organizing (Types of Organization & Delegation)',
      'Staffing (Recruitment, Selection & Training)',
      'Directing (Supervision, Motivation, Leadership & Communication)',
      'Controlling (Relationship with Planning)',
      'Financial Management & Capital Structure Planning',
      'Financial Markets (Money Market, Capital Market & SEBI)',
      'Marketing Management & Consumer Protection Act 2019'
    ],
    'physical-education': [
      'Management of Sporting Events (Fixtures, Knockout & League)',
      'Children and Women in Sports (Special Considerations)',
      'Yoga as Preventive Measure for Lifestyle Diseases',
      'Physical Education & Sports for CWSN (Divyang)',
      'Sports and Nutrition (Balanced Diet & Macronutrients)',
      'Test and Measurement in Sports (SAI Khelo India Test)',
      'Physiology, Injuries in Sports & Biomechanics'
    ],
    'political-science': [
      'The End of Bipolarity & Disintegration of the Soviet Union',
      'Contemporary Centres of Power (European Union, ASEAN, China)',
      'Contemporary South Asia (Peace, Conflict & Democratization)',
      'International Organizations (UN, Security Council Reform)',
      'Security in the Contemporary World (Traditional & Non-Traditional)',
      'Environment and Natural Resources & Global Commons',
      'Challenges of Nation Building & Sardar Patel\'s Integration',
      'Era of One-Party Dominance & Planned Economic Development',
      'India\'s External Relations & Foreign Policy Doctrines',
      'Democratic Resurgence & Recent Developments in Indian Politics'
    ],
    'history': [
      'Theme 1: Bricks, Beads and Bones (The Harappan Civilisation)',
      'Theme 2: Kings, Farmers and Towns (Early States and Economies)',
      'Theme 3: Kinship, Caste and Class (Early Societies c. 600 BCE - 600 CE)',
      'Theme 4: Thinkers, Beliefs and Buildings (Cultural Developments)',
      'Theme 6: Bhakti-Sufi Traditions (Changes in Religious Beliefs)',
      'Theme 7: An Imperial Capital: Vijayanagara',
      'Theme 10: Colonialism and the Countryside (Official Archives)',
      'Theme 11: Rebels and the Raj (1857 Revolt and its Representations)',
      'Theme 13: Mahatma Gandhi and the Nationalist Movement',
      'Theme 15: Framing the Constitution (The Beginning of a New Era)'
    ],
    // ISC Class 12 (CISCE 2027) Official Chapter Lists
    'isc-english-1': [
      'Composition (Descriptive, Narrative, Argumentative, Short Story & Reflective)',
      'Directed Writing (Article, Book/Film Review, Speech, Report & Statement of Purpose)',
      'Proposal Writing (Heading, Objectives & List of Measures)',
      'Functional Grammar (Transformation of Sentences, Prepositions & Phrasal Verbs)',
      'Unseen Comprehension & Precis (Summary Writing)'
    ],
    'isc-english-2': [
      'Drama: Macbeth (Act III)',
      'Drama: Macbeth (Act IV)',
      'Drama: Macbeth (Act V)',
      'Prose (Prism): Atithi/Guest, The Cookie Lady & There Will Come Soft Rains',
      'Prose (Prism): Indigo & The Medicine Bag',
      'Poetry (Rhapsody): Telephone Conversation, Tithonus & Beethoven',
      'Poetry (Rhapsody): Small Towns and the River & Death Be Not Proud'
    ],
    'isc-physics': [
      'Electrostatics (Coulomb Law, Electric Field, Gauss Theorem & Capacitance)',
      'Current Electricity (Kirchhoff Laws, Wheatstone Bridge & Potentiometer)',
      'Magnetic Effects of Current and Magnetism (Biot-Savart, Ampere Law & Moving Coil Galvanometer)',
      'Electromagnetic Induction and Alternating Currents (LCR, Resonance & Transformer)',
      'Electromagnetic Waves',
      'Optics (Ray Optics, Optical Instruments, Huygens Wave Theory, Interference & Diffraction)',
      'Dual Nature of Radiation and Matter',
      'Atoms and Nuclei (Bohr Model, Binding Energy, Fission & Fusion)',
      'Electronic Devices (Semiconductors, p-n Junction, Rectifiers & Logic Gates)'
    ],
    'isc-chemistry': [
      'Solutions (Raoult Law, Colligative Properties & van t Hoff Factor)',
      'Electrochemistry (Nernst Equation, Kohlrausch Law & Batteries)',
      'Chemical Kinetics (Rate Law, Order, Integrated Equations & Arrhenius Equation)',
      'd- and f-Block Elements (Transition Metals, KMnO4, K2Cr2O7 & Lanthanoids)',
      'Coordination Compounds (IUPAC, Werner Theory, VBT & Crystal Field Theory)',
      'Haloalkanes and Haloarenes (SN1/SN2 & Elimination)',
      'Alcohols, Phenols and Ethers',
      'Aldehydes, Ketones and Carboxylic Acids',
      'Organic Compounds Containing Nitrogen (Amines & Diazonium Salts)',
      'Biomolecules (Carbohydrates, Proteins, Enzymes, Vitamins & Nucleic Acids)'
    ],
    'isc-biology': [
      'Sexual Reproduction in Flowering Plants & Human Reproduction',
      'Reproductive Health',
      'Molecular Inheritance & Principles of Variation (Mendel, Linkage, DNA Replication, Lac Operon)',
      'Evolution (Origin of Life, Hardy-Weinberg Principle & Human Evolution)',
      'Human Health and Diseases (Immunity, AIDS, Cancer & Microbes in Human Welfare)',
      'Biotechnology: Principles, Processes and Applications (rDNA, PCR, Bt Crops)',
      'Organisms and Populations, Ecosystem & Biodiversity Conservation'
    ],
    'isc-mathematics': [
      'Section A: Relations, Functions & Inverse Trigonometric Functions',
      'Section A: Matrices & Determinants',
      'Section A: Continuity, Differentiability & Applications of Derivatives',
      'Section A: Integrals & Differential Equations',
      'Section A: Probability (Bayes Theorem & Random Variables)',
      'Section B: Vectors & Three-Dimensional Geometry (Lines & Planes)',
      'Section C: Application of Calculus in Commerce, Linear Regression & Linear Programming'
    ],
    'isc-computer-science': [
      'Boolean Algebra (Laws, De Morgan Theorems, SOP/POS & Karnaugh Maps)',
      'Computer Hardware (Logic Gates, Half/Full Adders, Encoders, Decoders & Multiplexers)',
      'Propositional Logic & Truth Tables',
      'Java Implementation of Algorithms & Recursion',
      'Object-Oriented Programming in Java: Inheritance, Polymorphism & Interfaces',
      'Data Structures (Stacks, Queues, Linked Lists, Binary Trees & Complexity)'
    ],
    'isc-economics': [
      'Microeconomic Theory: Demand, Elasticity of Demand & Consumer Equilibrium',
      'Microeconomic Theory: Laws of Returns, Cost, Revenue & Producer Equilibrium',
      'Forms of Market & Price Determination under Perfect Competition',
      'Theory of Income and Employment (Keynesian AD-AS & Multiplier)',
      'Money and Banking (Commercial Banks & Central Bank RBI)',
      'Balance of Payments, Foreign Exchange Rate & Public Finance (Fiscal Policy)',
      'National Income Aggregates (GDP, GNP, Circular Flow & Measurement)'
    ],
    'isc-accountancy': [
      'Section A: Accounting for Partnership Firms (Fundamentals, Goodwill & Reconstitution)',
      'Section A: Dissolution of Partnership Firm',
      'Section A: Joint Stock Company Accounts (Issue & Forfeiture of Shares)',
      'Section A: Issue and Redemption of Debentures',
      'Section A: Financial Statements of Companies (Schedule III)',
      'Section B: Financial Statement Analysis, Comparative/Common Size & Accounting Ratios',
      'Section B: Cash Flow Statement (AS-3 Revised)'
    ],
    'isc-commerce': [
      'Business Environment (Dimensions & SWOT Analysis)',
      'Financing: Capital Structure, Sources of Finance (Shares, Debentures, Loans) & Banking (RTGS/NEFT/UPI)',
      'Management: Meaning, Principles (Fayol & Taylor) & Functions (POSDC)',
      'Marketing: Concept, Marketing Mix (4 Ps), Branding, Labelling & Packaging',
      'Consumer Protection Act 2019 & Consumer Rights'
    ],
    'isc-history': [
      'Section A (Indian History): Towards Independence and Partition (1939–1947)',
      'Section A (Indian History): Establishment & Consolidation of Indian Democracy (1947–1966)',
      'Section A (Indian History): Changing Face of Indian Democracy (1966–1986) & Movements',
      'Section B (World History): World War II (1939–1945) & Cold War (1945–1991)',
      'Section B (World History): De-Colonisation in Asia (China) and Africa (Ghana, Kenya)',
      'Section B (World History): Middle East (Israeli-Palestinian Conflict 1916–1993) & Protest Movements'
    ],
    'isc-political-science': [
      'Forms of Government (Totalitarian, Authoritarian & Democratic; Unitary & Federal)',
      'Constitution (Meaning, Types & Amendment Procedures) & Franchise/Representation',
      'Organs of Government: The Legislature (Parliament) & The Executive (President, PM)',
      'Organs of Government: The Judiciary (Supreme Court, Judicial Review & Activism)',
      'Indian Democracy: Local Self-Government (73rd & 74th Amendments)',
      'Challenges Faced by Indian Democracy (Caste, Communalism & Regionalism)'
    ],
    'isc-physical-education': [
      'Section A: Sociological Aspects of Physical Education',
      'Section A: Training Methods (Isometric, Isotonic, Isokinetic, Circuit & Fartlek)',
      'Section A: Career Aspects in Physical Education & Competitions/Tournaments',
      'Section A: Health Education, Sports Injuries & First Aid',
      'Section B: Rules, Skills & Techniques of Major Games (Cricket, Football, Basketball, Athletics)'
    ],
    // IB Diploma Programme (Class 12) Chapters
    'ib-dp-physics': [
      'Space, Time and Motion (Kinematics, Forces, Momentum & Relativity)',
      'The Particulate Nature of Matter (Thermal Physics, Ideal Gases & Circuits)',
      'Wave Behaviour (SHM, Standing Waves, Doppler & Diffraction)',
      'Fields (Gravitational, Electric, Magnetic & Electromagnetic Induction)',
      'Nuclear and Quantum Physics (Photoelectric Effect, Binding Energy & Fission)'
    ],
    'ib-dp-chemistry': [
      'Structure 1–3: Models of Particulate Nature, Bonding & Periodicity',
      'Reactivity 1: Energetics, Enthalpy, Entropy & Gibbs Free Energy',
      'Reactivity 2: Chemical Kinetics & Equilibrium',
      'Reactivity 3: Acids, Bases, Redox & Electrochemistry',
      'Organic Chemistry & Analytical Techniques (MS, IR, ¹H NMR)'
    ],
    'ib-dp-biology': [
      'Unity and Diversity (Water, Nucleic Acids, Cell Structure & Evolution)',
      'Form and Function (Membranes, Enzymes, Respiration & Photosynthesis)',
      'Interaction and Interdependence (Neural, Immunity, Ecosystems & Climate)',
      'Continuity and Change (DNA Replication, Gene Expression, Inheritance & Speciation)'
    ],
    'ib-dp-math-aa': [
      'Topic 1: Number and Algebra (Sequences, Binomial, Complex Numbers & Proof)',
      'Topic 2: Functions (Composite, Inverse, Polynomials & Transformations)',
      'Topic 3: Geometry and Trigonometry (Vectors, Planes & Trig Identities)',
      'Topic 4: Statistics and Probability (Bayes, Binomial & Normal Distributions)',
      'Topic 5: Calculus (Differentiation, Integration, Maclaurin & Differential Equations)'
    ],
    'ib-dp-math-ai': [
      'Topic 1 & 2: Financial Modelling, Matrices & Eigenvalues',
      'Topic 3: Voronoi Diagrams, Graph Theory & Algorithms',
      'Topic 4: Statistical Testing (Chi-Squared, t-Test & Spearman Correlation)',
      'Topic 5: Modelling with Differential Equations & Numerical Integration'
    ],
    'ib-dp-cs': [
      'System Fundamentals, Computer Organisation & Logic Gates',
      'Networks, Protocols & Cybersecurity',
      'Computational Thinking, Pseudocode & Algorithm Efficiency',
      'Object-Oriented Programming & Abstract Data Structures (Lists, Trees, Graphs)'
    ],
    'ib-dp-lang-lit': [
      'Paper 1: Guided Textual Analysis (Non-Literary Multimodal Texts)',
      'Paper 2: Comparative Literary Essay (Context, Style & Theme)',
      'Global Issues, Authorial Choices & Reader Response'
    ],
    'ib-dp-economics': [
      'Microeconomics (Elasticities, Market Failure & Market Power)',
      'Macroeconomics (AD-AS, Fiscal/Monetary Policy, Inflation & Growth)',
      'The Global Economy (Trade, Exchange Rates, BoP & Sustainable Development)'
    ],
    'ib-dp-business': [
      'Business Organisation, Stakeholders & Strategic Toolkits (SWOT, STEEPLE, Ansoff)',
      'Human Resource Management & Organisational Culture',
      'Finance and Accounts (Ratio Analysis, Investment Appraisal & Cash Flow)',
      'Marketing Mix, Operations & Lean Production'
    ],
    'ib-dp-history': [
      'Paper 1 Source Analysis (OPCVL): The Move to Global War (1931–1941)',
      'Paper 2: Authoritarian States (20th Century Case Studies)',
      'Paper 2: The Cold War: Superpower Tensions and Rivalries (1945–1991)'
    ]
  }
};

export const CHAPTERS_BY_SUBJECT = {
  ...CHAPTERS_BY_CLASS_SUBJECT['10'],
  ...CHAPTERS_BY_CLASS_SUBJECT['12'],
};

export function getChaptersForSubject(classLevel, subjectId) {
  const cKey = String(classLevel) === '12' ? '12' : '10';
  if (CHAPTERS_BY_CLASS_SUBJECT[cKey]?.[subjectId]) {
    return CHAPTERS_BY_CLASS_SUBJECT[cKey][subjectId];
  }
  return CHAPTERS_BY_SUBJECT[subjectId] || ['Core Syllabus Unit 1', 'Core Syllabus Unit 2', 'Core Syllabus Unit 3'];
}

