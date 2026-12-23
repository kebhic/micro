// Une formule en ligne plus large que l'écran défile dans son propre cadre.
(function () {
  function regler() {
    document.querySelectorAll('.math.inline mjx-container').forEach(function (m) {
      m.classList.remove('longue');
      var bloc = m.closest('p,li,td,dd,figcaption,div');
      if (bloc && (m.getBoundingClientRect().width > bloc.getBoundingClientRect().width || m.getBoundingClientRect().right > document.documentElement.clientWidth)) m.classList.add('longue');
    });
  }
  window.addEventListener('load', function () {
    var pret = window.MathJax && MathJax.startup && MathJax.startup.promise;
    (pret || Promise.resolve()).then(function () { setTimeout(regler, 50); });
  });
  var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(regler, 200); });
})();
