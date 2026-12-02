/* Small, dependency-free behaviour for the page.
   Everything here is decoration: the page works and reads fine without it. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* 1. Scroll reveals, with a small stagger between cards */
  document.querySelectorAll('.work-grid, .strand-list').forEach(function (group) {
    Array.prototype.forEach.call(group.children, function (el, i) {
      el.style.transitionDelay = (i % 3) * 90 + 'ms';
    });
  });
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  /* Run fn every ms while el is on screen (stops when scrolled away) */
  function cycleWhileVisible(el, ms, fn) {
    if (!el || reduce) return;
    var timer = null;
    var start = function () { if (!timer) { fn(); timer = setInterval(fn, ms); } };
    var stop = function () { clearInterval(timer); timer = null; };
    if (!('IntersectionObserver' in window)) { start(); return; }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.isIntersecting ? start() : stop(); });
    }).observe(el);
  }

  /* 2. Postcode tiles: one lights up at a time */
  var tilesWrap = document.querySelector('.tiles');
  if (tilesWrap) {
    var tiles = tilesWrap.querySelectorAll('.tile'), ti = 0;
    cycleWhileVisible(tilesWrap, 1800, function () {
      tiles.forEach(function (t) { t.classList.remove('on'); });
      tiles[ti % tiles.length].classList.add('on'); ti++;
    });
  }

  /* 3. UK map: dots light up in sequence */
  var map = document.querySelector('.uk-map');
  if (map) {
    var dots = map.querySelectorAll('.map-dot'), di = 0;
    if (reduce) { dots.forEach(function (d) { d.classList.add('on'); }); }
    cycleWhileVisible(map, 1400, function () {
      dots.forEach(function (d) { d.classList.remove('on'); });
      dots[di % dots.length].classList.add('on'); di++;
    });
  }

  /* 4. Venn: circles and offers highlight each other (hover, focus or tap) */
  var offer = document.querySelector('.offer');
  if (offer) {
    var set = function (n) { if (n) { offer.setAttribute('data-active', n); } else { offer.removeAttribute('data-active'); } };
    offer.querySelectorAll('[data-s]').forEach(function (el) {
      var n = el.getAttribute('data-s');
      el.addEventListener('mouseenter', function () { set(n); });
      el.addEventListener('mouseleave', function () { set(null); });
      el.addEventListener('focus', function () { set(n); });
      el.addEventListener('blur', function () { set(null); });
      el.addEventListener('click', function () {
        set(offer.getAttribute('data-active') === n ? null : n);
      });
    });
  }
})();

/* Email buttons: if the visitor has no email app, mailto links do nothing.
   So also copy the address and show it briefly, which always works. */
(function () {
  document.querySelectorAll('a.btn[href^="mailto:"]').forEach(function (a) {
    a.addEventListener('click', function () {
      var addr = a.getAttribute('href').slice(7).split('?')[0];
      if (navigator.clipboard) { navigator.clipboard.writeText(addr).catch(function () {}); }
      var tip = document.createElement('span');
      tip.className = 'copied';
      tip.setAttribute('role', 'status');
      tip.textContent = addr + ' copied';
      a.parentNode.appendChild(tip);
      setTimeout(function () { tip.remove(); }, 3500);
    });
  });
})();
