/* Laboratoire : six modèles manipulables. Aucun outil externe. */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var C = { encre: '#16202a', doux: '#4a5a68', trait: '#ccd6d9', A: '#0b5563', B: '#b3263a', K: '#e0a100' };
  function el(n, a, p, t) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; if (p) p.appendChild(e); return e; }
  function nb(x, d) { if (Math.abs(x) < 1e-9) x = 0; return x.toLocaleString('fr-FR', { minimumFractionDigits: 0, maximumFractionDigits: d == null ? 2 : d }); }
  function $(s, r) { return (r || document).querySelector(s); }

  // Repère : x de 0 à X, y de 0 à Y
  function Plan(svg, X, Y, nx, ny, opt) {
    opt = opt || {}; var W = 640, H = opt.H || 470, g = 56, b = 46, d = 18, h = 26;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.textContent = '';
    var P = { svg: svg, x: function (v) { return g + v / X * (W - g - d); }, y: function (v) { return H - b - v / Y * (H - b - h); }, ix: function (p) { return (p - g) / (W - g - d) * X; }, iy: function (p) { return (H - b - p) / (H - b - h) * Y; }, X: X, Y: Y };
    var id = 'c' + Math.random().toString(36).slice(2); var df = el('defs', {}, svg), cp = el('clipPath', { id: id }, df); el('rect', { x: g, y: h, width: W - g - d, height: H - b - h }, cp);
    el('line', { x1: g, y1: H - b, x2: W - d, y2: H - b, stroke: C.encre, 'stroke-width': 1.6 }, svg); el('line', { x1: g, y1: H - b, x2: g, y2: h, stroke: C.encre, 'stroke-width': 1.6 }, svg);
    el('text', { x: W - d, y: H - 8, 'text-anchor': 'end', 'font-size': 14, fill: C.encre }, svg, nx); el('text', { x: g - 6, y: 16, 'font-size': 14, fill: C.encre }, svg, ny);
    (opt.gx || []).forEach(function (v) { el('text', { x: P.x(v), y: H - b + 18, 'text-anchor': 'middle', 'font-size': 12.5, fill: C.doux }, svg, nb(v)); el('line', { x1: P.x(v), x2: P.x(v), y1: H - b, y2: H - b + 4, stroke: C.encre }, svg); });
    (opt.gy || []).forEach(function (v) { el('text', { x: g - 9, y: P.y(v) + 4, 'text-anchor': 'end', 'font-size': 12.5, fill: C.doux }, svg, nb(v)); el('line', { x1: g - 4, x2: g, y1: P.y(v), y2: P.y(v), stroke: C.encre }, svg); });
    P.z = el('g', { 'clip-path': 'url(#' + id + ')' }, svg); P.o = el('g', {}, svg);
    P.vider = function () { P.z.textContent = ''; P.o.textContent = ''; };
    P.ligne = function (L, c, e, a) { a = a || {}; a.d = 'M' + L.map(function (p) { return P.x(p[0]).toFixed(1) + ' ' + P.y(p[1]).toFixed(1); }).join('L') + (a.ferme ? 'Z' : ''); delete a.ferme; a.fill = a.fill || 'none'; a.stroke = c; a['stroke-width'] = e || 2.6; a['stroke-linejoin'] = 'round'; return el('path', a, P.z); };
    P.courbe = function (f, x0, x1, c, e, a) { var L = []; for (var i = 0; i <= 160; i++) { var x = x0 + (x1 - x0) * i / 160, y = f(x); if (isFinite(y)) L.push([x, Math.min(y, Y * 3)]); } return P.ligne(L, c, e, a); };
    P.tiret = function (x, y) { P.ligne([[x, 0], [x, y], [0, y]], C.doux, 1.2, { 'stroke-dasharray': '5 4' }); };
    P.point = function (x, y, c, r, cl) { return el('circle', { cx: P.x(x), cy: P.y(y), r: r || 6, fill: c, stroke: '#fff', 'stroke-width': 1.6, 'class': cl || '' }, P.o); };
    P.mot = function (x, y, t, c, a) { a = a || {}; return el('text', { x: P.x(x) + (a.dx || 0), y: P.y(y) + (a.dy || 0), 'text-anchor': a.anc || 'start', 'font-size': a.t || 14.5, 'font-weight': 620, fill: c || C.encre, stroke: '#fff', 'stroke-width': 4, 'paint-order': 'stroke' }, P.o, t); };
    return P;
  }
  function reglages(zone, defs, maj) {
    var v = {};
    defs.forEach(function (d) {
      var l = document.createElement('label'); l.innerHTML = '<span></span><output></output><input type="range">'; l.firstChild.textContent = d[1];
      var i = $('input', l); i.min = d[2]; i.max = d[3]; i.step = d[4]; i.value = d[5]; v[d[0]] = d[5]; $('output', l).textContent = nb(d[5]) + (d[6] || '');
      i.addEventListener('input', function () { v[d[0]] = +i.value; $('output', l).textContent = nb(v[d[0]]) + (d[6] || ''); maj(v); }); zone.appendChild(l);
    });
    return v;
  }
  function mesures(zone, L) { zone.innerHTML = L.map(function (m) { return '<dt>' + m[0] + '</dt><dd>' + m[1] + '</dd>'; }).join(''); }
  function glisser(svg, cb) {
    var on = false;
    function pos(e) { var r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal; cb((e.clientX - r.left) / r.width * vb.width, (e.clientY - r.top) / r.height * vb.height); }
    svg.addEventListener('pointerdown', function (e) { on = true; svg.setPointerCapture(e.pointerId); pos(e); }); svg.addEventListener('pointermove', function (e) { if (on) pos(e); }); svg.addEventListener('pointerup', function () { on = false; }); svg.addEventListener('pointercancel', function () { on = false; });
  }

  var M = {};

  /* 1. Offre, demande et taxe : le marché du pain de Microéconomie 1 */
  M.marche = function (r) {
    var P = Plan($('svg.plan', r), 120, 62, 'quantité q', 'prix p', { gx: [0, 30, 60, 90, 120], gy: [0, 10, 20, 30, 40, 50, 60] });
    function maj(v) {
      P.vider(); var a = v.a, t = v.t, D = function (q) { return (a - q) / 2; }, S = function (q) { return (q + 30) / 3; };
      var q0 = Math.max(0, (3 * a - 60) / 5), q1 = Math.max(0, (3 * a - 60 - 6 * t) / 5), pc = D(q1), pv = pc - t, p0 = D(q0);
      if (t > 0 && q1 < q0) { P.ligne([[q1, pc], [q0, p0], [q1, S(q1)]], 'none', 0, { fill: C.K, 'fill-opacity': .55, ferme: 1 }); if (q1 > 0) P.ligne([[0, pc], [q1, pc], [q1, pv], [0, pv]], 'none', 0, { fill: C.doux, 'fill-opacity': .16, ferme: 1 }); }
      P.courbe(D, 0, a, C.A, 3); P.courbe(S, 0, 120, C.B, 3); if (t > 0) P.courbe(function (q) { return S(q) + t; }, 0, 120, C.B, 1.6, { 'stroke-dasharray': '7 5' });
      P.mot(Math.min(a * .82, 104), D(Math.min(a * .82, 104)), 'demande', C.A, { dy: -10, dx: 4 }); P.mot(104, S(104), 'offre', C.B, { dy: 20 });
      P.tiret(q1, pc); if (t > 0) P.tiret(q1, pv); P.point(q0, p0, C.K, 6.5); if (t > 0) { P.point(q1, pc, C.A); P.point(q1, pv, C.B); }
      var perte = t * (q0 - q1) / 2, sc = q1 * (a / 2 - pc) / 2, sp = q1 * (pv - 10) / 2;
      mesures($('.mes', r), [['Quantité échangée', nb(q1)], ['Prix payé', nb(pc)], ['Prix reçu', nb(pv)], ['Surplus des acheteurs', nb(sc, 1)], ['Surplus des vendeurs', nb(sp, 1)], ['Recette de la taxe', nb(t * q1, 1)], ['Perte sèche', nb(perte, 1)]]);
    }
    maj(reglages($('.curseurs', r), [['a', 'Niveau de la demande', 80, 150, 5, 120], ['t', 'Taxe par unité', 0, 25, 1, 10]], maj));
  };

  /* 2. Boîte d'Edgeworth */
  function edgeworth(svg, opt) {
    var X = 10, Y = 10, al = .62, be = .36, W = 620, H = 500, g = 40, d = 40, h = 36, b = 36, w = { x: 7.6, y: 2.2 };
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    function px(x) { return g + x / X * (W - g - d); } function py(y) { return H - b - y / Y * (H - b - h); }
    function chemin(L) { return 'M' + L.map(function (p) { return px(p[0]).toFixed(1) + ' ' + py(p[1]).toFixed(1); }).join('L'); }
    var et = { al: al, be: be };
    function contrat(x) { var k = et.al / (1 - et.al), l = et.be / (1 - et.be); return l * Y * x / (k * (X - x) + l * x); }
    function dess() {
      al = et.al; be = et.be; svg.textContent = '';
      var id = 'e' + Math.random().toString(36).slice(2), cp = el('clipPath', { id: id }, el('defs', {}, svg)); el('rect', { x: g, y: h, width: W - g - d, height: H - b - h }, cp);
      el('rect', { x: g, y: h, width: W - g - d, height: H - b - h, fill: '#fff' }, svg);
      var z = el('g', { 'clip-path': 'url(#' + id + ')' }, svg), i, x;
      var uA = Math.pow(w.x, al) * Math.pow(w.y, 1 - al), uB = Math.pow(X - w.x, be) * Math.pow(Y - w.y, 1 - be);
      function iA(x, u) { return Math.pow(u / Math.pow(x, al), 1 / (1 - al)); } function iB(x, u) { return Y - Math.pow(u / Math.pow(X - x, be), 1 / (1 - be)); }
      [.55, .78, 1.3, 1.65].forEach(function (k) { var L = [], N = []; for (i = 1; i < 200; i++) { x = X * i / 200; L.push([x, Math.min(iA(x, uA * k), 30)]); N.push([x, Math.max(iB(x, uB * k), -20)]); } el('path', { d: chemin(L), fill: 'none', stroke: C.A, 'stroke-width': 1, opacity: .28 }, z); el('path', { d: chemin(N), fill: 'none', stroke: C.B, 'stroke-width': 1, opacity: .28 }, z); });
      var hA = [], hB = [], len1 = [], len2 = [];
      for (i = 1; i < 400; i++) { x = X * i / 400; var a = iA(x, uA), c = iB(x, uB); hA.push([x, Math.min(a, 30)]); hB.push([x, Math.max(c, -20)]); if (c >= a) { len1.push([x, a]); len2.unshift([x, c]); } }
      if (len1.length > 2) el('path', { d: chemin(len1.concat(len2)) + 'Z', fill: C.K, 'fill-opacity': .3 }, z);
      var K = []; for (i = 0; i <= 120; i++) { x = X * i / 120; K.push([x, contrat(x)]); } el('path', { d: chemin(K), fill: 'none', stroke: C.K, 'stroke-width': 4 }, z);
      el('path', { d: chemin(hA), fill: 'none', stroke: C.A, 'stroke-width': 3 }, z); el('path', { d: chemin(hB), fill: 'none', stroke: C.B, 'stroke-width': 3 }, z);
      var p = (al * w.y + be * (Y - w.y)) / (X - al * w.x - be * (X - w.x)), ex = al * (p * w.x + w.y) / p, ey = (1 - al) * (p * w.x + w.y);
      el('path', { d: chemin([[-2, w.y + p * (w.x + 2)], [12, w.y - p * (12 - w.x)]]), stroke: C.encre, 'stroke-width': 1.6, 'stroke-dasharray': '7 5', fill: 'none' }, z);
      el('rect', { x: g, y: h, width: W - g - d, height: H - b - h, fill: 'none', stroke: C.encre, 'stroke-width': 2.4 }, svg);
      el('circle', { cx: px(ex), cy: py(ey), r: 7.5, fill: C.K, stroke: C.encre, 'stroke-width': 2 }, svg);
      el('circle', { cx: px(w.x), cy: py(w.y), r: 22, fill: 'transparent', 'class': 'poignee' }, svg); el('circle', { cx: px(w.x), cy: py(w.y), r: 9, fill: C.encre, stroke: '#fff', 'stroke-width': 2, 'class': 'poignee' }, svg);
      function t(x, y, s, c, a) { el('text', { x: x, y: y, 'font-size': 15.5, 'font-weight': 660, fill: c, 'text-anchor': a || 'start', 'paint-order': 'stroke', stroke: '#fff', 'stroke-width': 4 }, svg, s); }
      t(g, H - 10, 'Agent A', C.A); t(W - d, 22, 'Agent B', C.B, 'end'); t(W - d, H - 10, 'bien 1', C.doux, 'end'); t(g, 22, 'bien 2', C.doux);
      t(px(ex) - 12, py(ey) - 14, 'équilibre', C.encre, 'end'); t(px(w.x) + (w.x > 7.5 ? -14 : 14), py(w.y) + (w.y < 1.2 ? -16 : 24), 'dotations', C.encre, w.x > 7.5 ? 'end' : 'start');
      if (opt && opt.maj) opt.maj({ p: p, ex: ex, ey: ey, uA0: uA, uB0: uB, uA1: Math.pow(ex, al) * Math.pow(ey, 1 - al), uB1: Math.pow(X - ex, be) * Math.pow(Y - ey, 1 - be), w: w });
    }
    glisser(svg, function (a, c) { w.x = Math.max(.4, Math.min(9.6, (a - g) / (W - g - d) * X)); w.y = Math.max(.4, Math.min(9.6, (H - b - c) / (H - b - h) * Y)); dess(); });
    svg.setAttribute('tabindex', '0'); svg.addEventListener('keydown', function (e) { var k = { ArrowLeft: [-.2, 0], ArrowRight: [.2, 0], ArrowUp: [0, .2], ArrowDown: [0, -.2] }[e.key]; if (!k) return; e.preventDefault(); w.x = Math.max(.4, Math.min(9.6, w.x + k[0])); w.y = Math.max(.4, Math.min(9.6, w.y + k[1])); dess(); });
    dess(); return { et: et, dess: dess };
  }
  M.edgeworth = function (r) {
    var m = $('.mes', r), z = edgeworth($('svg.plan', r), { maj: function (s) { mesures(m, [['Prix du bien 1, en bien 2', nb(s.p)], ['A consomme', nb(s.ex) + ' ; ' + nb(s.ey)], ['B consomme', nb(10 - s.ex) + ' ; ' + nb(10 - s.ey)], ['Gain d\'utilité de A', '+' + nb((s.uA1 / s.uA0 - 1) * 100, 1) + ' %'], ['Gain d\'utilité de B', '+' + nb((s.uB1 / s.uB0 - 1) * 100, 1) + ' %']]); } });
    reglages($('.curseurs', r), [['al', 'Goût de A pour le bien 1', .15, .85, .01, .62], ['be', 'Goût de B pour le bien 1', .15, .85, .01, .36]], function (v) { z.et.al = v.al; z.et.be = v.be; z.dess(); });
  };

  /* 3. Choix du consommateur et décomposition de Slutsky */
  M.choix = function (r) {
    var P = Plan($('svg.plan', r), 62, 32, 'bien 1', 'bien 2', { gx: [0, 10, 20, 30, 40, 50, 60], gy: [0, 10, 20, 30] });
    function maj(v) {
      P.vider(); var R = v.R, p1 = v.p1, p2 = 60, p0 = 30, x0 = R / 2 / p0, y0 = R / 2 / p2, x1 = R / 2 / p1, y1 = y0, Rs = p1 * x0 + p2 * y0, xs = Rs / 2 / p1, ys = Rs / 2 / p2;
      function bud(R, p, c, a) { P.ligne([[0, R / p2], [R / p, 0]], c, 2.4, a); } function ind(u, c, e) { P.courbe(function (x) { return u / x; }, .5, 62, c, e || 2.4); }
      bud(R, p0, C.doux); ind(x0 * y0, C.doux, 1.8); if (p1 !== p0) { bud(Rs, p1, C.K, { 'stroke-dasharray': '7 5' }); bud(R, p1, C.A); ind(x1 * y1, C.A); ind(xs * ys, C.K, 1.8); }
      P.tiret(x0, y0); P.point(x0, y0, C.doux, 6.5); P.mot(x0, y0, 'avant', C.doux, { dx: 9, dy: -9 });
      if (p1 !== p0) { P.point(xs, ys, C.K, 6.5); P.point(x1, y1, C.A, 6.5); P.mot(x1, y1, 'après', C.A, { dx: 9, dy: -9 }); }
      mesures($('.mes', r), [['Panier de départ', nb(x0) + ' ; ' + nb(y0)], ['Nouveau panier', nb(x1) + ' ; ' + nb(y1)], ['Effet de substitution', nb(xs - x0)], ['Effet de revenu', nb(x1 - xs)], ['Effet total sur le bien 1', nb(x1 - x0)]]);
    }
    maj(reglages($('.curseurs', r), [['p1', 'Nouveau prix du bien 1 (il valait 30)', 15, 60, 1, 20], ['R', 'Revenu', 800, 1600, 50, 1200]], maj));
  };

  /* 4. Monopole */
  M.monopole = function (r) {
    var P = Plan($('svg.plan', r), 125, 64, 'quantité q', 'prix, coût', { gx: [0, 30, 60, 90, 120], gy: [0, 10, 20, 30, 40, 50, 60] });
    function maj(v) {
      P.vider(); var a = v.a, c0 = v.c, D = function (q) { return a - q / 2; }, Rm = function (q) { return a - q; }, Cm = function (q) { return c0 + q / 3; };
      var qm = (a - c0) * 3 / 4, qc = (a - c0) * 6 / 5, pm = D(qm), pc = D(qc);
      P.ligne([[qm, pm], [qc, pc], [qm, Cm(qm)]], 'none', 0, { fill: C.K, 'fill-opacity': .6, ferme: 1 }); P.ligne([[0, pm], [qm, pm], [qm, Cm(qm)], [0, c0]], 'none', 0, { fill: C.A, 'fill-opacity': .1, ferme: 1 });
      P.courbe(D, 0, 2 * a, C.A, 3); P.courbe(Rm, 0, a, C.A, 1.8, { 'stroke-dasharray': '7 5' }); P.courbe(Cm, 0, 125, C.B, 3);
      P.mot(2 * a * .8 > 118 ? 92 : 2 * a * .8, D(Math.min(2 * a * .8, 92)), 'demande', C.A, { dy: -10 }); P.mot(a * .8, Rm(a * .8), 'recette marginale', C.A, { dx: -8, dy: 4, anc: 'end', t: 13 }); P.mot(98, Cm(98), 'coût marginal', C.B, { dy: 24, anc: 'middle' });
      P.tiret(qm, pm); P.point(qm, pm, C.A, 6.5); P.point(qc, pc, C.K, 6.5); P.point(qm, Cm(qm), C.B, 4.5);
      mesures($('.mes', r), [['Quantité du monopole', nb(qm)], ['Prix du monopole', nb(pm)], ['Quantité concurrentielle', nb(qc)], ['Prix concurrentiel', nb(pc)], ['Taux de marge (Lerner)', nb((pm - Cm(qm)) / pm * 100, 1) + ' %'], ['Perte sèche', nb((qc - qm) * (pm - Cm(qm)) / 2, 1)]]);
    }
    maj(reglages($('.curseurs', r), [['a', 'Prix que paie le premier acheteur', 45, 62, 1, 60], ['c', 'Coût marginal de départ', 0, 25, 1, 10]], maj));
  };

  /* 5. Tâtonnement : trouver un prix sans connaître les coûts */
  M.tatonnement = function (r) {
    var P = Plan($('svg.plan', r), 20, 42, 'étape', 'prix d\'une tonne', { gx: [0, 5, 10, 15, 20], gy: [0, 10, 20, 30, 40] }), L = [0], tm = null, v;
    function rej(l) { return [Math.max(0, 60 - 1.5 * l), Math.max(0, 60 - 3 * l)]; }
    function exact(c) { var l = (120 - c) / 4.5; return l <= 20 ? l : (60 - c) / 1.5; }
    function dess() {
      P.vider(); var e = exact(v.c); P.ligne([[0, e], [20, e]], C.doux, 1.4, { 'stroke-dasharray': '6 5' }); P.mot(20, e, 'prix exact : ' + nb(e), C.doux, { anc: 'end', dy: -9 });
      if (L.length > 1) P.ligne(L.map(function (l, i) { return [i, l]; }), C.A, 2.8); L.forEach(function (l, i) { P.point(i, Math.min(l, 42), i === L.length - 1 ? C.B : C.A, i === L.length - 1 ? 7 : 4.5); });
      var l = L[L.length - 1], x = rej(l), s = x[0] + x[1];
      mesures($('.mes', r), [['Étape', L.length - 1], ['Prix affiché', nb(l)], ['Rejets de la première', nb(x[0]) + ' t'], ['Rejets de la seconde', nb(x[1]) + ' t'], ['Total, pour un plafond de ' + nb(v.c), nb(s) + ' t'], ['Le prix va donc', Math.abs(s - v.c) < .01 ? 'rester' : s > v.c ? 'monter' : 'baisser']]);
      $('.pas', r).disabled = L.length > 20;
    }
    function pas() { if (L.length > 20) { stop(); return; } var l = L[L.length - 1], x = rej(l); L.push(Math.max(0, l + v.s * (x[0] + x[1] - v.c))); dess(); }
    function stop() { clearInterval(tm); tm = null; $('.jouer', r).textContent = 'Lancer'; }
    v = reglages($('.curseurs', r), [['s', 'Pas : hausse du prix par tonne en trop', .05, .5, .05, .1], ['c', 'Plafond total de rejets', 30, 100, 5, 60, ' t']], function () { stop(); L = [0]; dess(); });
    $('.pas', r).onclick = pas; $('.zero', r).onclick = function () { stop(); L = [0]; dess(); };
    $('.jouer', r).onclick = function () { if (tm) return stop(); if (L.length > 20) L = [0]; this.textContent = 'Arrêter'; tm = setInterval(function () { pas(); if (L.length > 20) stop(); }, 550); }; dess();
  };

  /* 6. Simplexe pas à pas sur l'atelier */
  M.simplexe = function (r) {
    var P, T, B, N = ['q₁', 'q₂', 's₁', 's₂'], chem, v;
    function debut() { T = [[2, 1, 1, 0, v.h], [1, 2, 0, 1, v.w], [-v.c1, -v.c2, 0, 0, 0]]; B = [2, 3]; chem = [[0, 0]]; }
    function pivot() { var z = T[2], k = 0; for (var j = 1; j < 4; j++) if (z[j] < z[k] - 1e-9) k = j; if (z[k] > -1e-9) return null; var b = Infinity, l = -1; [0, 1].forEach(function (i) { if (T[i][k] > 1e-9 && T[i][4] / T[i][k] < b - 1e-9) { b = T[i][4] / T[i][k]; l = i; } }); return [l, k]; }
    function sol() { var x = [0, 0, 0, 0]; B.forEach(function (b, i) { x[b] = T[i][4]; }); return x; }
    function dess() {
      var M1 = Math.max(v.h / 2, v.w) * 1.05, M2 = Math.max(v.h, v.w / 2) * 1.05; M1 = Math.min(M1, 125); M2 = Math.min(M2, 125);
      P = Plan($('svg.plan', r), M1, M2, 'produit 1', 'produit 2', { gx: [0, 25, 50, 75, 100].filter(function (x) { return x <= M1; }), gy: [0, 25, 50, 75, 100].filter(function (x) { return x <= M2; }), H: 430 });
      var pts = [[0, 0]], a = Math.min(v.h / 2, v.w), b = Math.min(v.h, v.w / 2), ix = (2 * v.h - v.w) / 3, iy = (2 * v.w - v.h) / 3; pts.push([a, 0]); if (ix > 0 && iy > 0) pts.push([ix, iy]); pts.push([0, b]);
      P.ligne(pts, C.A, 2, { fill: C.A, 'fill-opacity': .1, ferme: 1 }); P.courbe(function (x) { return v.h - 2 * x; }, 0, v.h / 2, C.A, 1.3, { 'stroke-dasharray': '6 5' }); P.courbe(function (x) { return (v.w - x) / 2; }, 0, Math.min(v.w, M1), C.B, 1.3, { 'stroke-dasharray': '6 5' });
      var x = sol(), val = T[2][4]; if (val > 0) P.courbe(function (q) { return (val - v.c1 * q) / v.c2; }, 0, M1, C.K, 2);
      if (chem.length > 1) P.ligne(chem, C.encre, 3.4); pts.forEach(function (p) { P.point(p[0], p[1], C.A, 4.5); }); P.point(x[0], x[1], C.B, 8);
      var p = pivot(), f = !p;
      mesures($('.mes', r), [['Programme', nb(x[0]) + ' ; ' + nb(x[1])], ['Marge', nb(val)], ['Prix d\'une heure de machine', nb(T[2][2])], ['Prix d\'une heure de travail', nb(T[2][3])]]);
      $('.dit', r).textContent = f ? 'Plus aucun écart négatif : ce programme est le meilleur, et les deux prix en sont la preuve.' : N[p[1]] + ' entre, car son écart est le plus négatif ; ' + N[B[p[0]]] + ' sort, première variable à s\'annuler.';
      $('.tab', r).innerHTML = '<tr><th>Base</th>' + N.map(function (n) { return '<th>' + n + '</th>'; }).join('') + '<th>Niveau</th></tr>' + T.map(function (L, i) { return '<tr><td>' + (i < 2 ? N[B[i]] : 'écarts') + '</td>' + L.map(function (y, j) { return '<td' + (p && p[0] === i && p[1] === j ? ' class="piv"' : '') + '>' + nb(y) + '</td>'; }).join('') + '</tr>'; }).join('');
      $('.pas', r).disabled = f;
    }
    v = reglages($('.curseurs', r), [['h', 'Heures de machine', 30, 200, 5, 100], ['w', 'Heures de travail', 30, 200, 5, 110], ['c1', 'Marge du produit 1', 1, 10, .5, 5], ['c2', 'Marge du produit 2', 1, 10, .5, 4]], function () { debut(); dess(); });
    $('.pas', r).onclick = function () { var p = pivot(); if (!p) return; var l = p[0], k = p[1], d = T[l][k]; T[l] = T[l].map(function (y) { return y / d; }); T = T.map(function (L, i) { var f = L[k]; return i === l ? L : L.map(function (y, j) { return y - f * T[l][j]; }); }); B[l] = k; var x = sol(); chem.push([x[0], x[1]]); dess(); };
    $('.zero', r).onclick = function () { debut(); dess(); }; debut(); dess();
  };

  document.querySelectorAll('[data-labo]').forEach(function (r) { M[r.dataset.labo](r); });
  var a = document.getElementById('boite-accueil'); if (a) edgeworth(a);
  var pj = document.querySelector('.projeter'); if (pj) pj.onclick = function () { var on = document.body.classList.toggle('projection'); pj.textContent = on ? 'Quitter la projection' : 'Projeter en classe'; if (on && document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().catch(function () {}); else if (document.fullscreenElement) document.exitFullscreen(); };
})();
