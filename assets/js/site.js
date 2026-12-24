(function () {
  'use strict';
  const $ = (s, r) => [...(r || document).querySelectorAll(s)], calm = matchMedia('(prefers-reduced-motion: reduce)');
  const base = document.documentElement.dataset.base || '';

  /* Open now, in Bangkok time, from the listed hours */
  const hm = h => { if (h === 24) return 'midnight'; h = h % 24; const m = Math.round((h % 1) * 60); return Math.floor(h) + ':' + String(m).padStart(2, '0'); };
  const DAY = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  function bkk() {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Bangkok', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, x.value]));
    const ymd = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Bangkok' }).format(new Date());
    return { d: DAY.indexOf(p.weekday), h: +p.hour + p.minute / 60, t: +p.hour + ':' + p.minute, on: i => new Date(Date.parse(ymd + 'T00:00Z') + i * 864e5) };
  }
  function state(H, n) {
    const off = i => (H.x || []).includes(n.on(i).toISOString().slice(0, 10)), hol = off(0);
    if (!hol) for (const [a, b] of H[n.d] || []) if (n.h >= a && n.h < b) return { open: true, b, left: b - a >= 24 ? 99 : b - n.h, t: b - a >= 24 ? 'Open now, all day and night' : 'Listed open until ' + hm(b) };
    for (let i = 0; i < 15; i++) if (!off(i)) for (const [a] of H[(n.d + i) % 7] || []) if (i || a > n.h) return { open: false, i, b: a, hol, left: -(i * 24 + a - n.h), t: (hol ? 'Closed for the holidays, back ' : 'Closed now, opens ') + (i === 0 ? 'at ' : i === 1 ? 'tomorrow at ' : DAY[(n.d + i) % 7] + (hol || i > 6 ? ' ' + n.on(i).getUTCDate() + ' ' + n.on(i).toLocaleString('en', { month: 'short', timeZone: 'UTC' }) : '') + ' at ') + hm(a) };
    return { open: false, left: -999, t: 'Closed now' };
  }
  const TD = ['จันทร์', 'อังคาร', 'พุธ', 'พฤหัสบดี', 'ศุกร์', 'เสาร์', 'อาทิตย์'];
  function thai(s, n) {
    if (s.open) return s.left === 99 ? 'เปิดตลอด 24 ชั่วโมง' : 'เปิดอยู่ ถึง ' + hm(s.b).replace(':', '.') + ' น.'; if (s.i === undefined) return 'ปิดอยู่';
    const d = n.on(s.i); return (s.hol ? 'หยุดช่วงวันหยุด' : 'ปิดอยู่') + ' เปิด' + (s.i === 0 ? ' ' : s.i === 1 ? 'พรุ่งนี้ ' : 'วัน' + TD[(n.d + s.i) % 7] + (s.hol || s.i > 6 ? 'ที่ ' + d.getUTCDate() + ' ' + d.toLocaleString('th', { month: 'short', timeZone: 'UTC' }) : '') + ' ') + hm(s.b).replace(':', '.') + ' น.';
  }
  function tick() {
    const n = bkk();
    $('[data-h]').forEach(e => { const s = state(JSON.parse(e.dataset.h), n); e.textContent = e.closest('[lang=th]') ? thai(s, n) : s.t; e.className = 'now ' + (s.open ? 'y' : 'n'); const li = e.closest('li'); if (li) li._o = s.left; });
    $('.clock').forEach(e => { e.textContent = n.t; e.hidden = false; });
    $('[data-sort]').forEach(u => { const l = [...u.children]; const v = x => x._o === undefined ? -1e4 : x._o > 0 ? 1e3 : x._o; l.sort((a, b) => v(b) - v(a)); if (l.some((x, i) => x !== u.children[i])) l.forEach(x => u.append(x)); });
    $('.nopen').forEach(e => { const u = e.closest('section').querySelector('[data-sort]'); const c = [...u.children].filter(x => x._o > 0).length; e.textContent = c + ' of these ' + u.children.length + ' are listed as open right now.'; $('.live').forEach(p => { p.hidden = false; p.innerHTML = 'It is ' + n.t + ' in Bangkok. ' + c + ' of ' + u.children.length + ' places are listed as open. <a href="' + (document.querySelector('[data-page]') ? '#home~now' : '#now') + '">See which</a>'; }); });
  }
  tick(); setInterval(tick, 60000);
  $('.allh').forEach(b => { const u = b.closest('section').querySelector('.ds'); if (innerWidth > 760) return; u.classList.add('short'); b.hidden = false; u.after(b); b.style.marginTop = '18px'; b.addEventListener('click', () => { u.classList.remove('short'); const n = u.children[5]; if (n) { n.tabIndex = -1; n.focus(); } b.remove(); }); });

  /* The walk: the map moves under a fixed dot as the page scrolls. Transforms only. */
  $('.walk').forEach(w => {
    const map = w.querySelector('.wmap'), stage = w.querySelector('.stage'), steps = $('.step', w), D = w.querySelector('.dist b'), M = w.querySelector('.dist span'), trail = JSON.parse(w.dataset.trail);
    const L = [0]; for (let i = 1; i < trail.length; i++) L.push(L[i - 1] + Math.hypot(trail[i][0] - trail[i - 1][0], trail[i][1] - trail[i - 1][1]));
    const at = steps.map(s => +s.dataset.m), lab = steps.map(s => +s.dataset.l), full = L[L.length - 1]; let raf = 0, last = -1;
    const pt = m => { let i = 1; while (i < L.length - 1 && L[i] < m) i++; const f = Math.min(1, (m - L[i - 1]) / (L[i] - L[i - 1])); return [trail[i - 1][0] + (trail[i][0] - trail[i - 1][0]) * f, trail[i - 1][1] + (trail[i][1] - trail[i - 1][1]) * f]; };
    function draw() {
      raf = 0; if (!w.classList.contains('on')) return;
      const r = w.getBoundingClientRect(), vh = stage.clientHeight; if (r.bottom < -50 || r.top > vh + 50) return;
      const phone = innerWidth <= 760, mid = steps.map(s => { const b = s.getBoundingClientRect(); return phone ? b.top - vh * .56 : b.top + b.height / 2 - vh / 2; });
      let m = at[0], q = 0; for (let i = 0; i < mid.length - 1; i++) if (mid[i] <= 0) { const f = Math.max(0, Math.min(1, -mid[i] / (mid[i + 1] - mid[i]))); const e = f * f * (3 - 2 * f); m = at[i] + (at[i + 1] - at[i]) * e; q = lab[i] + (lab[i + 1] - lab[i]) * e; } if (mid[mid.length - 1] <= 0) m = at[at.length - 1];
      if (Math.abs(m - last) < .05) return; last = m;
      const k = map.clientWidth / 260, [x, y] = pt(m), W = stage.clientWidth;
      map.style.transform = 'translate3d(' + (W * (phone ? .5 : .68) - (x + 115) * k).toFixed(1) + 'px,' + (vh * (phone ? .27 : .54) - (y + 320) * k).toFixed(1) + 'px,0)';
      w.style.setProperty('--off', (1 - m / full).toFixed(4));
      D.textContent = Math.round(q / 5) * 5 + ' m'; M.textContent = m < 5 ? 'at BTS exit 1' : 'from BTS exit 1';
    }
    const ask = () => { if (!raf) raf = requestAnimationFrame(draw); };
    const set = () => { w.classList.toggle('on', !calm.matches); last = -1; if (calm.matches) { map.style.transform = ''; } ask(); };
    calm.addEventListener('change', set); addEventListener('scroll', ask, { passive: true }); addEventListener('resize', () => { last = -1; ask(); }); addEventListener('pageshown', () => { last = -1; ask(); }); set();
  });

  /* The planned house opens floor by floor: the top floor lifts first, then the next one down */
  $('.xp').forEach(x => {
    const st = x.querySelector('.xp-s'), box = x.querySelector('.xp-b'), head = x.querySelector('.xp-h'), im = $('.xp-i img', x), li = $('.xp-l li', x).reverse(), o = im.map(i => +i.dataset.o), F = 870 / 1295, GAP = .136, n = im.length; let raf = 0, last = -1;
    const c1 = v => Math.max(0, Math.min(1, v)), ez = t => t * t * (3 - 2 * t);
    function draw() {
      raf = 0; if (!x.classList.contains('on')) return;
      const r = x.getBoundingClientRect(), vh = st.clientHeight, vw = st.clientWidth; if (!vw || r.bottom < -50 || r.top > innerHeight + 50) return;
      const p = c1((65 - r.top) / (r.height - vh)), key = p.toFixed(4) + vw + vh; if (key === last) return; last = key;
      /* gap[i] is the space under floor i; the top gap opens first */
      const gap = im.map((_, i) => i ? ez(c1((p - .05 - (n - 1 - i) * .19) / .22)) : 0); let s = 0; const y = im.map((_, i) => o[i] + (s += gap[i]) * GAP);
      const phone = innerWidth <= 760, tall = phone || matchMedia('(max-width:1024px) and (orientation:portrait)').matches, pad = tall ? head.offsetTop + head.offsetHeight + 12 : 28, room = vh - pad - (phone ? 14 : 28), top = y[n - 1] + F, W0 = Math.min(phone ? vw - 2 * head.offsetLeft : vw * .52, room / (o[n - 1] + F)), W = Math.min(W0, room / top);
      const X = phone ? Math.max(6, (vw - W - 80) / 2) : Math.min(vw * .75 - W / 2, vw - W - 14), Y = pad + (room - W * top) / 2 + W * (top - F);
      box.style.setProperty('--w', W0 + 'px');
      im.forEach((e, i) => { e.style.transform = 'translate3d(' + X.toFixed(1) + 'px,' + (Y - y[i] * W).toFixed(1) + 'px,0) scale(' + (W / W0).toFixed(4) + ')'; });
      li.forEach((e, i) => { const on = i ? gap[i] > .45 : gap[1] > .8; e.classList.toggle('shown', on); e.style.transform = phone ? 'translate(' + Math.min(vw - 10, X + W + 50).toFixed(1) + 'px,' + (Y - y[i] * W + W * F * (i ? .2 : .88)).toFixed(1) + 'px) translate(-100%,-50%)' : 'translate(' + (X - 34).toFixed(1) + 'px,' + (Y - y[i] * W + W * F * .52).toFixed(1) + 'px) translate(-100%,-50%)'; });
    }
    const ask = () => { if (!raf) raf = requestAnimationFrame(draw); };
    /* on a phone held sideways there is no height to open into, so the open house is shown as it is */
    const set = () => { const on = !calm.matches && innerHeight >= 480; x.classList.toggle('on', on); last = -1; if (!on) { im.concat(li).forEach(e => { e.style.transform = ''; }); box.style.removeProperty('--w'); } ask(); };
    calm.addEventListener('change', set); addEventListener('scroll', ask, { passive: true }); addEventListener('resize', () => (!calm.matches && innerHeight >= 480) === x.classList.contains('on') ? ask() : set()); set();
  });

  /* The soi's cast: a few seconds of movement when they come into view, once more on a tap, then still */
  if (window.IntersectionObserver) { const seen = new IntersectionObserver(l => l.forEach(e => { if (e.isIntersecting) { e.target.classList.add('go'); seen.unobserve(e.target); } }), { threshold: .6 }); $('.ck').forEach(c => seen.observe(c)); }
  $('.ck').forEach(c => c.addEventListener('click', () => { c.classList.remove('go', 'hop'); c.getBoundingClientRect(); c.classList.add('go', 'hop'); }));

  /* Walk inside: the gate opens, then the 3D code loads. Nothing heavy loads before the tap. */
  const got = {}; const script = u => got[u] || (got[u] = new Promise((ok, no) => { const s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = () => { delete got[u]; no(); }; document.head.append(s); }));
  const webgl = () => { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; } };
  let busy = false;
  document.addEventListener('click', async e => {
    const b = e.target.closest('[data-tour]'); if (!b || busy) return; e.preventDefault(); busy = true;
    const no = b.dataset.tour, g = b.classList.contains('gate') ? b : null, say = g && g.querySelector('.go'), was = say && say.innerHTML;
    if (g) { g.classList.add('open'); say.textContent = 'Opening the gate'; }
    try {
      if (!webgl()) throw 0;
      const t0 = Date.now();
      if (!document.getElementById('tourcss')) { const l = document.createElement('link'); l.id = 'tourcss'; l.rel = 'stylesheet'; l.href = base + 'assets/tour.css'; document.head.append(l); await new Promise(r => { l.onload = l.onerror = r; }); }
      await script(base + 'assets/js/three-0.160.0.min.js'); await script(base + 'assets/js/tour-core.js'); await script(base + 'assets/js/tour-' + no + '.js');
      const w = calm.matches || !g ? 0 : 650 - (Date.now() - t0); if (w > 0) await new Promise(r => setTimeout(r, w));
      window['Tour' + no](base + 'assets/72/', b.dataset.start || undefined);
    } catch (err) {
      const f = document.querySelector('#rooms-' + no); const note = document.createElement('p'); note.className = 'door-n'; note.setAttribute('role', 'status');
      note.textContent = 'This browser could not open the 3D walk.' + (f && f.offsetParent ? ' The photos below show every room.' : ' The house page shows every room in pictures.'); if (!b.parentNode.querySelector('[role=status]')) b.after(note);
    }
    if (say) say.innerHTML = was; setTimeout(() => g && g.classList.remove('open'), 900); busy = false;
  });

  /* Who is open when: today's bars and a line for the present time */
  $('.when').forEach(w => { const n = bkk(), A = +w.dataset.a, B = +w.dataset.b, pc = h => Math.max(0, Math.min(100, (h - A) / (B - A) * 100));
    $('[data-bar]', w).forEach(r => { const H = JSON.parse(r.dataset.bar), off = (H.x || []).includes(n.on(0).toISOString().slice(0, 10)), L = off ? [] : H[n.d] || []; r.innerHTML = L.length ? L.map(([a, b]) => '<i style="left:' + pc(a) + '%;width:' + (pc(b) - pc(a)) + '%"><span>' + hm(a) + ' to ' + hm(b) + '</span></i>').join('') : '<em>Closed today</em>'; });
    const t = w.querySelector('.tnow'); if (n.h >= A && n.h <= B) { t.hidden = false; t.style.setProperty('--x', pc(n.h) / 100); }
    w.closest('section').querySelector('.day').textContent = 'Today, ' + ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][n.d]; });

  /* Directory filter */
  $('[data-filter]').forEach(s => { const u = document.getElementById(s.dataset.filter), q = document.getElementById('q'), c = document.getElementById('count');
    const run = () => { let n = 0; [...u.children].forEach(li => { const ok = (s.value === '' || li.dataset.type.split('|').includes(s.value)) && (!q.value || li.textContent.toLowerCase().includes(q.value.trim().toLowerCase())); li.hidden = !ok; n += ok; }); c.textContent = n === 1 ? '1 place' : n + ' places'; };
    s.addEventListener('change', run); q.addEventListener('input', run); s.closest('.tools').hidden = false; run(); });

  /* One language at a time on the listing page */
  $('.lgs').forEach(g => { g.hidden = false; const root = g.closest('main') || document; g.closest('section').classList.add('one'); const set = l => { $('.lg', root).forEach(e => { e.hidden = e.dataset.lg !== l; }); $('button', g).forEach(b => b.setAttribute('aria-pressed', b.dataset.lgb === l)); document.getElementById('ready').hidden = true; }; g.addEventListener('click', e => { const b = e.target.closest('[data-lgb]'); if (b) set(b.dataset.lgb); }); set(/^th/.test(navigator.language || '') ? 'th' : 'en'); });

  /* List a business: builds a message to send by phone, nothing is sent from the page */
  $('form[data-list]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault(); const v = n => f.elements[n].value.trim(), th = f.dataset.list === 'th', o = document.getElementById('msg'), lab = th ? ['ชื่อร้าน', 'ที่อยู่', 'เวลาเปิด-ปิด', 'เบอร์โทร', 'เพิ่มเติม'] : ['Name', 'Address', 'Opening hours', 'Phone', 'Notes'];
    o.textContent = (th ? 'ขอลงร้านในไกด์ซอยสุขุมวิท 95/1' : 'Please add this business to the Soi Sukhumvit 95/1 guide.') + '\n' + ['name', 'address', 'hours', 'phone', 'note'].map((k, i) => v(k) && lab[i] + ': ' + v(k)).filter(Boolean).join('\n');
    document.getElementById('sms').href = 'sms:+66631879655?&body=' + encodeURIComponent(o.textContent);
    const r = document.getElementById('ready'); r.hidden = false; r.focus(); r.scrollIntoView();
  }));
  document.addEventListener('click', async e => { const b = e.target.closest('[data-copy]'); if (!b) return; const t = document.getElementById(b.dataset.copy); let ok = false; try { await navigator.clipboard.writeText(t.textContent); ok = true; } catch (x) { const r = document.createRange(); r.selectNodeContents(t); const s = getSelection(); s.removeAllRanges(); s.addRange(r); try { ok = document.execCommand('copy'); } catch (y) {} } b.textContent = ok ? 'คัดลอกแล้ว / Copied' : 'เลือกข้อความแล้ว / Now copy it'; });
  document.addEventListener('click', e => { $('.menu[open]').forEach(m => { if (!m.contains(e.target) || e.target.closest('a')) m.open = false; }); });
})();
