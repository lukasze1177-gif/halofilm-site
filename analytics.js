// HaloFilm: zdarzenie wejscia z linku w wiadomosci (?firma=nazwa)
(function () {
  try {
    var firma = new URLSearchParams(window.location.search).get('firma');
    if (!firma) return;
    firma = firma.trim().slice(0, 100);
    if (!firma) return;
    var wyslano = false;
    function wyslij() {
      if (wyslano) return;
      if (window.umami && typeof window.umami.track === 'function') {
        wyslano = true;
        window.umami.track('wejscie_z_maila', { firma: firma, strona: window.location.pathname });
      }
    }
    wyslij();
    if (!wyslano) {
      var proby = 0;
      var timer = setInterval(function () {
        proby++;
        wyslij();
        if (wyslano || proby > 50) clearInterval(timer);
      }, 200);
      window.addEventListener('load', wyslij);
    }
  } catch (e) {}
})();
