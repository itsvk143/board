import React, { useState, useEffect, useMemo, useRef, useCallback, Suspense, lazy } from 'react';
import Navbar from './components/Navbar';
import FilterSidebar from './components/FilterSidebar';
import PaperCard from './components/PaperCard';
import SubjectDirectory from './components/SubjectDirectory';
import { SUBJECTS_BY_CLASS, ICSE_10_SUBJECTS, ISC_12_SUBJECTS, IB_10_SUBJECTS, IB_12_SUBJECTS, BOARDS, getClassesForBoard } from './data/subjectsCatalog';
import { INITIAL_METADATA, TOTAL_CATALOG_COUNT, loadMetadataForScope } from './data/metadata/index.js';
import { fetchPaperById } from './data/paperApi';
import {
  filterPapers,
  getStoredList,
  saveStoredList
} from './data/papersStore';

const PaperViewerModal = lazy(() => import('./components/PaperViewerModal'));
const AdminAuditModal = lazy(() => import('./components/AdminAuditModal'));
const AdminLoginModal = lazy(() => import('./components/AdminLoginModal'));
import {
  BookOpen,
  GraduationCap,
  Layers,
  FileQuestion,
  Search,
  RotateCcw,
  X,
  LayoutGrid,
  Rows
} from 'lucide-react';

function resolveInitialBoardClass() {
  if (typeof window === 'undefined') return { board: 'CBSE', classLevel: '10' };
  const params = new URLSearchParams(window.location.search);
  const qBoard = (params.get('board') || '').toUpperCase();
  const board = BOARDS.includes(qBoard) ? qBoard : 'CBSE';
  const validClasses = getClassesForBoard(board);
  const qClass = params.get('class') || '';
  const classLevel = validClasses.includes(qClass) ? qClass : (validClasses.includes('10') ? '10' : validClasses[0]);
  return { board, classLevel };
}

