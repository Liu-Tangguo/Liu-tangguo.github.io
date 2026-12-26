/* 全站共用脚本：只负责主题切换（跟随系统 / 亮色 / 暗色 三态循环）。
   纯静态，不统计访客、不加载任何外部资源。首页与文章页共用这一份。 */
(function () {
  'use strict';

  var KEY = 'oc-theme';
  function system() { return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'; }
  function stored() {
    try {
      var v = localStorage.getItem(KEY);
      return (v === 'dark' || v === 'light') ? v : 'auto';
    } catch (e) { return 'auto'; }
  }
  function forced() {
    try {
      var v = new URLSearchParams(location.search).get('theme');
      return (v === 'dark' || v === 'light') ? v : null;
    } catch (e) { return null; }
  }
  function label(m) { return m === 'auto' ? '主题：跟随系统' : (m === 'dark' ? '主题：暗色' : '主题：亮色'); }
  function applyMode(mode) {
    var t = mode === 'auto' ? system() : mode;
    var root = document.documentElement;
    root.setAttribute('data-theme', t);
    root.style.colorScheme = t;
    var btn = document.getElementById('themebtn');
    if (btn) {
      btn.setAttribute('data-mode', mode);
      btn.title = label(mode);
      btn.setAttribute('aria-label', label(mode));
    }
  }
  function saveMode(mode) {
    try {
      if (mode === 'auto') localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, mode);
    } catch (e) {}
  }
  var force = forced();
  var mode = force || stored();
  applyMode(mode);
  var tbtn = document.getElementById('themebtn');
  if (tbtn) {
    tbtn.addEventListener('click', function () {
      if (force) { force = null; mode = stored(); applyMode(mode); return; }
      mode = mode === 'auto' ? 'light' : (mode === 'light' ? 'dark' : 'auto');
      saveMode(mode);
      applyMode(mode);
    });
  }
  try {
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function () {
      if (mode === 'auto') applyMode('auto');
    });
  } catch (e) {}
})();
