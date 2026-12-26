(function () {
  'use strict';
  var WA = '50686867580';
  var MIN_MAY = 12;
  var KEY = 'acachete-pedido';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var col = function (n) { return '₡' + Number(n || 0).toLocaleString('en-US'); };

  // ---------- pedido ----------
  var pedido = [];
  try { pedido = JSON.parse(localStorage.getItem(KEY) || '[]') || []; } catch (e) { pedido = []; }
  function guardar() { try { localStorage.setItem(KEY, JSON.stringify(pedido)); } catch (e) {} pintar(); }
  function unidades() { return pedido.reduce(function (a, i) { return a + i.q; }, 0); }

  var lista = $('#lista');
  function abrir() { if (!lista) return; lista.hidden = false; document.body.style.overflow = 'hidden'; var x = $('.lista-panel .x'); if (x) x.focus(); }
  function cerrar() { if (!lista) return; lista.hidden = true; document.body.style.overflow = ''; }
  $$('[data-abrir-lista]').forEach(function (b) { b.addEventListener('click', abrir); });
  $$('[data-cerrar-lista]').forEach(function (b) { b.addEventListener('click', cerrar); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && lista && !lista.hidden) cerrar(); });

  function pintar() {
    var u = unidades();
    $$('[data-cuenta]').forEach(function (c) { c.textContent = u; c.hidden = !u; });
    if (!lista) return;
    var may = u >= MIN_MAY;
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
      d.appendChild(n); d.appendChild(s);
      var c = document.createElement('div'); c.className = 'cant';
      var m = document.createElement('button'); m.type = 'button'; m.textContent = '−'; m.setAttribute('aria-label', 'Quitar uno');
      var q = document.createElement('span'); q.textContent = it.q;
      var p = document.createElement('button'); p.type = 'button'; p.textContent = '+'; p.setAttribute('aria-label', 'Agregar uno');
      m.addEventListener('click', function () { it.q--; if (it.q < 1) pedido.splice(i, 1); guardar(); });
      p.addEventListener('click', function () { it.q++; guardar(); });
      c.appendChild(m); c.appendChild(q); c.appendChild(p);
      li.appendChild(img); li.appendChild(d); li.appendChild(c);
      ol.appendChild(li);
    });
    $('[data-vacia]', lista).hidden = !!pedido.length;
    $('[data-pie]', lista).hidden = !pedido.length;
    $('[data-total]', lista).textContent = col(total);
    var modo = $('[data-modo]', lista);
    modo.textContent = '';
    var b = document.createElement('b');
    if (may) {
      b.textContent = 'Precio mayorista. ';
      modo.appendChild(b);
      modo.appendChild(document.createTextNode('Llevas ' + u + ' unidades, así que se aplica el precio mayorista a todo el pedido.'));
    } else {
      b.textContent = 'Precio al detalle. ';
      modo.appendChild(b);
      modo.appendChild(document.createTextNode('Te faltan ' + (MIN_MAY - u) + ' unidad' + (MIN_MAY - u === 1 ? '' : 'es') + ' para el precio mayorista (desde ' + MIN_MAY + ' surtidas).'));
    }
    actualizarEnlace();
  }

  function actualizarEnlace() {
    var a = lista && $('[data-enviar]', lista);
    if (!a) return;
    var u = unidades(), may = u >= MIN_MAY, total = 0;
    var lin = ['Hola, quiero hacer este pedido desde el catálogo web de Acachete Style:', ''];
    pedido.forEach(function (it) {
      var pr = may ? it.may : it.det; total += pr * it.q;
      lin.push('• ' + it.q + ' x ' + it.ref + ' ' + it.n + (it.t ? ' (talla ' + it.t + ')' : '') + ' · ' + col(pr) + ' c/u');
    });
    lin.push('');
    lin.push('Unidades: ' + u + ' · Precio ' + (may ? 'mayorista' : 'al detalle'));
    lin.push('Total estimado: ' + col(total));
    var ent = $('[data-entrega]', lista); if (ent) lin.push('Entrega: ' + ent.value);
    var nom = $('[data-nombre]', lista); if (nom && nom.value.trim()) lin.push('Nombre: ' + nom.value.trim().slice(0, 60));
    a.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lin.join('\n'));
  }
  if (lista) {
    $('[data-entrega]', lista).addEventListener('change', actualizarEnlace);
    $('[data-nombre]', lista).addEventListener('input', actualizarEnlace);
    $('[data-vaciar]', lista).addEventListener('click', function () { pedido = []; guardar(); });
  }

  // ---------- tarjetas ----------
  $$('.p').forEach(function (card) {
    var btn = $('[data-agregar]', card);
    var sel = $('[data-talla]', card);
    btn.addEventListener('click', function () {
      var tallas = card.getAttribute('data-t');
      var t = sel ? sel.value : (tallas || '');
      if (sel && !t) { sel.classList.add('falta'); sel.focus(); return; }
      if (sel) sel.classList.remove('falta');
      var ref = card.getAttribute('data-ref');
      var ex = pedido.filter(function (i) { return i.ref === ref && i.t === t; })[0];
      if (ex) ex.q++;
      else pedido.push({ ref: ref, n: card.getAttribute('data-n'), t: t, q: 1,
        may: +card.getAttribute('data-may'), det: +card.getAttribute('data-det'), img: $('img', card).getAttribute('src') });
      guardar();
      btn.classList.add('listo'); btn.textContent = 'Agregado ✓';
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
  if (cards.length) {
    var q = $('[data-buscar]'), cat = '', sub = '';
    var res = $('[data-resultado]'), sin = $('[data-sin]');
    var norm = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    cards.forEach(function (c) { c._q = norm(c.getAttribute('data-q')); });
    function irArriba() {
      var f = document.getElementById('filtros');
      if (f && window.scrollY > f.offsetTop) window.scrollTo({ top: f.offsetTop - 66 });
    }
    function filtrar() {
      var palabras = norm(q.value).split(/\s+/).filter(Boolean), n = 0;
      cards.forEach(function (c) {
        var ok = (!cat || c.getAttribute('data-c') === cat) && (!sub || c.getAttribute('data-s') === sub) &&
          palabras.every(function (w) { return c._q.indexOf(w) > -1; });
        c.hidden = !ok; if (ok) n++;
      });
      $$('[data-grupo]').forEach(function (g) { g.hidden = !$$('.p:not([hidden])', g).length; });
      res.textContent = n + ' producto' + (n === 1 ? '' : 's');
      sin.hidden = !!n;
    }
    function ponerCat(c, desdeHash) {
      cat = c; sub = '';
      $$('.tab').forEach(function (t) { t.setAttribute('aria-pressed', String(t.getAttribute('data-cat') === c)); });
      $$('.chip').forEach(function (ch) { ch.hidden = !c || ch.getAttribute('data-de') !== c; ch.setAttribute('aria-pressed', 'false'); });
      if (!desdeHash) { try { history.replaceState(null, '', c ? '#' + c : location.pathname); } catch (e) {} }
      filtrar();
    }
    $$('.tab').forEach(function (t) { t.addEventListener('click', function () { ponerCat(t.getAttribute('data-cat')); irArriba(); }); });
    $$('.chip').forEach(function (ch) {
      ch.addEventListener('click', function () {
        var s = ch.getAttribute('data-sub'); sub = sub === s ? '' : s;
        $$('.chip').forEach(function (x) { x.setAttribute('aria-pressed', String(x.getAttribute('data-sub') === sub)); });
        filtrar(); irArriba();
      });
    });
    var tq; q.addEventListener('input', function () { clearTimeout(tq); tq = setTimeout(filtrar, 120); });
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
  var flota = document.createElement('button');
  flota.type = 'button'; flota.className = 'flota'; flota.setAttribute('data-abrir-lista', '');
  flota.innerHTML = 'Ver pedido <b data-cuenta>0</b>';
  flota.addEventListener('click', abrir);
  document.body.appendChild(flota);
  var pintarBase = pintar;
  pintar = function () { pintarBase(); flota.classList.toggle('ver', unidades() > 0); };

  pintar();
})();
