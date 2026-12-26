(function () {
  'use strict';
  var WA = '50686867580';
  var MIN_MAY = 12;
  var MIN_MAY_CLIENTE = 3;
  var KEY = 'acachete-pedido';
  var KEY_MODO = 'acachete-modo';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var col = function (n) { return '₡' + Number(n || 0).toLocaleString('en-US'); };
  var lee = function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } };
  var guarda = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  var cantidad = function (v) { v = parseInt(v, 10); return isNaN(v) || v < 1 ? 1 : Math.min(v, 999); };

  // ---------- estado ----------
  var pedido = lee(KEY, []);
  if (!Array.isArray(pedido)) pedido = [];
  var modo = lee(KEY_MODO, 'det') === 'may' ? 'may' : 'det';
  var flota = null, orden = null;
  function unidades() { return pedido.reduce(function (a, i) { return a + i.q; }, 0); }
  function guardar() { guarda(KEY, pedido); pintar(); }

  // ---------- tipo de precio ----------
  function ponerModo(m) {
    modo = m; guarda(KEY_MODO, m);
    document.documentElement.classList.toggle('modo-may', m === 'may');
    $$('[data-modo-btn]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-modo-btn') === m)); });
    pintar();
    if (orden && orden.value) ordenar();
  }
  $$('[data-modo-btn]').forEach(function (b) { b.addEventListener('click', function () { ponerModo(b.getAttribute('data-modo-btn')); }); });

  // ---------- panel del pedido ----------
  var lista = $('#lista');
  function abrir() { if (!lista) return; lista.hidden = false; document.body.style.overflow = 'hidden'; var x = $('.lista-panel .x'); if (x) x.focus(); }
  function cerrar() { if (!lista) return; lista.hidden = true; document.body.style.overflow = ''; }
  $$('[data-abrir-lista]').forEach(function (b) { b.addEventListener('click', abrir); });
  $$('[data-cerrar-lista]').forEach(function (b) { b.addEventListener('click', cerrar); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && lista && !lista.hidden) cerrar(); });

  function boton(txt, label, fn) {
    var b = document.createElement('button'); b.type = 'button'; b.textContent = txt; b.setAttribute('aria-label', label);
    b.addEventListener('click', fn); return b;
  }

  function pintar() {
    var u = unidades();
    $$('[data-cuenta]').forEach(function (c) { c.textContent = u; c.hidden = !u; });
    if (flota) flota.classList.toggle('ver', u > 0);
    if (!lista) return;
    var may = modo === 'may';
    var ol = $('[data-items]', lista);
    ol.textContent = '';
    var total = 0;
    pedido.forEach(function (it, i) {
      var precio = may ? it.may : it.det;
      total += precio * it.q;
      var li = document.createElement('li');
      var img = document.createElement('img'); img.src = it.img; img.alt = ''; img.width = 56; img.height = 74;
      var d = document.createElement('div');
      var n = document.createElement('div'); n.className = 'n'; n.textContent = it.n;
      var s = document.createElement('div'); s.className = 's';
      s.textContent = it.ref + (it.t ? ' · Talla ' + it.t : '') + ' · ' + col(precio) + ' c/u';
      var sub = document.createElement('div'); sub.className = 'sub'; sub.textContent = 'Subtotal ' + col(precio * it.q);
      d.appendChild(n); d.appendChild(s); d.appendChild(sub);
      var der = document.createElement('div'); der.className = 'der';
      var c = document.createElement('div'); c.className = 'cant';
      var q = document.createElement('input'); q.type = 'number'; q.inputMode = 'numeric'; q.min = 1; q.max = 999; q.value = it.q;
      q.setAttribute('aria-label', 'Cantidad de ' + it.n);
      q.addEventListener('change', function () { it.q = cantidad(q.value); guardar(); });
      c.appendChild(boton('−', 'Una menos', function () { if (it.q > 1) { it.q--; guardar(); } }));
      c.appendChild(q);
      c.appendChild(boton('+', 'Una más', function () { it.q = Math.min(it.q + 1, 999); guardar(); }));
      var quitar = boton('Quitar', 'Quitar ' + it.n + ' del pedido', function () { pedido.splice(i, 1); guardar(); });
      quitar.className = 'quitar';
      der.appendChild(c); der.appendChild(quitar);
      li.appendChild(img); li.appendChild(d); li.appendChild(der);
      ol.appendChild(li);
    });
    $('[data-vacia]', lista).hidden = !!pedido.length;
    $('[data-pie]', lista).hidden = !pedido.length;
    $('[data-total]', lista).textContent = col(total);
    var aviso = $('[data-modo]', lista);
    aviso.textContent = '';
    aviso.classList.toggle('alerta', may && u < MIN_MAY);
    var b = document.createElement('b');
    if (may) {
      b.textContent = 'Al por mayor · ' + u + ' unidad' + (u === 1 ? '' : 'es') + '. ';
      aviso.appendChild(b);
      aviso.appendChild(document.createTextNode(u >= MIN_MAY
        ? 'Cumples la compra mínima de ' + MIN_MAY + ' unidades surtidas.'
        : 'La primera compra al por mayor es desde ' + MIN_MAY + ' unidades surtidas (te faltan ' + (MIN_MAY - u) + '). Si ya compraste al por mayor antes, el mínimo es de ' + MIN_MAY_CLIENTE + '.'));
      if (pedido.some(function (i) { return i.s === 'cadenas'; })) aviso.appendChild(document.createTextNode(' Las cadenas al por mayor van sin dije.'));
    } else {
      b.textContent = 'Al detalle. ';
      aviso.appendChild(b);
      aviso.appendChild(document.createTextNode(u >= MIN_MAY ? 'Llevas ' + u + ' unidades: puedes pasarte a precio al por mayor.' : 'Desde ' + MIN_MAY + ' unidades surtidas puedes pedir al por mayor.'));
    }
    actualizarEnlace(total);
  }

  function actualizarEnlace(total) {
    var a = lista && $('[data-enviar]', lista);
    if (!a) return;
    var may = modo === 'may', u = unidades();
    var lin = ['Hola, quiero hacer este pedido ' + (may ? 'AL POR MAYOR' : 'AL DETALLE') + ' desde el catálogo web de Acachete Style:', ''];
    pedido.forEach(function (it) {
      var pr = may ? it.may : it.det;
      lin.push('• ' + it.q + ' x ' + it.ref + ' ' + it.n + (it.t ? ' (talla ' + it.t + ')' : '') + ' · ' + col(pr) + ' c/u = ' + col(pr * it.q));
    });
    lin.push('');
    lin.push('Unidades: ' + u);
    lin.push('Total estimado: ' + col(total));
    var ent = $('[data-entrega]', lista); if (ent) lin.push('Entrega: ' + ent.value);
    var nom = $('[data-nombre]', lista); if (nom && nom.value.trim()) lin.push('Nombre: ' + nom.value.trim().slice(0, 60));
    a.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lin.join('\n'));
  }
  if (lista) {
    $('[data-entrega]', lista).addEventListener('change', function () { pintar(); });
    $('[data-nombre]', lista).addEventListener('input', function () { pintar(); });
    $('[data-vaciar]', lista).addEventListener('click', function () { pedido = []; guardar(); });
  }

  // ---------- tarjetas ----------
  $$('.p').forEach(function (card) {
    var btn = $('[data-agregar]', card);
    var sel = $('[data-talla]', card);
    var q = $('[data-q]', card);
    $('[data-menos]', card).addEventListener('click', function () { q.value = Math.max(1, cantidad(q.value) - 1); });
    $('[data-mas]', card).addEventListener('click', function () { q.value = Math.min(999, cantidad(q.value) + 1); });
    q.addEventListener('change', function () { q.value = cantidad(q.value); });
    btn.addEventListener('click', function () {
      var tallas = card.getAttribute('data-t');
      var t = sel ? sel.value : (tallas || '');
      if (sel && !t) { sel.classList.add('falta'); sel.focus(); return; }
      if (sel) sel.classList.remove('falta');
      var n = cantidad(q.value);
      var ref = card.getAttribute('data-ref');
      var ex = pedido.filter(function (i) { return i.ref === ref && i.t === t; })[0];
      if (ex) ex.q = Math.min(ex.q + n, 999);
      else pedido.push({ ref: ref, n: card.getAttribute('data-n'), t: t, q: n, s: card.getAttribute('data-s'),
        may: +card.getAttribute('data-may'), det: +card.getAttribute('data-det'), img: $('img', card).getAttribute('src') });
      guardar();
      q.value = 1;
      btn.classList.add('listo'); btn.textContent = n > 1 ? n + ' agregados ✓' : 'Agregado ✓';
      setTimeout(function () { btn.classList.remove('listo'); btn.textContent = 'Agregar'; }, 1400);
    });
    if (sel) sel.addEventListener('change', function () { sel.classList.remove('falta'); });
  });

  // ---------- visor ----------
  var visor = $('#visor');
  if (visor && visor.showModal) {
    var vi = $('[data-visor-img]', visor);
    $$('.p-foto').forEach(function (b) {
      b.addEventListener('click', function () { vi.src = b.getAttribute('data-g'); vi.alt = $('img', b).alt; visor.showModal(); });
    });
    $('[data-cerrar-visor]', visor).addEventListener('click', function () { visor.close(); });
    visor.addEventListener('click', function (ev) { if (ev.target === visor) visor.close(); });
  }

  // ---------- filtros ----------
  var cards = $$('.p');
  orden = $('[data-orden]');
  function ordenar() {
    var o = orden.value, campo = modo === 'may' ? 'data-may' : 'data-det';
    $$('.grilla').forEach(function (g) {
      var hijos = $$('.p', g);
      hijos.sort(function (a, b) {
        if (o === 'asc') return a.getAttribute(campo) - b.getAttribute(campo) || a._i - b._i;
        if (o === 'desc') return b.getAttribute(campo) - a.getAttribute(campo) || a._i - b._i;
        if (o === 'az') return a.getAttribute('data-n').localeCompare(b.getAttribute('data-n'), 'es') || a._i - b._i;
        return a._i - b._i;
      });
      hijos.forEach(function (h) { g.appendChild(h); });
    });
  }
  if (cards.length && orden) {
    var q = $('[data-buscar]'), cat = '', sub = '';
    var res = $('[data-resultado]'), sin = $('[data-sin]'), sinOtros = $('[data-sin-otros]');
    var fTalla = $('[data-filtro-talla]');
    var norm = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    cards.forEach(function (c, i) { c._q = norm(c.getAttribute('data-q')); c._i = i; c._t = (c.getAttribute('data-t') || '').split(','); });
    var coincide = function (c, palabras, conCat) {
      var t = fTalla.value;
      return (!conCat || ((!cat || c.getAttribute('data-c') === cat) && (!sub || c.getAttribute('data-s') === sub))) &&
        (!t || c._t.indexOf(t) > -1) &&
        palabras.every(function (w) { return c._q.indexOf(w) > -1; });
    };
    var filtrar = function () {
      var palabras = norm(q.value).split(/\s+/).filter(Boolean), n = 0;
      cards.forEach(function (c) { var ok = coincide(c, palabras, true); c.hidden = !ok; if (ok) n++; });
      $$('[data-grupo]').forEach(function (g) { var k = $$('.p:not([hidden])', g).length; g.hidden = !k; var sp = $('h2 span', g); if (sp) sp.textContent = k; });
      res.textContent = n + ' producto' + (n === 1 ? '' : 's');
      sin.hidden = !!n;
      if (!n) sinOtros.hidden = !(cat && cards.some(function (c) { return coincide(c, palabras, false); }));
    };
    var irArriba = function () {
      var f = document.getElementById('filtros');
      if (f && window.scrollY > f.offsetTop) window.scrollTo({ top: f.offsetTop - 66 });
    };
    var ponerCat = function (c, desdeHash) {
      cat = c; sub = '';
      $$('.tab').forEach(function (t) { t.setAttribute('aria-pressed', String(t.getAttribute('data-cat') === c)); });
      $$('.chip').forEach(function (ch) { ch.hidden = !c || ch.getAttribute('data-de') !== c; ch.setAttribute('aria-pressed', 'false'); });
      if (!desdeHash) { try { history.replaceState(null, '', c ? '#' + c : location.pathname); } catch (e) {} }
      filtrar();
    };
    $$('.tab').forEach(function (t) { t.addEventListener('click', function () { ponerCat(t.getAttribute('data-cat')); irArriba(); }); });
    $$('.chip').forEach(function (ch) {
      ch.addEventListener('click', function () {
        var s = ch.getAttribute('data-sub'); sub = sub === s ? '' : s;
        $$('.chip').forEach(function (x) { x.setAttribute('aria-pressed', String(x.getAttribute('data-sub') === sub)); });
        filtrar(); irArriba();
      });
    });
    $('[data-buscar-todo]').addEventListener('click', function () { ponerCat(''); });
    fTalla.addEventListener('change', function () { filtrar(); irArriba(); });
    orden.addEventListener('change', function () { ordenar(); irArriba(); });
    var tq; q.addEventListener('input', function () { clearTimeout(tq); tq = setTimeout(filtrar, 120); });
    try { var qp = new URLSearchParams(location.search).get('q'); if (qp) q.value = qp.slice(0, 60); } catch (e) {}
    var h = location.hash.slice(1);
    var esCat = $$('.tab').some(function (t) { return t.getAttribute('data-cat') === h && h; });
    if (esCat) ponerCat(h, true); else filtrar();
    if (h && !esCat) { var el = document.getElementById(h); if (el) el.scrollIntoView(); }
  }

  // fotos con fundido suave
  $$('.p-foto img').forEach(function (im) {
    if (im.complete && im.naturalWidth) im.classList.add('ok');
    else { im.addEventListener('load', function () { im.classList.add('ok'); }); im.addEventListener('error', function () { im.classList.add('ok'); }); }
  });

  // botón flotante del pedido
  flota = document.createElement('button');
  flota.type = 'button'; flota.className = 'flota';
  flota.innerHTML = 'Ver pedido <b data-cuenta>0</b>';
  flota.addEventListener('click', abrir);
  document.body.appendChild(flota);


  // ---------- tema claro / oscuro ----------
  var temaBtn = $('[data-tema-btn]');
  function pintarTema() {
    var osc = document.documentElement.getAttribute('data-tema') === 'oscuro';
    if (temaBtn) {
      temaBtn.setAttribute('aria-label', osc ? 'Cambiar a modo claro' : 'Cambiar a modo oscuro');
      var tt = $('[data-tema-t]', temaBtn); if (tt) tt.textContent = osc ? 'Claro' : 'Oscuro';
    }
  }
  if (temaBtn) temaBtn.addEventListener('click', function () {
    var n = document.documentElement.getAttribute('data-tema') === 'oscuro' ? 'claro' : 'oscuro';
    document.documentElement.setAttribute('data-tema', n);
    try { localStorage.setItem('acachete-tema', n); } catch (e) {}
    pintarTema();
  });
  pintarTema();

  // ---------- menú lateral ----------
  var menu = $('#menu'), menuBtn = $('[data-abrir-menu]');
  function abrirMenu() { menu.hidden = false; menuBtn.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; var x = $('.menu-panel .x'); if (x) x.focus(); }
  function cerrarMenu() { menu.hidden = true; menuBtn.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; }
  if (menu && menuBtn) {
    menuBtn.addEventListener('click', abrirMenu);
    $$('[data-cerrar-menu]').forEach(function (b) { b.addEventListener('click', cerrarMenu); });
    $$('.menu-panel a').forEach(function (a) { a.addEventListener('click', cerrarMenu); });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && !menu.hidden) cerrarMenu(); });
  }

  // ---------- buscador del encabezado ----------
  var buscaBtn = $('[data-abrir-busca]'), busca = $('#busca'), buscaCat = $('[data-buscar]');
  if (buscaBtn && busca) {
    buscaBtn.addEventListener('click', function () {
      if (buscaCat) {
        var f = document.getElementById('filtros');
        window.scrollTo({ top: Math.max(0, f.offsetTop - 70) });
        buscaCat.focus();
        return;
      }
      busca.hidden = !busca.hidden;
      buscaBtn.setAttribute('aria-expanded', String(!busca.hidden));
      if (!busca.hidden) $('input', busca).focus();
    });
  }

  ponerModo(modo);
})();
