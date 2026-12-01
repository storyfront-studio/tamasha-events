(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const WA = window.TAMASHA.wa;

  // header + menu
  const hdr = $('.hdr'), nav = $('#nav'), burger = $('.burger');
  const onScroll = () => hdr.classList.toggle('solid', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  burger.addEventListener('click', () => { const o = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', o); });
  $$('a', nav).forEach(a => a.addEventListener('click', () => { nav.classList.remove('open'); burger.setAttribute('aria-expanded', false); }));

  // reveal
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), { rootMargin: '0px 0px -8% 0px' });
  $$('.reveal').forEach(el => io.observe(el));

  // toast
  const toast = $('#toast'); let tt;
  const say = m => { toast.textContent = m; toast.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('show'), 1800); };

  // "Add to my event" <-> form chips
  const count = $('.count'), KEY = 'tamasha-plan';
  let picks = new Set(); try { picks = new Set(JSON.parse(localStorage.getItem(KEY) || '[]')); } catch (e) {}
  const store = () => { try { localStorage.setItem(KEY, JSON.stringify([...picks])); } catch (e) {} };
  const setPick = (v, on) => { if (on) picks.add(v); else picks.delete(v); };
  const MAP = { 'Tents & décor': ['Tent', 'Décor & styling'], 'Catering': ['Outside catering'], 'Ruracio': ['Ruracio'], 'Wedding': ['Wedding'], 'Birthday': ['Birthday'], 'Corporate': ['Corporate'] };
  const sync = () => {
    $$('.add').forEach(b => { const on = (MAP[b.dataset.ev] || [b.dataset.ev]).every(v => picks.has(v)); b.setAttribute('aria-pressed', on); });
    $$('#plan-form .pick input').forEach(i => { i.checked = picks.has(i.value); });
    count.textContent = picks.size; count.hidden = !picks.size; store();
  };
  $$('.add').forEach(b => b.addEventListener('click', () => {
    const on = b.getAttribute('aria-pressed') !== 'true';
    (MAP[b.dataset.ev] || [b.dataset.ev]).forEach(v => setPick(v, on));
    sync(); say(on ? 'Added to your event plan' : 'Removed from your event plan');
  }));
  $$('#plan-form .pick input').forEach(i => i.addEventListener('change', () => { setPick(i.value, i.checked); sync(); }));
  sync();

  // gallery filter + lightbox
  const items = $$('.g-item');
  $$('.chip').forEach(c => c.addEventListener('click', () => {
    $$('.chip').forEach(x => { x.classList.toggle('on', x === c); x.setAttribute('aria-selected', x === c); });
    items.forEach(i => i.hidden = !(c.dataset.f === 'all' || i.dataset.cat === c.dataset.f));
  }));
  const lb = $('#lb'), lbImg = $('img', lb); let cur = 0;
  const vis = () => items.filter(i => !i.hidden);
  const show = i => { const v = vis(); cur = (i + v.length) % v.length; lbImg.src = v[cur].dataset.full; lbImg.alt = $('img', v[cur]).alt; };
  items.forEach(it => it.addEventListener('click', () => { show(vis().indexOf(it)); lb.hidden = false; document.body.style.overflow = 'hidden'; }));
  const close = () => { lb.hidden = true; document.body.style.overflow = ''; };
  $('.lb-x').onclick = close; $('.lb-p').onclick = () => show(cur - 1); $('.lb-n').onclick = () => show(cur + 1);
  lb.addEventListener('click', e => { if (e.target === lb) close(); });
  addEventListener('keydown', e => { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
  let sx = 0; lb.addEventListener('touchstart', e => sx = e.touches[0].clientX, { passive: true });
  lb.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1)); });

  // films: click to play (no autoplay)
  $$('.film-btn').forEach(b => b.addEventListener('click', () => {
    $$('.film video').forEach(v => v.pause());
    const v = document.createElement('video');
    Object.assign(v, { src: b.dataset.src, controls: true, playsInline: true, poster: $('img', b).src, preload: 'auto' });
    b.replaceWith(v); v.play().catch(() => {});
    v.addEventListener('play', () => $$('.film video').forEach(o => o !== v && o.pause()));
  }));

  // form -> WhatsApp
  const f = $('#plan-form'), d = $('#f-date');
  if (!f) return;
  d.min = new Date(Date.now() + 864e5).toISOString().slice(0, 10);
  f.addEventListener('submit', e => {
    e.preventDefault();
    const ev = $$('input[name=ev]:checked', f).map(i => i.value), ex = $$('input[name=ex]:checked', f).map(i => i.value);
    const val = n => f.elements[n].value.trim();
    if (!val('name') || !ev.length) { $('#f-err').hidden = false; return; }
    $('#f-err').hidden = true;
    const date = val('date') ? new Date(val('date') + 'T12:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' }) : 'Not set yet';
    const L = [`Hello Tamasha Events! I'd like to plan an event.`, ``, `*Event:* ${ev.join(', ')}`, `*Date:* ${date}`];
    if (val('guests')) L.push(`*Guests:* about ${val('guests')}`);
    if (val('venue')) L.push(`*Venue/area:* ${val('venue')}`);
    if (ex.length) L.push(`*I need:* ${ex.join(', ')}`);
    if (val('theme')) L.push(`*Theme/colours:* ${val('theme')}`);
    if (val('notes')) L.push(`*Notes:* ${val('notes')}`);
    L.push(``, `My name is ${val('name')}.`);
    window.open(`https://wa.me/${WA}?text=${encodeURIComponent(L.join('\n'))}`, '_blank', 'noopener');
  });
})();