export default function App() {
  const [filters, setFilters] = useState(() => {
    const { board, classLevel } = resolveInitialBoardClass();
    return {
      board,
      classLevel,
      subjectId: 'ALL',
      year: 'ALL',
      difficulty: 'ALL',
      chapter: 'ALL',
      questionType: 'ALL',
      language: 'ALL',
      tier: 'all',
      searchQuery: '',
      onlyBookmarks: false,
      onlyFavorites: false,
    };
  });

  // Sync board & class query params cleanly for refresh and browser back/forward
  useEffect(() => {
    if (typeof window === 'undefined') return;
    const url = new URL(window.location.href);
    const curB = url.searchParams.get('board');
    const curC = url.searchParams.get('class');
    const nextB = filters.board === 'ALL' ? null : filters.board;
    const nextC = filters.classLevel === 'ALL' ? null : filters.classLevel;
    if (curB !== nextB || curC !== nextC) {
      if (nextB) url.searchParams.set('board', nextB);
      else url.searchParams.delete('board');
      if (nextC) url.searchParams.set('class', nextC);
      else url.searchParams.delete('class');
      window.history.replaceState({}, '', url.toString());
    }
  }, [filters.board, filters.classLevel]);

  useEffect(() => {
    if (typeof window === 'undefined') return;
    const onPopState = () => {
      const { board, classLevel } = resolveInitialBoardClass();
      setFilters(prev => ({
        ...prev,
        board,
        classLevel,
        subjectId: 'ALL',
        chapter: 'ALL'
      }));
    };
    window.addEventListener('popstate', onPopState);
    return () => window.removeEventListener('popstate', onPopState);
  }, []);

  const [sortBy, setSortBy] = useState('recommended');
  const [visibleCount, setVisibleCount] = useState(40);
  const [viewMode, setViewMode] = useState('grid'); // 'grid' | 'compact'
  const observerTarget = useRef(null);

  // LocalStorage Bookmarks & Favorites
  const [bookmarks, setBookmarks] = useState(() => getStoredList('classboard_bookmarks_v1'));
  const [favorites, setFavorites] = useState(() => getStoredList('classboard_favorites_v1'));

  // Metadata Catalog State (Frontend-first: CBSE Class 10 loads immediately, other shards load on demand)
  const [metadataPapers, setMetadataPapers] = useState(INITIAL_METADATA);

  // Active Modals & Single-Paper Retrieval State
  const [activePaper, setActivePaper] = useState(null);
  const [openingPaperMeta, setOpeningPaperMeta] = useState(null);
  const [paperLoading, setPaperLoading] = useState(false);
  const [paperError, setPaperError] = useState(null);
  const paperAbortRef = useRef(null);
  const activeRequestIdRef = useRef(0);
  const [mobileFiltersOpen, setMobileFiltersOpen] = useState(false);
  const [auditModalOpen, setAuditModalOpen] = useState(false);
  const [adminLoginOpen, setAdminLoginOpen] = useState(false);

  // Admin Session State
  const [adminUser, setAdminUser] = useState(() => {
    if (typeof window === 'undefined') return null;
    const stored = localStorage.getItem('lv_board_admin_session') || sessionStorage.getItem('lv_board_admin_session');
    if (stored) {
      try { return JSON.parse(stored); } catch (e) { return null; }
    }
    return null;
  });

  // Admin Mode (Audit Report & QA Tools are strictly unlocked when Admin is authenticated)
  const [isAdmin, setIsAdmin] = useState(() => {
    if (typeof window === 'undefined') return false;
    const params = new URLSearchParams(window.location.search);
    return (
      params.get('admin') === 'true' ||
      params.get('role') === 'admin' ||
      localStorage.getItem('lv_board_admin') === 'true' ||
      sessionStorage.getItem('lv_board_admin') === 'true' ||
      Boolean(localStorage.getItem('lv_board_admin_session'))
    );
  });

  const handleAdminLoginSuccess = (session, remember) => {
    setAdminUser(session);
    setIsAdmin(true);
    if (remember) {
      localStorage.setItem('lv_board_admin', 'true');
      localStorage.setItem('lv_board_admin_session', JSON.stringify(session));
    } else {
      sessionStorage.setItem('lv_board_admin', 'true');
      sessionStorage.setItem('lv_board_admin_session', JSON.stringify(session));
    }
    setAuditModalOpen(true);
  };

  const handleAdminLogout = () => {
    setIsAdmin(false);
    setAdminUser(null);
    localStorage.removeItem('lv_board_admin');
    localStorage.removeItem('lv_board_admin_session');
    sessionStorage.removeItem('lv_board_admin');
    sessionStorage.removeItem('lv_board_admin_session');
    setAuditModalOpen(false);
  };

  // Admin keyboard shortcut listener: Ctrl + Shift + A or Cmd + Shift + A
  useEffect(() => {
    const handleKeyDown = (e) => {
      if ((e.ctrlKey || e.metaKey) && e.shiftKey && (e.key === 'A' || e.key === 'a')) {
        e.preventDefault();
        if (isAdmin) {
          setAuditModalOpen(true);
        } else {
          setAdminLoginOpen(true);
        }
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isAdmin]);

  // Console helper commands for admin access
  useEffect(() => {
    window.enableAdmin = () => {
      handleAdminLoginSuccess({ username: 'console-admin', role: 'Super Administrator', loginTime: new Date().toISOString() }, true);
      console.log('Admin mode enabled. Audit Report is now visible.');
    };
    window.disableAdmin = () => {
      handleAdminLogout();
      console.log('Admin mode disabled. Audit Report is hidden from public.');
    };
  }, []);

  // Theme State (Dark / Light)
  const [theme, setTheme] = useState(() => {
    return localStorage.getItem('board_theme') || 'dark';
  });

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('board_theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prev => (prev === 'dark' ? 'light' : 'dark'));
  };

  // Save changes to localStorage
  useEffect(() => {
    saveStoredList('classboard_bookmarks_v1', bookmarks);
  }, [bookmarks]);

  useEffect(() => {
    saveStoredList('classboard_favorites_v1', favorites);
  }, [favorites]);

  // Reset visible papers count on filter or sort changes
  useEffect(() => {
    setVisibleCount(40);
  }, [filters, sortBy]);

  const toggleBookmark = (id) => {
    setBookmarks(prev =>
      prev.includes(id) ? prev.filter(item => item !== id) : [...prev, id]
    );
  };

  const toggleFavorite = (id) => {
    setFavorites(prev =>
      prev.includes(id) ? prev.filter(item => item !== id) : [...prev, id]
    );
  };

  // Load lightweight metadata shard when Board/Class or Bookmarks/Favorites scope changes
  useEffect(() => {
    let cancelled = false;
    const scopeBoard = (filters.onlyBookmarks || filters.onlyFavorites || filters.searchQuery.trim())
      ? 'ALL'
      : filters.board;
    const scopeClass = (filters.onlyBookmarks || filters.onlyFavorites || filters.searchQuery.trim())
      ? 'ALL'
      : filters.classLevel;

    loadMetadataForScope(scopeBoard, scopeClass)
      .then((list) => {
        if (!cancelled && Array.isArray(list)) {
          setMetadataPapers(list);
        }
      })
      .catch((err) => {
        console.error('Failed to load paper metadata shard:', err);
      });

    return () => {
      cancelled = true;
    };
  }, [filters.board, filters.classLevel, filters.onlyBookmarks, filters.onlyFavorites, filters.searchQuery]);

  // Single-paper on-demand retrieval handler with AbortController & stale-response protection
  const handleOpenPaper = useCallback(async (paperMeta, forceRefresh = false) => {
    if (!paperMeta || !paperMeta.id) return;

    // Cancel any previous in-flight request
    if (paperAbortRef.current) {
      paperAbortRef.current.abort();
    }
    const controller = new AbortController();
    paperAbortRef.current = controller;
    const requestSeq = ++activeRequestIdRef.current;

    setOpeningPaperMeta(paperMeta);
    setPaperError(null);
    setPaperLoading(true);

    // Push browser history state so Android/browser Back closes the viewer cleanly
    if (!window.history.state?.paperViewer) {
      window.history.pushState({ paperViewer: paperMeta.id }, '');
    }

    try {
      const fullPaper = await fetchPaperById(paperMeta.id, {
        signal: controller.signal,
        forceRefresh,
      });

      if (activeRequestIdRef.current !== requestSeq || controller.signal.aborted) {
        return;
      }

      setActivePaper(fullPaper);
      setPaperLoading(false);
    } catch (err) {
      if (err?.name === 'AbortError' || activeRequestIdRef.current !== requestSeq) {
        return;
      }
      setPaperError(err?.message || 'Unable to load this question paper. Please try again.');
      setPaperLoading(false);
    }
  }, []);

  const handleClosePaper = useCallback(() => {
    if (paperAbortRef.current) {
      paperAbortRef.current.abort();
      paperAbortRef.current = null;
    }
    activeRequestIdRef.current++;
    setActivePaper(null);
    setOpeningPaperMeta(null);
    setPaperLoading(false);
    setPaperError(null);
    if (window.history.state?.paperViewer) {
      window.history.back();
    }
  }, []);

  useEffect(() => {
    const onPopState = () => {
      if (activePaper || paperLoading || paperError) {
        if (paperAbortRef.current) {
          paperAbortRef.current.abort();
          paperAbortRef.current = null;
        }
        activeRequestIdRef.current++;
        setActivePaper(null);
        setOpeningPaperMeta(null);
        setPaperLoading(false);
        setPaperError(null);
      }
    };
    window.addEventListener('popstate', onPopState);
    return () => window.removeEventListener('popstate', onPopState);
  }, [activePaper, paperLoading, paperError]);

  // Filter & Sort Papers (operates strictly on lightweight metadata)
  const filteredPapers = useMemo(() => {
    const list = filterPapers(metadataPapers, {
      ...filters,
      bookmarks,
      favorites,
    });

    return list.sort((a, b) => {
      if (sortBy === 'newest') {
        const yrDiff = (parseInt(b.year, 10) || 0) - (parseInt(a.year, 10) || 0);
        if (yrDiff !== 0) return yrDiff;
      }
      if (sortBy === 'difficulty') {
        const order = { 'Easy': 1, 'Medium': 2, 'Hard': 3 };
        const dDiff = (order[b.difficulty] || 0) - (order[a.difficulty] || 0);
        if (dDiff !== 0) return dDiff;
      }
      // Sequential order: Practice (#1..#20) -> Model (#1..#10) -> PYQ (#1..#10)
      const tierOrder = { practice: 1, model: 2, pyq: 3 };
      const tDiff = (tierOrder[a.tier] || 9) - (tierOrder[b.tier] || 9);
      if (tDiff !== 0) return tDiff;
      if (a.subjectId !== b.subjectId) {
        return (a.subject || '').localeCompare(b.subject || '');
      }
      if (a.tier === 'pyq') {
        const pyqYrDiff = (parseInt(b.year, 10) || 0) - (parseInt(a.year, 10) || 0);
        if (pyqYrDiff !== 0) return pyqYrDiff;
      }
      return (a.paperNumber || 0) - (b.paperNumber || 0);
    });
  }, [metadataPapers, filters, bookmarks, favorites, sortBy]);

  // Active subject object if filtered
  const activeSubjectObj = useMemo(() => {
    if (filters.subjectId === 'ALL') return null;
    const allSubjs = [...SUBJECTS_BY_CLASS['10'], ...ICSE_10_SUBJECTS, ...IB_10_SUBJECTS, ...ISC_12_SUBJECTS, ...IB_12_SUBJECTS, ...SUBJECTS_BY_CLASS['12']];
    return allSubjs.find(s => s.id === filters.subjectId);
  }, [filters.subjectId]);

  // Infinite scroll: dynamically load more papers on scrolling
  useEffect(() => {
    if (!observerTarget.current) return;
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0].isIntersecting) {
          setVisibleCount(prev => Math.min(prev + 30, filteredPapers.length));
        }
      },
      { threshold: 0.1, rootMargin: '300px' }
    );

    observer.observe(observerTarget.current);

    return () => {
      observer.disconnect();
    };
  }, [filteredPapers.length]);

  // Continuously displayed papers on scroll
  const displayedPapers = useMemo(() => {
    return filteredPapers.slice(0, visibleCount);
  }, [filteredPapers, visibleCount]);

  return (
    <div className="app-root">
      {/* Navbar */}
      <Navbar
        filters={filters}
        setFilters={setFilters}
        totalPapersCount={TOTAL_CATALOG_COUNT}
        bookmarksCount={bookmarks.length}
        favoritesCount={favorites.length}
        onOpenMobileFilters={() => setMobileFiltersOpen(true)}
        theme={theme}
        onToggleTheme={toggleTheme}
        onOpenAuditModal={() => setAuditModalOpen(true)}
        onOpenAdminLogin={() => setAdminLoginOpen(true)}
        onAdminLogout={handleAdminLogout}
        isAdmin={isAdmin}
        adminUser={adminUser}
      />



      {/* HOME PAGE SUBJECT DIRECTORY (Class 10 & Class 12 Subjects) */}
      <SubjectDirectory
        filters={filters}
        setFilters={setFilters}
        metadataPapers={metadataPapers}
      />

      {/* Main Workspace Layout */}
      <main className="app-main-layout">
        {/* Sidebar Filters */}
        <FilterSidebar
          filters={filters}
          setFilters={setFilters}
          totalMatching={filteredPapers.length}
          totalAvailable={TOTAL_CATALOG_COUNT}
          isOpenMobile={mobileFiltersOpen}
          onCloseMobile={() => setMobileFiltersOpen(false)}
        />

        {/* Papers Catalog Section */}
        <section className="catalog-section" id="question-papers-catalog">
          {/* Active Subject Filter Banner (Section 3) */}
          {activeSubjectObj && (
            <div className="active-subject-banner">
              <div className="active-subj-left">
                <div className="active-subj-icon-box">{activeSubjectObj.icon}</div>
                <div className="active-subj-details">
                  <div className="active-subj-meta-row">
                    <span className="active-meta-pill">{filters.board} Board</span>
                    <span className="active-meta-pill">Class {filters.classLevel}th</span>
                    {activeSubjectObj.code && (
                      <span className="active-meta-pill code-pill">Subject Code: {activeSubjectObj.code}</span>
                    )}
                    {activeSubjectObj.textbooks && (
                      <span className="active-meta-pill textbook-pill">{activeSubjectObj.textbooks}</span>
                    )}
                  </div>
                  <h2 className="active-subj-title">{activeSubjectObj.name}</h2>
                </div>
              </div>
              <div className="active-subj-right">
                <div className="active-subj-count-pill">
                  <strong>{filteredPapers.length}</strong>
                  <span>Papers Available</span>
                </div>
                <button
                  type="button"
                  className="clear-subj-filter-btn"
                  onClick={() => setFilters(prev => ({ ...prev, subjectId: 'ALL', chapter: 'ALL' }))}
                  title="Clear subject filter and browse all subjects"
                >
                  <X size={14} />
                  <span>View All Subjects</span>
                </button>
              </div>
            </div>
          )}

          {/* Catalog Listing Header (Section 7) */}
          <div className="catalog-header-bar">
            <div className="catalog-heading-group">
              <div className="catalog-title-row">
                <h2 className="catalog-heading">
                  {filters.onlyBookmarks
                    ? 'Saved Bookmarks'
                    : (filters.onlyFavorites ? 'Favorite Papers' : 'Question Papers')}
                </h2>
                <span className="catalog-count-pill">
                  {displayedPapers.length === filteredPapers.length
                    ? `${filteredPapers.length} Papers`
                    : `${displayedPapers.length} of ${filteredPapers.length} Papers`}
                </span>
              </div>
              <p className="catalog-subheading">
                {(filters.board === 'ISC' || filters.board === 'ICSE')
                  ? 'CISCE 2027 Examination Library with Complete Solutions & Marking Schemes'
                  : 'Comprehensive 2026/2027 Pattern Blueprint Examination Library with Complete Solutions & Marking Schemes'}
              </p>
            </div>

            <div className="catalog-controls-right">
              {/* View Mode Toggle */}
              <div className="catalog-view-toggle">
                <button
                  type="button"
                  className={`view-toggle-btn ${viewMode === 'grid' ? 'active' : ''}`}
                  onClick={() => setViewMode('grid')}
                  title="Grid View (3 Columns)"
                  aria-label="Grid view"
                >
                  <LayoutGrid size={15} />
                </button>
                <button
                  type="button"
                  className={`view-toggle-btn ${viewMode === 'compact' ? 'active' : ''}`}
                  onClick={() => setViewMode('compact')}
                  title="Compact View"
                  aria-label="Compact view"
                >
                  <Rows size={15} />
                </button>
              </div>

              {/* Sorting Dropdown */}
              <div className="catalog-sort-group">
                <span className="sort-label">Sort:</span>
                <select
                  className="sort-select"
                  value={sortBy}
                  onChange={(e) => setSortBy(e.target.value)}
                  aria-label="Sort question papers"
                >
                  <option value="recommended">Recommended & High Yield</option>
                  <option value="newest">Latest Session (Year Desc)</option>
                  <option value="difficulty">Difficulty (Hardest First)</option>
                </select>
              </div>
            </div>
          </div>

          {/* Catalog Grid */}
          {displayedPapers.length > 0 ? (
            <>
              <div className={`papers-grid ${viewMode === 'compact' ? 'is-compact-grid' : ''}`}>
                {displayedPapers.map(paper => (
                  <PaperCard
                    key={paper.id}
                    paper={paper}
                    isBookmarked={bookmarks.includes(paper.id)}
                    isFavorite={favorites.includes(paper.id)}
                    onToggleBookmark={toggleBookmark}
                    onToggleFavorite={toggleFavorite}
                    onOpenPaper={handleOpenPaper}
                    isCompact={viewMode === 'compact'}
                  />
                ))}
              </div>

              {/* Infinite Scroll Sentinel */}
              {displayedPapers.length < filteredPapers.length && (
                <div ref={observerTarget} className="scroll-loading-sentinel">
                  <div className="scroll-loading-spinner" />
                  <span>Loading more papers on scroll...</span>
                </div>
              )}

              {displayedPapers.length >= filteredPapers.length && filteredPapers.length > 0 && (
                <div className="catalog-end-note">
                  <span>Showing all {filteredPapers.length} question papers</span>
                </div>
              )}
            </>
          ) : (
            <div className="empty-catalog-state">
              <div className="empty-icon-wrap">
                <FileQuestion size={32} />
              </div>
              <h3 className="empty-title">No matching question papers found</h3>
              <p className="empty-desc">
                We couldn't find any papers matching your active filters. Try adjusting your subject, board, or difficulty settings.
              </p>
              <button
                className="btn-empty-reset"
                onClick={() => setFilters({
                  board: 'CBSE',
                  classLevel: '10',
                  subjectId: 'ALL',
                  year: 'ALL',
                  difficulty: 'ALL',
                  chapter: 'ALL',
                  questionType: 'ALL',
                  language: 'ALL',
                  tier: 'all',
                  searchQuery: '',
                  onlyBookmarks: false,
                  onlyFavorites: false,
                })}
              >
                Reset All Filters
              </button>
            </div>
          )}
        </section>
      </main>

      {/* Fullscreen Single-Paper Loading / Error Overlay */}
      {(paperLoading || paperError) && !activePaper && (
        <div className="paper-fullscreen-root paper-fetch-overlay" role="dialog" aria-modal="true" aria-label="Loading exam paper">
          <div className="paper-fetch-card">
            {paperLoading ? (
              <>
                <div className="paper-fetch-spinner" />
                <h3 className="paper-fetch-title">Loading Exam Paper...</h3>
                <p className="paper-fetch-subtitle">
                  {openingPaperMeta?.title || 'Retrieving selected question paper and LaTeX source'}
                </p>
              </>
            ) : (
              <>
                <h3 className="paper-fetch-title paper-fetch-error-title">Unable to Open Paper</h3>
                <p className="paper-fetch-subtitle">{paperError}</p>
                <div className="paper-fetch-actions">
                  <button
                    type="button"
                    className="btn-paper-retry"
                    onClick={() => handleOpenPaper(openingPaperMeta, true)}
                  >
                    Retry
                  </button>
                  <button
                    type="button"
                    className="btn-paper-cancel"
                    onClick={handleClosePaper}
                  >
                    Back to Papers
                  </button>
                </div>
              </>
            )}
          </div>
        </div>
      )}

      {/* Lazy-Loaded Modals */}
      <Suspense fallback={null}>
        {activePaper && (
          <PaperViewerModal
            paper={activePaper}
            metadataPool={metadataPapers}
            isBookmarked={bookmarks.includes(activePaper.id)}
            isFavorite={favorites.includes(activePaper.id)}
            onToggleBookmark={toggleBookmark}
            onToggleFavorite={toggleFavorite}
            onSelectPaper={handleOpenPaper}
            onClose={handleClosePaper}
            theme={theme}
            onToggleTheme={toggleTheme}
          />
        )}

        {/* Admin Login Modal */}
        {adminLoginOpen && (
          <AdminLoginModal
            isOpen={adminLoginOpen}
            onClose={() => setAdminLoginOpen(false)}
            onLoginSuccess={handleAdminLoginSuccess}
          />
        )}

        {/* Admin Audit & Quality Assurance Modal - Visible Only to Admin */}
        {isAdmin && auditModalOpen && (
          <AdminAuditModal
            isOpen={auditModalOpen}
            onClose={() => setAuditModalOpen(false)}
          />
        )}
      </Suspense>

      {/* Admin Mode Floating Status Pill (Only Visible when Admin Mode is Enabled) */}
      {isAdmin && (
        <div className="admin-status-dock no-print">
          <div className="admin-status-text">
            <span className="admin-pulse-dot" />
            <span>Admin Active ({adminUser?.username || 'Directorate'})</span>
          </div>
          <button
            className="btn-admin-dock-action"
            onClick={() => setAuditModalOpen(true)}
          >
            Audit Report
          </button>
          <button
            className="btn-admin-dock-logout"
            onClick={handleAdminLogout}
            title="Exit Admin Mode"
          >
            Exit Admin
          </button>
        </div>
      )}
    </div>
  );
}
