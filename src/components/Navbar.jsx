import React from 'react';
import { Bookmark, Heart, Sparkles, Search, SlidersHorizontal, Sun, Moon, ShieldCheck, Lock, LogOut } from 'lucide-react';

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
  return (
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
            {['CBSE', 'ICSE', 'ISC', 'IB'].map((b) => (
              <button
                key={b}
                className={`board-pill ${filters.board === b ? 'active' : ''}`}
                onClick={() => setFilters(prev => ({
                  ...prev,
                  board: b,
                  classLevel: b === 'ICSE' ? '10' : (b === 'ISC' ? '12' : prev.classLevel),
                  subjectId: 'ALL',
                  chapter: 'ALL'
                }))}
              >
                {b}
              </button>
            ))}
          </div>

          {/* Quick Class Selection (Compact & placed near Board Selection) */}
          <div className="board-pill-group class-pill-group">
            {(filters.board === 'ICSE' ? ['10'] : (filters.board === 'ISC' ? ['12'] : ['10', '12'])).map((c) => (
              <button
                key={c}
                className={`board-pill ${filters.classLevel === c ? 'active' : ''}`}
                onClick={() => setFilters(prev => ({
                  ...prev,
                  classLevel: c,
                  subjectId: 'ALL',
                  chapter: 'ALL'
                }))}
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
  );
}
