import { CLASS_12_PHYS_BANK } from './class12PhysBank.js';
import { CLASS_12_CHEM_BANK } from './class12ChemBank.js';
import { CLASS_12_MATH_BANK } from './class12MathBank.js';
import { CLASS_12_BIO_BANK } from './class12BioBank.js';
import { CLASS_12_ENG_CORE_BANK } from './class12EngCoreBank.js';
import { CLASS_12_CS_BANK } from './class12CsBank.js';
import { CLASS_12_PE_BANK } from './class12PeBank.js';
import { CLASS_12_ECO_BANK } from './class12EcoBank.js';
import { CLASS_12_ACC_BANK } from './class12AccBank.js';
import { CLASS_12_BST_BANK } from './class12BstBank.js';
import { ISC_12_ENG_LANG_BANK } from './isc12/englishLanguage.js';
import { ISC_12_ENG_LIT_BANK } from './isc12/literatureInEnglish.js';
import { ISC_12_PHYSICS_BANK } from './isc12/physics.js';
import { ISC_12_CHEMISTRY_BANK } from './isc12/chemistry.js';
import { ISC_12_BIOLOGY_BANK } from './isc12/biology.js';
import { ISC_12_MATH_BANK } from './isc12/mathematics.js';
import { ISC_12_CS_BANK } from './isc12/computerScience.js';
import { ISC_12_ECONOMICS_BANK } from './isc12/economics.js';
import { ISC_12_ACCOUNTANCY_BANK } from './isc12/accountancy.js';
import { ISC_12_COMMERCE_BANK } from './isc12/commerce.js';
import { ISC_12_HISTORY_BANK } from './isc12/history.js';
import { ISC_12_POL_SCI_BANK } from './isc12/politicalScience.js';
import { ISC_12_PE_BANK } from './isc12/physicalEducation.js';
import { IB_12_DP_PHYSICS_BANK } from './ib12/physics.js';
import { IB_12_DP_CHEMISTRY_BANK } from './ib12/chemistry.js';
import { IB_12_DP_BIOLOGY_BANK } from './ib12/biology.js';
import { IB_12_DP_MATH_AA_BANK } from './ib12/mathAa.js';
import { IB_12_DP_MATH_AI_BANK } from './ib12/mathAi.js';
import { IB_12_DP_CS_BANK } from './ib12/cs.js';
import { IB_12_DP_ENG_LANG_LIT_BANK } from './ib12/langLit.js';
import { IB_12_DP_ECONOMICS_BANK } from './ib12/economics.js';
import { IB_12_DP_BUSINESS_BANK } from './ib12/business.js';
import { IB_12_DP_HISTORY_BANK } from './ib12/history.js';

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

  // 5. CLASS 12 COMPUTER SCIENCE (083)
  'computer-science': CLASS_12_CS_BANK,

  // 6. CLASS 12 ENGLISH CORE (301)
  english: CLASS_12_ENG_CORE_BANK,

  // 7. CLASS 12 ECONOMICS (030)
  economics: CLASS_12_ECO_BANK,

  // 8. CLASS 12 ACCOUNTANCY (055)
  accountancy: CLASS_12_ACC_BANK,

  // 9. CLASS 12 BUSINESS STUDIES (054)
  'business-studies': CLASS_12_BST_BANK,

  // 10. CLASS 12 PHYSICAL EDUCATION (048)
  'physical-education': CLASS_12_PE_BANK,

  // 10b. ISC CLASS 12 (CISCE 2027) Dedicated Question Banks
  'isc-english-1': ISC_12_ENG_LANG_BANK,
  'isc-english-2': ISC_12_ENG_LIT_BANK,
  'isc-physics': ISC_12_PHYSICS_BANK,
  'isc-chemistry': ISC_12_CHEMISTRY_BANK,
  'isc-biology': ISC_12_BIOLOGY_BANK,
  'isc-mathematics': ISC_12_MATH_BANK,
  'isc-computer-science': ISC_12_CS_BANK,
  'isc-economics': ISC_12_ECONOMICS_BANK,
  'isc-accountancy': ISC_12_ACCOUNTANCY_BANK,
  'isc-commerce': ISC_12_COMMERCE_BANK,
  'isc-history': ISC_12_HISTORY_BANK,
  'isc-political-science': ISC_12_POL_SCI_BANK,
  'isc-physical-education': ISC_12_PE_BANK,

  // 10c. IB DIPLOMA PROGRAMME (CLASS 12) Dedicated Question Banks
  'ib-dp-physics': IB_12_DP_PHYSICS_BANK,
  'ib-dp-chemistry': IB_12_DP_CHEMISTRY_BANK,
  'ib-dp-biology': IB_12_DP_BIOLOGY_BANK,
  'ib-dp-math-aa': IB_12_DP_MATH_AA_BANK,
  'ib-dp-math-ai': IB_12_DP_MATH_AI_BANK,
  'ib-dp-cs': IB_12_DP_CS_BANK,
  'ib-dp-lang-lit': IB_12_DP_ENG_LANG_LIT_BANK,
  'ib-dp-economics': IB_12_DP_ECONOMICS_BANK,
  'ib-dp-business': IB_12_DP_BUSINESS_BANK,
  'ib-dp-history': IB_12_DP_HISTORY_BANK,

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
