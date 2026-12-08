import { CLASS_10_SOCIAL_SCIENCE_BANK } from './class10SocialScienceBank.js';
import { CLASS_10_MATH_BANK } from './class10MathBank.js';
import { CLASS_10_SCIENCE_BANK } from './class10ScienceBank.js';
import { CLASS_10_ENGLISH_184_BANK } from './class10English184Bank.js';
import { CLASS_10_ENGLISH_101_BANK } from './class10English101Bank.js';
import { CLASS_10_HINDI_A_BANK } from './class10HindiABank.js';
import { CLASS_10_HINDI_B_BANK } from './class10HindiBBank.js';
import { CLASS_10_CA_BANK } from './class10CaBank.js';
import { CLASS_10_IT_BANK } from './class10ItBank.js';
import { CLASS_10_AI_BANK } from './class10AiBank.js';
import { CLASS_10_SKT_BANK } from './class10SktBank.js';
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

  // 3. CLASS 10 COMPUTER APPLICATIONS (165)
  'computer-applications': CLASS_10_CA_BANK,

  // 4. CLASS 10 INFORMATION TECHNOLOGY (402)
  'information-technology': CLASS_10_IT_BANK,

  // 5. CLASS 10 ARTIFICIAL INTELLIGENCE (417)
  'artificial-intelligence': CLASS_10_AI_BANK,

  // 6. CLASS 10 SANSKRIT (122)
  sanskrit: CLASS_10_SKT_BANK,

  // 7-11. Preserved Class 10 Banks
  'social-science': CLASS_10_SOCIAL_SCIENCE_BANK,
  'english-184': CLASS_10_ENGLISH_184_BANK,
  'english-101': CLASS_10_ENGLISH_101_BANK,
  'hindi-a': CLASS_10_HINDI_A_BANK,
  'hindi-b': CLASS_10_HINDI_B_BANK
};
