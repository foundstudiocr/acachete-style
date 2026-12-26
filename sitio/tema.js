(function () {
  var t = null;
  try { t = localStorage.getItem('acachete-tema'); } catch (e) {}
  if (t !== 'oscuro' && t !== 'claro') t = (window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches) ? 'oscuro' : 'claro';
  document.documentElement.setAttribute('data-tema', t);
})();
