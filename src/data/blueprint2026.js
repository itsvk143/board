/**
 * Official 2026 Board Examination Blueprints & Pattern Specifications
 * Covers CBSE (NEP 2020 Competency Model), ICSE/ISC (Specimen 2026), and IB DP/MYP.
 */

export const BLUEPRINT_2026 = {
  CBSE: {
    '10': {
      name: 'CBSE Class 10 NEP 2020 Competency Blueprint (2027)',
      board: 'CBSE',
      classLevel: '10',
      totalQuestions: 38,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '5 Sections: A (20 Qs, 1M each), B (5 Qs, 2M each), C (6 Qs, 3M each), D (4 Qs, 5M each), E (3 Case Studies, 4M each).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective & Multiple Choice Questions — 1 Mark each)',
          instructions: 'Questions 1 to 18 are MCQs and Questions 19-20 are Assertion-Reasoning. Each question carries 1 mark.',
          questionCount: 20,
          marksPerQ: 1,
          totalMarks: 20,
          qRange: [1, 20],
          hasAR: true,
          arRange: [19, 20]
        },
        {
          sectionId: 'B',
          title: 'Section B (Very Short Answer Questions — 2 Marks each)',
          instructions: 'Questions 21 to 25 carry 2 marks each. Answers should typically not exceed 40 words.',
          questionCount: 5,
          marksPerQ: 2,
          totalMarks: 10,
          qRange: [21, 25]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer Questions — 3 Marks each)',
          instructions: 'Questions 26 to 31 carry 3 marks each. Answers should typically not exceed 60 words.',
          questionCount: 6,
          marksPerQ: 3,
          totalMarks: 18,
          qRange: [26, 31]
        },
        {
          sectionId: 'D',
          title: 'Section D (Long Answer Questions — 5 Marks each)',
          instructions: 'Questions 32 to 35 carry 5 marks each. Detailed derivations or extended solutions required.',
          questionCount: 4,
          marksPerQ: 5,
          totalMarks: 20,
          qRange: [32, 35]
        },
        {
          sectionId: 'E',
          title: 'Section E (Case Study / Competency-Based Integrated Units — 4 Marks each)',
          instructions: 'Questions 36 to 38 carry 4 marks each with sub-parts (i), (ii), and (iii). Internal choice is provided in sub-part (iii).',
          questionCount: 3,
          marksPerQ: 4,
          totalMarks: 12,
          qRange: [36, 38]
        }
      ]
    },
    '10-ai-it-2027': {
      name: 'CBSE Class 10 Skill Education (AI 417 / IT 402) Blueprint (2027)',
      board: 'CBSE',
      classLevel: '10',
      totalQuestions: 21,
      maxMarks: 50,
      durationMinutes: 120,
      competencyPercent: 50,
      instructionsSummary: '2 Sections (21 Qs, 50M, 2 Hrs): Section A Objective (24M: Q1 Emp Skills 4M + Q2-Q5 Subject-Specific 20M), Section B Subjective (26M: Q6-Q16 11x2M attempt 7 = 14M + Q17-Q21 5x4M attempt 3 = 12M).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A: Objective Type Questions (24 Marks)',
          instructions: 'Q1 Employability Skills (answer any 4/6 = 4M); Q2–Q5 Subject-Specific (answer any 5/6 each = 20M).',
          questionCount: 5,
          marksPerQ: 5,
          marksList: [4, 5, 5, 5, 5],
          totalMarks: 24,
          qRange: [1, 5],
          hasAR: false
        },
        {
          sectionId: 'B',
          title: 'Section B: Subjective Type — Short Answer (14 Marks)',
          instructions: 'Questions 6 to 16 carry 2 marks each (attempt any 7 out of 11 for 14 marks).',
          questionCount: 11,
          marksPerQ: 2,
          totalMarks: 14,
          qRange: [6, 16]
        },
        {
          sectionId: 'C',
          title: 'Section B (Part II): Subjective Type — Descriptive / Practical (12 Marks)',
          instructions: 'Questions 17 to 21 carry 4 marks each (attempt any 3 out of 5 for 12 marks).',
          questionCount: 5,
          marksPerQ: 4,
          totalMarks: 12,
          qRange: [17, 21]
        }
      ]
    },
    '10-ca-2027': {
      name: 'CBSE Class 10 Computer Applications (165) Official Blueprint (2027)',
      board: 'CBSE',
      classLevel: '10',
      totalQuestions: 26,
      maxMarks: 50,
      durationMinutes: 120,
      competencyPercent: 50,
      instructionsSummary: '5 Sections (26 Qs, 50M, 2 Hrs): A (12x1M), B (7x2M), C (4x3M), D (1x4M), E (2x4M Case-Based).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & A-R — 1 Mark each)',
          instructions: 'Questions 1 to 12 carry 1 mark each (10 MCQs + 2 A-R).',
          questionCount: 12,
          marksPerQ: 1,
          totalMarks: 12,
          qRange: [1, 12],
          hasAR: true,
          arRange: [11, 12]
        },
        {
          sectionId: 'B',
          title: 'Section B (Short Answer I — 2 Marks each)',
          instructions: 'Questions 13 to 19 carry 2 marks each.',
          questionCount: 7,
          marksPerQ: 2,
          totalMarks: 14,
          qRange: [13, 19]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer II — 3 Marks each)',
          instructions: 'Questions 20 to 23 carry 3 marks each.',
          questionCount: 4,
          marksPerQ: 3,
          totalMarks: 12,
          qRange: [20, 23]
        },
        {
          sectionId: 'D',
          title: 'Section D (Long Answer HTML/CSS — 4 Marks)',
          instructions: 'Question 24 carries 4 marks.',
          questionCount: 1,
          marksPerQ: 4,
          totalMarks: 4,
          qRange: [24, 24]
        },
        {
          sectionId: 'E',
          title: 'Section E (Case-Based / Source-Based — 4 Marks each)',
          instructions: 'Questions 25 and 26 carry 4 marks each.',
          questionCount: 2,
          marksPerQ: 4,
          totalMarks: 8,
          qRange: [25, 26]
        }
      ]
    },
    '10-sanskrit-2027': {
      name: 'CBSE Class 10 Sanskrit (122) Official SQP Blueprint (2027)',
      board: 'CBSE',
      classLevel: '10',
      totalQuestions: 18,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '4 Sections (18 Qs, 80M, 3 Hrs): क अपठितावबोधनम् (10M), ख रचनात्मकं कार्यम् (15M), ग अनुप्रयुक्तव्याकरणम् (25M), घ पठितावबोधनम् (30M).',
      sections: [
        {
          sectionId: 'A',
          title: 'खण्डः क — अपठितावबोधनम् (10 अङ्काः)',
          instructions: 'प्रश्नः 1 (10 अङ्काः) — अपठित-गद्यांशः।',
          questionCount: 1,
          marksPerQ: 10,
          marksList: [10],
          totalMarks: 10,
          qRange: [1, 1],
          hasAR: false
        },
        {
          sectionId: 'B',
          title: 'खण्डः ख — रचनात्मकं कार्यम् (15 अङ्काः)',
          instructions: 'प्रश्नाः 2–4 (पत्रम् 5M, चित्रवर्णनम्/अनुच्छेदः 5M, अनुवादः 5M)।',
          questionCount: 3,
          marksPerQ: 5,
          marksList: [5, 5, 5],
          totalMarks: 15,
          qRange: [2, 4]
        },
        {
          sectionId: 'C',
          title: 'खण्डः ग — अनुप्रयुक्तव्याकरणम् (25 अङ्काः)',
          instructions: 'प्रश्नाः 5–11 (सन्धि 4M, समास 4M, प्रत्यय 4M, वाच्य 3M, समय 4M, अव्यय 3M, अशुद्धि-संशोधन 3M)।',
          questionCount: 7,
          marksPerQ: 3.57,
          marksList: [4, 4, 4, 3, 4, 3, 3],
          totalMarks: 25,
          qRange: [5, 11]
        },
        {
          sectionId: 'D',
          title: 'खण्डः घ — पठितावबोधनम् (30 अङ्काः)',
          instructions: 'प्रश्नाः 12–18 (गद्यांश 5M, पद्यांश 5M, नाट्यांश 5M, प्रश्ननिर्माण 4M, अन्वय/भावार्थ 4M, घटनाक्रम 4M, प्रसङ्गार्थ 3M)।',
          questionCount: 7,
          marksPerQ: 4.28,
          marksList: [5, 5, 5, 4, 4, 4, 3],
          totalMarks: 30,
          qRange: [12, 18]
        }
      ]
    },
    '12-science': {
      name: 'CBSE Class 12 Science (Physics / Chemistry / Biology) Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 33,
      maxMarks: 70,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '5 Sections: A (16 Qs, 1M each), B (5 Qs, 2M each), C (7 Qs, 3M each), D (2 Case Studies, 4M each), E (3 LA, 5M each).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & Assertion-Reasoning — 1 Mark each)',
          instructions: 'Questions 1 to 12 are MCQs and Questions 13 to 16 are Assertion-Reasoning. Each question carries 1 mark.',
          questionCount: 16,
          marksPerQ: 1,
          totalMarks: 16,
          qRange: [1, 16],
          hasAR: true,
          arRange: [13, 16]
        },
        {
          sectionId: 'B',
          title: 'Section B (Short Answer Type I — 2 Marks each)',
          instructions: 'Questions 17 to 21 carry 2 marks each.',
          questionCount: 5,
          marksPerQ: 2,
          totalMarks: 10,
          qRange: [17, 21]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer Type II — 3 Marks each)',
          instructions: 'Questions 22 to 28 carry 3 marks each.',
          questionCount: 7,
          marksPerQ: 3,
          totalMarks: 21,
          qRange: [22, 28]
        },
        {
          sectionId: 'D',
          title: 'Section D (Case-Based Integrated Assessment — 4 Marks each)',
          instructions: 'Questions 29 and 30 are case studies carrying 4 marks each with sub-questions.',
          questionCount: 2,
          marksPerQ: 4,
          totalMarks: 8,
          qRange: [29, 30]
        },
        {
          sectionId: 'E',
          title: 'Section E (Long Answer Questions — 5 Marks each)',
          instructions: 'Questions 31 to 33 carry 5 marks each. Full internal choices are provided.',
          questionCount: 3,
          marksPerQ: 5,
          totalMarks: 15,
          qRange: [31, 33]
        }
      ]
    },
    '12-math': {
      name: 'CBSE Class 12 Mathematics Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 38,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '5 Sections: A (20 Qs, 1M each), B (5 Qs, 2M each), C (6 Qs, 3M each), D (4 Qs, 5M each), E (3 Case Studies, 4M each).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & Assertion-Reasoning — 1 Mark each)',
          instructions: 'Questions 1 to 18 are MCQs and Questions 19-20 are Assertion-Reasoning. Each question carries 1 mark.',
          questionCount: 20,
          marksPerQ: 1,
          totalMarks: 20,
          qRange: [1, 20],
          hasAR: true,
          arRange: [19, 20]
        },
        {
          sectionId: 'B',
          title: 'Section B (Very Short Answer — 2 Marks each)',
          instructions: 'Questions 21 to 25 carry 2 marks each.',
          questionCount: 5,
          marksPerQ: 2,
          totalMarks: 10,
          qRange: [21, 25]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer — 3 Marks each)',
          instructions: 'Questions 26 to 31 carry 3 marks each.',
          questionCount: 6,
          marksPerQ: 3,
          totalMarks: 18,
          qRange: [26, 31]
        },
        {
          sectionId: 'D',
          title: 'Section D (Long Answer — 5 Marks each)',
          instructions: 'Questions 32 to 35 carry 5 marks each.',
          questionCount: 4,
          marksPerQ: 5,
          totalMarks: 20,
          qRange: [32, 35]
        },
        {
          sectionId: 'E',
          title: 'Section E (Case-Based Integrated Assessment — 4 Marks each)',
          instructions: 'Questions 36 to 38 carry 4 marks each with sub-questions.',
          questionCount: 3,
          marksPerQ: 4,
          totalMarks: 12,
          qRange: [36, 38]
        }
      ]
    },
    '10-ai-it-2027': {
      name: 'CBSE Class 10 Skill Education (AI 417 / IT 402) Blueprint (2027)',
      board: 'CBSE',
      classLevel: '10',
      totalQuestions: 21,
      maxMarks: 50,
      durationMinutes: 120,
      competencyPercent: 50,
      instructionsSummary: '2 Sections (21 Qs, 50M, 2 Hrs): Section A Objective (24M: Q1 Emp Skills 4M + Q2-Q5 Subject-Specific 20M), Section B Subjective (26M: Q6-Q16 11x2M attempt 7 = 14M + Q17-Q21 5x4M attempt 3 = 12M).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A: Objective Type Questions (24 Marks)',
          instructions: 'Q1 Employability Skills (answer any 4/6 = 4M); Q2–Q5 Subject-Specific (answer any 5/6 each = 20M).',
          questionCount: 5,
          marksPerQ: 5,
          marksList: [4, 5, 5, 5, 5],
          totalMarks: 24,
          qRange: [1, 5],
          hasAR: false
        },
        {
          sectionId: 'B',
          title: 'Section B: Subjective Type — Short Answer (14 Marks)',
          instructions: 'Questions 6 to 16 carry 2 marks each (attempt any 7 out of 11 for 14 marks).',
          questionCount: 11,
          marksPerQ: 2,
          totalMarks: 14,
          qRange: [6, 16]
        },
        {
          sectionId: 'C',
          title: 'Section B (Part II): Subjective Type — Descriptive / Practical (12 Marks)',
          instructions: 'Questions 17 to 21 carry 4 marks each (attempt any 3 out of 5 for 12 marks).',
          questionCount: 5,
          marksPerQ: 4,
          totalMarks: 12,
          qRange: [17, 21]
        }
      ]
    },
    '10-ca-2027': {
      name: 'CBSE Class 10 Computer Applications (165) Official Blueprint (2027)',
      board: 'CBSE',
      classLevel: '10',
      totalQuestions: 26,
      maxMarks: 50,
      durationMinutes: 120,
      competencyPercent: 50,
      instructionsSummary: '5 Sections (26 Qs, 50M, 2 Hrs): A (12x1M), B (7x2M), C (4x3M), D (1x4M), E (2x4M Case-Based).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & A-R — 1 Mark each)',
          instructions: 'Questions 1 to 12 carry 1 mark each (10 MCQs + 2 A-R).',
          questionCount: 12,
          marksPerQ: 1,
          totalMarks: 12,
          qRange: [1, 12],
          hasAR: true,
          arRange: [11, 12]
        },
        {
          sectionId: 'B',
          title: 'Section B (Short Answer I — 2 Marks each)',
          instructions: 'Questions 13 to 19 carry 2 marks each.',
          questionCount: 7,
          marksPerQ: 2,
          totalMarks: 14,
          qRange: [13, 19]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer II — 3 Marks each)',
          instructions: 'Questions 20 to 23 carry 3 marks each.',
          questionCount: 4,
          marksPerQ: 3,
          totalMarks: 12,
          qRange: [20, 23]
        },
        {
          sectionId: 'D',
          title: 'Section D (Long Answer HTML/CSS — 4 Marks)',
          instructions: 'Question 24 carries 4 marks.',
          questionCount: 1,
          marksPerQ: 4,
          totalMarks: 4,
          qRange: [24, 24]
        },
        {
          sectionId: 'E',
          title: 'Section E (Case-Based / Source-Based — 4 Marks each)',
          instructions: 'Questions 25 and 26 carry 4 marks each.',
          questionCount: 2,
          marksPerQ: 4,
          totalMarks: 8,
          qRange: [25, 26]
        }
      ]
    },
    '10-sanskrit-2027': {
      name: 'CBSE Class 10 Sanskrit (122) Official SQP Blueprint (2027)',
      board: 'CBSE',
      classLevel: '10',
      totalQuestions: 18,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '4 Sections (18 Qs, 80M, 3 Hrs): क अपठितावबोधनम् (10M), ख रचनात्मकं कार्यम् (15M), ग अनुप्रयुक्तव्याकरणम् (25M), घ पठितावबोधनम् (30M).',
      sections: [
        {
          sectionId: 'A',
          title: 'खण्डः क — अपठितावबोधनम् (10 अङ्काः)',
          instructions: 'प्रश्नः 1 (10 अङ्काः) — अपठित-गद्यांशः।',
          questionCount: 1,
          marksPerQ: 10,
          marksList: [10],
          totalMarks: 10,
          qRange: [1, 1],
          hasAR: false
        },
        {
          sectionId: 'B',
          title: 'खण्डः ख — रचनात्मकं कार्यम् (15 अङ्काः)',
          instructions: 'प्रश्नाः 2–4 (पत्रम् 5M, चित्रवर्णनम्/अनुच्छेदः 5M, अनुवादः 5M)।',
          questionCount: 3,
          marksPerQ: 5,
          marksList: [5, 5, 5],
          totalMarks: 15,
          qRange: [2, 4]
        },
        {
          sectionId: 'C',
          title: 'खण्डः ग — अनुप्रयुक्तव्याकरणम् (25 अङ्काः)',
          instructions: 'प्रश्नाः 5–11 (सन्धि 4M, समास 4M, प्रत्यय 4M, वाच्य 3M, समय 4M, अव्यय 3M, अशुद्धि-संशोधन 3M)।',
          questionCount: 7,
          marksPerQ: 3.57,
          marksList: [4, 4, 4, 3, 4, 3, 3],
          totalMarks: 25,
          qRange: [5, 11]
        },
        {
          sectionId: 'D',
          title: 'खण्डः घ — पठितावबोधनम् (30 अङ्काः)',
          instructions: 'प्रश्नाः 12–18 (गद्यांश 5M, पद्यांश 5M, नाट्यांश 5M, प्रश्ननिर्माण 4M, अन्वय/भावार्थ 4M, घटनाक्रम 4M, प्रसङ्गार्थ 3M)।',
          questionCount: 7,
          marksPerQ: 4.28,
          marksList: [5, 5, 5, 4, 4, 4, 3],
          totalMarks: 30,
          qRange: [12, 18]
        }
      ]
    },
    '12-cs': {
      name: 'CBSE Class 12 Computer Science Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 35,
      maxMarks: 70,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '5 Sections: A (18 Qs, 1M each), B (7 Qs, 2M each), C (5 Qs, 3M each), D (2 Case/SQL, 4M each), E (3 LA, 5M each).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & A-R — 1 Mark each)',
          instructions: 'Questions 1 to 18 carry 1 mark each.',
          questionCount: 18,
          marksPerQ: 1,
          totalMarks: 18,
          qRange: [1, 18],
          hasAR: true,
          arRange: [17, 18]
        },
        {
          sectionId: 'B',
          title: 'Section B (Python & Fundamentals — 2 Marks each)',
          instructions: 'Questions 19 to 25 carry 2 marks each.',
          questionCount: 7,
          marksPerQ: 2,
          totalMarks: 14,
          qRange: [19, 25]
        },
        {
          sectionId: 'C',
          title: 'Section C (Database Management & SQL — 3 Marks each)',
          instructions: 'Questions 26 to 30 carry 3 marks each.',
          questionCount: 5,
          marksPerQ: 3,
          totalMarks: 15,
          qRange: [26, 30]
        },
        {
          sectionId: 'D',
          title: 'Section D (Case-Based Network Design & Python — 4 Marks each)',
          instructions: 'Questions 31 and 32 carry 4 marks each with case scenarios.',
          questionCount: 2,
          marksPerQ: 4,
          totalMarks: 8,
          qRange: [31, 32]
        },
        {
          sectionId: 'E',
          title: 'Section E (Stack Data Structures & File Handling — 5 Marks each)',
          instructions: 'Questions 33 to 35 carry 5 marks each with code implementations.',
          questionCount: 3,
          marksPerQ: 5,
          totalMarks: 15,
          qRange: [33, 35]
        }
      ]
    },
    '12-eng-core': {
      name: 'CBSE Class 12 English Core (301) Official Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 13,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '3 Sections (13 Qs, 80M): Section A Reading (22M: Q1 12M, Q2 10M), Section B Creative Writing (18M: Q3 4M, Q4 4M, Q5 5M, Q6 5M), Section C Literature (40M: Q7 6M, Q8 4M, Q9 6M, Q10 10M, Q11 4M, Q12 5M, Q13 5M).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A: Reading Skills (22 Marks)',
          instructions: 'Q1 (12 marks) & Q2 (10 marks) — Unseen Passages.',
          questionCount: 2,
          marksPerQ: 11,
          marksList: [12, 10],
          totalMarks: 22,
          qRange: [1, 2],
          hasAR: false
        },
        {
          sectionId: 'B',
          title: 'Section B: Creative Writing Skills (18 Marks)',
          instructions: 'Q3 (4M), Q4 (4M), Q5 (5M), Q6 (5M).',
          questionCount: 4,
          marksPerQ: 4.5,
          marksList: [4, 4, 5, 5],
          totalMarks: 18,
          qRange: [3, 6]
        },
        {
          sectionId: 'C',
          title: 'Section C: Literature Textbooks & Supplementary Reading (40 Marks)',
          instructions: 'Q7 (6M), Q8 (4M), Q9 (6M), Q10 (10M: 5×2M), Q11 (4M: 2×2M), Q12 (5M), Q13 (5M).',
          questionCount: 7,
          marksPerQ: 5.7,
          marksList: [6, 4, 6, 10, 4, 5, 5],
          totalMarks: 40,
          qRange: [7, 13]
        }
      ]
    },
    '12-cs-2027': {
      name: 'CBSE Class 12 Computer Science (083) Official Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 37,
      maxMarks: 70,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '5 Sections (37 Qs, 70M): A (21 Qs × 1M), B (7 Qs × 2M), C (3 Qs × 3M), D (4 Qs × 4M), E (2 Qs × 5M).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & A-R — 1 Mark each)',
          instructions: 'Questions 1 to 21 carry 1 mark each (19 MCQs + 2 A-R).',
          questionCount: 21,
          marksPerQ: 1,
          totalMarks: 21,
          qRange: [1, 21],
          hasAR: true,
          arRange: [20, 21]
        },
        {
          sectionId: 'B',
          title: 'Section B (Very Short Answer — 2 Marks each)',
          instructions: 'Questions 22 to 28 carry 2 marks each.',
          questionCount: 7,
          marksPerQ: 2,
          totalMarks: 14,
          qRange: [22, 28]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer — 3 Marks each)',
          instructions: 'Questions 29 to 31 carry 3 marks each.',
          questionCount: 3,
          marksPerQ: 3,
          totalMarks: 9,
          qRange: [29, 31]
        },
        {
          sectionId: 'D',
          title: 'Section D (Case-Based / SQL / Python — 4 Marks each)',
          instructions: 'Questions 32 to 35 carry 4 marks each.',
          questionCount: 4,
          marksPerQ: 4,
          totalMarks: 16,
          qRange: [32, 35]
        },
        {
          sectionId: 'E',
          title: 'Section E (Long Answer — 5 Marks each)',
          instructions: 'Questions 36 and 37 carry 5 marks each.',
          questionCount: 2,
          marksPerQ: 5,
          totalMarks: 10,
          qRange: [36, 37]
        }
      ]
    },
    '12-pe-2027': {
      name: 'CBSE Class 12 Physical Education (048) Official Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 37,
      maxMarks: 70,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '5 Sections (37 Qs, 70M): A (18 Qs × 1M), B (6 Qs × 2M, attempt 5), C (6 Qs × 3M, attempt 5), D (3 Case × 4M), E (4 Qs × 5M, attempt 3).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & A-R — 1 Mark each)',
          instructions: 'Questions 1 to 18 carry 1 mark each (16 MCQs + 2 A-R).',
          questionCount: 18,
          marksPerQ: 1,
          totalMarks: 18,
          qRange: [1, 18],
          hasAR: true,
          arRange: [17, 18]
        },
        {
          sectionId: 'B',
          title: 'Section B (Very Short Answer — 2 Marks each, Attempt any 5)',
          instructions: 'Questions 19 to 24 carry 2 marks each (attempt any 5 for 10 marks).',
          questionCount: 6,
          marksPerQ: 2,
          totalMarks: 10,
          qRange: [19, 24]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer — 3 Marks each, Attempt any 5)',
          instructions: 'Questions 25 to 30 carry 3 marks each (attempt any 5 for 15 marks).',
          questionCount: 6,
          marksPerQ: 3,
          totalMarks: 15,
          qRange: [25, 30]
        },
        {
          sectionId: 'D',
          title: 'Section D (Case-Based Studies — 4 Marks each)',
          instructions: 'Questions 31 to 33 carry 4 marks each.',
          questionCount: 3,
          marksPerQ: 4,
          totalMarks: 12,
          qRange: [31, 33]
        },
        {
          sectionId: 'E',
          title: 'Section E (Long Answer — 5 Marks each, Attempt any 3)',
          instructions: 'Questions 34 to 37 carry 5 marks each (attempt any 3 for 15 marks).',
          questionCount: 4,
          marksPerQ: 5,
          totalMarks: 15,
          qRange: [34, 37]
        }
      ]
    },
    '12-eco-bst-2027': {
      name: 'CBSE Class 12 Economics / Business Studies Official Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 34,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '4 Sections (34 Qs, 80M): A (20 Qs × 1M), B (4 Qs × 3M), C (6 Qs × 4M), D (4 Qs × 6M).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & A-R — 1 Mark each)',
          instructions: 'Questions 1 to 20 carry 1 mark each (16 MCQs + 4 A-R).',
          questionCount: 20,
          marksPerQ: 1,
          totalMarks: 20,
          qRange: [1, 20],
          hasAR: true,
          arRange: [17, 20]
        },
        {
          sectionId: 'B',
          title: 'Section B (Short Answer I — 3 Marks each)',
          instructions: 'Questions 21 to 24 carry 3 marks each.',
          questionCount: 4,
          marksPerQ: 3,
          totalMarks: 12,
          qRange: [21, 24]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer II / Case-Based — 4 Marks each)',
          instructions: 'Questions 25 to 30 carry 4 marks each.',
          questionCount: 6,
          marksPerQ: 4,
          totalMarks: 24,
          qRange: [25, 30]
        },
        {
          sectionId: 'D',
          title: 'Section D (Long Answer — 6 Marks each)',
          instructions: 'Questions 31 to 34 carry 6 marks each.',
          questionCount: 4,
          marksPerQ: 6,
          totalMarks: 24,
          qRange: [31, 34]
        }
      ]
    },
    '12-acc-2027': {
      name: 'CBSE Class 12 Accountancy (055) Official Blueprint (2027)',
      board: 'CBSE',
      classLevel: '12',
      totalQuestions: 34,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: '4 Sections (34 Qs, 80M): A (20 Qs × 1M), B (6 Qs × 3M), C (3 Qs × 4M), D (5 Qs × 6M).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Objective MCQs & A-R — 1 Mark each)',
          instructions: 'Questions 1 to 20 carry 1 mark each (16 MCQs + 4 A-R).',
          questionCount: 20,
          marksPerQ: 1,
          totalMarks: 20,
          qRange: [1, 20],
          hasAR: true,
          arRange: [17, 20]
        },
        {
          sectionId: 'B',
          title: 'Section B (Short Answer I — 3 Marks each)',
          instructions: 'Questions 21 to 26 carry 3 marks each.',
          questionCount: 6,
          marksPerQ: 3,
          totalMarks: 18,
          qRange: [21, 26]
        },
        {
          sectionId: 'C',
          title: 'Section C (Short Answer II — 4 Marks each)',
          instructions: 'Questions 27 to 29 carry 4 marks each.',
          questionCount: 3,
          marksPerQ: 4,
          totalMarks: 12,
          qRange: [27, 29]
        },
        {
          sectionId: 'D',
          title: 'Section D (Long Answer — 6 Marks each)',
          instructions: 'Questions 30 to 34 carry 6 marks each.',
          questionCount: 5,
          marksPerQ: 6,
          totalMarks: 30,
          qRange: [30, 34]
        }
      ]
    }
  },

  ICSE: {
    '10': {
      name: 'ICSE Class 10 Specimen 2027 Blueprint',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      durationMinutes: 150,
      competencyPercent: 40,
      instructionsSummary: '2 Sections: Section A (40 Marks Compulsory) and Section B (40 Marks, attempt 4 out of 6 questions).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Compulsory — 40 Marks)',
          instructions: 'Question 1 (15 MCQs of 1M = 15M), Question 2 (5 subparts of 2M = 10M), Question 3 (3 subparts of 5M = 15M). All questions in this section are compulsory.',
          questionCount: 18,
          totalMarks: 40,
          qRange: [1, 18]
        },
        {
          sectionId: 'B',
          title: 'Section B (Attempt Any 4 Questions — 40 Marks)',
          instructions: 'Answer any four questions from this section. Each question carries 10 marks with structured sub-parts.',
          questionCount: 6,
          marksPerQ: 10,
          totalMarks: 40,
          qRange: [19, 24]
        }
      ]
    },
    '10-eng-lang': {
      name: 'ICSE Class 10 English Language (Paper 1, Code 01-1) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 120,
      competencyPercent: 45,
      instructionsSummary: 'External Theory: 80 Marks (2 Hours) | Internal Assessment (Aural & Oral): 20 Marks. Section A (Functional Grammar, Comprehension & Precis — 40M) and Section B (Composition, Letters, Notice & Email — 40M).',
      sections: [
        { sectionId: 'A', title: 'Section A (Grammar, Comprehension & Precis — 40 Marks Compulsory)', instructions: 'Complete all 18 compulsory grammar, vocabulary, comprehension, and summary items.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Section B (Composition, Letter, Notice & Email — 40 Marks)', instructions: 'Attempt structured writing tasks (Composition, Formal/Informal Letter, Notice & Email).', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-eng-lit': {
      name: 'ICSE Class 10 Literature in English (Paper 2, Code 01-2) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 120,
      competencyPercent: 45,
      instructionsSummary: 'External Theory: 80 Marks (2 Hours) | Internal Assessment: 20 Marks. Prescribed texts: Julius Caesar (Acts III–V) & Treasure Chest (Prose & Poetry).',
      sections: [
        { sectionId: 'A', title: 'Section A (Compulsory Objective & Extract MCQs — 40 Marks)', instructions: 'All 18 compulsory questions covering Julius Caesar (Acts III–V) and Treasure Chest Prose & Poetry.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Section B (Reference to Context — Attempt 4 of 6 — 40 Marks)', instructions: 'Attempt at least 1 from Drama (Julius Caesar), 1 from Prose, and 1 from Poetry, plus 1 free choice.', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-hindi': {
      name: 'ICSE Class 10 Hindi (Second Language, Code 05) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 180,
      competencyPercent: 40,
      instructionsSummary: 'External Theory: 80 Marks (3 Hours) | Internal Assessment: 20 Marks. Section A (Language & Grammar — 40M) and Section B (Sahitya Sagar & Ekanki Sanchay — 40M).',
      sections: [
        { sectionId: 'A', title: 'Section A (व्याकरण एवं अपठित बोध — 40 Marks Compulsory)', instructions: 'All 18 compulsory grammar, vocabulary, and comprehension questions.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Section B (साहित्य सागर एवं एकांकी संचय — Attempt Any 4 — 40 Marks)', instructions: 'Attempt any 4 structured literature questions.', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-hcg-1': {
      name: 'ICSE Class 10 History & Civics (HCG Paper 1, Code 50-1) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 120,
      competencyPercent: 40,
      instructionsSummary: 'External Theory: 80 Marks (2 Hours) | Internal Assessment: 20 Marks. Part I Compulsory (Civics & History Short Qs) & Part II (Attempt 2 Civics + 3 History).',
      sections: [
        { sectionId: 'A', title: 'Part I (Compulsory Short & Objective Questions — 40 Marks)', instructions: 'Attempt all 18 compulsory questions from Civics and History.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Part II (Structured Questions: Civics & History — 40 Marks)', instructions: 'Attempt 4 structured questions across Union Legislature/Executive/Judiciary, National Movement & Contemporary World.', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-hcg-2': {
      name: 'ICSE Class 10 Geography (HCG Paper 2, Code 50-2) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 120,
      competencyPercent: 45,
      instructionsSummary: 'External Theory: 80 Marks (2 Hours) | Internal Assessment: 20 Marks. Part I (Topographical Map, India Map & MCQs) & Part II (Geography of India).',
      sections: [
        { sectionId: 'A', title: 'Part I (Map Work, Topo Sheet & Objective Questions — 40 Marks)', instructions: 'All 18 compulsory questions on Topographical Maps, India Map features, and concepts.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Part II (Geography of India — Attempt Any 4 — 40 Marks)', instructions: 'Attempt any 4 structured questions covering Climate, Soils, Vegetation, Water, Minerals, Agriculture, Industries & Waste.', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-math': {
      name: 'ICSE Class 10 Mathematics (Code 51) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 180,
      competencyPercent: 45,
      instructionsSummary: 'External Theory: 80 Marks (3 Hours) | Internal Assessment: 20 Marks. Section A (40 Marks Compulsory) and Section B (40 Marks, attempt 4).',
      sections: [
        { sectionId: 'A', title: 'Section A (Compulsory — 40 Marks)', instructions: 'All 18 compulsory questions across Commercial Math, Algebra, Geometry, Trigonometry & Statistics.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Section B (Attempt Any 4 Questions — 40 Marks)', instructions: 'Answer any 4 structured multi-part problems (10 Marks each).', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-science': {
      name: 'ICSE Class 10 Science (Physics / Chemistry / Biology) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 120,
      competencyPercent: 45,
      instructionsSummary: 'External Theory: 80 Marks (2 Hours) | Internal Practical Assessment: 20 Marks. Section A (40 Marks Compulsory) and Section B (40 Marks, attempt 4 of 6).',
      sections: [
        { sectionId: 'A', title: 'Section A (Compulsory — 40 Marks)', instructions: 'All 18 compulsory MCQs and short-answer questions.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Section B (Attempt Any 4 Questions — 40 Marks)', instructions: 'Answer any 4 structured questions (10 Marks each).', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-group2-comm': {
      name: 'ICSE Class 10 Group II Commerce / Economics Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 120,
      competencyPercent: 40,
      instructionsSummary: 'External Theory: 80 Marks (2 Hours) | Internal Project Assessment: 20 Marks. Section A (40M Compulsory) and Section B (40M, attempt 4 of 6).',
      sections: [
        { sectionId: 'A', title: 'Section A (Compulsory — 40 Marks)', instructions: 'All 18 compulsory objective and short-answer questions.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Section B (Attempt Any 4 Questions — 40 Marks)', instructions: 'Answer any 4 structured questions (10 Marks each).', questionCount: 6, marksPerQ: 10, totalMarks: 40, qRange: [19, 24] }
      ]
    },
    '10-group3-100': {
      name: 'ICSE Class 10 Group III (Section A & B) Blueprint (2027)',
      board: 'ICSE',
      classLevel: '10',
      totalQuestions: 24,
      maxMarks: 100,
      internalMarks: 100,
      durationMinutes: 120,
      competencyPercent: 50,
      instructionsSummary: 'Group III (50% External + 50% Internal): External Theory 100 Marks (2 Hours) | Internal Practical / Project Work 100 Marks.',
      sections: [
        { sectionId: 'A', title: 'Section A (Compulsory — 40 Marks)', instructions: 'All 18 compulsory objective and short-answer / output-prediction questions.', questionCount: 18, totalMarks: 40, qRange: [1, 18] },
        { sectionId: 'B', title: 'Section B (Attempt Any 4 Questions — 60 Marks)', instructions: 'Answer any 4 structured / programming / practical-scenario questions (15 Marks each).', questionCount: 6, marksPerQ: 15, totalMarks: 60, qRange: [19, 24] }
      ]
    },
    '12': {
      name: 'ISC Class 12 Specimen 2027 Blueprint',
      board: 'ICSE',
      classLevel: '12',
      totalQuestions: 22,
      maxMarks: 70,
      durationMinutes: 180,
      competencyPercent: 40,
      instructionsSummary: '4 Sections: A (Compulsory 16M), B (Short 14M), C (Structured 21M), D (Long/Analytical 19M).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Compulsory Objective & Very Short — 16 Marks)',
          instructions: 'Questions 1 to 14 are compulsory objective and very short items.',
          questionCount: 14,
          totalMarks: 16,
          qRange: [1, 14]
        },
        {
          sectionId: 'B',
          title: 'Section B (Short Answer — 10 Marks)',
          instructions: 'Questions 15 to 19 carry 2 marks each.',
          questionCount: 5,
          marksPerQ: 2,
          totalMarks: 10,
          qRange: [15, 19]
        },
        {
          sectionId: 'C',
          title: 'Section C (Structured Answer — 21 Marks)',
          instructions: 'Questions 20 to 26 carry 3 marks each.',
          questionCount: 7,
          marksPerQ: 3,
          totalMarks: 21,
          qRange: [20, 26]
        },
        {
          sectionId: 'D',
          title: 'Section D (Long Answer & Case Analysis — 23 Marks)',
          instructions: 'Questions 27 to 29 carry comprehensive analytical sub-parts.',
          questionCount: 3,
          totalMarks: 23,
          qRange: [27, 29]
        }
      ]
    }
  },

  ISC: {
    '12-80-20': {
      name: 'ISC Class 12 (CISCE 2027) Theory 80M + Project 20M Blueprint',
      board: 'ISC',
      classLevel: '12',
      totalQuestions: 29,
      maxMarks: 80,
      internalMarks: 20,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: 'External Theory: 80 Marks (3 Hours) | Internal Project Assessment: 20 Marks. Sections A (16M), B (20M), C (24M), D (20M).',
      sections: [
        { sectionId: 'A', title: 'Section A (Compulsory Objective & Very Short — 16 Marks)', instructions: 'Questions 1 to 14 are compulsory objective and very short questions.', questionCount: 14, totalMarks: 16, qRange: [1, 14] },
        { sectionId: 'B', title: 'Section B (Short Answer — 20 Marks)', instructions: 'Questions 15 to 19 carry short structured problems.', questionCount: 5, marksPerQ: 4, totalMarks: 20, qRange: [15, 19] },
        { sectionId: 'C', title: 'Section C (Structured Answer — 24 Marks)', instructions: 'Questions 20 to 26 carry analytical structured questions.', questionCount: 7, totalMarks: 24, qRange: [20, 26] },
        { sectionId: 'D', title: 'Section D (Long Answer & Case/Extract Analysis — 20 Marks)', instructions: 'Questions 27 to 29 carry extended analytical sub-parts.', questionCount: 3, totalMarks: 20, qRange: [27, 29] }
      ]
    },
    '12-70-30': {
      name: 'ISC Class 12 (CISCE 2027) Theory 70M + Practical 30M Blueprint',
      board: 'ISC',
      classLevel: '12',
      totalQuestions: 29,
      maxMarks: 70,
      internalMarks: 30,
      durationMinutes: 180,
      competencyPercent: 50,
      instructionsSummary: 'External Theory: 70 Marks (3 Hours) | Practical Examination + Project + File: 30 Marks.',
      sections: [
        { sectionId: 'A', title: 'Section A (Compulsory Objective & Very Short — 16 Marks)', instructions: 'Questions 1 to 14 are compulsory objective and very short questions.', questionCount: 14, totalMarks: 16, qRange: [1, 14] },
        { sectionId: 'B', title: 'Section B (Short Answer — 10 Marks)', instructions: 'Questions 15 to 19 carry 2 marks each.', questionCount: 5, marksPerQ: 2, totalMarks: 10, qRange: [15, 19] },
        { sectionId: 'C', title: 'Section C (Structured Answer — 21 Marks)', instructions: 'Questions 20 to 26 carry 3 marks each.', questionCount: 7, marksPerQ: 3, totalMarks: 21, qRange: [20, 26] },
        { sectionId: 'D', title: 'Section D (Long Answer & Case Analysis — 23 Marks)', instructions: 'Questions 27 to 29 carry comprehensive analytical sub-parts.', questionCount: 3, totalMarks: 23, qRange: [27, 29] }
      ]
    }
  },

  IB: {
    '10': {
      name: 'IB MYP eAssessment 2027 Blueprint',
      board: 'IB',
      classLevel: '10',
      totalQuestions: 16,
      maxMarks: 80,
      durationMinutes: 120,
      competencyPercent: 60,
      instructionsSummary: 'Criterion A (Knowing and understanding) and Criteria C/D (Thinking critically and real-world application).',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Criterion A: Knowing and Understanding — 35 Marks)',
          instructions: 'Answer all questions. Use relevant scientific or mathematical principles and IB command terms.',
          questionCount: 8,
          totalMarks: 35,
          qRange: [1, 8]
        },
        {
          sectionId: 'B',
          title: 'Section B (Criteria C & D: Critical Thinking & Global Contexts — 45 Marks)',
          instructions: 'Analyze the stimulus materials, evaluate experimental methodologies, and address real-world scenarios.',
          questionCount: 8,
          totalMarks: 45,
          qRange: [9, 16]
        }
      ]
    },
    '12': {
      name: 'IB Diploma Programme (DP) 2027 Assessment Model',
      board: 'IB',
      classLevel: '12',
      totalQuestions: 18,
      maxMarks: 80,
      durationMinutes: 180,
      competencyPercent: 65,
      instructionsSummary: 'Section A: Data-based and short response questions. Section B: Extended response using DP command terms.',
      sections: [
        {
          sectionId: 'A',
          title: 'Section A (Core Syllabus & Experimental Data Analysis — 35 Marks)',
          instructions: 'Questions 1 to 10 are compulsory data analysis and structured questions based on stimulus material.',
          questionCount: 10,
          totalMarks: 35,
          qRange: [1, 10]
        },
        {
          sectionId: 'B',
          title: 'Section B (Extended Response & Applied Problem Solving — 45 Marks)',
          instructions: 'Answer extended questions. Clear mathematical steps and explicit use of command terms required.',
          questionCount: 8,
          totalMarks: 45,
          qRange: [11, 18]
        }
      ]
    }
  }
};

/**
 * Returns the matching 2026 blueprint config for a given board, class, and subject.
 */
export function getBlueprint(board, classLevel, subjectId) {
  if (board === 'CBSE') {
    if (classLevel === '10') {
      if (subjectId === 'artificial-intelligence' || subjectId === 'information-technology') {
        return BLUEPRINT_2026.CBSE['10-ai-it-2027'];
      }
      if (subjectId === 'computer-applications') {
        return BLUEPRINT_2026.CBSE['10-ca-2027'];
      }
      if (subjectId === 'sanskrit') {
        return BLUEPRINT_2026.CBSE['10-sanskrit-2027'];
      }
      return BLUEPRINT_2026.CBSE['10'];
    }
    if (subjectId === 'english') {
      return BLUEPRINT_2026.CBSE['12-eng-core'];
    }
    if (subjectId === 'computer-science') {
      return BLUEPRINT_2026.CBSE['12-cs-2027'];
    }
    if (subjectId === 'physical-education') {
      return BLUEPRINT_2026.CBSE['12-pe-2027'];
    }
    if (subjectId === 'economics' || subjectId === 'business-studies') {
      return BLUEPRINT_2026.CBSE['12-eco-bst-2027'];
    }
    if (subjectId === 'accountancy') {
      return BLUEPRINT_2026.CBSE['12-acc-2027'];
    }
    if (['mathematics', 'political-science', 'history'].includes(subjectId)) {
      return BLUEPRINT_2026.CBSE['12-math'];
    }
    return BLUEPRINT_2026.CBSE['12-science'];
  }
  if (board === 'ISC') {
    if ([
      'isc-physics',
      'isc-chemistry',
      'isc-biology',
      'isc-computer-science',
      'isc-physical-education'
    ].includes(subjectId)) {
      return BLUEPRINT_2026.ISC['12-70-30'];
    }
    return BLUEPRINT_2026.ISC['12-80-20'];
  }
  if (board === 'ICSE') {
    if (String(classLevel) === '10') {
      if (subjectId === 'icse-english-1') return BLUEPRINT_2026.ICSE['10-eng-lang'];
      if (subjectId === 'icse-english-2') return BLUEPRINT_2026.ICSE['10-eng-lit'];
      if (subjectId === 'icse-hindi') return BLUEPRINT_2026.ICSE['10-hindi'];
      if (subjectId === 'icse-history-civics') return BLUEPRINT_2026.ICSE['10-hcg-1'];
      if (subjectId === 'icse-geography') return BLUEPRINT_2026.ICSE['10-hcg-2'];
      if (subjectId === 'icse-mathematics') return BLUEPRINT_2026.ICSE['10-math'];
      if (['icse-physics', 'icse-chemistry', 'icse-biology'].includes(subjectId)) return BLUEPRINT_2026.ICSE['10-science'];
      if (['icse-economics', 'icse-commercial-studies', 'icse-environmental-science', 'icse-bengali', 'icse-sanskrit', 'icse-french', 'icse-german', 'icse-spanish'].includes(subjectId)) return BLUEPRINT_2026.ICSE['10-group2-comm'];
      if ([
        'icse-computer-applications',
        'icse-robotics-ai',
        'icse-economic-applications',
        'icse-commercial-applications',
        'icse-physical-education',
        'icse-home-science',
        'icse-art',
        'icse-performing-arts',
        'icse-cookery',
        'icse-fashion-designing',
        'icse-yoga',
        'icse-technical-drawing',
        'icse-environmental-applications',
        'icse-mass-media',
        'icse-hospitality-management',
        'icse-assistant-beauty-therapist',
        'icse-assistant-hair-stylist',
        'icse-basic-data-entry',
        'icse-dietetic-aide',
        'icse-cashier',
        'icse-early-years-facilitator',
        'icse-auto-service-technician'
      ].includes(subjectId)) {
        return BLUEPRINT_2026.ICSE['10-group3-100'];
      }
    }
    return BLUEPRINT_2026.ICSE[classLevel] || BLUEPRINT_2026.ICSE['10'];
  }
  if (board === 'IB') {
    return BLUEPRINT_2026.IB[classLevel] || BLUEPRINT_2026.IB['12'];
  }
  return BLUEPRINT_2026.CBSE['10'];
}
