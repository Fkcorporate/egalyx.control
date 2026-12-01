/* egalyx-veille.js — « Interface Veille » (egalyx/apparence.py) : repère l'en-tête de chaque page pour
   lui donner la présentation du module Veille (titre sobre sur les listes, bandeau marine liseré or sur
   les fiches), puis vérifie la lisibilité des textes (clair et sombre). Ne modifie aucune donnée. */
(function () {
  'use strict';
  var html = document.documentElement;
  if (!html.classList.contains('ui-v')) return;

  var EXCLUS = '.card, .fk-card, .pg-carte, .modal, table, .dropdown-menu, .offcanvas, .sidebar, nav.navbar, .toast, form .form-label';

  function estDetail() { return html.classList.contains('ui-v-detail'); }
  // module Audit : bandeau bleu en haut de toutes les pages (tableaux de bord, programme, listes), pas seulement des fiches
  function avecBandeau() { return estDetail() || html.classList.contains('ui-v-m-audit'); }

  /* ---------------------------------------------------------- en-tête de page */
  function trouverEntete(main) {
    var connu = main.querySelector('.page-header, .page-header-modern, .pg-entete, .header-section, .page-title-section, .au-tete');
    if (connu && !connu.closest(EXCLUS) && haut(connu, main) < 420) return connu;
    var titres = main.querySelectorAll('h1, h2, h3, h4, .h1, .h2, .h3, .h4');
    for (var i = 0; i < titres.length; i++) {
      var t = titres[i];
      if (t.closest(EXCLUS) || !visible(t)) continue;
      if (haut(t, main) > 420) return null;            // pas d'en-tête en haut de page : on ne touche à rien
      var bloc = t, n = 0;
      while (bloc.parentElement && bloc.parentElement !== main && n < 5) {
        var p = bloc.parentElement;
        if (p.querySelector('.card, .fk-card, .pg-carte, .pg-kpis, table, form, .nav-tabs')) break;
        if (p.matches('.container, .container-fluid, .detail-container, main, .main-content, [class*="col-"]')) break;
        if (p.children.length > 4) break;
        bloc = p; n++;
      }
      return bloc;
    }
    return null;
  }
  function haut(el, main) { return el.getBoundingClientRect().top - main.getBoundingClientRect().top; }
  function visible(el) { return !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length); }

  function poserEntete() {
    var main = document.querySelector('.main-content') || document.querySelector('main');
    if (!main) return;
    var tete = trouverEntete(main);
    if (!tete || tete.classList.contains('v-tete')) return;
    tete.classList.add('v-tete', avecBandeau() ? 'v-tete-detail' : 'v-tete-liste');
    if (avecBandeau()) {
      // le fil d'Ariane placé juste au-dessus rejoint le bandeau
      var avant = tete.previousElementSibling;
      if (avant && avant.matches('nav[aria-label="breadcrumb"], .breadcrumb, nav.breadcrumb-nav') && !tete.contains(avant)) {
        tete.insertBefore(avant, tete.firstChild);
      }
    }
  }

  /* ---------------------------------------------------------- lisibilité */
  function rgb(c) {
    var m = c && c.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?/);
    return m ? [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]] : null;
  }
  function lum(c) {
    var a = [c[0], c[1], c[2]].map(function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); });
    return .2126 * a[0] + .7152 * a[1] + .0722 * a[2];
  }
  function contraste(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
  // moyenne d'un dégradé, transparence comprise (un voile à 4 % ne rend pas le fond foncé)
  function degrade(img) {
    if (!img || img.indexOf('gradient') < 0) return null;
    var m = img.match(/rgba?\([^)]+\)/g);
    if (!m || !m.length) return null;
    var t = [0, 0, 0, 0]; m.forEach(function (x) { var c = rgb(x); t[0] += c[0]; t[1] += c[1]; t[2] += c[2]; t[3] += c[3]; });
    return [t[0] / m.length, t[1] / m.length, t[2] / m.length, t[3] / m.length];
  }
  // couleur réellement vue derrière l'élément : on empile les fonds (semi-transparents compris) jusqu'au premier opaque
  function fond(el) {
    var couches = [];
    for (var e = el; e && e.nodeType === 1; e = e.parentElement) {
      var s = getComputedStyle(e), g = degrade(s.backgroundImage), c = rgb(s.backgroundColor);
      if (g && g[3] > .02) { couches.push(g); if (g[3] > .9) break; }
      if (c && c[3] > .02) { couches.push(c); if (c[3] > .9) break; }
    }
    var r = sombre() ? [11, 18, 32] : [248, 249, 253];
    for (var i = couches.length - 1; i >= 0; i--) {
      var k = couches[i], a = Math.min(1, k[3]);
      r = [k[0] * a + r[0] * (1 - a), k[1] * a + r[1] * (1 - a), k[2] * a + r[2] * (1 - a)];
    }
    return [r[0], r[1], r[2], 1];
  }
  /* mode sombre : les blocs restés blancs (styles propres à certaines pages) prennent la couleur des cartes */
  function sombre() { return html.getAttribute('data-bs-theme') === 'dark'; }
  function assombrir() {
    if (!sombre()) return;
    var main = document.querySelector('.main-content');
    if (!main) return;
    var tous = main.querySelectorAll('div, section, article, aside, header, footer, ul, li, td, th, a, button, span.input-group-text');
    var n = Math.min(tous.length, 6000);
    for (var i = 0; i < n; i++) {
      var el = tous[i];
      if (el.hasAttribute('data-v-sombre') || el.closest('.v-tete-detail, .badge, .fk-badge, .progress, .dropdown-menu, svg, canvas, .v-neutre, .modal')) continue;
      var s = getComputedStyle(el), c = rgb(s.backgroundColor);
      var estBouton = el.matches('.btn, button, a, [class*="btn"]');
      var degradeClair = false;
      if (s.backgroundImage && s.backgroundImage.indexOf('gradient') >= 0) {
        var g = degrade(s.backgroundImage);
        degradeClair = !!g && g[3] > .6 && lum(g) > .82;
        if (degradeClair) { el.style.setProperty('background-image', 'none', 'important'); c = [255, 255, 255, 1]; }
      }
      if (c && c[3] > .6 && lum(c) > .82 && (degradeClair || !s.backgroundImage || s.backgroundImage === 'none')) {
        var r = el.getBoundingClientRect();
        if (estBouton || r.width * r.height > 2500) {
          el.style.setProperty('background-color', estBouton ? '#16223a' : '#111a2e', 'important');
          el.setAttribute('data-v-sombre', '1');
        }
      }
      var b = rgb(s.borderTopColor);
      if (b && parseFloat(s.borderTopWidth) > 0 && lum(b) > .8 && !el.matches('.btn-outline-light')) {
        el.style.setProperty('border-color', '#24324d', 'important');
        el.setAttribute('data-v-sombre', '1');
      }
    }
  }
  function eclaircir() {
    document.querySelectorAll('[data-v-sombre]').forEach(function (el) {
      el.style.removeProperty('background-color'); el.style.removeProperty('background-image'); el.style.removeProperty('border-color'); el.removeAttribute('data-v-sombre');
    });
  }

  // nouvelle couleur lisible en gardant la teinte (un orange reste orange, juste plus clair ou plus foncé)
  function ajuster(c, f, seuil) {
    var vers = lum(f) < .35 ? [241, 245, 249] : [10, 22, 40];
    for (var k = .2; k < 1; k += .2) {
      var m = [c[0] + (vers[0] - c[0]) * k, c[1] + (vers[1] - c[1]) * k, c[2] + (vers[2] - c[2]) * k];
      if (contraste(m, f) >= seuil) return 'rgb(' + m.map(Math.round).join(',') + ')';
    }
    return 'rgb(' + vers.join(',') + ')';
  }
  function corriger(el, seuil) {
    if (el.closest('svg, canvas, script, style, .v-neutre, .navbar-brand-fk') || !visible(el)) return;
    var s = getComputedStyle(el);
    if (s.backgroundClip === 'text' || s.webkitBackgroundClip === 'text') return;   // texte en dégradé
    if (+s.opacity < .3) return;
    var c = rgb(s.color);
    if (!c || c[3] < .3) return;
    var f = fond(el);
    if (contraste(c, f) >= seuil) return;
    el.style.setProperty('color', ajuster(c, f, seuil + .5), 'important');
    el.style.setProperty('-webkit-text-fill-color', 'currentColor', 'important');
    el.setAttribute('data-v-lisible', '1');
  }
  function verifierLisibilite() {
    var main = document.querySelector('.main-content');
    if (!main) return;
    // parcours des textes eux-mêmes : chaque élément qui porte du texte est vérifié une fois
    var vus = new Set(), parcours = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, null), t, n = 0;
    while ((t = parcours.nextNode()) && n < 12000) {
      if (!t.textContent.trim()) continue;
      var el = t.parentElement;
      if (!el || vus.has(el)) continue;
      vus.add(el); n++;
      corriger(el, 3);
    }
    // icônes (sans texte) : seuil plus bas, les grandes icônes d'illustration des états vides sont laissées pâles
    var icones = main.querySelectorAll('i[class*="fa-"], span[class*="fa-"]');
    for (var i = 0; i < icones.length && i < 4000; i++) {
      var ic = icones[i];
      if (vus.has(ic) || ic.matches('.fa-2x, .fa-3x, .fa-4x, .fa-5x, .star-favori, [class*="empty"] *, .text-muted, .opacity-25, .opacity-50')) continue;
      corriger(ic, 2);
    }
  }
  function effacerCorrections() {
    document.querySelectorAll('[data-v-lisible]').forEach(function (el) {
      el.style.removeProperty('color'); el.style.removeProperty('-webkit-text-fill-color'); el.removeAttribute('data-v-lisible');
    });
  }

  var attentes = [];
  var themeCorrige = null;
  function passe() {
    // corrections effacées seulement si le thème a changé ; sinon on complète (pas de clignotement)
    var theme = html.getAttribute('data-bs-theme') || 'light';
    if (themeCorrige !== theme) { effacerCorrections(); eclaircir(); themeCorrige = theme; }
    assombrir();
    verifierLisibilite();
  }
  function relancer() {
    // egalyx-sombre.js retouche aussi la page après un changement de thème : on repasse derrière lui
    attentes.forEach(clearTimeout);
    attentes = [150, 700, 1600].map(function (d) { return setTimeout(passe, d); });
  }

  function demarrer() {
    poserEntete();
    assombrir();
    verifierLisibilite();
    // passage clair <-> sombre : on revérifie
    new MutationObserver(relancer).observe(html, { attributes: true, attributeFilter: ['data-bs-theme'] });
    // contenus chargés plus tard (onglets, listes filtrées, fenêtres) : revérification légère
    document.addEventListener('shown.bs.tab', relancer);
    document.addEventListener('shown.bs.modal', relancer);
    document.addEventListener('shown.bs.collapse', relancer);
    document.addEventListener('shown.bs.dropdown', relancer);
    // un clic peut afficher un panneau, une ligne, un contenu chargé : revérification juste après
    var apresClic;
    document.addEventListener('click', function () { clearTimeout(apresClic); apresClic = setTimeout(passe, 450); }, true);
    if (window.jQuery) window.jQuery(document).on('draw.dt', function () { setTimeout(passe, 50); });   // tableaux DataTables
    relancer();
    setTimeout(passe, 3500);
    window.egxVeille = { verifier: passe };
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer);
  else demarrer();
})();
