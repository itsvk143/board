import { CLASS_12_PHYS_BANK } from './class12PhysBank.js';
import { CLASS_12_CHEM_BANK } from './class12ChemBank.js';
import { CLASS_12_MATH_BANK } from './class12MathBank.js';
import { CLASS_12_BIO_BANK } from './class12BioBank.js';

/**
 * Class 12 Authentic Question Bank Repository
 * LV Institute Board Examination System
 * Strictly aligns with CBSE, ICSE, and IB Class 12 Curriculum.
 */

export const CLASS_12_QUESTIONS = {
  // 1. CLASS 12 PHYSICS
  physics: CLASS_12_PHYS_BANK,

  // 2. CLASS 12 CHEMISTRY
  chemistry: CLASS_12_CHEM_BANK,

  // 3. CLASS 12 MATHEMATICS
  mathematics: CLASS_12_MATH_BANK,

  // 4. CLASS 12 BIOLOGY
  biology: CLASS_12_BIO_BANK,

  // 5. CLASS 12 COMPUTER SCIENCE
  'computer-science': {
    mcqs: [
      {
        text: 'Which of the following is an immutable data type in Python?',
        chapter: 'Python Functions & File Handling',
        options: ['(A) Tuple', '(B) List', '(C) Dictionary', '(D) Set'],
        ans: '(A) Tuple',
        sol: 'Tuples cannot be altered after creation in memory, hence immutable.',
        rubric: '1 mark for Python data types.'
      },
      {
        text: 'In SQL, which clause is used to filter records after an aggregate `GROUP BY` operation?',
        chapter: 'Database Concepts & SQL Queries',
        options: ['(A) HAVING', '(B) WHERE', '(C) ORDER BY', '(D) LIKE'],
        ans: '(A) HAVING',
        sol: '`WHERE` filters rows before grouping; `HAVING` filters aggregated group outcomes.',
        rubric: '1 mark for SQL syntax.'
      },
      {
        text: 'Which network topology requires a central hub or switch for device interconnection?',
        chapter: 'Computer Networks & Protocols',
        options: ['(A) Star Topology', '(B) Bus Topology', '(C) Ring Topology', '(D) Mesh Topology'],
        ans: '(A) Star Topology',
        sol: 'In star topology, every peripheral node connects directly to a central hub/switch.',
        rubric: '1 mark for network topologies.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** In Python, default arguments must always follow non-default positional arguments in a function definition.\n**Reason (R):** The Python parser assigns parameters from left to right, making ambiguous assignment unavoidable if defaults precede non-defaults.',
        chapter: 'Python Functions & File Handling',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'Defining `def f(a=1, b):` raises SyntaxError because parameter binding would be ambiguous.',
        rubric: '1 mark for function parameter rules.'
      }
    ],
    vsa: [
      {
        text: 'Write the difference between `read()` and `readline()` functions in Python file handling.',
        chapter: 'Python Functions & File Handling',
        ans: '`read()` returns whole file as string; `readline()` reads a single line.',
        sol: '`f.read(n)` reads entire file contents (or $n$ characters) into a single string. `f.readline()` reads text until the next newline character `\\n`.',
        rubric: '1 mark for read(); 1 mark for readline().'
      }
    ],
    sa: [
      {
        text: 'Write a Python function `Push(Book)` and `Pop(Book)` to insert and delete book records in a stack implemented as a list.',
        chapter: 'Data Structures (Stack/Queue)',
        ans: 'See Python stack implementation.',
        sol: '```python\ndef Push(Book, item):\n    Book.append(item)\n\ndef Pop(Book):\n    if len(Book) == 0:\n        return "Underflow"\n    return Book.pop()\n```',
        rubric: '1.5 marks for Push with append; 1.5 marks for Pop with underflow check.'
      }
    ],
    la: [
      {
        text: 'Consider the relation `STUDENT (RollNo, Name, Marks, Stream, Section)`. Write SQL commands for:\n(i) Display students with Marks > 85 in Science.\n(ii) Count students in each Stream.\n(iii) Display highest marks per Stream where count > 5.\n(iv) Increase Marks by 5 for Computer Science.\n(v) Delete records where Marks < 33.',
        chapter: 'Database Concepts & SQL Queries',
        ans: 'SQL DDL and DML statements.',
        sol: '(i) `SELECT * FROM STUDENT WHERE Marks > 85 AND Stream = \'Science\';`\n(ii) `SELECT Stream, COUNT(*) FROM STUDENT GROUP BY Stream;`\n(iii) `SELECT Stream, MAX(Marks) FROM STUDENT GROUP BY Stream HAVING COUNT(*) > 5;`\n(iv) `UPDATE STUDENT SET Marks = Marks + 5 WHERE Stream = \'Computer Science\';`\n(v) `DELETE FROM STUDENT WHERE Marks < 33;`',
        rubric: '1 mark for each valid SQL statement.'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: Educational Campus Local Area Network Planning',
        text: 'TechEdu University plans a high-speed campus network across 4 blocks: Admin Block (distance 120m), Science Block (80m), Library (50m), and Hostel (250m). The server room is positioned inside the Science Block which houses the largest number of terminals (150 computers).',
        chapter: 'Computer Networks & Protocols',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'Suggest the most suitable cable transmission medium for interconnecting blocks across campus.',
            answer: 'Optical Fiber Cable (OFC) for high bandwidth and minimal attenuation over hundreds of meters.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'Suggest the optimal block to house the central server and justify why.',
            answer: 'Science Block, by 80-20 rule because it has the highest number of computers (150) reducing inter-block network traffic.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'Where should a Repeater and a Hub/Switch be placed in this campus topology?',
            answer: 'A Hub/Switch should be placed inside each block to connect its local terminals. A Repeater should be placed on the link to Hostel ($250\\text{ m}$) to amplify attenuated signals.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks for hardware placement.'
      }
    ]
  },

  // 6. CLASS 12 ENGLISH CORE
  'english': {
    mcqs: [
      {
        text: 'In Alphonse Daudet\'s "The Last Lesson", what did M. Hamel write on the blackboard at the conclusion of his final French class?',
        chapter: 'Flamingo: Prose & Poetry Analysis',
        options: [
          '(A) Vive La France!',
          '(B) Liberté, Égalité, Fraternité',
          '(C) Fin de l\'Histoire',
          '(D) Adieu Chers Enfants'
        ],
        ans: '(A) Vive La France!',
        sol: 'M. Hamel turned to the blackboard, took a piece of chalk, and bearing on with all his might, wrote as large as he could: "Vive La France!"',
        rubric: '1 mark for correct historical quote from text.'
      },
      {
        text: 'In "Lost Spring", why does Anees Jung describe Saheb\'s name, Saheb-e-Alam, as containing a deep sense of irony?',
        chapter: 'Flamingo: Prose & Poetry Analysis',
        options: [
          '(A) His name means "Lord of the Universe", yet he is a barefoot ragpicker surviving on garbage dumps',
          '(B) He comes from a royal lineage in Dhaka but sells tea in Seemapuri',
          '(C) He dreams of becoming an aviator despite being illiterate',
          '(D) He works in a glass bangle factory earning high wages'
        ],
        ans: '(A) His name means "Lord of the Universe", yet he is a barefoot ragpicker surviving on garbage dumps',
        sol: 'Saheb-e-Alam translates literally to Lord of the Universe, an ironic contrast with his impoverished existence scouring garbage for survival.',
        rubric: '1 mark for literary irony analysis.'
      },
      {
        text: 'In the poem "My Mother at Sixty-six", what poetic device is employed in the phrase "trees sprinting, the merry children spilling out of their homes"?',
        chapter: 'Flamingo: Prose & Poetry Analysis',
        options: [
          '(A) Metaphor and Personification contrasting youthful vitality with the mother\'s decay',
          '(B) Hyperbole emphasizing travel speed',
          '(C) Oxymoron highlighting silence',
          '(D) Simile comparing trees to childhood memories'
        ],
        ans: '(A) Metaphor and Personification contrasting youthful vitality with the mother\'s decay',
        sol: 'Kamala Das uses personification (trees sprinting) and dynamic imagery of children spilling out to contrast active, vibrant youth with her pale, aging mother.',
        rubric: '1 mark for poetic device and thematic contrast.'
      },
      {
        text: 'In Jack Finney\'s "The Third Level", what does Sam Weiner\'s letter from Galesburg, Illinois (dated July 18, 1894) symbolize for Charley?',
        chapter: 'Vistas: Supplementary Reader Studies',
        options: [
          '(A) A psychological manifestation of waking-life escapism and longing for peaceful pre-war tranquility',
          '(B) Historical proof of secret subterranean architectural tunnels in Grand Central',
          '(C) A financial swindle involving old-style currency exchange',
          '(D) An invitation to join a clandestine political society'
        ],
        ans: '(A) A psychological manifestation of waking-life escapism and longing for peaceful pre-war tranquility',
        sol: 'The third level serves as an escapist refuge from the insecurities, wars, and anxieties of the modern 20th-century world.',
        rubric: '1 mark for thematic interpretation of escapism.'
      },
      {
        text: 'In "The Enemy" by Pearl S. Buck, what fundamental moral dilemma confronts Dr. Sadao Hoki upon discovering the wounded American prisoner of war?',
        chapter: 'Vistas: Supplementary Reader Studies',
        options: [
          '(A) Professional duty as a physician to save human life versus patriotic allegiance to wartime Japan',
          '(B) Fear of General Takima discovering his surgical malpractice',
          '(C) Financial ruin versus reward from the Japanese Imperial Army',
          '(D) Conflict between modern American surgical techniques and traditional Japanese ethics'
        ],
        ans: '(A) Professional duty as a physician to save human life versus patriotic allegiance to wartime Japan',
        sol: 'Dr. Sadao experiences an acute internal struggle between his humanitarian medical Hippocratic oath and his civic loyalty as a Japanese citizen during WWII.',
        rubric: '1 mark for central moral dilemma identification.'
      }
    ],
    ars: [
      {
        text: 'Assertion (A): In "Keeping Quiet", Pablo Neruda advocates for a moment of quiet introspection rather than total inactivity or death.\nReason (R): Neruda explicitly clarifies that "Life is what it is about" and warns against confusing stillness with inertia.',
        chapter: 'Flamingo: Prose & Poetry Analysis',
        options: [
          '(A) Both (A) and (R) are true, and (R) is the correct explanation of (A).',
          '(B) Both (A) and (R) are true, but (R) is NOT the correct explanation of (A).',
          '(C) (A) is true, but (R) is false.',
          '(D) (A) is false, but (R) is true.'
        ],
        ans: '(A) Both (A) and (R) are true, and (R) is the correct explanation of (A).',
        sol: 'Neruda advocates temporary stillness to end mutual strife and environmental destruction, not permanent death or morbid passivity.',
        rubric: '1 mark for philosophical distinction in Neruda\'s poetry.'
      }
    ],
    vsa: [
      {
        text: 'What did Franz notice that was unusual about the school atmosphere on the morning of M. Hamel\'s last French lesson?',
        chapter: 'Flamingo: Prose & Poetry Analysis',
        ans: 'Instead of the usual morning commotion, the school was as quiet as a Sunday morning. M. Hamel wore his fine ceremonial green coat and frilled shirt, and village elders (including old Hauser) sat quietly on the back benches.',
        sol: 'Atmospheric contrast + ceremonial dress + presence of villagers.',
        rubric: '1 mark for quietness, 1 mark for village elders and teacher\'s dress.'
      },
      {
        text: 'What mandatory components must be included in a formal Notice drafted for a school bulletin board?',
        chapter: 'Notice, Invitations & Formal Responses',
        ans: '1. Name of issuing institution/organization. 2. The word "NOTICE" in bold capital letters. 3. Date of issue. 4. Clear, eye-catching heading/subject. 5. Body mentioning target date, time, venue, and purpose. 6. Signature, name, and designation of issuing authority. 7. Bounding box.',
        sol: 'Formal CBSE notice writing format specification.',
        rubric: '1 mark for heading and issuing authority, 1 mark for date, venue, and box.'
      }
    ],
    sa: [
      {
        text: 'How does the metaphor of the "rattrap" illuminate the human condition in Selma Lagerlöf\'s story? What brings about the peddler\'s ultimate spiritual redemption?',
        chapter: 'Flamingo: Prose & Poetry Analysis',
        ans: 'The peddler views the entire material world as a giant rattrap offering baits of riches, food, and shelter to trap unsuspecting souls. He gets trapped after stealing the crofter\'s 30 kronor. His redemption is catalyzed by Edla Willmansson\'s unconditional kindness, compassion, and respect, which awaken his dormant dignity and lead him to leave behind the stolen money with a letter signed as "Captain von Stahle."',
        sol: 'World as rattrap metaphor + Edla\'s transformative compassion.',
        rubric: '1.5 marks for rattrap metaphor analysis, 1.5 marks for Edla\'s psychological transformation.'
      },
      {
        text: 'You are the Sports Captain of St. Xavier\'s Senior Secondary School, Delhi. Draft a notice in not more than 50 words inviting students of Classes XI and XII to register for trials for the Annual Inter-School Basketball Tournament.',
        chapter: 'Notice, Invitations & Formal Responses',
        ans: 'ST. XAVIER\'S SENIOR SECONDARY SCHOOL, DELHI\nNOTICE\n\n15th October 2026\n\nINTER-SCHOOL BASKETBALL SELECTION TRIALS\n\nTrials to select the school basketball team for the Annual Inter-School Tournament will be conducted on 25th October 2026 at 3:30 PM in the School Sports Complex. Interested students of Classes XI and XII should register with the undersigned by 22nd October 2026.\n\nAryan Mehta\nSports Captain',
        sol: 'Format: Box, Header, Date, Heading, Body, Sign-off.',
        rubric: '1 mark for format (box, header, date), 1 mark for content details, 1 mark for grammatical accuracy and word count.'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study 1: Analytical Reading Comprehension & Editorial Prose',
        chapter: 'Reading Comprehension & Advanced Prose',
        text: 'The transition toward artificial intelligence and autonomous generative systems in education is reshaping the pedagogy of contemporary classrooms. While cognitive tools offer hyper-personalized learning pathways, concerns persist regarding the erosion of critical discernment and linguistic eloquence among young scholars. Educators argue that authentic human synthesis cannot be substituted by predictive statistical linguistic algorithms.',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'Identify the primary dialectical tension highlighted in the passage regarding AI in education.',
            answer: 'The tension between hyper-personalized learning benefits versus the risk of eroding critical discernment and authentic human synthesis.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'What term in the passage describes the ability to judge and evaluate information rigorously?',
            answer: '"Critical discernment".'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'Based on the passage, why do educators assert that algorithmic prediction cannot replace genuine human inquiry?',
            answer: 'Because algorithmic prediction operates on statistical linguistic probabilities rather than original consciousness, moral empathy, and authentic creative insight.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks for analytical comprehension.'
      }
    ],
    la: [
      {
        text: 'The battle of Champaran was won when Gandhi persuaded the prominent lawyers of Bihar to support the sharecroppers and showed readiness to go to jail for their cause. Discuss how Gandhi\'s leadership model in "Indigo" revolutionized India\'s freedom movement through civil disobedience and constructive grassroots self-reliance.',
        chapter: 'Flamingo: Prose & Poetry Analysis',
        ans: 'In Louis Fischer\'s "Indigo", Gandhi\'s intervention in Champaran exemplifies transformative grassroots leadership:\n1. Priority to the oppressed: Gandhi refused to accept legal fees, recognizing that fear-stricken peasants needed liberation from intimidation before courtroom victories.\n2. Defiance of unjust orders: When ordered to leave Champaran, Gandhi signed the summons with "disobey the order", establishing the first successful demonstration of non-violent civil disobedience in British India.\n3. Evidence-based negotiation: He collected testimonies of thousands of sharecroppers, forcing the Lieutenant Governor to appoint an inquiry commission and secure a 25% refund, destroying the myth of British planter invincibility.\n4. Holistic community upliftment: Gandhi addressed health, sanitation, and education in Champaran villages by summoning volunteers like Mahadev Desai and Kasturba Gandhi, proving that political freedom is meaningless without socio-economic self-reliance.',
        sol: 'Civil disobedience + fear removal + constructive socio-economic program.',
        rubric: '2 marks for civil disobedience analysis, 2 marks for evidence and negotiation, 1 mark for holistic self-reliance.'
      }
    ]
  },

  // 7. CLASS 12 ECONOMICS
  'economics': {
    mcqs: [
      {
        text: 'Which of the following is included in the domestic territory of India for National Income calculation?',
        chapter: 'National Income and Related Aggregates',
        options: [
          '(A) Embassy of India in Japan',
          '(B) Russian Embassy located in New Delhi',
          '(C) Branch of an American Bank in Mumbai',
          '(D) World Health Organization (WHO) office in Geneva'
        ],
        ans: '(A) Embassy of India in Japan',
        sol: 'Embassies, consulates, and military establishments of a country located abroad are part of its domestic territory.',
        rubric: '1 mark for domestic territory concept.'
      },
      {
        text: 'If the value of Marginal Propensity to Consume (MPC) is $0.8$, then the value of Investment Multiplier ($k$) is:',
        chapter: 'Determination of Income and Employment (AD-AS & Multiplier)',
        options: ['(A) 4', '(B) 5', '(C) 8', '(D) 1.25'],
        ans: '(B) 5',
        sol: '$k = \\frac{1}{1 - \\text{MPC}} = \\frac{1}{1 - 0.8} = \\frac{1}{0.2} = 5$.',
        rubric: '1 mark for multiplier calculation.'
      },
      {
        text: 'What will be the impact of an increase in Cash Reserve Ratio (CRR) by the Reserve Bank of India on credit creation capacity of commercial banks?',
        chapter: 'Money and Banking (Credit Creation, Central Bank)',
        options: [
          '(A) Credit creation capacity will increase',
          '(B) Credit creation capacity will decrease',
          '(C) Credit creation capacity remains unchanged',
          '(D) Commercial banks can issue currency notes'
        ],
        ans: '(B) Credit creation capacity will decrease',
        sol: 'Higher CRR requires commercial banks to keep a larger proportion of deposits idle with the RBI, reducing lendable reserves.',
        rubric: '1 mark for CRR monetary policy mechanism.'
      },
      {
        text: 'Which deficit measures the extent to which government borrowings are used to finance its consumption (non-capital) expenditures?',
        chapter: 'Government Budget and the Economy (Fiscal Deficits)',
        options: ['(A) Fiscal Deficit', '(B) Revenue Deficit', '(C) Primary Deficit', '(D) Monetized Deficit'],
        ans: '(B) Revenue Deficit',
        sol: 'Revenue Deficit = Revenue Expenditure - Revenue Receipts. It reflects dissavings on government consumption account.',
        rubric: '1 mark for budgetary deficit identification.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** Real GDP is widely acknowledged as a superior indicator of economic welfare and growth compared to Nominal GDP.\n**Reason (R):** Real GDP measures physical output at constant base-year prices, eliminating the distorting impact of general price inflation.',
        chapter: 'National Income and Related Aggregates',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'Nominal GDP can rise simply due to price inflation without any expansion in goods and services.',
        rubric: '1 mark for Real vs Nominal GDP comparison.'
      }
    ],
    vsa: [
      {
        text: 'Distinguish between Intermediate Goods and Final Goods with an illustrative example of each.',
        chapter: 'National Income and Related Aggregates',
        ans: 'Intermediate: used for resale or further production (flour bought by baker); Final: purchased for final consumption or capital formation (bread bought by consumer).',
        sol: '1. Intermediate goods remain within the production boundary and are either resold or completely used up in production during the year (e.g. milk bought by sweet-maker).\n2. Final goods cross the production boundary and are ready for use by final consumers or investors (e.g. refrigerator bought by household).',
        rubric: '1 mark for distinction; 1 mark for valid examples.'
      },
      {
        text: 'What is meant by \'Deficient Demand\' (Deflationary Gap)? Mention any one fiscal policy measure to correct it.',
        chapter: 'Determination of Income and Employment (AD-AS & Multiplier)',
        ans: 'Aggregate Demand falls short of Aggregate Supply at full employment. Measure: Increase government expenditure or reduce personal income taxes.',
        sol: 'Deficient demand occurs when Aggregate Demand is less than Aggregate Supply corresponding to full employment level of output. Fiscal correction: Increase public capital expenditure (infrastructure spending) or reduce tax rates to stimulate disposable income.',
        rubric: '1 mark for definition; 1 mark for fiscal policy measure.'
      }
    ],
    sa: [
      {
        text: 'Explain the "Lender of Last Resort" function of the Central Bank (Reserve Bank of India).',
        chapter: 'Money and Banking (Credit Creation, Central Bank)',
        ans: 'Provides liquidity advances against eligible securities to solvent commercial banks facing temporary liquidity crunches.',
        sol: '1. Emergency Liquidity: When commercial banks face an acute liquidity crisis and fail to mobilize funds from the open financial market, they approach the RBI as a last recourse.\n2. Safeguarding Solvency: The Central Bank extends loans against approved securities to prevent bank runs and financial insolvency.\n3. Financial Stability: This preserves confidence in the banking system and prevents panic contagion throughout the economy.',
        rubric: '1 mark per key aspect (total 3 marks).'
      },
      {
        text: '"The 1991 New Economic Policy (NEP) marked a paradigm shift in India\'s developmental trajectory." Explain the three pillars of LPG reforms.',
        chapter: 'Indian Economic Development (1947-1990 & 1991 Reforms)',
        ans: 'Liberalization (abolishing industrial licensing), Privatization (disinvestment), Globalization (lowering tariffs and attracting FDI).',
        sol: '1. Liberalization: De-licensing industries, removing export-import quotas, and deregulating financial interest rates.\n2. Privatization: Disinvestment in public sector undertakings (PSUs) and expanding private sector participation.\n3. Globalization: Integrating domestic economy with global markets via tariff reductions, rupee convertibility on current account, and foreign direct investment (FDI).',
        rubric: '1 mark per pillar with policy explanation (total 3 marks).'
      }
    ],
    la: [
      {
        text: 'From the following macroeconomic data, calculate: (i) Gross Domestic Product at Market Price ($\\text{GDP}_{\\text{MP}}$), and (ii) National Income ($\\text{NNP}_{\\text{FC}}$) using the Expenditure Method.\n\nData (in ₹ Crores):\n1. Private Final Consumption Expenditure: $1,200$\n2. Government Final Consumption Expenditure: $400$\n3. Gross Domestic Fixed Capital Formation: $300$\n4. Change in Stock (Inventory Investment): $50$\n5. Net Exports: $-30$\n6. Net Factor Income from Abroad (NFIA): $-20$\n7. Consumption of Fixed Capital (Depreciation): $60$\n8. Net Indirect Taxes (NIT): $110$',
        chapter: 'National Income and Related Aggregates',
        ans: '(i) GDP_MP = ₹1,920 Crores; (ii) NNP_FC = ₹1,730 Crores.',
        sol: '1. $\\text{GDP}_{\\text{MP}} = \\text{PFCE} + \\text{GFCE} + \\text{GDCF} + \\text{Net Exports}$\n   $= 1200 + 400 + (300 + 50) + (-30) = 1950 - 30 = 1920\\text{ ₹ Crores}$.\n\n2. $\\text{NNP}_{\\text{FC}} = \\text{GDP}_{\\text{MP}} - \\text{Depreciation} + \\text{NFIA} - \\text{NIT}$\n   $= 1920 - 60 + (-20) - 110 = 1920 - 190 = 1730\\text{ ₹ Crores}$.',
        rubric: '2.5 marks for step-wise GDP_MP calculation; 2.5 marks for step-wise NNP_FC calculation.'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: Monetary Policy Transmission and Inflation Targeting Framework',
        text: 'The Monetary Policy Committee (MPC) of the Reserve Bank of India operates under a statutory flexible inflation targeting mandate of 4% with a tolerance band of +/- 2% (CPI). During episodes of global commodity supply shocks, the MPC calibrated the benchmark Repo Rate to curb demand-pull pressures and anchor inflationary expectations while maintaining output growth recovery.',
        chapter: 'Money and Banking (Credit Creation, Central Bank)',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'Define the term "Repo Rate".',
            answer: 'The rate of interest at which the Central Bank lends short-term funds to commercial banks against government securities.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'How does a hike in the Repo Rate help in containing demand-pull inflation?',
            answer: 'It raises borrowing costs for commercial banks, leading to higher retail lending rates, which cools consumer credit and aggregate demand.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'State the statutory inflation target band adopted by the Reserve Bank of India under the RBI Act.',
            answer: '4% Headline Consumer Price Index (CPI) inflation with a permissible upper tolerance limit of 6% and lower tolerance limit of 2% ($4\\% \\pm 2\\%$).'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks.'
      }
    ]
  },

  // 8. CLASS 12 ACCOUNTANCY
  'accountancy': {
    mcqs: [
      {
        text: 'In the absence of an express Partnership Deed, interest on advances/loans given by a partner to the firm is payable at:',
        chapter: 'Accounting for Partnership Firms: Fundamentals & Goodwill',
        options: ['(A) 6% per annum', '(B) 10% per annum', '(C) 12% per annum', '(D) No interest is allowed'],
        ans: '(A) 6% per annum',
        sol: 'Under Section 13(d) of the Indian Partnership Act 1932, a partner is entitled to interest at 6% p.a. on loan advances.',
        rubric: '1 mark for Partnership Act rules.'
      },
      {
        text: 'At the time of admission of a new partner, general reserve appearing in the balance sheet is transferred to:',
        chapter: 'Reconstitution: Admission of a Partner',
        options: [
          '(A) All partners\' capital accounts in new ratio',
          '(B) Old partners\' capital accounts in old profit-sharing ratio',
          '(C) Sacrificing partners in sacrificing ratio',
          '(D) Revaluation Account'
        ],
        ans: '(B) Old partners\' capital accounts in old profit-sharing ratio',
        sol: 'Accumulated profits and reserves belong to old partners and must be credited to their capital accounts in old ratio.',
        rubric: '1 mark for accumulated reserve treatment.'
      },
      {
        text: 'Current Ratio of a company is $2 : 1$. Which of the following transactions will improve the Current Ratio?',
        chapter: 'Financial Statement Analysis & Accounting Ratios',
        options: [
          '(A) Payment of current liability ₹20,000 in cash',
          '(B) Purchase of goods on credit ₹30,000',
          '(C) Sale of goods costing ₹20,000 for ₹15,000',
          '(D) Issue of debentures for purchase of machinery'
        ],
        ans: '(A) Payment of current liability ₹20,000 in cash',
        sol: 'When ratio > 1:1, an equal reduction in both Current Assets and Current Liabilities increases the ratio (e.g. (200-20)/(100-20) = 180/80 = 2.25:1).',
        rubric: '1 mark for accounting ratio mathematical behavior.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** Goodwill is recognized and recorded in the books of accounts only when monetary consideration has been paid for it.\n**Reason (R):** As per Accounting Standard-26 (Intangible Assets), internally generated goodwill should not be recognized as an asset in balance sheets.',
        chapter: 'Accounting for Partnership Firms: Fundamentals & Goodwill',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'AS-26 explicitly mandates that purchased goodwill alone meets recognition criteria.',
        rubric: '1 mark for AS-26 standards.'
      }
    ],
    vsa: [
      {
        text: 'Pass the journal entry for forfeiture of 200 equity shares of ₹10 each, ₹8 called up, on which allotment money of ₹3 was unpaid.',
        chapter: 'Accounting for Share Capital (Issue & Forfeiture)',
        ans: 'Debit Share Capital Account (₹1,600), Credit Calls-in-Arrears Account (₹600), Credit Share Forfeiture Account (₹1,000).',
        sol: '```\nShare Capital A/c (200 x ₹8)        Dr.  1,600\n    To Calls-in-Arrears A/c (200 x ₹3)               600\n    To Share Forfeiture A/c (200 x ₹5)             1,000\n(Being 200 shares forfeited for non-payment of allotment)\n```',
        rubric: '1 mark for debiting called-up capital; 1 mark for forfeiture split.'
      },
      {
        text: 'State any two circumstances under which a partnership firm is reconstituted.',
        chapter: 'Reconstitution: Admission of a Partner',
        ans: 'Admission of a new partner; Change in profit sharing ratio among existing partners.',
        sol: '1. Admission of a partner into the partnership firm.\n2. Retirement or death of an existing partner.',
        rubric: '1 mark per valid circumstance.'
      }
    ],
    sa: [
      {
        text: '$X$ and $Y$ are partners sharing profits in the ratio of $3 : 2$. They admit $Z$ as a partner for $\\frac{1}{4}$th share in future profits. $Z$ acquires his share from $X$ and $Y$ in the ratio of $2 : 1$. Calculate the new profit-sharing ratio and sacrificing ratio.',
        chapter: 'Reconstitution: Admission of a Partner',
        ans: 'Sacrificing Ratio = 2:1; New Profit Sharing Ratio = 26:19:15.',
        sol: '1. $Z$\'s share $= 1/4 = 15/60$.\n2. $X$\'s sacrifice $= 1/4 \\times 2/3 = 2/12 = 10/60$.\n3. $Y$\'s sacrifice $= 1/4 \\times 1/3 = 1/12 = 5/60$.\n4. $X$\'s new share $= 3/5 - 2/12 = (36 - 10)/60 = 26/60$.\n5. $Y$\'s new share $= 2/5 - 1/12 = (24 - 5)/60 = 19/60$.\n6. $Z$\'s new share $= 1/4 = 15/60$.\nNew Ratio $= 26 : 19 : 15$. Sacrificing Ratio $= 2 : 1$.',
        rubric: '1 mark for sacrifice calculation; 2 marks for new ratio derivation.'
      }
    ],
    la: [
      {
        text: 'Alpha Ltd. invited applications for issuing $1,00,000$ equity shares of ₹10 each at a premium of ₹2 per share payable as: ₹3 on application, ₹5 on allotment (including premium), and ₹4 on first and final call. Applications were received for $1,40,000$ shares. Pro-rata allotment was made to all applicants. Excess application money was adjusted towards allotment. All calls were duly received except from Mohan holding 1,000 shares who failed to pay allotment and call money. His shares were forfeited and reissued at ₹9 per share as fully paid up. Pass necessary journal entries.',
        chapter: 'Accounting for Share Capital (Issue & Forfeiture)',
        ans: 'Complete journal entries for application, pro-rata allotment, calls, forfeiture, and reissue with transfer to Capital Reserve.',
        sol: '1. Bank A/c Dr. 4,20,000 / To Share Application 4,20,000.\n2. Share Application Dr. 4,20,000 / To Share Capital 3,00,000 / To Share Allotment (pro-rata advance) 1,20,000.\n3. Share Allotment Dr. 5,00,000 / To Share Capital 3,00,000 / To Securities Premium 2,00,000.\n4. Net received on allotment after pro-rata adjustment and Mohan\'s default.\n5. Share Call Due & Received.\n6. Forfeiture of Mohan\'s 1,000 shares.\n7. Reissue at ₹9 (discount ₹1 against forfeiture).\n8. Transfer net forfeiture surplus to Capital Reserve.',
        rubric: '1 mark for application, 1 mark for allotment, 1 mark for call, 1 mark for forfeiture, 1 mark for reissue & capital reserve.'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: Working Capital and Solvency Evaluation for Premier Retail Ltd',
        text: 'Premier Retail Ltd reported Revenue from Operations of ₹24,00,000, Gross Profit margin of 25%, Inventory Turnover Ratio of 6 times, Trade Receivables Turnover of 8 times, and Debt-to-Equity Ratio of 1.5:1. Management seeks to optimize working capital cycles and evaluate capital structure leverage.',
        chapter: 'Financial Statement Analysis & Accounting Ratios',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'Calculate the Cost of Revenue from Operations (Cost of Goods Sold).',
            answer: '$\\text{COGS} = \\text{Revenue} - \\text{Gross Profit} = 24,00,000 - (25\\% \\times 24,00,000) = ₹18,00,000$.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'Calculate the Average Inventory maintained by the company.',
            answer: '$\\text{Average Inventory} = \\frac{\\text{COGS}}{\\text{Inventory Turnover}} = \\frac{18,00,000}{6} = ₹3,00,000$.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'Explain the financial implications if the Debt-to-Equity ratio increases from 1.5:1 to 3:1.',
            answer: 'Higher leverage elevates financial risk, debt-service burden, and bankruptcy vulnerability during market downturns, though it may magnify Return on Equity if trading on equity is favorable.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks.'
      }
    ]
  },

  // 9. CLASS 12 BUSINESS STUDIES
  'business-studies': {
    mcqs: [
      {
        text: 'Which management principle formulated by Henri Fayol states that "An employee should receive orders from one superior only"?',
        chapter: 'Principles of Management (Fayol & Taylor)',
        options: ['(A) Unity of Direction', '(B) Unity of Command', '(C) Scalar Chain', '(D) Discipline'],
        ans: '(B) Unity of Command',
        sol: 'Unity of Command prevents dual subordination, conflicting instructions, and confusion in task execution.',
        rubric: '1 mark for Fayol\'s management principles.'
      },
      {
        text: 'Which regulatory authority in India is mandated with protecting investor interests and regulating the securities market?',
        chapter: 'Financial Markets (Money Market, Capital Market & SEBI)',
        options: ['(A) Reserve Bank of India (RBI)', '(B) Securities and Exchange Board of India (SEBI)', '(C) NITI Aayog', '(D) National Stock Exchange (NSE)'],
        ans: '(B) Securities and Exchange Board of India (SEBI)',
        sol: 'SEBI is the apex statutory market watchdog protecting investor rights and enforcing fair practices.',
        rubric: '1 mark for capital market regulator.'
      },
      {
        text: 'The process of delegating authority to subordinates consists of which three fundamental elements?',
        chapter: 'Planning and Organizing (Types of Organization & Delegation)',
        options: [
          '(A) Planning, Organizing, Controlling',
          '(B) Authority, Responsibility, Accountability',
          '(C) Selection, Training, Promotion',
          '(D) Motivation, Leadership, Communication'
        ],
        ans: '(B) Authority, Responsibility, Accountability',
        sol: 'Delegation combines granting of authority, assignment of responsibility, and creation of accountability.',
        rubric: '1 mark for delegation framework.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** Delegation does not mean abdication of authority by the delegating manager.\n**Reason (R):** While authority and responsibility can be shared with subordinates, ultimate accountability to superiors remains absolute with the delegator.',
        chapter: 'Planning and Organizing (Types of Organization & Delegation)',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'A manager cannot evade responsibility to their own superior by blaming subordinate errors.',
        rubric: '1 mark for accountability principles.'
      }
    ],
    vsa: [
      {
        text: 'Define the term \'Span of Management\' and state how it shapes organization structure.',
        chapter: 'Planning and Organizing (Types of Organization & Delegation)',
        ans: 'Number of subordinates a manager can effectively supervise; determines the number of hierarchical levels (tall vs flat).',
        sol: 'Span of management refers to the number of subordinates that can be effectively handled by a manager. A narrow span creates a tall structure with many management levels, while a wide span creates a flat organizational structure.',
        rubric: '1 mark for definition; 1 mark for structural impact.'
      },
      {
        text: 'State any two consumer rights guaranteed under the Consumer Protection Act 2019.',
        chapter: 'Marketing Management & Consumer Protection Act 2019',
        ans: 'Right to Safety; Right to Information (or Right to Seek Redressal).',
        sol: '1. Right to Safety: Protection against goods and services that are hazardous to health and life.\n2. Right to be Informed: Complete disclosure regarding quality, quantity, potency, purity, and price.',
        rubric: '1 mark per consumer right.'
      }
    ],
    sa: [
      {
        text: 'Explain any three Scientific Techniques developed by F.W. Taylor to improve shop-floor efficiency.',
        chapter: 'Principles of Management (Fayol & Taylor)',
        ans: 'Functional Foremanship, Method Study, Differential Piece Wage System.',
        sol: '1. Functional Foremanship: Dividing supervision across 8 specialist foremen (4 in planning, 4 in execution).\n2. Method Study: Identifying the "one best way" of performing a job to minimize production cost and maximize quality.\n3. Differential Piece Wage System: Rewarding efficient workers with higher wage rates, motivating below-standard performers to improve.',
        rubric: '1 mark per technique explained (total 3 marks).'
      }
    ],
    la: [
      {
        text: '"Planning and Controlling are Siamese twins of management." Critically evaluate the close interrelationship between Planning and Controlling functions.',
        chapter: 'Controlling (Relationship with Planning)',
        ans: 'Planning sets standards for controlling; Controlling provides feedback for future plans; Planning is looking ahead while Controlling is looking back and forward.',
        sol: '1. Interdependence: Planning provides the benchmark standards against which controlling measures actual performance. Controlling is meaningless without prior planning standards.\n2. Forward and Backward Looking: Planning is forward-looking as it sets future targets; Controlling is backward-looking as it audits past performance, yet forward-looking as it prescribes corrective actions for future cycles.\n3. Gap Identification: Controlling identifies deviations (variances) and roots out inefficiencies.\n4. Feedback Loop: Insights gained during controlling feed directly into formulating the next cycle of realistic plans.',
        rubric: '1 mark per core relationship argument (total 5 marks).'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: Brand Expansion and Working Capital Management at Apex Consumer Goods',
        text: 'Apex Consumer Goods Ltd plans to launch an organic beverage line across 20 cities. The Finance Director recommended financing fixed asset expansions through long-term equity and debentures, while maintaining an optimal Working Capital buffer to manage raw material inventories and customer credit periods.',
        chapter: 'Financial Management & Capital Structure Planning',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'Identify the financial decision involved when Apex determines the debt-equity mix for funding plant machinery.',
            answer: 'Financing Decision (Capital Structure Decision).'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'State two factors that determine the working capital requirements of a manufacturing business.',
            answer: '1. Length of operating cycle (production period). 2. Credit policy allowed to customers vs received from suppliers.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'Explain the concept of "Trading on Equity" and how it impacts shareholders\' earnings per share.',
            answer: 'Trading on Equity refers to the use of fixed-cost debt in capital structure to magnify Return on Equity, beneficial when Return on Investment exceeds the cost of debt.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks.'
      }
    ]
  },

  // 10. CLASS 12 PHYSICAL EDUCATION
  'physical-education': {
    mcqs: [
      {
        text: 'In a single knockout tournament of 21 teams, how many total byes will be awarded in the fixture?',
        chapter: 'Management of Sporting Events (Fixtures, Knockout & League)',
        options: ['(A) 5', '(B) 11', '(C) 7', '(D) 13'],
        ans: '(B) 11',
        sol: 'Next power of 2 is $2^5 = 32$. Number of byes $= 32 - 21 = 11$.',
        rubric: '1 mark for knockout bye formula.'
      },
      {
        text: 'Which asana is recognized as an effective preventive measure for bronchial asthma and respiratory ailments?',
        chapter: 'Yoga as Preventive Measure for Lifestyle Diseases',
        options: ['(A) Matsyasana', '(B) Tadasana', '(C) Vajrasana', '(D) Shalabhasana'],
        ans: '(A) Matsyasana',
        sol: 'Matsyasana (Fish Pose) expands the chest cavity, deepening lung capacity and relieving asthma symptoms.',
        rubric: '1 mark for yoga therapy.'
      },
      {
        text: 'Newton\'s Third Law of Motion (Action and Reaction) is most prominently observable in athletics during:',
        chapter: 'Physiology, Injuries in Sports & Biomechanics',
        options: [
          '(A) High jump takeoff and sprint starting blocks',
          '(B) Holding a stationary discus',
          '(C) Slow jogging',
          '(D) Static stretching'
        ],
        ans: '(A) High jump takeoff and sprint starting blocks',
        sol: 'When an athlete exerts force against the block/ground (action), the ground exerts an equal and opposite reaction propelling the athlete forward.',
        rubric: '1 mark for biomechanics application.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** Carbohydrates and fats are classified as macronutrients in human sports nutrition.\n**Reason (R):** Macronutrients are required in large quantities daily to supply the primary calories needed for athletic performance.',
        chapter: 'Sports and Nutrition (Balanced Diet & Macronutrients)',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'Carbohydrates (4 kcal/g) and fats (9 kcal/g) furnish the primary metabolic energy for muscle contraction.',
        rubric: '1 mark for sports nutrition.'
      }
    ],
    vsa: [
      {
        text: 'State any two causes and two corrective exercises for the postural deformity of \'Kyphosis\' (Round Shoulders).',
        chapter: 'Children and Women in Sports (Special Considerations)',
        ans: 'Causes: carrying heavy schoolbags, weak back muscles. Corrective: Bhujangasana, Dhanurasana.',
        sol: 'Causes: Slouching posture and carrying heavy loads. Corrective Exercises: 1. Regular practice of Bhujangasana (Cobra Pose). 2. Chakrasana (Wheel Pose).',
        rubric: '1 mark for causes; 1 mark for corrective asanas.'
      },
      {
        text: 'What is the immediate PRICE protocol followed in managing soft-tissue sports injuries like sprains?',
        chapter: 'Physiology, Injuries in Sports & Biomechanics',
        ans: 'Protection, Rest, Ice, Compression, Elevation.',
        sol: 'Protection (splinting), Rest (stopping play), Ice (20-min cryotherapy), Compression (elastic bandage), Elevation (above heart level).',
        rubric: '2 marks for complete PRICE expansion and explanation.'
      }
    ],
    sa: [
      {
        text: 'Explain the three interrelated conditions constituting the \'Female Athlete Triad\'.',
        chapter: 'Children and Women in Sports (Special Considerations)',
        ans: 'Osteoporosis, Amenorrhea, Low Energy Availability (Disordered Eating).',
        sol: '1. Low Energy Availability: Caloric intake is insufficient to support physiological requirements.\n2. Amenorrhea: Absence or cessation of menstrual cycles for three or more consecutive months.\n3. Osteoporosis: Premature loss of bone mineral density, increasing susceptibility to stress fractures.',
        rubric: '1 mark per syndrome element (total 3 marks).'
      }
    ],
    la: [
      {
        text: 'Explain the physiological factors determining: (i) Strength, and (ii) Endurance in an athletic performer.',
        chapter: 'Physiology, Injuries in Sports & Biomechanics',
        ans: 'Strength: muscle cross-section, fast-twitch fibers, nerve coordination; Endurance: VO2 max, slow-twitch fibers, lactate threshold.',
        sol: '1. Factors Determining Strength: Muscle cross-sectional area (hypertrophy), proportion of fast-twitch (Type II) fibers, neural recruitment synchronization, and neuromuscular coordination.\n2. Factors Determining Endurance: Aerobic capacity (VO2 max), proportion of slow-twitch (Type I) fibers, cardiac output, lung vital capacity, and muscle glycogen storage buffer.',
        rubric: '2.5 marks for strength physiological factors; 2.5 marks for endurance factors.'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: Fitness Assessment under SAI Khelo India Battery',
        text: 'A senior secondary school conducted the national SAI Khelo India fitness battery across Class 11 and 12 students. Tests included the 600m Run/Walk, Sit and Reach Test, Partial Curl-ups, and Push-ups for boys / Modified Push-ups for girls.',
        chapter: 'Test and Measurement in Sports (SAI Khelo India Test)',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'Which fitness component is measured by the Sit and Reach Test?',
            answer: 'Hamstring and lower back flexibility.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'What physiological ability does the 600m Run/Walk test evaluate?',
            answer: 'Cardiovascular and aerobic endurance.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'Why is core abdominal endurance measured via Partial Curl-ups important for posture maintenance?',
            answer: 'Strong rectus abdominis muscles stabilize the pelvic girdle, prevent lumbar lordosis, and reduce sports-related lower back injuries.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks.'
      }
    ]
  },

  // 11. CLASS 12 POLITICAL SCIENCE
  'political-science': {
    mcqs: [
      {
        text: 'The collapse of which iconic barrier in November 1989 symbolized the beginning of the end of the Cold War and the socialist bloc?',
        chapter: 'The End of Bipolarity & Disintegration of the Soviet Union',
        options: ['(A) Berlin Wall', '(B) Great Wall of China', '(C) Iron Curtain of Prague', '(D) Maginot Line'],
        ans: '(A) Berlin Wall',
        sol: 'The fall of the Berlin Wall unified Germany and triggered the disintegration of the Soviet bloc.',
        rubric: '1 mark for Cold War timeline milestone.'
      },
      {
        text: 'Which prominent leader was affectionately titled the "Iron Man of India" for successfully integrating 565 princely states into the Indian Union?',
        chapter: 'Challenges of Nation Building & Sardar Patel\'s Integration',
        options: ['(A) Jawaharlal Nehru', '(B) Sardar Vallabhbhai Patel', '(C) B.R. Ambedkar', '(D) Subhas Chandra Bose'],
        ans: '(B) Sardar Vallabhbhai Patel',
        sol: 'As India\'s first Deputy Prime Minister and Home Minister, Sardar Patel orchestrated the historic integration of princely territories.',
        rubric: '1 mark for historical statesman recall.'
      },
      {
        text: 'Which treaty signed in 1992 formally established the European Union (EU)?',
        chapter: 'Contemporary Centres of Power (European Union, ASEAN, China)',
        options: ['(A) Treaty of Versailles', '(B) Treaty of Rome', '(C) Maastricht Treaty', '(D) Lisbon Treaty'],
        ans: '(C) Maastricht Treaty',
        sol: 'The Maastricht Treaty in 1992 created the European Union and laid foundation for the single currency (Euro).',
        rubric: '1 mark for international treaty.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** The policy of Non-Alignment followed by India was not one of neutrality or passive isolationism.\n**Reason (R):** India actively intervened in international affairs to soften Cold War rivalries and mediated conflicts such as the Korean War.',
        chapter: 'India\'s External Relations & Foreign Policy Doctrines',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'Non-alignment meant strategic autonomy and proactive conflict resolution rather than passive disengagement.',
        rubric: '1 mark for foreign policy doctrines.'
      }
    ],
    vsa: [
      {
        text: 'Mention any two disastrous consequences of \'Shock Therapy\' in post-Soviet Russia.',
        chapter: 'The End of Bipolarity & Disintegration of the Soviet Union',
        ans: 'Collapse of industrial value (garage sale); hyperinflation and wipeout of savings.',
        sol: '1. The value of the Russian Ruble crashed dramatically, leading to hyperinflation.\n2. About 90% of state-owned industries were privatized at throwaway prices in the "largest garage sale in history".',
        rubric: '1 mark per consequence.'
      },
      {
        text: 'State the three major nation-building challenges India faced immediately after independence in 1947.',
        chapter: 'Challenges of Nation Building & Sardar Patel\'s Integration',
        ans: 'Shaping a united nation; Establishing democracy; Ensuring development of entire society.',
        sol: '1. Accommodating diversity and maintaining territorial unity.\n2. Establishing a functioning parliamentary democracy based on universal adult suffrage.\n3. Ensuring equitable economic development and eradication of poverty.',
        rubric: '2 marks for all three challenges.'
      }
    ],
    sa: [
      {
        text: 'Explain the "ASEAN Way" as an alternative approach to regional security and cooperation.',
        chapter: 'Contemporary Centres of Power (European Union, ASEAN, China)',
        ans: 'Informal, non-confrontational, cooperative consensus diplomacy respecting national sovereignty.',
        sol: '1. Consensus-Based: Emphasizes quiet diplomacy rather than rigid supranational institutions.\n2. Non-Confrontation: Solves conflicts through informal dialogue and mutual accommodation.\n3. Respect for Sovereignty: Strict non-interference in the internal affairs of member nations.',
        rubric: '1 mark per tenet (total 3 marks).'
      }
    ],
    la: [
      {
        text: '"The composition of the United Nations Security Council (UNSC) must reflect contemporary 21st-century geopolitical realities." Discuss the strong arguments supporting India\'s bid for permanent membership in the UNSC.',
        chapter: 'International Organizations (UN, Security Council Reform)',
        ans: 'Largest democracy and population, growing economic power, extensive UN peacekeeping contributions, champion of Global South.',
        sol: '1. Demographic Weight: India is the world\'s most populous nation, representing over 1.4 billion people.\n2. Democratic Credentials: The world\'s largest and most vibrant functioning democracy.\n3. Economic Stature: One of the fastest-growing major economies and a global technology hub.\n4. UN Peacekeeping: Historically one of the largest troop-contributing countries to UN Peacekeeping missions worldwide.\n5. Global South Leadership: Trusted advocate for developing economies on climate equity, multilateralism, and peace.',
        rubric: '1 mark per reasoned argument (total 5 marks).'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: Evolution of Coalition Politics and Democratic Resurgence in India',
        text: 'The era from 1989 to 2014 was marked by the emergence of coalition governments at the Centre in India (NDA and UPA). Regional parties gained decisive national leverage, deepening federalism and ensuring broader geographic representation in the central cabinet.',
        chapter: 'Democratic Resurgence & Recent Developments in Indian Politics',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'What historical factor ended the era of one-party dominance at the Centre in 1989?',
            answer: 'The rise of regional political parties and fragmentation of single-party parliamentary majorities.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'How did coalition governance strengthen Indian federalism?',
            answer: 'It compelled national parties to accommodate regional aspirations and fiscal demands in policy formulation.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'State two differences between the UPA and NDA coalition models.',
            answer: '1. Core lead party: UPA was led by Congress, while NDA is led by BJP.\n2. Political ideology: UPA leaned towards center-left secular welfarism; NDA leans towards center-right nationalism and governance reforms.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks.'
      }
    ]
  },

  // 12. CLASS 12 HISTORY
  'history': {
    mcqs: [
      {
        text: 'Which prominent architectural feature with high walls, public baths, and a granary was located on the raised platform at Mohenjo-daro?',
        chapter: 'Theme 1: Bricks, Beads and Bones (The Harappan Civilisation)',
        options: ['(A) Lower Town', '(B) Citadel', '(C) Dockyard', '(D) Cemetery R-37'],
        ans: '(B) Citadel',
        sol: 'The Citadel was the elevated fortified quarter housing monuments for public civic ceremonies.',
        rubric: '1 mark for Harappan urban layout.'
      },
      {
        text: 'Who deciphered the ancient Brahmi and Kharosthi scripts in 1838, unlocking the edicts of Emperor Ashoka?',
        chapter: 'Theme 2: Kings, Farmers and Towns (Early States and Economies)',
        options: ['(A) Alexander Cunningham', '(B) James Prinsep', '(C) John Marshall', '(D) Mortimer Wheeler'],
        ans: '(B) James Prinsep',
        sol: 'James Prinsep, an officer in the mint of the East India Company, deciphered Ashokan inscriptions.',
        rubric: '1 mark for epigraphy breakthrough.'
      },
      {
        text: 'The splendid Virupaksha temple and Hazara Rama temple were constructed in which imperial capital?',
        chapter: 'Theme 7: An Imperial Capital: Vijayanagara',
        options: ['(A) Vijayanagara (Hampi)', '(B) Thanjavur', '(C) Madurai', '(D) Patliputra'],
        ans: '(A) Vijayanagara (Hampi)',
        sol: 'Vijayanagara rulers championed temple architecture honoring patron deity Virupaksha.',
        rubric: '1 mark for medieval temple patronage.'
      }
    ],
    ars: [
      {
        text: '**Assertion (A):** The Harappan civilization demonstrated an extraordinarily sophisticated urban drainage and sewage network.\n**Reason (R):** Harappan streets were planned on a grid pattern, and domestic waste drains discharged into covered street drains.',
        chapter: 'Theme 1: Bricks, Beads and Bones (The Harappan Civilisation)',
        options: [
          '(A) Both A and R are true and R is the correct explanation of A.',
          '(B) Both A and R are true but R is NOT the correct explanation of A.',
          '(C) A is true but R is false.',
          '(D) A is false but R is true.'
        ],
        ans: '(A) Both A and R are true and R is the correct explanation of A.',
        sol: 'Town planning ensured hygienic sewage disposal with inspection sumps for regular clearing.',
        rubric: '1 mark for Harappan engineering.'
      }
    ],
    vsa: [
      {
        text: 'Mention any two prominent features of the \'Great Bath\' discovered at Mohenjo-daro.',
        chapter: 'Theme 1: Bricks, Beads and Bones (The Harappan Civilisation)',
        ans: 'Rectangular tank in courtyard; watertight floor made of gypsum mortar and bitumen.',
        sol: '1. Watertight Construction: Bricks laid on edge with gypsum mortar lining.\n2. Ritual Bathing: Steps leading into the tank with adjoining dressing rooms for ceremonial ablutions.',
        rubric: '1 mark per feature.'
      },
      {
        text: 'State two core principles of Emperor Ashoka\'s policy of \'Dhamma\'.',
        chapter: 'Theme 2: Kings, Farmers and Towns (Early States and Economies)',
        ans: 'Non-violence (Ahimsa) towards living beings; Respect and obedience to elders and parents.',
        sol: '1. Compassion and Ahimsa: Abstaining from slaughter of living beings.\n2. Moral Conduct: Respect for parents, teachers, brahmins, and humane treatment of servants.',
        rubric: '1 mark per principle.'
      }
    ],
    sa: [
      {
        text: 'Analyze the major causes that ignited the popular peasant uprising in Maharashtra (the Deccan Riots) in 1875.',
        chapter: 'Theme 10: Colonialism and the Countryside (Official Archives)',
        ans: 'Oppressive Ryotwari land revenue, usurious interest rates by moneylenders (Sahukars), crash in cotton export prices after US Civil War.',
        sol: '1. Excessive Land Revenue: Ryotwari system demanded exorbitant cash revenue unaffected by crop failure.\n2. Cotton Boom Collapse: Following the end of the American Civil War, British cotton demand collapsed, devastating cotton farmers.\n3. Debt Trap & Usury: Moneylenders exploited illiterate ryots with manipulated bonds, refusing credit extensions.',
        rubric: '1 mark per cause (total 3 marks).'
      }
    ],
    la: [
      {
        text: '"The Salt March of March-April 1930 was not merely an agitation against a salt monopoly; it catalyzed a mass national awakening and compelled the British Raj to negotiate." Critically evaluate this statement.',
        chapter: 'Theme 13: Mahatma Gandhi and the Nationalist Movement',
        ans: 'Choice of salt as universal symbol uniting rich and poor, 240-mile march from Sabarmati to Dandi, widespread civil disobedience across India, women\'s participation, Round Table Conferences.',
        sol: '1. Universal Symbol: Salt was a basic dietary necessity consumed equally by every peasant and worker. The colonial salt tax symbolized imperial oppression.\n2. The Dandi March: Walking 240 miles across Gujarat captivated national and international press headlines.\n3. Mass Defiance: Breaking the salt law inspired countrywide boycott of foreign cloth, picketing of liquor stores, and defiance of forest laws.\n4. Women\'s Mobilization: For the first time, thousands of women participated actively on the frontlines of the freedom struggle.\n5. Political Equal: The movement forced the British to negotiate as equals, resulting in the Gandhi-Irwin Pact and invitations to the Round Table Conferences in London.',
        rubric: '1 mark per analytical point (total 5 marks).'
      }
    ],
    caseStudies: [
      {
        title: 'Case Study: The Mahanavami Dibba and Sacred Geography at Vijayanagara',
        text: 'The Mahanavami Dibba is a massive platform rising from a base of about 11,000 sq ft to a height of 40 ft. Rituals associated with the structure coincided with Mahanavami (the ten-day autumn festival). The Vijayanagara kings displayed their prestige, power, and suzerainty during this occasion through military parades and state ceremonies.',
        chapter: 'Theme 7: An Imperial Capital: Vijayanagara',
        subQuestions: [
          {
            subId: '(i)',
            marks: 1,
            questionText: 'What was the \'Mahanavami Dibba\' in the Royal Centre of Vijayanagara?',
            answer: 'A colossal ceremonial masonry platform used for state rituals and royal reviews.'
          },
          {
            subId: '(ii)',
            marks: 1,
            questionText: 'Which religious festival was celebrated around the Mahanavami Dibba?',
            answer: 'The ten-day Navaratri / Mahanavami / Durga Puja festival.'
          },
          {
            subId: '(iii)',
            marks: 2,
            questionText: 'How did the Vijayanagara rulers utilize this festival to reinforce their political authority?',
            answer: 'Kings inspected military forces, received tribute and gifts from subordinate nayakas (commanders), and displayed royal splendor before public gatherings.'
          }
        ],
        rubric: 'Part (i) 1 mark, Part (ii) 1 mark, Part (iii) 2 marks.'
      }
    ]
  }
};
