import React, { useMemo } from 'react';
import katex from 'katex';

// Bounded KaTeX compilation cache to prevent repeated recompilation across section switches/reopens
const KATEX_CACHE = new Map();
const MAX_KATEX_CACHE = 1200;

function renderCachedKatex(formula, isDisplay, paperId, questionId) {
  const cacheKey = `${isDisplay ? 'D' : 'I'}:${formula}`;
  const cached = KATEX_CACHE.get(cacheKey);
  if (cached !== undefined) {
    return cached;
  }

  const html = katex.renderToString(formula, {
    displayMode: isDisplay,
    throwOnError: false,
    output: 'htmlAndMathml',
  });

  if (html.includes('katex-error')) {
    console.warn('[LatexRenderer] KaTeX warning', { paperId, questionId, formula });
  }

  if (KATEX_CACHE.size >= MAX_KATEX_CACHE) {
    const oldestKey = KATEX_CACHE.keys().next().value;
    if (oldestKey !== undefined) KATEX_CACHE.delete(oldestKey);
  }
  KATEX_CACHE.set(cacheKey, html);
  return html;
}

/**
 * Parses a string containing LaTeX markers ($...$ for inline, $$...$$ for display)
 * and renders clean HTML using KaTeX while preserving original source on error.
 */
const LatexRenderer = React.memo(function LatexRenderer({
  content = '',
  className = '',
  inline = false,
  paperId = null,
  questionId = null,
}) {
  const renderedElements = useMemo(() => {
    if (!content || typeof content !== 'string') return null;

    if (!content.includes('$')) {
      return <span>{content}</span>;
    }

    const elements = [];
    let lastIndex = 0;
    const regex = /(\$\$[\s\S]+?\$\$|\$[^\$\n]+?\$)/g;
    let match;
    let keyCounter = 0;

    while ((match = regex.exec(content)) !== null) {
      const matchIndex = match.index;
      if (matchIndex > lastIndex) {
        const textBefore = content.substring(lastIndex, matchIndex);
        elements.push(<span key={`txt-${keyCounter++}`}>{textBefore}</span>);
      }

      const rawFormula = match[0];
      const isDisplay = rawFormula.startsWith('$$');
      const formula = isDisplay
        ? rawFormula.slice(2, -2).trim()
        : rawFormula.slice(1, -1).trim();

      try {
        const html = renderCachedKatex(formula, isDisplay, paperId, questionId);
        elements.push(
          <span
            key={`math-${keyCounter++}`}
            className={isDisplay ? 'katex-display-wrapper' : 'katex-inline-wrapper'}
            dangerouslySetInnerHTML={{ __html: html }}
          />
        );
      } catch (err) {
        console.error('[LatexRenderer] Failed to render expression', { paperId, questionId, rawFormula, err });
        elements.push(
          <code key={`err-${keyCounter++}`} className="katex-fallback">
            {rawFormula}
          </code>
        );
      }

      lastIndex = matchIndex + rawFormula.length;
    }

    if (lastIndex < content.length) {
      elements.push(<span key="txt-end">{content.substring(lastIndex)}</span>);
    }

    return elements;
  }, [content, paperId, questionId]);

  if (inline) {
    return <span className={`latex-inline-container ${className}`}>{renderedElements}</span>;
  }

  return <div className={`latex-container ${className}`}>{renderedElements}</div>;
});

export default LatexRenderer;
