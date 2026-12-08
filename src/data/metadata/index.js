/**
 * Sharded Lightweight Paper Metadata Loader
 * Default CBSE Class 10 loads synchronously; other board/class shards load dynamically.
 * Contains ZERO question bodies, options, answers, explanations, or LaTeX sources.
 */
import cbse10Metadata from './CBSE-10.js';

export const INITIAL_METADATA = cbse10Metadata;
export const TOTAL_CATALOG_COUNT = 2760;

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
      keys.push(`${b}-${c}`);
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
