import React, { useState } from 'react';
import {
  GraduationCap,
  BookOpen,
  ArrowRight,
  Sparkles,
  Layers,
  CheckCircle2,
  Filter,
  Check
} from 'lucide-react';
import {
  getSubjectsForBoardClass
} from '../data/subjectsCatalog';

export default function SubjectDirectory({
  filters,
  setFilters,
  onSelectSubjectAndClass,
  metadataPapers = [],
}) {


  const handleSubjectClick = (classLevel, subjectId) => {
    // If already selected, toggle off
    if (filters.classLevel === classLevel && filters.subjectId === subjectId) {
      setFilters(prev => ({
        ...prev,
        subjectId: 'ALL',
        chapter: 'ALL'
      }));
    } else {
      setFilters(prev => ({
        ...prev,
        classLevel,
        subjectId,
        chapter: 'ALL'
      }));
      // Smooth scroll down to the question papers grid
      const catalogEl = document.getElementById('question-papers-catalog');
      if (catalogEl) {
        catalogEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }
  };

  const currentClass = filters.classLevel === '12' ? '12' : '10';
  const classesToDisplay = [currentClass];

  return (
    <section className="subject-directory-section">
      <div className="subject-directory-container">
        {/* Section Header */}
        <div className="subject-directory-header">
          <div className="subject-dir-badge">
            <GraduationCap size={16} />
            <span>{filters.board} Board Curriculum • Class {currentClass}th</span>
          </div>
          <h2 className="subject-dir-title">
            Browse <span className="brand-highlight">Class {currentClass}th</span> Subjects
          </h2>
        </div>

        {/* Subjects List by Class */}
        {classesToDisplay.map((cls) => {
          const subjects = getSubjectsForBoardClass(filters.board, cls);
          return (
            <div key={cls} className="class-subject-group">
              <div className="class-group-header">
                <div className="class-group-title">
                  <span className="class-badge-pill">Class {cls}th Curriculum</span>
                  <span className="class-group-count">{subjects.length} Subjects Available</span>
                </div>
                <div className="class-group-note">
                  CBSE • ICSE • ISC • IB Standards
                </div>
              </div>

              <div className="subject-cards-grid">
                {subjects.map((subj) => {
                  const isSelected =
                    filters.classLevel === cls && filters.subjectId === subj.id;
                  const matchingPapers = metadataPapers.filter(
                    p => p.board === filters.board && String(p.classLevel) === String(cls) && p.subjectId === subj.id
                  );
                  const totalCount = matchingPapers.length || 40;
                  const practiceCount = matchingPapers.length ? matchingPapers.filter(p => p.tier === 'practice').length : 20;
                  const modelCount = matchingPapers.length ? matchingPapers.filter(p => p.tier === 'model').length : 10;
                  const pyqCount = matchingPapers.length ? matchingPapers.filter(p => p.tier === 'pyq').length : 10;

                  return (
                    <div
                      key={`${cls}-${subj.id}`}
                      className={`subject-card ${isSelected ? 'is-selected' : ''}`}
                      onClick={() => handleSubjectClick(cls, subj.id)}
                    >
                      {/* Top Row: Icon & Class Tag */}
                      <div className="subj-card-top">
                        <div className="subj-icon-box">
                          {subj.icon}
                        </div>
                        <div className="subj-top-badges">
                          <span className="subj-class-badge">
                            {filters.board} Class {cls}{subj.code ? ` · Code ${subj.code}` : ''}
                          </span>
                          {isSelected && (
                            <span className="subj-active-badge">
                              <Check size={12} /> Active Filter
                            </span>
                          )}
                        </div>
                      </div>

                      {/* Subject Name & Paper Count */}
                      <div className="subj-card-body">
                        <h3 className="subj-card-name">{subj.name}</h3>
                        <div className="subj-papers-meta">
                          <strong>{totalCount} Question Papers</strong> ({filters.board} {cls}th)
                        </div>

                        {/* 3-Tier Breakdown Badges */}
                        <div className="subj-tier-breakdown">
                          <span className="tier-pill-mini practice">{practiceCount} Practice</span>
                          <span className="tier-pill-mini model">{modelCount} Model</span>
                          <span className="tier-pill-mini pyq">{pyqCount} PYQs</span>
                        </div>
                      </div>

                      {/* Card Footer Button */}
                      <div className="subj-card-footer">
                        <span className="subj-explore-text">
                          {isSelected ? 'Viewing Papers Below' : `Explore ${totalCount} Papers`}
                        </span>
                        <ArrowRight size={15} className="subj-arrow-icon" />
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}
