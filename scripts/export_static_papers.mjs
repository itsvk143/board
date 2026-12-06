/**
 * Build-time Static Paper Exporter (Frontend-First Architecture)
 * Splits the 2,640-paper catalog into:
 * 1. Sharded lightweight metadata modules: src/data/metadata/<BOARD>-<CLASS>.js (Zero question content)
 * 2. Individual per-paper JSON endpoints: public/api/papers/<paperId>.json (On-demand single-paper retrieval)
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { ALL_PAPERS } from '../src/data/papersData.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

const API_PAPERS_DIR = path.join(ROOT, 'public', 'api', 'papers');
const META_DIR = path.join(ROOT, 'src', 'data', 'metadata');

fs.mkdirSync(API_PAPERS_DIR, { recursive: true });
fs.mkdirSync(META_DIR, { recursive: true });

const shards = {
  'CBSE-10': [],
  'CBSE-12': [],
  'ICSE-10': [],
  'ICSE-12': [],
  'IB-10': [],
  'IB-12': [],
};

for (const paper of ALL_PAPERS) {
  const questionTypesSet = new Set();
  for (const sec of paper.sections || []) {
    for (const q of sec.questions || []) {
      if (q.type) questionTypesSet.add(q.type);
    }
  }

  const shardKey = `${paper.board}-${paper.classLevel}`;
  if (!shards[shardKey]) shards[shardKey] = [];

  // Strictly lightweight card metadata (zero questions, zero options, zero solutions, zero LaTeX)
  shards[shardKey].push({
    id: paper.id,
    paperNumber: paper.paperNumber,
    title: paper.title,
    board: paper.board,
    classLevel: paper.classLevel,
    subject: paper.subject,
    subjectId: paper.subjectId,
    subjectCode: paper.subjectCode || null,
    course: paper.course || null,
    textbooks: paper.textbooks || null,
    tier: paper.tier,
    tierTitle: paper.tierTitle,
    academicSession: paper.academicSession,
    year: paper.year,
    archiveYear: paper.archiveYear || null,
    durationMinutes: paper.durationMinutes,
    maxMarks: paper.maxMarks,
    difficulty: paper.difficulty,
    language: paper.language,
    questionCount: paper.questionCount,
    chaptersCovered: paper.chaptersCovered || [],
    chaptersCount: (paper.syllabusCoverage || []).length || (paper.chaptersCovered || []).length,
    uniqueTopicsCount: paper.syllabusAudit?.uniqueTopicsCount || 0,
    mappedQuestions: paper.syllabusAudit?.mappedQuestions || paper.questionCount,
    questionTypes: Array.from(questionTypesSet),
    recommendationScore: paper.recommendationScore,
    officialLink: paper.officialLink || null,
    isCopyrightCompliant: paper.isCopyrightCompliant,
    hasFullSolutions: paper.hasFullSolutions,
    hasMarkingScheme: paper.hasMarkingScheme,
    hasAnswerKey: paper.hasAnswerKey,
    pdfDownloadAllowed: paper.pdfDownloadAllowed,
  });

  // Full single-paper JSON payload for on-demand GET /api/papers/<paperId>.json
  const outPath = path.join(API_PAPERS_DIR, `${paper.id}.json`);
  fs.writeFileSync(outPath, JSON.stringify(paper));
}

for (const [key, list] of Object.entries(shards)) {
  const outFile = path.join(META_DIR, `${key}.js`);
  fs.writeFileSync(
    outFile,
    `// Lightweight metadata shard for ${key} (${list.length} papers, zero question content)\nexport default ${JSON.stringify(list)};\n`,
    'utf8'
  );
  const kb = (fs.statSync(outFile).size / 1024).toFixed(1);
  console.log(`Wrote metadata shard ${key}.js (${list.length} papers, ${kb} KB)`);
}

const indexContent = `/**
 * Sharded Lightweight Paper Metadata Loader
 * Default CBSE Class 10 loads synchronously; other board/class shards load dynamically.
 * Contains ZERO question bodies, options, answers, explanations, or LaTeX sources.
 */
import cbse10Metadata from './CBSE-10.js';

export const INITIAL_METADATA = cbse10Metadata;
export const TOTAL_CATALOG_COUNT = ${ALL_PAPERS.length};

const shardCache = new Map([['CBSE-10', cbse10Metadata]]);

const SHARD_LOADERS = {
  'CBSE-10': async () => cbse10Metadata,
  'CBSE-12': () => import('./CBSE-12.js').then(m => m.default),
  'ICSE-10': () => import('./ICSE-10.js').then(m => m.default),
  'ICSE-12': () => import('./ICSE-12.js').then(m => m.default),
  'IB-10': () => import('./IB-10.js').then(m => m.default),
  'IB-12': () => import('./IB-12.js').then(m => m.default),
};

export async function loadMetadataForScope(board, classLevel) {
  const keys = [];
  const boards = board && board !== 'ALL' ? [board] : ['CBSE', 'ICSE', 'IB'];
  const classes = classLevel && classLevel !== 'ALL' ? [String(classLevel)] : ['10', '12'];

  for (const b of boards) {
    for (const c of classes) {
      keys.push(\`\${b}-\${c}\`);
    }
  }

  const results = await Promise.all(
    keys.map(async (k) => {
      if (shardCache.has(k)) return shardCache.get(k);
      const loader = SHARD_LOADERS[k];
      if (!loader) return [];
      const data = await loader();
      shardCache.set(k, data);
      return data;
    })
  );

  return results.flat();
}
`;

fs.writeFileSync(path.join(META_DIR, 'index.js'), indexContent, 'utf8');
console.log(`Exported ${ALL_PAPERS.length} individual paper JSON files to public/api/papers/`);
