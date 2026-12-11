/* Knowledge-site interaction measurement. No personal data or free-text event parameters. */
(() => {
  'use strict';
  const send = (name, params = {}) => {
    if (typeof window.gtag === 'function') window.gtag('event', name, { ...params, send_to: 'G-PGPL7STX1K' });
  };
  const services = ['search-engine-optimization', 'search-intelligence-and-strategy', 'marketing-analytics', 'market-and-consumer-research'];
  const solutions = ['organic-search-discoverability', 'crawlability-and-indexing', 'b2b-service-page-visibility', 'local-business-discoverability', 'content-architecture', 'marketing-performance-measurement', 'consumer-and-market-understanding'];
  const selectSolution = i => { if (Number.isInteger(i) && i >= 0 && i < solutions.length) send('solution_select', { solution_type: solutions[i] }); };
  document.addEventListener('click', e => {
    if (!e.isTrusted || !(e.target instanceof Element)) return;
    const summary = e.target.closest('summary');
    if (summary) {
      const detail = summary.closest('details.svc-disclosure');
      if (detail && !detail.open) {
        const i = [...document.querySelectorAll('details.svc-disclosure')].indexOf(detail);
        if (services[i]) send('service_expand', { service_type: services[i] });
      }
      return;
    }
    const tab = e.target.closest('button[data-tab]');
    if (tab) {
      if (tab.getAttribute('aria-selected') !== 'true') selectSolution(Number(tab.dataset.tab));
      return;
    }
    const a = e.target.closest('a[href]');
    if (!a) return;
    const href = a.getAttribute('href') || '';
    if (href.startsWith('mailto:')) { send('email_contact_click'); return; }
    const service = services.find(s => href === '/services/' + s + '/');
    if (service && a.matches('.svc-link')) send('service_cta_click', { service_type: service });
    const solution = solutions.find(s => href === '/solutions/' + s + '/');
    if (solution && a.matches('.sol-link')) send('solution_cta_click', { solution_type: solution });
  }, true);
  document.addEventListener('keydown', e => {
    if (!e.isTrusted || !(e.target instanceof Element)) return;
    const tab = e.target.closest('button[data-tab]');
    if (!tab) return;
    const i = Number(tab.dataset.tab), n = solutions.length;
    if (!Number.isInteger(i) || i < 0 || i >= n) return;
    const next = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? (i + 1) % n : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? (i + n - 1) % n : e.key === 'Home' ? 0 : e.key === 'End' ? n - 1 : i;
    if (next !== i) selectSolution(next);
  }, true);
})();
