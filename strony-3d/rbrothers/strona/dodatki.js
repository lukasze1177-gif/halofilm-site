// Dwa dodatki do strony z Lovable: przycisk DOMY POD KLUCZ w menu i scena 3D w zakładce Tarasy.
const B = document.currentScript.dataset.b || '', DOMY = document.currentScript.dataset.domy || '/domy-pod-klucz/';
// Czat z Lovable wymaga ich serwera, więc jego przycisk otwiera formularz.
addEventListener('click', e => { if (e.target.closest?.('button[aria-label*="pomocnika"]')) { e.stopPropagation(); e.preventDefault(); location.href = B + '/kontakt/#formularz'; } }, true);
addEventListener('load', () => setTimeout(() => {
  const dodaj = () => {
    for (const nav of document.querySelectorAll('nav.premium-nav, #mobile-navigation')) {
      if (nav.querySelector('.domy-btn')) continue;
      const cel = nav.id === 'mobile-navigation' ? nav.querySelector('div') || nav : nav;
      const a = document.createElement('a');
      a.className = 'domy-btn'; a.href = DOMY; a.textContent = 'Domy pod klucz';
      cel.prepend(a);
    }
    // Powrót do HaloFilm: tylko w kopii pokazowej na halofilmpolska.pl, nigdy na rbrothers.pl.
    const logo = B.startsWith('/strony-3d/') && document.querySelector('header.premium-header > div > a');
    if (logo && !document.querySelector('.hf-wroc')) {
      const w = document.createElement('a');
      w.className = 'hf-wroc'; w.href = '/strony-3d/'; w.setAttribute('aria-label', 'Wróć do strony HaloFilm');
      w.innerHTML = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M15 10H5M9 6l-4 4 4 4"/></svg>HaloFilm';
      logo.after(w);
    }
    if (location.pathname.replace(/\/$/, '') !== B + '/oferta') return;
    const b = document.querySelector('main section .max-w-7xl');
    if (!b || b.querySelector('taras-3d')) return;
    if (!document.querySelector('script[src$="/taras-3d.js"]')) { const s = document.createElement('script'); s.src = B + '/taras-3d.js'; document.head.append(s); }
    b.classList.add('t3g');
    const e = document.createElement('taras-3d');
    e.innerHTML = '<img slot="kadr" src="' + B + '/taras-3d.jpg" alt="Wizualizacja: dom z oświetlonym drewnianym tarasem o zmierzchu">';
    b.append(e);
  };
  dodaj(); setInterval(dodaj, 250);
}, 600));
