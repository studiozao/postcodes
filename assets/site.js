/* ---- SETTINGS ----
   SHOW_QUOTES: set to false to hide every client quote on the page (blocks marked data-quote). */
const SHOW_QUOTES = false;

if (!SHOW_QUOTES) {
  document.querySelectorAll('[data-quote]').forEach(function (q) { q.hidden = true; });
}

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

/* Connects: live countdown to the next session; hides itself once it has happened */
(function () {
  var now = new Date();
  var ukDay = function (d) { return d.toLocaleDateString('en-GB', { timeZone: 'Europe/London' }); };
  var chip = document.querySelector('.connect-chip');
  if (chip && now > new Date(chip.getAttribute('data-end'))) {
    var next = chip.querySelector('.chip-next'); if (next) next.remove();
  }
  document.querySelectorAll('.ticket[data-start]').forEach(function (t) {
    var start = new Date(t.getAttribute('data-start')), end = new Date(t.getAttribute('data-end'));
    var cd = t.querySelector('.countdown'), txt = t.querySelector('.cd-text');
    if (now > end) { t.classList.add('is-past'); return; }
    var label;
    if (now >= start) label = 'Live now';
    else if (ukDay(now) === ukDay(start)) label = 'Today';
    else {
      var tomorrow = new Date(now.getTime() + 864e5);
      if (ukDay(tomorrow) === ukDay(start)) label = 'Tomorrow';
      else label = 'In ' + Math.ceil((start - now) / 864e5) + ' days';
    }
    txt.textContent = label; cd.hidden = false;
  });
})();

/* Our work: filter cards by strand and by place.
   Postcode tiles and map pins show every card for their place. A link to one card clears both filters. */
(function () {
  var buttons = document.querySelectorAll('.filter');
  var cards = document.querySelectorAll('.work-card[data-strand]');
  var chip = document.querySelector('.place-filter');
  if (!buttons.length) return;
  var state = { strand: 'all', place: null };
  function render() {
    buttons.forEach(function (b) {
      var on = b.getAttribute('data-filter') === state.strand;
      b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    cards.forEach(function (c) {
      var okStrand = state.strand === 'all' || c.getAttribute('data-strand') === state.strand;
      var okPlace = !state.place || c.getAttribute('data-place') === state.place;
      c.classList.toggle('is-filtered', !(okStrand && okPlace));
    });
    if (chip) {
      chip.hidden = !state.place;
      if (state.place) chip.querySelector('.pf-name').textContent = state.place;
    }
  }
  buttons.forEach(function (b) {
    b.addEventListener('click', function () { state.strand = b.getAttribute('data-filter'); render(); });
  });
  if (chip) chip.querySelector('.pf-clear').addEventListener('click', function () { state.place = null; render(); });
  document.querySelectorAll('a[data-place]').forEach(function (a) {
    a.addEventListener('click', function () {
      state.place = a.getAttribute('data-place'); state.strand = 'all'; render();
      document.querySelectorAll('.work-card.reveal').forEach(function (c) { c.classList.add('in'); });
    });
  });
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    var h = a.getAttribute('href');
    var target = h.length > 1 ? document.querySelector(h) : null;
    if (target && target.classList.contains('work-card')) a.addEventListener('click', function () { state = { strand: 'all', place: null }; render(); });
  });
})();

/* Expertise strip: numbers count up once when they scroll into view */
(function () {
  var nums = document.querySelectorAll('.big-num[data-count]');
  if (!nums.length || !('IntersectionObserver' in window)) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function run(el) {
    var end = +el.getAttribute('data-count'), pre = el.getAttribute('data-prefix') || '', suf = el.getAttribute('data-suffix') || '';
    var final = el.textContent, t0 = null, dur = 1400;
    function step(ts) {
      if (!t0) t0 = ts;
      var k = Math.min(1, (ts - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
      el.textContent = pre + v.toLocaleString('en-GB') + suf;
      if (k < 1) requestAnimationFrame(step); else el.textContent = final;
    }
    requestAnimationFrame(step);
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } });
  }, { threshold: 0.6 });
  nums.forEach(function (n) { io.observe(n); });
})();

/* Placeholder buttons (href="#", e.g. "Book a 30-minute call" until the Calendly link is added):
   stop them jumping to the top of the page. */
(function () {
  document.querySelectorAll('a.btn[href="#"]').forEach(function (a) {
    a.setAttribute('aria-disabled', 'true');
    a.addEventListener('click', function (e) { e.preventDefault(); });
  });
})();
