/* Shared shell for the two walk-throughs: overlay, look-around, stops, floors.
   Loaded only when someone taps "Walk inside". Needs THREE (three-0.160.0.min.js). */
(function () {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;

  window.TourShell = function (opt) {
    const T = THREE, root = document.createElement('div');
    root.className = 'tour'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', opt.title);
    root.innerHTML =
      '<div class="tour-view"><canvas tabindex="0" role="img" aria-label="' + opt.title + ', 3D view. Arrow keys turn, Tab picks a stop, Escape closes."></canvas><div class="tour-spots"></div></div>' +
      '<div class="tour-top"><p class="tour-name"></p><p class="tour-label"></p><button class="tour-x" type="button">Close</button></div>' +
      '<div class="tour-floors" role="group" aria-label="Floors"></div>' +
      '<div class="tour-foot"><div class="tour-say" aria-live="polite"><b></b><span></span></div>' +
      '<div class="tour-step"><button type="button" class="tour-prev">Back</button><button type="button" class="tour-next">Next room</button></div></div>' +
      '<p class="tour-hint">' + opt.hint + '</p>';
    const q = s => root.querySelector(s), cv = q('canvas'), view = q('.tour-view'), spots = q('.tour-spots');
    q('.tour-name').textContent = opt.title; q('.tour-label').textContent = opt.label;
    if (opt.preview) root.classList.add('is-preview');
    document.body.append(root); document.documentElement.classList.add('tour-open');
    const back = document.activeElement;

    const R = new T.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' });
    R.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    const scene = new T.Scene(), cam = new T.PerspectiveCamera(60, 1, .04, 90);
    cam.rotation.order = 'YXZ';
    const S = { T, R, scene, cam, root, still, yaw: 0, pitch: 0, limit: null, busy: false, here: null, spotList: [], dirty: 2 };
    let raf = 0, dead = false, hintGone = false;

    S.size = () => {
      const w = view.clientWidth, h = view.clientHeight; if (!w || !h) return;
      R.setSize(w, h, false); cam.aspect = w / h;
      if (opt.fov) cam.fov = opt.fov(cam.aspect, S.here);
      cam.updateProjectionMatrix(); S.dirty = 2;
    };
    const ro = new ResizeObserver(S.size); ro.observe(view);

    const v = new T.Vector3();
    function place() {
      const taken = [], W = view.clientWidth, H = view.clientHeight;
      for (const s of S.spotList) s.far = s.pos.distanceTo(cam.position);
      for (const s of S.spotList.slice().sort((a, b) => a.far - b.far)) {
        v.copy(s.pos).project(cam); s.w = s.w || s.el.offsetWidth;
        const X = (v.x + 1) / 2 * W, Y = (1 - v.y) / 2 * H;
        let on = v.z < 1 && Math.abs(v.x) < .97 && Y > 60 && Y < H - 60 && !S.busy;
        if (on && view.clientWidth < 700 && X + s.w / 2 > view.clientWidth - 66 && Math.abs(Y - H / 2) < 140) on = false;
        /* two labels never sit on top of each other: the nearer one wins */
        if (on && taken.some(t => Math.abs(t.X - X) < (t.w + s.w) / 2 + 6 && Math.abs(t.Y - Y) < 50)) on = false;
        if (on) taken.push({ X, Y, w: s.w });
        s.el.style.opacity = on ? 1 : 0; s.el.style.visibility = on ? 'visible' : 'hidden'; s.el.style.pointerEvents = on ? 'auto' : 'none'; s.el.tabIndex = on ? 0 : -1;
        s.el.style.transform = 'translate(-50%,-50%) translate(' + ((v.x + 1) / 2 * view.clientWidth).toFixed(1) + 'px,' + ((1 - v.y) / 2 * view.clientHeight).toFixed(1) + 'px)';
      }
    }
    S.spots = list => {
      if (spots.contains(document.activeElement)) cv.focus({ preventScroll: true });
      spots.textContent = '';
      S.spotList = list.map(d => {
        const el = document.createElement('button'); el.type = 'button'; el.className = 'tour-spot' + (d.kind ? ' ' + d.kind : '');
        el.innerHTML = '<i></i>'; el.append(d.label); el.onclick = () => d.go(); spots.append(el);
        return { el, pos: d.pos };
      });
      S.dirty = 2;
    };
    S.say = (t, d) => { q('.tour-say b').textContent = t; q('.tour-say span').textContent = d || ''; };
    S.floors = (list, pick) => {
      const box = q('.tour-floors'); box.textContent = '';
      list.forEach(f => { const b = document.createElement('button'); b.type = 'button'; b.textContent = f.name; b.dataset.id = f.id; b.setAttribute('aria-label', f.id === 'g' ? 'Ground floor' : /oof/.test(f.name) ? 'Rooftop' : 'Floor ' + f.name); b.onclick = () => pick(f.id); box.append(b); });
    };
    S.floor = id => root.querySelectorAll('.tour-floors button').forEach(b => b.setAttribute('aria-pressed', b.dataset.id === id));
    S.steps = (p, n) => { q('.tour-prev').onclick = p; q('.tour-next').onclick = n; };
    S.tween = (ms, f) => new Promise(ok => {
      if (still || ms < 20) { f(1); S.dirty = 2; return ok(); }
      const t0 = performance.now(); S.busy = true;
      (function go(now) {
        if (dead) return ok();
        const k = Math.min(1, Math.max(0, (now - t0) / ms)); f(ease(k)); S.dirty = 2;
        k < 1 ? requestAnimationFrame(go) : (S.busy = false, ok());
      })(t0);
    });

    /* look around */
    let d = null, vy = 0, vp = 0, moved = 0;
    const clampLook = () => {
      const L = S.limit;
      if (L) { S.yaw = Math.max(L.y0, Math.min(L.y1, S.yaw)); S.pitch = Math.max(L.p0, Math.min(L.p1, S.pitch)); }
      else S.pitch = Math.max(-1.1, Math.min(1.1, S.pitch));
    };
    cv.addEventListener('pointerdown', e => { d = { x: e.clientX, y: e.clientY }; moved = 0; vy = vp = 0; try { cv.setPointerCapture(e.pointerId); } catch (_) {} });
    cv.addEventListener('pointermove', e => {
      if (!d) return;
      const k = cam.fov * Math.PI / 180 / view.clientHeight * 1.15, dx = e.clientX - d.x, dy = e.clientY - d.y;
      d.x = e.clientX; d.y = e.clientY; moved += Math.abs(dx) + Math.abs(dy);
      vy = dx * k; vp = dy * k; S.yaw += vy; S.pitch += vp; clampLook(); S.dirty = 2;
      if (moved > 24 && !hintGone) { hintGone = true; q('.tour-hint').classList.add('gone'); }
    });
    const up = e => { if (!d) return; d = null; if (moved < 8 && S.ontap && !S.busy) { const r = cv.getBoundingClientRect(); S.ontap(((e.clientX - r.left) / r.width) * 2 - 1, 1 - ((e.clientY - r.top) / r.height) * 2); } };
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', () => d = null);
    root.addEventListener('keydown', e => {
      const k = e.key;
      if (k === 'Escape') return S.close();
      if (k === 'ArrowLeft') S.yaw += .12; else if (k === 'ArrowRight') S.yaw -= .12;
      else if (k === 'ArrowUp' && e.target === cv) S.pitch += .07; else if (k === 'ArrowDown' && e.target === cv) S.pitch -= .07;
      else if (k === 'Tab') {
        const f = [...root.querySelectorAll('button,canvas')].filter(x => x.tabIndex >= 0), i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
        return;
      } else return;
      e.preventDefault(); clampLook(); S.dirty = 2;
    });

    setTimeout(() => q('.tour-hint') && q('.tour-hint').classList.add('gone'), 7000);
    (function loop() {
      if (dead) return; raf = requestAnimationFrame(loop);
      if (!d && !still && (Math.abs(vy) > .0002 || Math.abs(vp) > .0002)) { S.yaw += vy; S.pitch += vp; vy *= .92; vp *= .92; clampLook(); S.dirty = 2; }
      if (S.ontick) S.ontick();
      if (S.dirty > 0) { cam.rotation.set(S.pitch, S.yaw, 0); cam.updateMatrixWorld(); R.render(scene, cam); place(); S.dirty--; }
    })();
    S.clampLook = clampLook;
    const shut = () => {
      if (dead) return; dead = true; cancelAnimationFrame(raf); ro.disconnect(); R.dispose(); if (R.forceContextLoss) R.forceContextLoss();
      root.remove(); document.documentElement.classList.remove('tour-open'); if (back && back.focus) back.focus();
    };
    /* The phone's Back button closes the walk instead of leaving the page */
    let pushed = false; const gone = () => { removeEventListener('popstate', gone); pushed = false; shut(); };
    try { history.pushState({ tour: 1 }, ''); pushed = true; addEventListener('popstate', gone); } catch (e) {}
    S.close = () => { if (pushed) { history.back(); setTimeout(() => { if (pushed) gone(); }, 250); } else shut(); };
    q('.tour-x').onclick = () => S.close();
    setTimeout(() => cv.focus({ preventScroll: true }), 50); S.size();
    return S;
  };
})();
