/**
 * On-Demand Single-Paper Retrieval Client (Frontend-First Architecture)
 * Fetches ONLY the requested paper by ID from /api/papers/<paperId>.json.
 * Features:
 * - Bounded per-paperId LRU/Map cache (never mixes papers)
 * - In-flight request deduplication
 * - AbortController cancellation for rapid paper switching
 * - 12s timeout & strict schema validation
 */

const PAPER_CACHE = new Map();
const IN_FLIGHT_REQUESTS = new Map();
const MAX_CACHE_ENTRIES = 30;
const REQUEST_TIMEOUT_MS = 12000;

function isValidPaperId(paperId) {
  return typeof paperId === 'string' && /^[a-z0-9-]+$/i.test(paperId.trim());
}

function setBoundedCache(paperId, paperData) {
  if (PAPER_CACHE.has(paperId)) {
    PAPER_CACHE.delete(paperId);
  } else if (PAPER_CACHE.size >= MAX_CACHE_ENTRIES) {
    const oldestKey = PAPER_CACHE.keys().next().value;
    if (oldestKey !== undefined) {
      PAPER_CACHE.delete(oldestKey);
    }
  }
  PAPER_CACHE.set(paperId, {
    data: paperData,
    cachedAt: Date.now(),
  });
}

export function getCachedPaper(paperId) {
  const entry = PAPER_CACHE.get(paperId);
  return entry ? entry.data : null;
}

export function invalidatePaperCache(paperId) {
  if (paperId) {
    PAPER_CACHE.delete(paperId);
  } else {
    PAPER_CACHE.clear();
  }
}

/**
 * Retrieve a single complete question paper by its unique ID.
 * Never fetches other papers or full question banks.
 */
export async function fetchPaperById(paperId, options = {}) {
  const { signal, forceRefresh = false } = options;

  if (!isValidPaperId(paperId)) {
    throw new Error(`Invalid paper ID: "${String(paperId)}"`);
  }

  const cleanId = paperId.trim();

  if (!forceRefresh) {
    const cached = getCachedPaper(cleanId);
    if (cached && cached.id === cleanId) {
      return cached;
    }
  }

  if (IN_FLIGHT_REQUESTS.has(cleanId) && !forceRefresh) {
    const existingPromise = IN_FLIGHT_REQUESTS.get(cleanId);
    if (!signal) return existingPromise;
    return Promise.race([
      existingPromise,
      new Promise((_, reject) => {
        if (signal.aborted) {
          reject(new DOMException('Aborted', 'AbortError'));
          return;
        }
        signal.addEventListener(
          'abort',
          () => reject(new DOMException('Aborted', 'AbortError')),
          { once: true }
        );
      }),
    ]);
  }

  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), REQUEST_TIMEOUT_MS);

  const onExternalAbort = () => controller.abort();
  if (signal) {
    if (signal.aborted) {
      clearTimeout(timeoutId);
      throw new DOMException('Aborted', 'AbortError');
    }
    signal.addEventListener('abort', onExternalAbort, { once: true });
  }

  const requestPromise = (async () => {
    try {
      const response = await fetch(`/api/papers/${encodeURIComponent(cleanId)}.json`, {
        method: 'GET',
        headers: { Accept: 'application/json' },
        signal: controller.signal,
      });

      if (!response.ok) {
        if (response.status === 404) {
          throw new Error(`Exam paper "${cleanId}" was not found.`);
        }
        throw new Error(`Failed to retrieve exam paper (HTTP ${response.status}).`);
      }

      const data = await response.json();

      if (!data || data.id !== cleanId || !Array.isArray(data.sections) || data.sections.length === 0) {
        throw new Error(`Incomplete or invalid paper payload received for "${cleanId}".`);
      }

      setBoundedCache(cleanId, data);
      return data;
    } catch (err) {
      if (err?.name === 'AbortError') {
        throw err;
      }
      console.error(`[paperApi] Retrieval failed for paper "${cleanId}":`, err);
      throw err instanceof Error ? err : new Error('Unable to load question paper.');
    } finally {
      clearTimeout(timeoutId);
      if (signal) {
        signal.removeEventListener('abort', onExternalAbort);
      }
      IN_FLIGHT_REQUESTS.delete(cleanId);
    }
  })();

  IN_FLIGHT_REQUESTS.set(cleanId, requestPromise);
  return requestPromise;
}
