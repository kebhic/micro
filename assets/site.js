(function () {
  'use strict';
  var m = document.querySelector('.menu'), n = document.querySelector('.tete nav');
  if (m) m.onclick = function () { var o = n.classList.toggle('ouvert'); m.setAttribute('aria-expanded', o); };
  function plat(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, ' ').replace(/œ/g, 'oe'); }

  /* catalogue */
  var cat = document.getElementById('catalogue');
  if (cat) {
    var f = { s: '', d: '' };
    document.querySelectorAll('.filtres button').forEach(function (b) {
      b.onclick = function () { f[b.dataset.k] = b.dataset.v; document.querySelectorAll('.filtres button[data-k="' + b.dataset.k + '"]').forEach(function (c) { c.setAttribute('aria-pressed', c === b); });
        cat.querySelectorAll('tbody tr').forEach(function (t) { t.hidden = (f.s && t.dataset.s !== f.s) || (f.d && t.dataset.d !== f.d); }); };
    });
  }

  /* carte des dépendances */
  var ca = document.querySelector('.carte');
  if (ca) {
    var V = JSON.parse(document.getElementById('volumes').textContent), lec = document.querySelector('.lecture'), init = lec.innerHTML, actif = null;
    function tous(c, k, s) { (V[c][k] || []).forEach(function (d) { if (!s[d]) { s[d] = 1; tous(d, k, s); } }); return s; }
    function noms(o) { return Object.keys(o).sort().map(function (c) { return c; }).join(', '); }
    ca.querySelectorAll('button').forEach(function (b) {
      b.onclick = function () {
        var c = b.dataset.c; ca.querySelectorAll('button').forEach(function (x) { x.classList.remove('moi', 'av', 'ap'); });
        if (actif === c) { actif = null; ca.classList.remove('actif'); lec.innerHTML = init; return; }
        actif = c; ca.classList.add('actif'); var av = tous(c, 'pre', {}), ap = tous(c, 'ali', {}); b.classList.add('moi');
        ca.querySelectorAll('button').forEach(function (x) { if (av[x.dataset.c]) x.classList.add('av'); if (ap[x.dataset.c]) x.classList.add('ap'); });
        lec.innerHTML = '<p><b class="ui"></b><br><span></span></p>'; lec.querySelector('b').textContent = c + '. ' + V[c].titre;
        lec.querySelector('span').innerHTML = 'À lire avant : ' + (noms(av) || 'rien') + '. Ouvre ensuite : ' + (noms(ap) || 'aucun autre volume') + '. <a href="' + V[c].url + '">Voir la fiche</a>';
      };
    });
  }

  /* énoncés */
  var ch = document.getElementById('q');
  if (ch) {
    var res = document.querySelector('.res'), cpt = document.querySelector('.compte'), D = [], g = '', lim = 60;
    var u = new URLSearchParams(location.search); ch.value = u.get('q') || '';
    var N = { def: 'Définition', thm: 'Théorème', prp: 'Proposition', lem: 'Lemme', cor: 'Corollaire', exm: 'Exemple', exr: 'Exercice' };
    function maj() {
      var q = plat(ch.value).split(/\s+/).filter(Boolean), R = D.filter(function (e) { return (!g || (g === 'thm' ? /thm|prp|lem|cor/.test(e.g) : e.g === g)) && q.every(function (m) { return e.p.indexOf(m) >= 0; }); });
      cpt.textContent = R.length.toLocaleString('fr-FR') + (R.length > 1 ? ' énoncés' : ' énoncé'); res.textContent = '';
      R.slice(0, lim).forEach(function (e) { var li = document.createElement('li'); li.innerHTML = '<span class="g"></span><a></a><span class="v"></span>'; li.children[0].textContent = N[e.g] + ' ' + e.n; li.children[0].className = 'g ' + e.g; li.children[1].textContent = e.t; li.children[1].href = e.u; li.children[2].textContent = e.v + ', ' + e.c; res.appendChild(li); });
      document.getElementById('plus').hidden = R.length <= lim;
      if (!R.length) { var li = document.createElement('li'); li.innerHTML = '<span class="rien">Aucun énoncé ne contient tous ces mots. Essayez un seul mot, ou un autre type.</span>'; res.appendChild(li); }
    }
    fetch('donnees/enonces.json').then(function (r) { return r.json(); }).then(function (j) { D = j; D.forEach(function (e) { e.p = plat(e.t + ' ' + (e.x || '') + ' ' + e.c + ' ' + e.v + ' ' + N[e.g] + ' ' + e.n); }); maj(); }).catch(function () { cpt.textContent = 'La liste n\'a pas pu être chargée. Rechargez la page.'; });
    ch.addEventListener('input', function () { lim = 60; maj(); }); document.getElementById('plus').onclick = function () { lim += 120; maj(); };
    document.querySelectorAll('.filtres button').forEach(function (b) { b.onclick = function () { g = b.dataset.v; lim = 60; document.querySelectorAll('.filtres button').forEach(function (c) { c.setAttribute('aria-pressed', c === b); }); maj(); }; });
  }

  /* bibliographie */
  var fb = document.getElementById('fbib');
  if (fb) fb.addEventListener('input', function () { var q = plat(fb.value).split(/\s+/); document.querySelectorAll('.csl-entry').forEach(function (e) { var t = plat(e.textContent); e.hidden = !q.every(function (m) { return t.indexOf(m) >= 0; }); }); });
})();
