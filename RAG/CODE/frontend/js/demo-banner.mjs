import { addStrings, applyI18n } from './i18n.mjs';

addStrings({
  en: {
    'demo.notice': "Interactive prototype. Not the PFE evaluation: the report's results come from separate offline experiments.",
    'demo.dismiss': 'Dismiss notice',
  },
  fr: {
    'demo.notice': "Prototype interactif. Ce n'est pas l'évaluation du PFE : les résultats du rapport proviennent d'expériences hors ligne distinctes.",
    'demo.dismiss': 'Fermer le message',
  },
});

let dismissed = false;
try { dismissed = sessionStorage.getItem('ragify-demo-dismissed') === '1'; } catch { /* storage unavailable */ }
if (!dismissed) {
  fetch('/api/health').then(response => response.ok ? response.json() : null).then(health => {
    if (health?.demo_banner !== true) return;
    const banner = document.createElement('aside');
    banner.className = 'demo-banner';
    banner.setAttribute('role', 'note');
    banner.innerHTML = '<span data-i18n="demo.notice"></span><button type="button" data-i18n-attr="aria-label:demo.dismiss" aria-label="Dismiss notice">×</button>';
    banner.querySelector('button').addEventListener('click', () => {
      try { sessionStorage.setItem('ragify-demo-dismissed', '1'); } catch { /* storage unavailable */ }
      banner.remove();
    });
    document.body.prepend(banner);
    applyI18n(banner);
  }).catch(() => {});
}
