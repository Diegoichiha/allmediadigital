(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const body = document.body;

  // header, announcement, mobile menu
  const header = $('header');
  const navTop = () => header.style.setProperty('--navtop', header.getBoundingClientRect().bottom + 'px');
  const onScroll = () => header.classList.toggle('scrolled', scrollY > 30);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  $('.promo button')?.addEventListener('click', e => e.target.closest('.promo').remove());
  const burger = $('.burger');
  const setMenu = open => {
    navTop();
    body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open);
    body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(!body.classList.contains('menu-open')));
  $$('nav.main a').forEach(a => a.addEventListener('click', () => setMenu(false)));

  // reveal on scroll
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0, rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach(el => io.observe(el));

  // run a loop only while its section is on screen
  const whileVisible = (el, cb) => new IntersectionObserver(es => cb(es[0].isIntersecting)).observe(el);

  if ($('.flow')) {
  // hero coverflow
  const flow = $('.flow');
  const slides = $$('.slide', flow);
  let cur = 0, timer, startX = null, seen = true;
  const paint = () => {
    const n = slides.length, step = slides[0].offsetWidth;
    slides.forEach((s, i) => {
      let d = ((i - cur) % n + n) % n;
      if (d > n / 2) d -= n;
      const a = Math.abs(d);
      s.style.transform = `translateX(${d * (step * .93 + 16)}px) scale(${d ? .86 : 1})`;
      s.style.filter = d ? 'brightness(.42)' : 'none';
      s.style.opacity = a > 2 ? 0 : 1;
      s.style.zIndex = 5 - a;
      s.setAttribute('aria-hidden', d !== 0);
    });
  };
  const go = k => { cur = (cur + k + slides.length) % slides.length; paint(); };
  let first = true;
  const play = () => {
    clearTimeout(timer);
    if (calm || !seen || startX !== null) return;
    timer = setTimeout(() => { first = false; go(1); play(); }, first ? 1200 : 2500);
  };
  flow.addEventListener('pointerdown', e => { startX = e.clientX; flow.classList.add('drag'); clearTimeout(timer); });
  addEventListener('pointerup', e => {
    if (startX === null) return;
    const dx = e.clientX - startX;
    startX = null;
    flow.classList.remove('drag');
    if (Math.abs(dx) > 40) go(dx < 0 ? 1 : -1);
    play();
  });
  addEventListener('pointercancel', () => { startX = null; flow.classList.remove('drag'); play(); });
  flow.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') go(1);
    if (e.key === 'ArrowLeft') go(-1);
  });
  addEventListener('resize', paint);
  paint();
  whileVisible(flow, v => { seen = v; play(); });
  }

  if ($('.player')) {
  // system demo player
  const stages = $$('.stage'), tracks = $$('.tracks button'), btn = $('.play');
  let st = 0, p = 0, paused = calm, onView = false, last = 0;
  const show = k => {
    st = (k + stages.length) % stages.length; p = 0;
    stages.forEach((s, i) => s.classList.toggle('on', i === st));
    tracks.forEach((t, i) => { t.classList.toggle('on', i === st); t.style.setProperty('--p', i < st ? 1 : 0); });
    if (paused) tracks[st].style.setProperty('--p', 1);
  };
  const label = () => { btn.textContent = paused ? '▶' : '❚❚'; btn.setAttribute('aria-pressed', !paused); };
  btn.addEventListener('click', () => { paused = !paused; label(); });
  tracks.forEach((t, i) => t.addEventListener('click', () => show(i)));
  const tick = now => {
    const dt = Math.min(now - last, 100); last = now;
    if (!paused && onView) {
      p += dt / 4200;
      if (p >= 1) show(st + 1);
      tracks[st].style.setProperty('--p', p);
    }
    requestAnimationFrame(tick);
  };
  show(0); label(); requestAnimationFrame(tick);
  whileVisible($('.player'), v => { onView = v; });
  }

  if ($('.rail')) {
  // topics rail: slow endless drift, draggable
  const rail = $('.rail'), list = $('ul', rail);
  const originals = [...list.children];
  originals.forEach(li => {
    const c = li.cloneNode(true);
    c.setAttribute('aria-hidden', 'true');
    list.append(c);
  });
  const loopWidth = () => list.children[originals.length].offsetLeft - list.children[0].offsetLeft;
  let pos = 0, held = false, over = false, railSeen = false, dragX = 0;
  const drift = () => {
    if (railSeen && !held && !over && !calm) pos += .6;
    else if (!held) pos = rail.scrollLeft;
    const w = loopWidth();
    if (pos >= w) pos -= w;
    if (railSeen && !held && !over && !calm) rail.scrollLeft = pos;
    requestAnimationFrame(drift);
  };
  rail.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') over = true; });
  rail.addEventListener('pointerleave', () => { over = false; });
  rail.addEventListener('pointerdown', e => { held = true; dragX = e.clientX; if (e.pointerType === 'mouse') rail.classList.add('drag'); });
  addEventListener('pointermove', e => {
    if (!held || e.pointerType !== 'mouse') return;
    rail.scrollLeft -= e.clientX - dragX; dragX = e.clientX;
  });
  ['pointerup', 'pointercancel'].forEach(ev => addEventListener(ev, () => { held = false; rail.classList.remove('drag'); pos = rail.scrollLeft; }));
  requestAnimationFrame(drift);
  whileVisible(rail, v => { railSeen = v; });
  }

  if ($('.work-track')) {
  // work carousel
  const track = $('.work-track'), cases = $$('.case', track);
  let active = 0;
  const centre = el => el.offsetLeft + el.offsetWidth / 2;
  const mark = () => {
    const mid = track.scrollLeft + track.clientWidth / 2;
    active = cases.reduce((best, c, i) => Math.abs(centre(c) - mid) < Math.abs(centre(cases[best]) - mid) ? i : best, 0);
    cases.forEach((c, i) => c.classList.toggle('on', i === active));
  };
  const to = i => {
    const c = cases[(i + cases.length) % cases.length];
    track.scrollTo({ left: centre(c) - track.clientWidth / 2, behavior: calm ? 'auto' : 'smooth' });
  };
  track.addEventListener('scroll', mark, { passive: true });
  $('[data-prev]').addEventListener('click', () => to(active - 1));
  $('[data-next]').addEventListener('click', () => to(active + 1));
  mark();
  }

  // cuenta regresiva al cierre del mes
  const clock = $('.countdown');
  if (clock) {
    const tickClock = () => {
      const now = new Date(), end = new Date(now.getFullYear(), now.getMonth() + 1, 1);
      let s = Math.max(0, Math.floor((end - now) / 1000));
      const d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60);
      clock.textContent = `${d}d ${String(h).padStart(2, '0')}h ${String(m).padStart(2, '0')}m ${String(s % 60).padStart(2, '0')}s`;
    };
    tickClock();
    setInterval(tickClock, 1000);
  }

  // mosaico de testimonios: columnas equilibradas, textos recortados y "ver más"
  const wall = $('.wall');
  if (wall) {
    const box = wall.parentElement, cards = $$('.say', wall);
    let count = 0;
    const clip = () => cards.forEach(c => {
      const text = $('p', c), more = $('.more', c);
      if (!c.classList.contains('open')) more.hidden = text.scrollHeight <= text.clientHeight + 2;
    });
    const layout = () => {
      const w = wall.clientWidth, n = w >= 1000 ? 4 : w >= 720 ? 3 : w >= 500 ? 2 : 1;
      if (n !== count) {
        count = n;
        const cols = Array.from({ length: n }, () => Object.assign(document.createElement('div'), { className: 'col' }));
        wall.replaceChildren(...cols);
        cards.forEach(c => cols.reduce((a, b) => b.offsetHeight < a.offsetHeight ? b : a).append(c));
        wall.classList.add('cols');
      }
      clip();
    };
    $$('.more', wall).forEach(b => b.addEventListener('click', () => { b.closest('.say').classList.add('open'); b.hidden = true; }));
    $('#wall-more').addEventListener('click', () => { box.classList.add('all'); $('.wall-more', box).remove(); });
    layout();
    document.fonts.ready.then(() => { count = 0; layout(); });
    addEventListener('resize', layout);
  }

  // brillo que sigue al cursor en las tarjetas de sectores
  if (!calm) $$('.press li').forEach(li => {
    li.addEventListener('pointermove', e => {
      const r = li.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      li.style.setProperty('--mx', x + 'px');
      li.style.setProperty('--my', y + 'px');
      li.style.setProperty('--rx', ((.5 - y / r.height) * 12).toFixed(2) + 'deg');
      li.style.setProperty('--ry', ((x / r.width - .5) * 12).toFixed(2) + 'deg');
    });
    li.addEventListener('pointerleave', () => { li.style.removeProperty('--rx'); li.style.removeProperty('--ry'); });
  });

  // login notice and one-time audit popup
  const login = $('#login'), offer = $('#offer');
  $$('.login').forEach(b => b.addEventListener('click', () => { setMenu(false); login.showModal(); }));
  $$('dialog').forEach(d => {
    d.addEventListener('click', e => { if (e.target === d || e.target.closest('[data-close]')) d.close(); });
  });
  const maybeOffer = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    if (scrollY / max < .45) return;
    const form = $('#audit').getBoundingClientRect();
    if (form.top < innerHeight && form.bottom > 0) return;
    if (login.open || body.classList.contains('menu-open')) return;
    removeEventListener('scroll', maybeOffer);
    try {
      if (sessionStorage.getItem('adm-offer')) return;
      sessionStorage.setItem('adm-offer', '1');
    } catch (e) { /* storage blocked: show once per page view */ }
    offer.showModal();
  };
  if (offer) addEventListener('scroll', maybeOffer, { passive: true });

  // lead form (Netlify Forms when hosted there)
  const form = $('form.lead'), status = form && $('.status', form);
  form?.addEventListener('submit', async e => {
    e.preventDefault();
    status.textContent = form.dataset.sending;
    try {
      const r = await fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams(new FormData(form)).toString()
      });
      if (!r.ok || /github\.io$|^localhost$|^127\./.test(location.hostname)) throw new Error('not connected');
      form.reset();
      status.textContent = form.dataset.ok;
    } catch (err) {
      status.textContent = form.dataset.fail;
    }
  });

  // highlight current section in the nav
  const links = $$('nav.main a[href^="#"]');
  const spy = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) links.forEach(a => a.classList.toggle('on', a.hash === '#' + e.target.id));
  }), { rootMargin: '-45% 0px -50% 0px' });
  $$('main section[id]').forEach(s => spy.observe(s));
})();
