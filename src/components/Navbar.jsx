import React from 'react';
import { Bookmark, Heart, Search, SlidersHorizontal, Sun, Moon, ShieldCheck, Lock, LogOut, ChevronDown } from 'lucide-react';
import { BOARDS, getClassesForBoard, getSubjectsForBoardClass } from '../data/subjectsCatalog';

export default function Navbar({
  filters,
  setFilters,
  totalPapersCount,
  bookmarksCount,
  favoritesCount,
  onOpenMobileFilters,
  theme,
  onToggleTheme,
  onOpenAuditModal,
  onOpenAdminLogin,
  onAdminLogout,
  isAdmin,
  adminUser,
}) {
  const availableClasses = getClassesForBoard(filters.board);
  const availableSubjects = getSubjectsForBoardClass(filters.board, filters.classLevel);

  const handleBoardSelect = (nextBoard) => {
    setFilters(prev => {
      const valid = getClassesForBoard(nextBoard);
      const nextClass = valid.includes(prev.classLevel) ? prev.classLevel : valid[0];
      return {
        ...prev,
        board: nextBoard,
        classLevel: nextClass,
        subjectId: 'ALL',
        chapter: 'ALL',
      };
    });
  };

  const handleClassSelect = (nextClass) => {
    setFilters(prev => ({
      ...prev,
      classLevel: nextClass,
      subjectId: 'ALL',
      chapter: 'ALL',
    }));
  };

  return (
    <>
    <header className="navbar-root">
      <div className="navbar-container">
        {/* Brand Logo */}
        <div className="navbar-brand-group">
          <div className="brand-logo-icon">
            <img src="/logo.png" alt="LV Institute Board Logo" className="brand-logo-img" />
          </div>
          <div>
            <div className="brand-title">
              LV Institute <span className="brand-highlight">Board</span>
              <span className="brand-badge">v2.4</span>
            </div>
            <div className="brand-subtitle">
              Comprehensive Question Paper Library • CBSE • ICSE • ISC • IB
            </div>
          </div>
        </div>

        {/* Global Search Bar */}
        <div className="navbar-search-wrapper">
          <Search className="search-icon" size={18} />
          <input
            type="text"
            className="navbar-search-input"
            placeholder="Search papers, chapters, topics (e.g. Calculus, Optics, 2025)..."
            value={filters.searchQuery || ''}
            onChange={(e) => setFilters(prev => ({ ...prev, searchQuery: e.target.value }))}
          />
          {filters.searchQuery && (
            <button
              className="search-clear-btn"
              onClick={() => setFilters(prev => ({ ...prev, searchQuery: '' }))}
              title="Clear search"
            >
              ×
            </button>
          )}
        </div>

        {/* Action Controls & Bookmarks */}
        <div className="navbar-actions">
          {/* Quick Board Filters */}
          <div className="board-pill-group">
            {BOARDS.map((b) => (
              <button
                key={b}
                className={`board-pill ${filters.board === b ? 'active' : ''}`}
                onClick={() => handleBoardSelect(b)}
              >
                {b}
              </button>
            ))}
          </div>

          {/* Quick Class Selection (Compact & placed near Board Selection) */}
          <div className="board-pill-group class-pill-group">
            {availableClasses.map((c) => (
              <button
                key={c}
                className={`board-pill ${filters.classLevel === c ? 'active' : ''}`}
                onClick={() => handleClassSelect(c)}
              >
                Class {c}
              </button>
            ))}
          </div>

          {/* Administrator Access - Toggle between Admin Login and Admin Controls */}
          {isAdmin ? (
            <div className="admin-nav-group">
              <button
                className="audit-nav-trigger-btn"
                onClick={onOpenAuditModal}
                title="Question Bank Audit & Syllabus Conformance (Admin Only)"
              >
                <ShieldCheck size={16} className="text-emerald-400" />
                <span className="audit-nav-text">Audit Report</span>
                <span className="audit-nav-badge">Admin</span>
              </button>
              <button
                className="admin-logout-nav-btn"
                onClick={onAdminLogout}
                title="Exit Administrator Mode"
              >
                <LogOut size={13} />
                <span>Exit Admin</span>
              </button>
            </div>
          ) : (
            <button
              className="admin-login-nav-btn"
              onClick={onOpenAdminLogin}
              title="Faculty & Directorate Portal"
            >
              <Lock size={13} className="text-indigo-400" />
              <span>Admin Login</span>
            </button>
          )}

          {/* Bookmarks Toggle */}
          <button
            className={`icon-nav-btn ${filters.onlyBookmarks ? 'active' : ''}`}
            onClick={() => setFilters(prev => ({
              ...prev,
              onlyBookmarks: !prev.onlyBookmarks,
              onlyFavorites: false
            }))}
            title="View Saved Bookmarks"
          >
            <Bookmark size={18} />
            <span className="btn-count-badge">{bookmarksCount}</span>
          </button>

          {/* Favorites Toggle */}
          <button
            className={`icon-nav-btn ${filters.onlyFavorites ? 'active' : ''}`}
            onClick={() => setFilters(prev => ({
              ...prev,
              onlyFavorites: !prev.onlyFavorites,
              onlyBookmarks: false
            }))}
            title="View Favorites"
          >
            <Heart size={18} className={filters.onlyFavorites ? 'fill-rose-500 text-rose-500' : ''} />
            <span className="btn-count-badge">{favoritesCount}</span>
          </button>

          {/* Theme Toggle Button */}
          <button
            className="icon-nav-btn theme-toggle-btn"
            onClick={onToggleTheme}
            title={theme === 'dark' ? 'Switch to Light Theme' : 'Switch to Dark Theme'}
            aria-label="Toggle theme"
          >
            {theme === 'dark' ? (
              <Sun size={18} className="text-amber-400" />
            ) : (
              <Moon size={18} className="text-indigo-600" />
            )}
          </button>

          {/* Mobile Filters Toggle */}
          <button
            className="mobile-filter-trigger"
            onClick={onOpenMobileFilters}
            title="Open Filters"
          >
            <SlidersHorizontal size={18} />
          </button>
        </div>
      </div>
    </header>

    {/* Dedicated Sticky Mobile/Tablet Board & Class Selection Bar (< 768px) */}
    <div className="mobile-curriculum-bar" role="region" aria-label="Curriculum Selection">
      <div className="mobile-curriculum-inner">
        <div className="mobile-curriculum-grid">
          <div className="mobile-select-group">
            <label htmlFor="mobile-board-select" className="mobile-select-label">
              BOARD TYPE
            </label>
            <div className="mobile-select-wrap">
              <select
                id="mobile-board-select"
                className="mobile-select-control"
                value={filters.board}
                onChange={(e) => handleBoardSelect(e.target.value)}
                aria-label="Board Type"
              >
                {BOARDS.map((b) => (
                  <option key={b} value={b}>{b}</option>
                ))}
              </select>
              <ChevronDown size={16} className="mobile-select-arrow" aria-hidden="true" />
            </div>
          </div>

          <div className="mobile-select-group">
            <label htmlFor="mobile-class-select" className="mobile-select-label">
              SELECT CLASS
            </label>
            <div className="mobile-select-wrap">
              <select
                id="mobile-class-select"
                className="mobile-select-control"
                value={filters.classLevel}
                onChange={(e) => handleClassSelect(e.target.value)}
                aria-label="Select Class"
              >
                {availableClasses.map((c) => (
                  <option key={c} value={c}>Class {c}</option>
                ))}
              </select>
              <ChevronDown size={16} className="mobile-select-arrow" aria-hidden="true" />
            </div>
          </div>
        </div>

        {/* Dynamic Subject Dropdown based on selected Board & Class */}
        <div className="mobile-subject-row">
          <label htmlFor="mobile-subject-select" className="mobile-select-label">
            SELECT SUBJECT
          </label>
          <div className="mobile-select-wrap">
            <select
              id="mobile-subject-select"
              className="mobile-select-control"
              value={filters.subjectId || 'ALL'}
              onChange={(e) => setFilters(prev => ({
                ...prev,
                subjectId: e.target.value,
                chapter: 'ALL',
              }))}
              aria-label="Select Subject"
            >
              <option value="ALL">All {filters.board} Class {filters.classLevel} Subjects ({availableSubjects.length})</option>
              {availableSubjects.map((sub) => (
                <option key={sub.id} value={sub.id}>
                  {sub.name}{sub.code ? ` (Code ${sub.code})` : ''}
                </option>
              ))}
            </select>
            <ChevronDown size={16} className="mobile-select-arrow" aria-hidden="true" />
          </div>
        </div>
      </div>
    </div>
    </>
  );
}
