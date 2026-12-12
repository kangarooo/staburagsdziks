(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Mobile menu */
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  function setMenu(open) {
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? btn.dataset.close : btn.dataset.open);
    nav.classList.toggle('open', open);
    document.body.classList.toggle('menu-open', open);
  }
  btn.addEventListener('click', function () { setMenu(btn.getAttribute('aria-expanded') !== 'true'); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });

  /* Copy IBAN */
  document.querySelectorAll('.copy').forEach(function (b) {
    b.addEventListener('click', function () {
      var label = b.textContent;
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(b.dataset.copy).then(function () {
        b.textContent = b.dataset.done; b.classList.add('done');
        setTimeout(function () { b.textContent = label; b.classList.remove('done'); }, 1800);
      }, function () {});
    });
  });

  /* The weeping cliff: springs running down the engraving */
  var drips = document.querySelector('.drips');
  if (drips && !reduce) {
    for (var i = 0; i < 26; i++) {
      var d = document.createElement('i');
      d.style.left = (8 + Math.random() * 84).toFixed(1) + '%';
      d.style.animationDuration = (2.2 + Math.random() * 2.6).toFixed(2) + 's';
      d.style.animationDelay = (-Math.random() * 4).toFixed(2) + 's';
      d.style.opacity = (0.35 + Math.random() * 0.6).toFixed(2);
      drips.appendChild(d);
    }
  }

  /* Pause all looping motion */
  var mt = document.querySelector('.motion-toggle');
  if (mt) mt.addEventListener('click', function () {
    var still = document.documentElement.classList.toggle('still');
    mt.setAttribute('aria-pressed', String(still));
    mt.textContent = still ? mt.dataset.play : mt.dataset.pause;
  });

  /* The flood: scrolling through the story raises the water over the 1866 engraving */
  var flood = document.querySelector('.flood');
  if (flood && !reduce) {
    var chapters = flood.querySelectorAll('.chapter');
    var bars = flood.querySelectorAll('.progress i');
    var depth = flood.querySelector('.depth b');
    var ticking = false;
    var update = function () {
      ticking = false;
      var r = flood.getBoundingClientRect();
      var total = flood.offsetHeight - window.innerHeight;
      var p = Math.min(1, Math.max(0, -r.top / (total || 1)));
      var idx = Math.min(chapters.length - 1, Math.floor(p * chapters.length));
      chapters.forEach(function (c, k) { c.classList.toggle('on', k === idx); });
      bars.forEach(function (b, k) { b.classList.toggle('on', k <= idx); });
      // water rises during the last third: up to 18.5 m cliff + 6.5 m on top ≈ fills the frame
      var w = Math.min(1, Math.max(0, (p - 0.74) / 0.22));
      flood.style.setProperty('--flood', w.toFixed(3));
      if (depth) depth.textContent = (w * 6.5).toFixed(1).replace(".", depth.dataset.sep || ".");
    };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener('resize', update);
    update();
  }
})();
