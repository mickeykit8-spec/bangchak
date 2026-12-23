/* 72 House & Cafe: walk through real photographs.
   type "room"  a one-point photo projected onto the inside of a box, so stepping forward has real depth
   type "flat"  a photo on a curved screen you can look around
   type "360"   an equirectangular photo. To upgrade a stop, set type:'360' and point src at the new file. */
(function () {
  const W = 1295, H = 864;
  const STOPS = [
    { id: 'street', floor: 'g', src: 'street', type: 'flat', t: 'Outside No. 72', d: 'Look for the oak slats and the white window grille.', to: [['cafe', 650, 640, 'Go in']] },
    { id: 'cafe', floor: 'g', src: 'cafe', type: 'room', back: [528, 254, 795, 541], vp: [663, 443], t: 'Café', d: 'Ground floor, ceiling two storeys high. When you book the whole house, the café is closed to the public.', to: [['table', 330, 560, 'Long table'], ['kitchen', 616, 482, 'Kitchen'], ['room1', 700, 372, 'Up to 1.5'], ['street', 1180, 760, 'Outside']] },
    { id: 'table', floor: 'g', src: 'cafe-table', type: 'flat', t: 'Long table', d: 'Seats six, beside the front door.', to: [['cafe', 1180, 700, 'Back to the café']] },
    { id: 'kitchen', floor: 'g', src: 'kitchen', type: 'flat', t: 'Kitchen', d: 'Microwave, air fryer, kettle, sink and a portable electric stove. No oven for guests.', to: [['cafe', 120, 420, 'Back to the café']] },
    { id: 'room1', floor: '1.5', src: 'room1', type: 'room', back: [530, 348, 808, 610], vp: [668, 440], t: 'Room on floor 1.5', d: 'Queen bed and a sofa bed. No window. Uses the bathroom on the ground floor.', to: [['room1b', 660, 545, 'To the bed'], ['cafe', 1150, 760, 'Down to the café']] },
    { id: 'room1b', floor: '1.5', src: 'room1-bed', type: 'flat', t: 'Room on floor 1.5, the bed', d: 'Queen bed with the sofa bed beside it.', to: [['room1', 180, 640, 'Back'], ['famdoor', 90, 330, 'Up to floors 2 and 3']] },
    { id: 'famdoor', floor: '2-3', src: 'room3-door', type: 'flat', t: 'Family room, at the door', d: 'Floors 2 and 3 each have a family room: one queen and two singles, with a private bathroom.', to: [['family', 560, 560, 'Go in'], ['bath', 250, 430, 'Bathroom']] },
    { id: 'family', floor: '2-3', src: 'room3', type: 'room', back: [417, 254, 745, 516], vp: [607, 396], t: 'Family room', d: 'Three beds in a row, then a seat by the street window.', to: [['famwin', 580, 480, 'To the window'], ['fam2', 1110, 760, 'Turn around']] },
    { id: 'famwin', floor: '2-3', src: 'room2-window', type: 'room', back: [422, 166, 1047, 672], vp: [715, 400], t: 'Family room, window end', d: 'Sofa, two chairs, sheer and blackout curtains.', to: [['fam2', 200, 640, 'Turn around']] },
    { id: 'fam2', floor: '2-3', src: 'room2', type: 'flat', t: 'Family room, looking back', d: 'Desk, small fridge, and the way out to the stairs.', to: [['room4', 600, 440, 'Up to the penthouse'], ['family', 300, 720, 'Turn around']] },
    { id: 'bath', floor: '2-3', src: 'bath', type: 'flat', t: 'One of the bathrooms', d: 'Rain shower with hot water, hair dryer on the wall. Every room but 1.5 has its own.', to: [['famdoor', 1120, 600, 'Back to the room']] },
    { id: 'room4', floor: '4', src: 'room4', type: 'flat', t: 'Penthouse', d: 'Top floor: king bed, sofa bed, desk and a door to the terrace.', to: [['room4b', 860, 690, 'By the bed'], ['terrace', 610, 420, 'Out to the terrace']] },
    { id: 'room4b', floor: '4', src: 'room4-bed', type: 'flat', t: 'Penthouse, from the bed', d: 'TV on the wall, sofa bed round the corner.', to: [['terrace', 690, 440, 'Out to the terrace'], ['room4', 380, 640, 'Back']] },
    { id: 'terrace', floor: '4', src: 'terrace', type: 'flat', t: 'Terrace', d: 'Behind the penthouse, with steel stairs up to the roof.', to: [['roof', 1190, 330, 'Up to the roof'], ['room4', 430, 470, 'Penthouse']] },
    { id: 'roof', floor: 'roof', src: 'roof', type: 'flat', t: 'Rooftop', d: 'Open sky, folding table for four and a charcoal grill.', to: [['bbq', 710, 520, 'The grill'], ['roof2', 150, 760, 'Turn around'], ['terrace', 440, 480, 'Down the stairs']] },
    { id: 'roof2', floor: 'roof', src: 'roof-back', type: 'flat', t: 'Rooftop, other way', d: 'String lights run the length of the roof.', to: [['roof', 760, 560, 'Turn around']] },
    { id: 'bbq', floor: 'roof', src: 'roof-bbq', type: 'flat', t: 'The grill', d: 'Charcoal barbecue on wheels.', to: [['roof', 200, 760, 'Back']] }
  ];
  const FLOORS = [{ id: 'roof', name: 'Roof', at: 'roof' }, { id: '4', name: '4', at: 'room4' }, { id: '2-3', name: '2–3', at: 'famdoor' }, { id: '1.5', name: '1.5', at: 'room1' }, { id: 'g', name: 'G', at: 'cafe' }];
  const order = STOPS.map(s => s.id), by = Object.fromEntries(STOPS.map(s => [s.id, s]));

  window.Tour72 = function (base, start) {
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const HF = 74 * Math.PI / 180, f = (W / 2) / Math.tan(HF / 2);
    const S = TourShell({
      title: '72 House & Cafe', label: 'Real photos',
      hint: 'Drag to look around. Tap a white dot to walk there.',
      fov: a => Math.min(62, 2 * Math.atan(Math.tan(HF / 2) * .8 / a) * 180 / Math.PI + (a < 1 ? 62 : 0))
    });
    const T = S.T; S.scene.background = new T.Color(0x0f1a22);
    S.R.outputColorSpace = T.SRGBColorSpace;
    const loader = new T.TextureLoader(), cache = {};
    const tex = id => cache[id] || (cache[id] = new Promise((ok, no) => loader.load(base + by[id].src + '.webp', t => { t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; t.generateMipmaps = false; t.minFilter = T.LinearFilter; ok(t); }, undefined, no)));
    const V = (x, y, z) => new T.Vector3(x, y, z);

    function sheet(p00, p10, p01, p11, n, m, uv) {
      const pos = [], u = [], idx = [], a = V(), b = V(), c = V();
      for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) {
        a.lerpVectors(p00, p10, i / n); b.lerpVectors(p01, p11, i / n); c.lerpVectors(a, b, j / m);
        pos.push(c.x, c.y, c.z); const q = uv(c); u.push(q[0], q[1]);
        if (i < n && j < m) { const k = j * (n + 1) + i; idx.push(k, k + 1, k + n + 1, k + 1, k + n + 2, k + n + 1); }
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); g.setIndex(idx); return g;
    }
    function build(s, t) {
      const g = new T.Group(), m = new T.MeshBasicMaterial({ map: t, side: T.DoubleSide, transparent: true }); g.userData.m = m;
      const add = geo => g.add(new T.Mesh(geo, m));
      if (s.type === '360') { const sp = new T.SphereGeometry(20, 64, 32); sp.scale(-1, 1, 1); add(sp); g.userData.at = () => V(0, 0, -5); return g; }
      if (s.type === 'room') {
        const [x0, y0, x1, y1] = s.back, [cx, cy] = s.vp, D = 3.8 * f / (x1 - x0), k = D / f;
        const X0 = (x0 - cx) * k, X1 = (x1 - cx) * k, Y0 = (cy - y1) * k, Y1 = (cy - y0) * k, N = -.12;
        const uv = p => { const z = Math.min(-.02, p.z); return [(cx + p.x / -z * f) / W, 1 - (cy - p.y / -z * f) / H]; };
        /* clamp the photo at its own edge instead of smearing past it */
        const cl = p => { const q = uv(p); return [Math.max(.001, Math.min(.999, q[0])), Math.max(.001, Math.min(.999, q[1]))]; };
        const b = [V(X0, Y0, -D), V(X1, Y0, -D), V(X0, Y1, -D), V(X1, Y1, -D)], n = [V(X0, Y0, N), V(X1, Y0, N), V(X0, Y1, N), V(X1, Y1, N)];
        /* walls get finer slices near the camera, where projection bends most */
        const strip = (a0, a1, b0, b1) => { let last = 0; for (const e of [.35, .6, .78, .9, 1]) { const L = (p, q, r) => V().lerpVectors(p, q, r); add(sheet(L(b0, a0, last), L(b1, a1, last), L(b0, a0, e), L(b1, a1, e), 24, 24, cl)); last = e; } };
        add(sheet(b[0], b[1], b[2], b[3], 2, 2, cl));
        strip(n[0], n[1], b[0], b[1]); strip(n[2], n[3], b[2], b[3]); strip(n[0], n[2], b[0], b[2]); strip(n[1], n[3], b[1], b[3]);
        g.userData.at = (x, y) => V((x - cx) / f, (cy - y) / f, -1).multiplyScalar(3);
        g.userData.walk = Math.min(1.9, D * .3);
        g.userData.lim = { y0: -Math.atan((W - cx) / f), y1: Math.atan(cx / f), p0: -Math.atan((H - cy) / f), p1: Math.atan(cy / f) };
        return g;
      }
      const R0 = 6, n = 40, pos = [], u = [], idx = [], h = R0 * (H / W) * HF * 1.06;
      for (let i = 0; i <= n; i++) { const a = -HF / 2 + HF * i / n; for (const j of [0, 1]) { pos.push(Math.sin(a) * R0, (j - .5) * h, -Math.cos(a) * R0); u.push(i / n, j); } if (i < n) { const k = i * 2; idx.push(k, k + 2, k + 1, k + 2, k + 3, k + 1); } }
      const geo = new T.BufferGeometry(); geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); geo.setIndex(idx); add(geo);
      g.userData.at = (x, y) => { const a = (x / W - .5) * HF; return V(Math.sin(a) * R0 * .98, (.5 - y / H) * h, -Math.cos(a) * R0 * .98); };
      g.userData.walk = 1.1; const vh = Math.atan(h / 2 / R0);
      g.userData.lim = { y0: -HF / 2, y1: HF / 2, p0: -vh, p1: vh };
      return g;
    }
    function fit() { /* keep the view inside the photo */
      const s = S.g && S.g.userData; if (!s || !s.lim) { S.limit = null; return; }
      const vf = S.cam.fov * Math.PI / 360, hf = Math.atan(Math.tan(vf) * S.cam.aspect), L = s.lim, k = .96;
      const pair = (a, b, h) => a + h * k > b - h * k ? [(a + b) / 2, (a + b) / 2] : [a + h * k, b - h * k];
      const y = pair(L.y0, L.y1, hf), p = pair(L.p0, L.p1, vf);
      S.limit = { y0: y[0], y1: y[1], p0: p[0], p1: p[1] }; S.clampLook();
    }
    const fovFor = () => { /* biggest view that the photo can fill */
      const L = S.g.userData.lim, a = S.cam.aspect; if (!L) { S.cam.fov = 70; } else {
        const v = (L.p1 - L.p0) * .92, h = 2 * Math.atan(Math.tan(v / 2) * a), hmax = (L.y1 - L.y0) * .9;
        const vf = h > hmax ? 2 * Math.atan(Math.tan(hmax / 2) / a) : v; S.cam.fov = Math.min(66, vf * 180 / Math.PI);
      } S.cam.updateProjectionMatrix(); fit();
    };
    const oldSize = S.size; S.size = () => { oldSize(); if (S.g) fovFor(); };
    addEventListener('resize', () => setTimeout(() => S.g && fovFor(), 60));

    async function go(id, from) {
      if (S.busy || (S.here && S.here.id === id)) return; S.busy = true;
      const s = by[id]; let t;
      try { t = await tex(id); } catch (_) { S.busy = false; S.say(s.t, 'This photo did not load. Check your connection and tap again.'); return; }
      const old = S.g, g = build(s, t), m = g.userData.m; m.opacity = 0; g.renderOrder = 1; S.spots([]);
      const c0 = S.cam.position.clone(), dir = V();
      if (from) dir.copy(from).sub(c0).normalize().multiplyScalar(old && old.userData.walk || 1); else dir.set(0, 0, -.5);
      if (old) await S.tween(620, k => { S.cam.position.copy(c0).addScaledVector(dir, k); });
      S.busy = true; S.scene.add(g); S.g = g; S.here = s;
      const y0 = S.yaw, piv = new T.Group();
      if (old) { S.scene.remove(old); old.position.copy(S.cam.position).multiplyScalar(-1); piv.add(old); S.scene.add(piv); old.userData.m.depthWrite = false; m.depthTest = false; }
      S.cam.position.set(0, 0, 0);
      fovFor(); S.yaw = S.limit ? (S.limit.y0 + S.limit.y1) / 2 : 0; S.pitch = 0; S.clampLook(); piv.rotation.y = S.yaw - y0;
      S.say(s.t, s.d); S.floor(s.floor);
      await S.tween(old ? 380 : 500, k => { m.opacity = k; S.cam.position.z = (1 - k) * .35; });
      if (old) { S.scene.remove(piv); old.children.forEach(o => o.geometry.dispose()); old.userData.m.dispose(); }
      m.opacity = 1; m.transparent = false; m.depthTest = true; m.needsUpdate = true; S.busy = false;
      S.spots(s.to.map(([to, x, y, label]) => { const p = g.userData.at(x, y); return { pos: p, label, go: () => go(to, p) }; }));
      s.to.forEach(o => tex(o[0]).catch(() => {}));
      root.dispatchEvent(new CustomEvent('tour:stop', { detail: id, bubbles: true }));
    }
    const root = S.root;
    S.floors(FLOORS, id => go(FLOORS.find(x => x.id === id).at));
    const step = n => () => go(order[(order.indexOf(S.here.id) + n + order.length) % order.length]);
    S.steps(step(-1), step(1));
    /* a small sideways lean while looking gives the photo rooms real parallax */
    S.ontick = () => { if (S.busy || !S.here || still) return; const lean = S.here.type === 'room' ? -Math.sin(S.yaw) * .32 : 0; if (Math.abs(S.cam.position.x - lean) > .002) { S.cam.position.x += (lean - S.cam.position.x) * .12; S.dirty = 2; } };
    S.go = go; go(start || 'street');
    return S;
  };
  window.Tour72.stops = STOPS;
})();
