/* 全站共用脚本：主题切换（跟随系统 / 亮色 / 暗色 三态循环）+ 首页主视觉的小小视差。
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

  /* 首页橙子星球：鼠标靠近时，糖果、宝石和星星按远近轻轻让开一点点。
     只改每片的 translate（不打断 CSS 的 transform 浮动关键帧）；
     触屏、减少动态偏好下完全不启用。 */
  var art = document.querySelector('.hero-art');
  var canHover = false;
  try { canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches; } catch (e) {}
  if (art && canHover && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var pieces = art.querySelectorAll('.hero-piece');
    var ticking = false, px = 0, py = 0;
    var paint = function () {
      ticking = false;
      pieces.forEach(function (el) {
        var depth = parseFloat(el.getAttribute('data-depth')) || 1;
        el.style.setProperty('--par-x', (px * depth * 2.4).toFixed(2) + 'px');
        el.style.setProperty('--par-y', (py * depth * 1.8).toFixed(2) + 'px');
      });
    };
    var queue = function () {
      if (!ticking) { ticking = true; window.requestAnimationFrame(paint); }
    };
    art.addEventListener('pointermove', function (e) {
      if (e.pointerType && e.pointerType !== 'mouse') return;
      var r = art.getBoundingClientRect();
      if (!r.width || !r.height) return;
      px = Math.max(-1, Math.min(1, (e.clientX - r.left) / r.width * 2 - 1));
      py = Math.max(-1, Math.min(1, (e.clientY - r.top) / r.height * 2 - 1));
      queue();
    });
    art.addEventListener('pointerleave', function () { px = 0; py = 0; queue(); });
  }
})();
