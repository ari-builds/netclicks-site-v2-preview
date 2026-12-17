/**
 * NetClicks UTM Tracker — lightweight, <1 KB
 * Captures full UTM set on first touch, persists per session, decorates outbound links.
 * Usage: <script src="assets/track.js" defer></script>
 * API: window.ncUtm() -> {source, medium, campaign, content, term, batchId} | null
 */
(function () {
  'use strict';

  const UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  const STORAGE_KEY = 'nc_utm';

  function readUtmFromUrl() {
    const params = new URLSearchParams(window.location.search);
    const utm = {};
    let hasUtm = false;
    for (const key of UTM_KEYS) {
      const val = params.get(key);
      if (val) {
        utm[key] = val;
        hasUtm = true;
      }
    }
    // Extract batchId from utm_content (format: B20261220-001-A)
    if (utm.utm_content) {
      const m = utm.utm_content.match(/^([BCD]\d{8}-\d{3})/);
      if (m) utm.batchId = m[1];
    }
    return hasUtm ? utm : null;
  }

  function readUtmFromStorage() {
    try {
      const stored = sessionStorage.getItem(STORAGE_KEY);
      if (stored) return JSON.parse(stored);
    } catch {}
    return null;
  }

  function writeUtmToStorage(utm) {
    try {
      sessionStorage.setItem(STORAGE_KEY, JSON.stringify(utm));
      // Also store in localStorage for cross-session attribution (first-touch)
      const existing = localStorage.getItem(STORAGE_KEY);
      if (!existing) localStorage.setItem(STORAGE_KEY, JSON.stringify(utm));
    } catch {}
  }

  function getUtm() {
    return readUtmFromStorage();
  }

  function decorateUrl(baseUrl, utm) {
    if (!utm) return baseUrl;
    const url = new URL(baseUrl, window.location.origin);
    for (const [key, val] of Object.entries(utm)) {
      if (key === 'batchId') continue;
      url.searchParams.set(key, val);
    }
    return url.toString();
  }

  function decorateLinks() {
    const utm = getUtm();
    if (!utm) return;
    document.querySelectorAll('a[href]').forEach(a => {
      const href = a.getAttribute('href');
      if (!href) return;
      // Only decorate internal links (same origin) or apply.html
      try {
        const url = new URL(href, window.location.origin);
        if (url.origin === window.location.origin ||
            url.pathname.includes('apply.html')) {
          a.setAttribute('href', decorateUrl(href, utm));
        }
      } catch {}
    });
  }

  // Expose API
  window.ncUtm = getUtm;

  // Init on DOM ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
      const fresh = readUtmFromUrl();
      if (fresh) writeUtmToStorage(fresh);
      decorateLinks();
    });
  } else {
    const fresh = readUtmFromUrl();
    if (fresh) writeUtmToStorage(fresh);
    decorateLinks();
  }

  // Re-decorate after dynamic content (simple MutationObserver)
  const mo = new MutationObserver(decorateLinks);
  mo.observe(document.body, { childList: true, subtree: true });
})();