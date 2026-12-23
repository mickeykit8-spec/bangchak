/* Thaithong 73: a walk-in model built from the measured floor plan (metres).
   Design preview. Everything that a designer may change sits in THEME and the furniture blocks.
   When real rooms exist, add an equirectangular photo to a stop as photo360:'file.webp' and it replaces the model there.
   Axes: x 0 to 3.8 across, z 0 at the back wall to 13.6 at the street, y up. */
(function () {
  const THEME = {
    plaster: 0xE9E6DF, concrete: 0xA9A6A0, ceiling: 0xF1EFEA, tile: 0x8F8D89, wood: 0xB58A5E, walnut: 0x5B3B26, olive: 0x67693F,
    orange: 0xB4501F, navy: 0x233B52, steel: 0xC5C9CC, black: 0x1B1E21, white: 0xF5F3EE, linen: 0xE6E0D4, rug: 0x8A3626, mustard: 0xC9983F, sage: 0x5D7A52, wet: 0xDDE4E4
  };
  const W = 3.8, D = 13.6, U = 1.9, L15 = 2.7, F2 = 5.7, F3 = 8.8, F4 = 11.9, HP = .45;
  /* Heights are assumed: the plan has none. About 3.0 m a floor, 2.55 m under the loft. */

  const STOPS = [
    { id: 'door', floor: 'g', p: [3.1, HP, 12.55], look: [1.3, 3.0, 5.5], t: 'Front door', d: 'You come in from the soi. The front half is open two storeys up.' },
    { id: 'living', floor: 'g', p: [2.95, HP, 9.1], look: [.2, 1.1, 10.2], t: 'Living room', d: 'Sofa on one wall, TV on the other. The house is 3.8 m wide.' },
    { id: 'dining', floor: 'g', p: [1.55, 0, 7.05], look: [1.2, .95, 3.4], t: 'Dining and kitchen', d: 'Under the loft: a table for four, then the kitchen along the left wall.' },
    { id: 'bath1', floor: 'g', p: [2.2, 0, .3], look: [3.3, .55, 1.5], t: 'Bathroom 1 and laundry', d: 'At the back of the ground floor, with the washing machine beside it.' },
    { id: 'loft', floor: '1.5', p: [2.3, L15, 5.9], look: [.4, L15 + .7, 2.8], t: 'Loft lounge', d: 'Looks down over the living room.' },
    { id: 'loftview', floor: '1.5', p: [1.3, L15, 5.95], look: [2.1, 2.1, 11.8], t: 'Loft rail', d: 'The view back to the street window.' },
    { id: 'bath2', floor: '2', p: [1.45, F2, U + 3.6], look: [.7, F2 + .9, U + .6], t: 'Bathroom 2', d: 'The second and last bathroom. Floor 3 has none.' },
    { id: 'bed1', floor: '2', p: [3.1, F2, U + 5.5], look: [.8, F2 + .9, U + 8.0], t: 'Bedroom 1', d: 'One queen and two singles in the long front room, with a curtain between.' },
    { id: 'bed1w', floor: '2', p: [3.1, F2, U + 8.3], look: [.9, F2 + 1.0, U + 11.4], t: 'Bedroom 1, street end', d: 'The two singles, then the window and a narrow balcony.' },
    { id: 'bed2', floor: '3', p: [3.15, F3, U + 5.3], look: [.8, F3 + .95, U + 8.2], t: 'Bedroom 2', d: 'Queen bed. The sliding glass wall is already in the house.' },
    { id: 'bed3', floor: '3', p: [3.1, F3, U + 8.5], look: [.8, F3 + .95, U + 11.2], t: 'Bedroom 3', d: 'Queen bed at the street end. You reach it through bedroom 2.' },
    { id: 'top', floor: '4', p: [2.2, F4, U + 4.6], look: [1.9, F4 + .8, U + 10.5], t: 'Top floor', d: 'Planned as a hang-out space later: floor cushions, low table, fans.' }
  ];
  const FLOORS = [{ id: '4', name: '4', at: 'top' }, { id: '3', name: '3', at: 'bed2' }, { id: '2', name: '2', at: 'bed1' }, { id: '1.5', name: '1.5', at: 'loft' }, { id: 'g', name: 'G', at: 'living' }];

  /* ---------- small painted textures, made in the browser ---------- */
  function paint(T, w, h, fn, rx, ry) {
    const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h);
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(rx || 1, ry || 1); t.anisotropy = 8; return t;
  }
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const hex = c => '#' + c.toString(16).padStart(6, '0');
  const shade = (c, k) => { const f = v => Math.max(0, Math.min(255, Math.round(v * k))); return 'rgb(' + f(c >> 16) + ',' + f(c >> 8 & 255) + ',' + f(c & 255) + ')'; };
  const speck = (g, w, h, n, a) => { for (let i = 0; i < n; i++) { g.fillStyle = rnd() > .5 ? 'rgba(255,255,255,' + a + ')' : 'rgba(0,0,0,' + a + ')'; const r = 1 + rnd() * 3; g.fillRect(rnd() * w, rnd() * h, r, r); } };
  const cloud = (g, w, h, n, a) => { for (let i = 0; i < n; i++) { const x = rnd() * w, y = rnd() * h, r = 30 + rnd() * 120, q = g.createRadialGradient(x, y, 0, x, y, r), k = rnd() > .5 ? '255,255,255' : '40,38,34'; q.addColorStop(0, 'rgba(' + k + ',' + a + ')'); q.addColorStop(1, 'rgba(' + k + ',0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); } };

  function house(T, scene) {
    const TX = {
      wood: paint(T, 512, 512, (g, w, h) => { for (let r = 0; r < 8; r++) { let x = -rnd() * 200; while (x < w) { const l = 180 + rnd() * 160; g.fillStyle = shade(THEME.wood, .86 + rnd() * .24); g.fillRect(x, r * 64, l, 64); for (let i = 0; i < 12; i++) { g.strokeStyle = 'rgba(60,35,15,' + (.04 + rnd() * .08) + ')'; g.beginPath(); const y = r * 64 + rnd() * 64; g.moveTo(x, y); g.bezierCurveTo(x + l / 3, y + rnd() * 8 - 4, x + l / 1.5, y + rnd() * 8 - 4, x + l, y); g.stroke(); } g.fillStyle = 'rgba(40,20,8,.45)'; g.fillRect(x + l - 1, r * 64, 1.4, 64); x += l; } g.fillStyle = 'rgba(40,20,8,.45)'; g.fillRect(0, r * 64, w, 1.4); } }),
      tile: paint(T, 512, 512, (g, w, h) => { g.fillStyle = hex(THEME.tile); g.fillRect(0, 0, w, h); cloud(g, w, h, 46, .07); speck(g, w, h, 900, .05); g.strokeStyle = 'rgba(235,235,232,.5)'; g.lineWidth = 3; for (const p of [0, 256]) { g.strokeRect(p, -4, 256, 530); g.strokeRect(-4, p, 530, 256); } }),
      conc: paint(T, 1024, 512, (g, w, h) => { g.fillStyle = hex(THEME.concrete); g.fillRect(0, 0, w, h); cloud(g, w, h, 90, .022); speck(g, w, h, 2600, .045); g.strokeStyle = 'rgba(50,48,44,.32)'; g.lineWidth = 2; for (let x = 0; x <= w; x += 256) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } g.beginPath(); g.moveTo(0, 256); g.lineTo(w, 256); g.stroke(); g.fillStyle = 'rgba(40,38,35,.45)'; for (let x = 64; x < w; x += 128) for (let y = 64; y < h; y += 128) { g.beginPath(); g.arc(x, y, 3.4, 0, 7); g.fill(); } }),
      plas: paint(T, 512, 512, (g, w, h) => { g.fillStyle = hex(THEME.plaster); g.fillRect(0, 0, w, h); cloud(g, w, h, 30, .035); speck(g, w, h, 1200, .018); }),
      wal: paint(T, 512, 128, (g, w, h) => { g.fillStyle = hex(THEME.walnut); g.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { g.strokeStyle = (rnd() > .5 ? 'rgba(20,8,0,' : 'rgba(190,130,85,') + (.05 + rnd() * .12) + ')'; g.beginPath(); const y = rnd() * h; g.moveTo(0, y); g.bezierCurveTo(170, y + rnd() * 14 - 7, 340, y + rnd() * 14 - 7, 512, y); g.stroke(); } }),
      wtile: paint(T, 256, 256, (g, w, h) => { g.fillStyle = '#5d6b5f'; g.fillRect(0, 0, w, h); for (let y = 0; y < 8; y++) for (let x = 0; x < 4; x++) { g.fillStyle = shade(0xB9C9C2, .93 + rnd() * .1); g.fillRect(x * 64 + 1.5, y * 32 + 1.5, 61, 29); } }),
      gtile: paint(T, 256, 256, (g, w, h) => { g.fillStyle = '#2f3323'; g.fillRect(0, 0, w, h); for (let y = 0; y < 8; y++) for (let x = 0; x < 4; x++) { g.fillStyle = shade(THEME.olive, .85 + rnd() * .35); g.fillRect(x * 64 + 1.5, y * 32 + 1.5, 61, 29); } }),
      rug: paint(T, 512, 512, (g, w, h) => { g.fillStyle = hex(THEME.rug); g.fillRect(0, 0, w, h); g.fillStyle = '#d9b987'; g.fillRect(24, 24, w - 48, 8); g.fillRect(24, h - 32, w - 48, 8); g.fillRect(24, 24, 8, h - 48); g.fillRect(w - 32, 24, 8, h - 48); for (let y = 0; y < 6; y++) for (let x = 0; x < 6; x++) { const X = 76 + x * 72, Y = 76 + y * 72; g.save(); g.translate(X, Y); g.rotate(Math.PI / 4); g.fillStyle = (x + y) % 2 ? '#23364a' : '#d9b987'; g.fillRect(-20, -20, 40, 40); g.fillStyle = hex(THEME.rug); g.fillRect(-9, -9, 18, 18); g.restore(); } for (let i = 0; i < 512; i += 3) { g.fillStyle = 'rgba(0,0,0,.05)'; g.fillRect(0, i, w, 1); } }),
      fab: paint(T, 128, 128, (g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); for (let i = 0; i < 128; i += 3) { g.fillStyle = 'rgba(0,0,0,.07)'; g.fillRect(i, 0, 1, h); g.fillRect(0, i, w, 1); } }),
      sky: paint(T, 256, 256, (g, w, h) => { const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, '#dfeaf2'); q.addColorStop(.62, '#f7f5ee'); q.addColorStop(1, '#d8d3c6'); g.fillStyle = q; g.fillRect(0, 0, w, h); g.fillStyle = '#a9bdd8'; g.fillRect(0, 92, 96, 164); g.fillStyle = '#eee9cf'; g.fillRect(98, 104, 84, 152); g.fillStyle = '#e8c8c2'; g.fillRect(184, 96, 72, 160); g.fillStyle = 'rgba(70,90,110,.5)'; for (let x = 10; x < 250; x += 29) for (const y of [116, 168, 214]) g.fillRect(x, y, 18, 26); }),
      blob: paint(T, 128, 128, (g) => { const q = g.createRadialGradient(64, 64, 8, 64, 64, 64); q.addColorStop(0, 'rgba(20,14,8,.55)'); q.addColorStop(.6, 'rgba(20,14,8,.25)'); q.addColorStop(1, 'rgba(20,14,8,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); }),
      edge: paint(T, 8, 64, (g) => { const q = g.createLinearGradient(0, 0, 0, 64); q.addColorStop(0, 'rgba(25,18,10,0)'); q.addColorStop(1, 'rgba(25,18,10,.34)'); g.fillStyle = q; g.fillRect(0, 0, 8, 64); })
    };
    const cache = {};
    const mat = (c, o) => { o = o || {}; const k = c + JSON.stringify([o.r, o.m, o.t && o.t.uuid, o.a, o.e]); return cache[k] || (cache[k] = new T.MeshStandardMaterial({ color: o.t ? 0xffffff : c, map: o.t || null, roughness: o.r == null ? .82 : o.r, metalness: o.m || 0, transparent: o.a != null, opacity: o.a == null ? 1 : o.a, emissive: o.e || 0, emissiveIntensity: o.e ? 1 : 0, envMapIntensity: .55 })); };
    const surf = (tx, sx, sy) => { const t = tx.clone(); t.needsUpdate = true; t.repeat.set(sx, sy); return mat(0, { t }); };
    const G = new T.Group(); scene.add(G); const floors = [];
    const put = (m, x, y, z, sh) => { m.position.set(x, y, z); m.castShadow = sh !== 0 && sh !== 2; m.receiveShadow = sh !== 0; G.add(m); return m; };
    const box = (x, y, z, w, h, d, c, o) => put(new T.Mesh(new T.BoxGeometry(w, h, d), c.isMaterial ? c : mat(c, o)), x + w / 2, y + h / 2, z + d / 2, o && o.s);
    /* soft-cornered box, for upholstery */
    const soft = (x, y, z, w, h, d, c, r, o) => {
      r = Math.min(r || .06, w / 2.1, h / 2.1, d / 2.1); const s = new T.Shape(), a = w / 2 - r, b = h / 2 - r;
      s.absarc(a, b, r, 0, Math.PI / 2); s.absarc(-a, b, r, Math.PI / 2, Math.PI); s.absarc(-a, -b, r, Math.PI, Math.PI * 1.5); s.absarc(a, -b, r, Math.PI * 1.5, Math.PI * 2);
      const g = new T.ExtrudeGeometry(s, { depth: d - 2 * r, bevelEnabled: true, bevelThickness: r, bevelSize: 0, bevelSegments: 4, curveSegments: 6 }); g.translate(0, 0, -(d - 2 * r) / 2);
      const m = mat(c, Object.assign({ r: .95 }, o)); return put(new T.Mesh(g, m), x + w / 2, y + h / 2, z + d / 2);
    };
    const cyl = (x, y, z, r1, r2, h, c, o) => put(new T.Mesh(new T.CylinderGeometry(r1, r2, h, 28, 1, !!(o && o.open)), mat(c, o)), x, y + h / 2, z, o && o.s);
    const plane = (w, h, m) => new T.Mesh(new T.PlaneGeometry(w, h), m);
    const blob = (x, y, z, w, d, k) => { const m = plane(w, d, new T.MeshBasicMaterial({ map: TX.blob, transparent: true, depthWrite: false, opacity: k || 1 })); m.rotation.x = -Math.PI / 2; m.position.set(x, y + .012, z); m.renderOrder = 2; G.add(m); };
    const rim = (x, y, z, len, rot, up, dep) => { /* soft dark edge where surfaces meet */
      const m = plane(len, dep || .4, new T.MeshBasicMaterial({ map: TX.edge, transparent: true, depthWrite: false })); m.rotation.order = 'YXZ'; m.rotation.y = rot; m.rotation.x = up ? Math.PI / 2 : -Math.PI / 2; m.position.set(x, y, z); m.renderOrder = 1; G.add(m);
    };
    const floor = (y, x0, x1, z0, z1, tx, sc, id) => { const m = plane(x1 - x0, z1 - z0, surf(tx, (x1 - x0) / sc, (z1 - z0) / sc)); m.rotation.x = -Math.PI / 2; m.position.set((x0 + x1) / 2, y, (z0 + z1) / 2); m.receiveShadow = true; m.userData = { floor: id, y }; G.add(m); floors.push(m); return m; };
    const wallZ = (x, y, z0, z1, h, face, m) => { const p = plane(z1 - z0, h, m || surf(TX.plas, (z1 - z0) / 3, h / 3)); p.rotation.y = face * Math.PI / 2; p.position.set(x, y + h / 2, (z0 + z1) / 2); p.receiveShadow = true; G.add(p); };
    const ceil = (y, z0, z1, m, x0, x1) => { x0 = x0 || 0; x1 = x1 || W; const p = plane(x1 - x0, z1 - z0, m || mat(THEME.ceiling)); p.rotation.x = Math.PI / 2; p.position.set((x0 + x1) / 2, y, (z0 + z1) / 2); G.add(p); };
    const room = (y, z0, z1, h) => { rim(.2, y + .006, (z0 + z1) / 2, z1 - z0, Math.PI / 2); rim(W - .2, y + .006, (z0 + z1) / 2, z1 - z0, -Math.PI / 2); rim(.2, y + h - .006, (z0 + z1) / 2, z1 - z0, Math.PI / 2, 1); rim(W - .2, y + h - .006, (z0 + z1) / 2, z1 - z0, -Math.PI / 2, 1); };
    const beam = (y, z, h) => box(0, y - h, z - .1, W, h, .2, THEME.ceiling, { s: 2 });
    const cols = (y, h, zs) => zs.forEach(z => { box(0, y, z - .1, .1, h, .2, THEME.plaster, { s: 2 }); box(W - .1, y, z - .1, .1, h, .2, THEME.plaster, { s: 2 }); });

    /* ---------- furniture ---------- */
    const legs = (x, y, z, w, d, h, c, t) => { t = t || .035; [[0, 0], [w - t, 0], [0, d - t], [w - t, d - t]].forEach(([a, b]) => box(x + a, y, z + b, t, h, t, c)); };
    const cushion = (x, y, z, c, rz) => { const m = soft(x, y, z, .16, .4, .42, c, .07, { t: null }); m.rotation.z = rz || -.22; };
    const chair = (x, y, z, ry, c) => { const g0 = G.children.length; legs(-.2, 0, -.2, .4, .4, .44, THEME.black, .024); soft(-.21, .43, -.21, .42, .05, .42, c, .02); soft(-.21, .62, .17, .42, .24, .035, c, .015); box(-.18, .44, .18, .024, .3, .024, THEME.black); box(.156, .44, .18, .024, .3, .024, THEME.black); const g = new T.Group(); while (G.children.length > g0) g.add(G.children[g0]); g.position.set(x, y, z); g.rotation.y = ry; G.add(g); blob(x, y, z, .7, .7, .7); };
    const plant = (x, y, z, s) => { cyl(x, y, z, .17 * s, .13 * s, .3 * s, THEME.linen); blob(x, y, z, .7 * s, .7 * s); const m = new T.MeshStandardMaterial({ color: THEME.sage, roughness: .8, side: T.DoubleSide }); for (let i = 0; i < 16; i++) { const l = (.45 + rnd() * .5) * s, sh = new T.Shape(); sh.moveTo(0, 0); sh.quadraticCurveTo(.075 * s, l * .5, 0, l); sh.quadraticCurveTo(-.075 * s, l * .5, 0, 0); const q = new T.Mesh(new T.ShapeGeometry(sh, 6), m); q.position.set(x, y + .28 * s, z); q.rotation.order = 'YXZ'; q.rotation.y = i * 2.4; q.rotation.x = .15 + rnd() * .75; q.castShadow = true; G.add(q); } };
    const bed = (y, z, w, c1, c2) => { const l = 2.05; blob(l / 2, y, z + w / 2, 2.7, w + .7); box(.02, y + .12, z, l, .17, w, surf(TX.wal, 2, .5)); box(.02, y, z, .06, 1.02, w, surf(TX.wal, 1, 1)); legs(.1, y, z + .05, l - .16, w - .1, .13, THEME.walnut, .05); soft(.09, y + .27, z + .03, l - .1, .22, w - .06, THEME.white, .08); soft(.72, y + .33, z - .01, l - .76, .2, w + .02, c1, .07, { r: 1 }); soft(1.5, y + .37, z - .02, .52, .18, w + .04, c2, .06, { r: 1 }); const n = w > 1.2 ? 2 : 1, pw = w > 1.2 ? .62 : .6; for (let i = 0; i < n; i++) { const m = soft(.14, y + .46, z + (w - n * pw - (n - 1) * .08) / 2 + i * (pw + .08), .42, .15, pw, THEME.white, .07); m.rotation.z = .3; } };
    const side = (y, z) => { box(.03, y + .14, z, .4, .34, .4, surf(TX.wal, 1, 1)); legs(.05, y, z + .02, .36, .36, .15, THEME.black, .02); cyl(.22, y + .48, z + .2, .055, .075, .16, THEME.orange); cyl(.22, y + .63, z + .2, .08, .13, .17, 0xfff3da, { e: 0xffd9a0, s: 0 }); };
    const pend = (x, y, z, top) => { cyl(x, y + .2, z, .006, .006, top - y - .2, THEME.black, { s: 0 }); const m = cyl(x, y, z, .05, .21, .19, THEME.olive, { open: true, r: .5 }); m.material = m.material.clone(); m.material.side = T.DoubleSide; const b = new T.Mesh(new T.SphereGeometry(.05, 16, 12), new T.MeshBasicMaterial({ color: 0xffe9c4 })); b.position.set(x, y + .04, z); G.add(b); };
    const art = (x, y, z, w, h, ry, a, b, c) => { const t = paint(T, 128, 160, (g) => { g.fillStyle = a; g.fillRect(0, 0, 128, 160); g.fillStyle = b; g.beginPath(); g.arc(64, 62, 36, 0, 7); g.fill(); g.fillStyle = c; g.fillRect(0, 104, 128, 56); }); const f = new T.Group(), k = new T.Mesh(new T.BoxGeometry(w + .05, h + .05, .03), mat(THEME.walnut)); const p = plane(w, h, mat(0, { t })); p.position.z = .017; f.add(k, p); f.position.set(x, y, z); f.rotation.y = ry; G.add(f); };
    const rail = (x0, x1, y, z) => { box(x0, y + .92, z - .02, x1 - x0, .04, .04, THEME.black); box(x0, y + .78, z - .008, x1 - x0, .016, .016, THEME.black); box(x0, y + .1, z - .008, x1 - x0, .016, .016, THEME.black); for (let x = x0, i = 0; x <= x1 + .001; x += .12, i++) { box(x - .006, y + .02, z - .006, .012, .9, .012, THEME.black); if (i % 2) { const q = new T.Mesh(new T.OctahedronGeometry(.032), mat(THEME.black)); q.position.set(x, y + (i % 4 === 1 ? .32 : .56), z); G.add(q); } } };
    const curtain = (x0, x1, y, z, h, c, a) => { const n = Math.round((x1 - x0) / .05), g = new T.PlaneGeometry(x1 - x0, h, n * 2, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin(p.getX(i) * 52) * .035); g.computeVertexNormals(); const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: c, roughness: 1, side: T.DoubleSide, transparent: a != null, opacity: a == null ? 1 : a })); m.position.set((x0 + x1) / 2, y + h / 2, z); m.castShadow = a == null; m.receiveShadow = true; G.add(m); };
    const stair = (y, z0, len, rise, n) => { const t = surf(TX.conc, .4, .2); for (let i = 0; i < n; i++) { box(2.92, y + rise * i / n, z0 + len * i / n, .88, rise / n, len / n + .03, t); box(2.92, y + rise * (i + 1) / n - .03, z0 + len * i / n - .02, .88, .032, len / n + .03, surf(TX.wal, 1, .3)); } };
    const windowWall = (y, z, h, sill, top, x0, x1) => { /* street front with glazing */
      box(0, y, z, W, sill, .1, THEME.plaster, { s: 2 }); box(0, y + top, z, W, h - top, .1, THEME.plaster, { s: 2 }); box(0, y + sill, z, x0, top - sill, .1, THEME.plaster, { s: 2 }); box(x1, y + sill, z, W - x1, top - sill, .1, THEME.plaster, { s: 2 });
      const n = 4, w = (x1 - x0) / n; for (let i = 0; i <= n; i++) box(x0 + i * w - .02, y + sill, z + .02, .04, top - sill, .05, THEME.white, { s: 2 }); box(x0, y + sill, z + .02, x1 - x0, .04, .05, THEME.white, { s: 2 }); box(x0, y + top - .04, z + .02, x1 - x0, .04, .05, THEME.white, { s: 2 });
      const s = plane(9, 7, new T.MeshBasicMaterial({ map: TX.sky, toneMapped: false })); s.rotation.y = Math.PI; s.position.set(W / 2, y + 1.7, z + 2.6); G.add(s); };

    /* ---------- ground floor ---------- */
    floor(0, 0, W, 0, 7.5, TX.tile, 1.2, 'g'); floor(HP, 0, W, 7.5, D, TX.tile, 1.2, 'g'); floor(HP, 2.8, W, 6.6, 7.5, TX.tile, 1.2, 'g');
    box(0, 0, 7.48, 2.8, HP, .03, surf(TX.conc, .8, .15)); box(2.3, 0, 6.6, .25, .15, .9, surf(TX.conc, .1, .3)); box(2.55, 0, 6.6, .25, .3, .9, surf(TX.conc, .1, .3)); box(2.78, 0, 6.6, .03, HP, .9, surf(TX.conc, .3, .15));
    wallZ(0, 0, 0, D, F2, 1); wallZ(W, 0, 0, D, F2, -1, surf(TX.conc, 4, 1.8)); cols(0, F2, [6.7, 10.1]);
    ceil(F2 - .15, 6.6, D, surf(TX.conc, 1.2, 2)); beam(F2 - .15, 10.1, .3); ceil(L15 - .15, 1.8, 6.6, surf(TX.conc, 1.2, 1.6));
    room(HP, 7.5, D, F2 - HP - .15); room(0, 1.9, 6.6, L15 - .15);
    /* street front: 2.5 m window, recessed door on the right */
    { const x = 2.55; box(0, HP, D, x, .35, .1, THEME.plaster, { s: 2 }); box(0, 3.1, D - 0, W, 2.6, .1, THEME.plaster, { s: 2 }); for (const a of [0, .84, 1.67, 2.5]) box(a, HP + .35, D + .02, .05, 2.3, .06, THEME.black, { s: 2 }); box(0, HP + .35, D + .02, x, .05, .06, THEME.black, { s: 2 }); box(0, 3.05, D + .02, x, .05, .06, THEME.black, { s: 2 });
      box(x, HP, D - 1.0, .06, 2.65, 1.1, THEME.plaster, { s: 2 }); box(x, 3.1, D - 1.0, W - x, 2.6, .06, THEME.plaster, { s: 2 }); box(x + .06, HP, D - 1.02, .14, 2.65, .06, THEME.plaster, { s: 2 }); box(3.66, HP, D - 1.02, .14, 2.65, .06, THEME.plaster, { s: 2 }); box(x + .2, HP, D - 1.02, .91, 2.65, .05, surf(TX.wal, 1, 2)); cyl(x + .3, HP + .9, D - 1.06, .012, .012, .5, THEME.steel, { m: .8, r: .3 });
      const s = plane(9, 9, new T.MeshBasicMaterial({ map: TX.sky, toneMapped: false })); s.rotation.y = Math.PI; s.position.set(1.9, 3.2, D + 3); G.add(s); for (const a of [0, 1.24, 2.5, 3.75]) box(a, 3.55, D - .04, .05, 1.6, .06, THEME.black, { s: 2 }); const up = plane(W, 1.6, new T.MeshBasicMaterial({ map: TX.sky, toneMapped: false })); up.rotation.y = Math.PI; up.position.set(W / 2, 4.35, D - .012); G.add(up); }
    /* living: sofa left, TV right */
    { const y = HP, r = plane(1.75, 2.5, surf(TX.rug, 1, 1)); r.rotation.x = -Math.PI / 2; r.position.set(1.75, y + .015, 9.9); r.receiveShadow = true; G.add(r);
      blob(.6, y, 9.9, 1.6, 3); legs(.08, y, 8.8, .82, 2.2, .14, THEME.walnut, .05); soft(.04, y + .13, 8.75, .94, .24, 2.3, THEME.navy, .06); soft(.04, y + .2, 8.75, .24, .64, 2.3, THEME.navy, .09); soft(.04, y + .2, 8.72, .94, .42, .2, THEME.navy, .08); soft(.04, y + .2, 10.88, .94, .42, .2, THEME.navy, .08); soft(.24, y + .34, 8.92, .72, .17, .97, THEME.navy, .07); soft(.24, y + .34, 9.9, .72, .17, .97, THEME.navy, .07);
      cushion(.3, y + .5, 9.0, THEME.mustard); cushion(.3, y + .5, 10.4, THEME.orange); cushion(.34, y + .48, 10.0, THEME.linen, -.3);
      cyl(1.75, y + .36, 9.9, .42, .42, .04, 0, { t: TX.wal }); cyl(1.75, y, 9.9, .03, .16, .36, THEME.black); blob(1.75, y, 9.9, 1.1, 1.1); cyl(1.65, y + .4, 9.8, .06, .045, .12, THEME.orange); box(1.8, y + .4, 9.92, .22, .03, .16, THEME.sage);
      box(3.38, y + .18, 9.0, .4, .36, 1.8, surf(TX.wal, 2, .6)); legs(3.4, y, 9.05, .36, 1.7, .18, THEME.black, .025); blob(3.55, y, 9.9, .8, 2.3); box(3.755, y + .85, 9.35, .03, .66, 1.15, THEME.black, { r: .25 }); box(3.5, y + .54, 9.15, .2, .2, .14, THEME.orange); cyl(3.58, y + .54, 10.6, .05, .06, .22, THEME.linen);
      soft(1.0, y + .28, 11.6, .74, .16, .72, THEME.orange, .06); const b = soft(.98, y + .36, 12.16, .78, .6, .14, THEME.orange, .06); b.rotation.x = .25; legs(1.04, y, 11.64, .66, .6, .3, THEME.walnut, .04); blob(1.37, y, 11.95, 1.2, 1.2);
      cyl(.35, y, 12.0, .14, .14, .03, THEME.black); cyl(.35, y + .03, 12.0, .012, .012, 1.4, THEME.black); cyl(.35, y + 1.38, 12.0, .12, .19, .26, 0xfff0d2, { e: 0xffd596, s: 0 }); plant(.42, y, 12.95, 1.5); plant(3.45, y, 11.6, 1.1);
      art(.02, y + 1.75, 9.2, .6, .78, Math.PI / 2, '#e9dcc0', '#b4501f', '#233b52'); art(.02, y + 1.75, 10.72, .6, .78, Math.PI / 2, '#d8d2c2', '#c9983f', '#67693f'); }
    /* dining under the loft */
    blob(1.45, 0, 5.6, 1.6, 2.1); box(1.05, .71, 4.95, .8, .045, 1.35, surf(TX.wal, 1.4, 1)); legs(1.08, 0, 5.0, .74, 1.25, .71, THEME.black, .035); chair(.78, 0, 5.3, Math.PI / 2 * -1, THEME.olive); chair(.78, 0, 5.95, -Math.PI / 2, THEME.olive); chair(2.12, 0, 5.3, Math.PI / 2, THEME.olive); chair(2.12, 0, 5.95, Math.PI / 2, THEME.olive);
    [5.2, 5.62, 6.04].forEach(z => pend(1.45, 1.62, z, L15 - .15)); cyl(1.45, .755, 5.6, .12, .07, .07, THEME.orange);
    /* kitchen */
    box(0, 0, 2.15, .6, .86, 2.2, THEME.olive, { r: .7 }); for (let z = 2.15; z < 4.3; z += .55) { box(.6, .06, z + .02, .012, .76, .51, THEME.olive, { r: .55 }); box(.612, .7, z + .15, .012, .014, .25, THEME.steel, { m: .8, r: .3 }); } box(0, .86, 2.13, .63, .04, 2.24, THEME.steel, { m: .75, r: .32 }); blob(.4, 0, 3.2, 1.2, 2.8);
    { const m = plane(2.2, .62, surf(TX.gtile, 3.4, 1)); m.rotation.y = Math.PI / 2; m.position.set(.012, 1.21, 3.25); G.add(m); } box(.02, 1.56, 2.2, .26, .035, 2.1, surf(TX.wal, 2, .3)); for (let i = 0; i < 6; i++) cyl(.15, 1.595, 2.4 + i * .3, .05, .04, .1 + (i % 3) * .04, [THEME.linen, THEME.orange, THEME.sage][i % 3]);
    box(.12, .9, 2.4, .4, .012, .5, THEME.black, { r: .2 }); cyl(.1, .9, 3.4, .012, .012, .3, THEME.steel, { m: .8, r: .25 }); box(.1, 1.19, 3.39, .2, .02, .02, THEME.steel, { m: .8, r: .25 }); box(.15, .885, 3.2, .36, .03, .42, 0x555b5e, { m: .6, r: .4 }); box(.05, .9, 3.8, .36, .26, .46, THEME.white, { r: .4 }); box(.02, 0, 4.4, .6, 1.5, .56, THEME.black, { r: .3 });
    /* back: laundry and bathroom 1 */
    box(1.9, 0, 1.8, 1.0, 2.55, .1, THEME.plaster, { s: 2 }); box(2.9, 0, 1.8, .9, 2.55, .1, THEME.plaster, { s: 2 }); ceil(2.55, 0, 1.8); box(0, 0, -.05, W, 2.6, .05, surf(TX.wtile, 6, 4)); wallZ(.01, 0, 0, 1.8, 2.55, 1, surf(TX.wtile, 3, 4)); wallZ(W - .01, 0, 0, 1.8, 2.55, -1, surf(TX.wtile, 3, 4)); box(1.9, 0, .8, .08, 2.55, 1.0, surf(TX.wtile, 2, 4)); box(2.74, 0, .8, .06, 2.55, 1.0, THEME.plaster, { s: 2 });
    box(.12, 0, .1, .6, .86, .6, THEME.white, { r: .4 }); { const c = cyl(.42, .28, .71, .2, .2, .03, 0x59646b, { r: .15, m: .3 }); c.rotation.x = Math.PI / 2; } box(2.0, .72, 1.3, .7, .06, .45, surf(TX.wal, 1, 1)); cyl(2.35, .78, 1.5, .2, .15, .12, THEME.white, { r: .25 }); soft(3.05, 0, 1.15, .38, .4, .56, THEME.white, .08, { r: .25 }); box(3.02, .38, 1.65, .44, .42, .14, THEME.white, { r: .25 }); cyl(3.7, 1.0, .5, .012, .012, 1.05, THEME.black); cyl(3.55, 2.02, .5, .12, .12, .02, THEME.black);
    /* stairs, stacked on the right on every floor */
    stair(0, 2.95, 2.7, L15, 14); box(2.86, 0, 2.9, .06, L15 - .15, 2.75, THEME.plaster, { s: 2 }); box(2.86, 0, 5.65, .06, 2.55, .95, THEME.plaster, { s: 2 });

    /* ---------- loft ---------- */
    floor(L15, 0, 2.86, 1.9, 6.6, TX.wood, 1.3, '1.5'); floor(L15, 2.86, W, 5.65, 6.6, TX.wood, 1.3, '1.5'); floor(L15, 2.86, W, 1.9, 2.95, TX.wood, 1.3, '1.5'); box(0, L15 - .15, 6.55, W, .17, .08, THEME.plaster, { s: 2 });
    box(0, L15, 1.82, W, F2 - L15, .1, THEME.plaster, { s: 2 }); ceil(F2 - .15, 1.9, 6.6, surf(TX.conc, 1.2, 1.6), 0, 2.86); rail(.03, 3.77, L15, 6.56); room(L15, 1.9, 6.6, F2 - L15 - .15);
    { const y = L15, r = plane(1.7, 2, surf(TX.rug, 1, 1)); r.rotation.x = -Math.PI / 2; r.position.set(1.6, y + .014, 3.7); r.receiveShadow = true; G.add(r); blob(.5, y, 3.6, 1.4, 2.2); legs(.08, y, 2.85, .76, 1.5, .13, THEME.walnut, .05); soft(.04, y + .12, 2.8, .86, .24, 1.6, THEME.sage, .06); soft(.04, y + .2, 2.8, .22, .6, 1.6, THEME.sage, .08); soft(.24, y + .33, 2.86, .64, .15, 1.48, THEME.sage, .07); cushion(.3, y + .46, 3.0, THEME.linen); cushion(.3, y + .46, 3.8, THEME.mustard); cyl(1.6, y + .34, 3.7, .32, .32, .035, 0, { t: TX.wal }); cyl(1.6, y, 3.7, .02, .14, .34, THEME.black); blob(1.6, y, 3.7, .9, .9); plant(.4, y, 5.9, 1.2); soft(1.2, y + .26, 5.15, .7, .15, .7, THEME.orange, .06); legs(1.24, y, 5.2, .62, .6, .28, THEME.walnut, .04); const b = soft(1.2, y + .34, 5.72, .7, .52, .13, THEME.orange, .05); b.rotation.x = .22; art(.02, y + 1.6, 3.6, .9, .66, Math.PI / 2, '#e6e0d4', '#5d7a52', '#8a3626'); }
    stair(L15, 2.95, 2.7, F2 - L15, 14); box(2.86, L15, 2.95, .05, F2 - L15, 2.7, THEME.plaster, { s: 2 });

    /* ---------- floors 2 and 3 ---------- */
    [[F2, '2'], [F3, '3']].forEach(([y, id]) => {
      const h = 2.95; floor(y, 0, 2.86, U, U + 4.7, TX.wood, 1.3, id); floor(y, 2.86, W, 5.65, U + 4.7, TX.wood, 1.3, id); floor(y, 0, W, U + 4.7, D, TX.wood, 1.3, id); ceil(y + h, U, D); wallZ(0, y, U, D, h, 1); wallZ(W, y, U, D, h, -1); box(0, y, U - .1, W, h, .1, THEME.plaster, { s: 2 });
      cols(y, h, [U + 4.75, U + 8.15]); beam(y + h, U + 4.75, .32); beam(y + h, U + 8.15, .32); room(y, U + 4.8, D, h); windowWall(y, D, h, .85, 2.25, .7, 3.1);
      box(0, y, U + 4.65, 2.75, h, .1, THEME.plaster, { s: 2 }); box(2.75, y + 2.1, U + 4.65, 1.05, h - 2.1, .1, THEME.plaster, { s: 2 }); { const d = box(3.72, y, U + 4.76, .04, 2.08, .88, surf(TX.wal, 1, 2)); }
      stair(y, U + 1.0, 2.75, id === '2' ? F3 - F2 : F4 - F3, 14); box(2.86, y, U + 1.0, .05, h, 2.75, THEME.plaster, { s: 2 });
      curtain(.32, .82, y + .06, D - .1, 2.4, THEME.olive); curtain(3.0, 3.5, y + .06, D - .1, 2.4, THEME.olive); curtain(.8, 3.02, y + .06, D - .05, 2.4, 0xffffff, .42); box(.25, y + 2.46, D - .11, 3.3, .02, .02, THEME.black);
      [U + 6.4, U + 9.9].forEach(z => { cyl(1.9, y + h - .14, z, .06, .06, .14, THEME.white, { s: 0 }); const m = new T.Mesh(new T.CircleGeometry(.05, 20), new T.MeshBasicMaterial({ color: 0xfff1d6 })); m.rotation.x = Math.PI / 2; m.position.set(1.9, y + h - .142, z); G.add(m); });
      soft(1.45, y + 2.42, D - .3, .9, .28, .22, THEME.white, .05, { r: .5 });
    });
    /* bathroom 2 */
    { const y = F2; box(0, y, U + 3.3, 1.8, 2.95, .08, surf(TX.wtile, 3, 4)); box(1.75, y, U, .08, 2.95, 1.55, surf(TX.wtile, 3, 4)); box(1.75, y, U + 2.4, .08, 2.95, .95, surf(TX.wtile, 2, 4)); box(1.75, y + 2.1, U + 1.5, .08, .85, .9, surf(TX.wtile, 2, 1)); wallZ(.01, y, U, U + 3.3, 2.95, 1, surf(TX.gtile, 5, 4.4)); box(0, y, U, 1.76, 2.95, .02, surf(TX.wtile, 3, 4.4)); floor(y + .004, 0, 1.8, U, U + 3.3, TX.tile, 1.0, '2'); soft(.62, y, U + .12, .38, .4, .6, THEME.white, .08, { r: .25 }); box(.6, y + .38, U + .06, .42, .4, .16, THEME.white, { r: .25 }); box(.05, y + .74, U + 2.55, 1.2, .06, .48, surf(TX.wal, 2, .8)); cyl(.62, y + .8, U + 2.8, .22, .17, .13, THEME.white, { r: .2 }); cyl(.06, y + 1.0, U + 1.75, .012, .012, 1.1, THEME.black); cyl(.22, y + 2.08, U + 1.75, .13, .13, .02, THEME.black); const m = plane(.7, .9, mat(0xcfdadf, { r: .05, m: .9 })); m.rotation.y = Math.PI; m.position.set(.62, y + 1.55, U + 3.28); G.add(m); STOPS.find(s => s.id === 'bath2').p = [1.35, y, U + 2.1]; STOPS.find(s => s.id === 'bath2').look = [.55, y + .95, U + .1]; }
    bed(F2, U + 5.35, 1.55, THEME.linen, THEME.olive); side(F2, U + 4.9); side(F2, U + 7.0); bed(F2, U + 8.55, .95, THEME.linen, THEME.navy); bed(F2, U + 10.1, .95, THEME.linen, THEME.navy); side(F2, U + 9.6); curtain(.02, .7, F2 + .05, U + 8.2, 2.5, THEME.olive); box(0, F2 + 2.57, U + 8.19, W, .02, .02, THEME.black); art(W - .02, F2 + 1.6, U + 6.3, .6, .8, -Math.PI / 2, '#e9dcc0', '#8a3626', '#c9983f'); art(.02, F2 + 1.75, U + 6.12, .9, .6, Math.PI / 2, '#dcd8cc', '#67693f', '#b4501f'); plant(3.45, F2, U + 11.0, 1.1); box(3.3, F2 + .7, U + 9.0, .46, .04, 1.1, surf(TX.wal, 1, 1)); legs(3.32, F2, U + 9.04, .42, 1.02, .7, THEME.black, .025); chair(3.0, F2, U + 9.5, -Math.PI / 2, THEME.orange);
    /* floor 3: sliding glass wall between the two rooms, as in the house today */
    { const y = F3, z = U + 8.15, w = THEME.white; for (const x of [0, .95, 1.88, 2.8, 3.74]) box(x, y, z - .03, .06, 2.62, .06, w, { r: .5 }); box(0, y + 2.02, z - .03, W, .07, .06, w, { r: .5 }); box(0, y, z - .03, W, .04, .06, w, { r: .5 }); for (const x0 of [0, .95, 1.88]) { box(x0 + .16, y, z - .012, .018, 2.02, .024, w); box(x0 + .78, y, z - .012, .018, 2.02, .024, w); box(x0, y + .16, z - .012, .95, .018, .024, w); box(x0, y + 1.84, z - .012, .95, .018, .024, w); const g = plane(.93, 2.0, new T.MeshStandardMaterial({ color: 0xdfeaec, transparent: true, opacity: .2, roughness: .1, side: T.DoubleSide, depthWrite: false })); g.position.set(x0 + .48, y + 1.02, z); G.add(g); } curtain(.04, .5, y + .05, z - .12, 1.96, THEME.linen);
      bed(y, U + 5.4, 1.55, THEME.linen, THEME.orange); side(y, U + 4.95); side(y, U + 7.05); bed(y, U + 9.0, 1.55, THEME.linen, THEME.sage); side(y, U + 8.5); side(y, U + 10.65); art(.02, y + 1.75, U + 6.17, .9, .6, Math.PI / 2, '#e9dcc0', '#c9983f', '#233b52'); art(.02, y + 1.75, U + 9.77, .9, .6, Math.PI / 2, '#dcd8cc', '#b4501f', '#5d7a52'); box(3.36, y + .7, U + 9.6, .4, .04, 1.0, surf(TX.wal, 1, 1)); legs(3.38, y, U + 9.64, .36, .92, .7, THEME.black, .025); chair(3.05, y, U + 10.1, -Math.PI / 2, THEME.olive); const r = plane(1.2, 1.9, surf(TX.rug, 1, 1)); r.rotation.x = -Math.PI / 2; r.position.set(2.6, y + .014, U + 6.4); r.receiveShadow = true; G.add(r); }

    /* ---------- top floor ---------- */
    { const y = F4, h = 2.7; floor(y, 0, 2.8, U, D, TX.conc, 2.4, '4'); floor(y, 2.8, W, U + 3.9, D, TX.conc, 2.4, '4'); wallZ(0, y, U, D, h, 1, surf(TX.conc, 3, 1)); wallZ(W, y, U, D, h, -1); box(0, y, U - .1, W, h, .1, THEME.plaster, { s: 2 }); ceil(y + h, U, D, mat(THEME.ceiling)); windowWall(y, D, h, .9, 2.2, .5, 3.3); room(y, U, D, h); cols(y, h, [U + 4.75, U + 8.15]); beam(y + h, U + 4.75, .28); beam(y + h, U + 8.15, .28); box(2.8, y, U, .08, h, 3.9, THEME.plaster, { s: 2 });
      const r = plane(3, 3.6, surf(TX.rug, 1, 1)); r.rotation.x = -Math.PI / 2; r.position.set(1.9, y + .014, U + 8.6); r.receiveShadow = true; G.add(r); [[.95, 7.6, 'mustard'], [2.85, 7.6, 'sage'], [.95, 9.5, 'navy'], [2.85, 9.5, 'orange']].forEach(([x, z, c]) => { const m = cyl(x, y + .02, U + z, .38, .4, .24, THEME[c], { r: 1 }); blob(x, y, U + z, 1.1, 1.1); }); box(1.4, y + .26, U + 8.25, 1.0, .04, .65, surf(TX.wal, 1, 1)); legs(1.44, y, U + 8.3, .92, .55, .26, THEME.black, .03); blob(1.9, y, U + 8.57, 1.5, 1.1); box(0, y, U + 1.0, .5, 1.05, 2.4, surf(TX.wal, 2, 1)); box(0, y + 1.05, U + .97, .55, .04, 2.46, THEME.steel, { m: .75, r: .3 }); [1.5, 2.6].forEach(z => { cyl(.85, y + .7, U + z, .18, .18, .05, THEME.orange); cyl(.85, y, U + z, .016, .016, .7, THEME.black); cyl(.85, y, U + z, .16, .17, .02, THEME.black); }); plant(3.4, y, U + 11.1, 1.5); plant(.4, y, U + 11.0, 1.3); for (let z = 5.4; z < 11.3; z += .55) { const m = new T.Mesh(new T.SphereGeometry(.035, 12, 10), new T.MeshBasicMaterial({ color: 0xffe3b0 })); m.position.set(1.9 + Math.sin(z * 2.2) * 1.2, y + h - .32 - Math.abs(Math.sin(z * 2.9)) * .15, U + z); G.add(m); } }

    /* ---------- light ---------- */
    scene.add(new T.HemisphereLight(0xfff6e8, 0x9c8a74, 1.15));
    const lamp = (x, y, z, i, d, c) => { const l = new T.PointLight(c || 0xffd9a6, i, d, 1.6); l.position.set(x, y, z); scene.add(l); return l; };
    const L = { g: [[1.9, 3.9, 10, 9, 9], [1.45, 1.55, 5.6, 2.4, 4.5]], '1.5': [[1.5, L15 + 2.1, 3.9, 5, 6], [1.9, 3.9, 10, 7, 9]], 2: [[1.9, F2 + 2.4, U + 7, 6, 7], [1.0, F2 + 2.3, U + 1.4, 4, 4]], 3: [[1.9, F3 + 2.4, U + 6.4, 5, 6], [1.9, F3 + 2.4, U + 9.8, 5, 6]], 4: [[1.9, F4 + 2.2, U + 8.6, 6, 7], [1.2, F4 + 2.2, U + 3, 3, 5]] };
    const pts = [lamp(0, 0, 0, 0, 5), lamp(0, 0, 0, 0, 5)];
    const sun = new T.DirectionalLight(0xfff0d8, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; sun.shadow.radius = 6; Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 5, bottom: -5, near: .5, far: 16 }); scene.add(sun, sun.target);
    const mid = { g: [HP + .3, 9.6], '1.5': [L15, 4.5], 2: [F2, U + 8], 3: [F3, U + 8], 4: [F4, U + 8] };
    G.userData.light = id => { const m = mid[id]; sun.target.position.set(1.9, m[0], m[1]); sun.position.set(3.1, m[0] + 5.2, m[1] + 6.4); L[id].forEach((a, i) => { pts[i].position.set(a[0], a[1], a[2]); pts[i].intensity = a[3]; pts[i].distance = a[4]; }); };
    G.userData.floors = floors;
    /* only the open floor casts shadow, so the slab above does not block the light */
    return G;
  }

  /* walkable rectangles per floor: x0,x1,z0,z1 */
  const WALK = { g: [[1.3, 3.2, 7.7, 12.4], [.75, 2.7, 6.7, 7.4], [2.2, 2.7, 2.1, 6.7], [.8, 1.8, .3, 4.6]], '1.5': [[1.1, 2.7, 2.2, 6.3], [2.7, 3.6, 5.8, 6.3]], 2: [[2.35, 3.45, U + 4.9, U + 11.2]], 3: [[2.35, 3.45, U + 4.9, U + 11.2]], 4: [[.8, 3.4, U + 4.2, U + 11.2], [1.1, 2.5, U + .5, U + 4.2]] };
  const ground = (f, x, z) => f === 'g' ? (z >= 7.5 || (x > 2.8 && z > 6.6) ? HP : 0) : { '1.5': L15, 2: F2, 3: F3, 4: F4 }[f];

  window.Tour73 = function (base, start) {
    const S = TourShell({ title: 'Thaithong 73', label: 'Design preview, not real photos', preview: true, hint: 'Drag to look around. Tap the floor to walk there.', fov: a => a < 1 ? 78 : 66 });
    const T = S.T, EYE = 1.52; S.scene.background = new T.Color(0xe9edf0);
    S.R.toneMapping = T.ACESFilmicToneMapping; S.R.toneMappingExposure = 1.02; S.R.shadowMap.enabled = true; S.R.shadowMap.type = T.PCFSoftShadowMap; S.R.shadowMap.autoUpdate = false;
    { const pm = new T.PMREMGenerator(S.R), e = new T.Scene(); e.background = new T.Color(0xcfc8bc); const p = (x, y, z, w, h, c) => { const m = new T.Mesh(new T.BoxGeometry(w, h, .2), new T.MeshBasicMaterial({ color: c })); m.position.set(x, y, z); m.lookAt(0, 0, 0); e.add(m); }; p(0, 1, 6, 7, 4, 0xffffff); p(0, 6, 0, 6, 6, 0xfff3df); p(-6, 0, 0, 6, 4, 0x8c8579); p(6, 0, 0, 6, 4, 0x9a948a); S.scene.environment = pm.fromScene(e, .05).texture; pm.dispose(); }
    const G = house(T, S.scene), by = Object.fromEntries(STOPS.map(s => [s.id, s])), order = STOPS.map(s => s.id), V = (a, y) => new T.Vector3(a[0], a[1] + (y || 0), a[2]);
    const lightTo = f => { G.userData.light(f); S.R.shadowMap.needsUpdate = true; S.dirty = 2; };
    const aim = (p, q) => { const d = q.clone().sub(p); return { y: Math.atan2(-d.x, -d.z), p: Math.atan2(d.y, Math.hypot(d.x, d.z)) }; };
    const near = (a, b) => { let d = (b - a) % (2 * Math.PI); if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; return a + d; };
    const fade = document.createElement('div'); fade.style.cssText = 'position:absolute;inset:0;background:#e9e4da;opacity:0;pointer-events:none'; S.root.querySelector('.tour-view').append(fade);
    let f = null;
    async function go(id, fast) {
      if (S.busy) return; const s = by[id], to = V(s.p, EYE), a = aim(to, new T.Vector3(...s.look)), c0 = S.cam.position.clone(), y0 = S.yaw, p0 = S.pitch, same = f === s.floor && !fast; S.spots([]);
      if (same) { const y1 = near(y0, a.y), l = c0.distanceTo(to); await S.tween(700 + l * 170, k => { S.cam.position.lerpVectors(c0, to, k); S.cam.position.y = ground(f, S.cam.position.x, S.cam.position.z) * .0 + c0.y + (to.y - c0.y) * k; S.yaw = y0 + (y1 - y0) * k; S.pitch = p0 + (a.p - p0) * k; }); }
      else {
        /* stairs: lift towards the next floor, then come up into the room */
        const up = f && FLOORS.findIndex(x => x.id === s.floor) < FLOORS.findIndex(x => x.id === f) ? 1 : -1;
        if (f) await S.tween(420, k => { S.cam.position.y = c0.y + up * .55 * k; fade.style.opacity = k; });
        f = s.floor; lightTo(f); S.yaw = a.y; S.pitch = a.p; S.busy = false;
        await S.tween(f ? 620 : 10, k => { S.cam.position.copy(to); S.cam.position.y = to.y - up * .45 * (1 - k); fade.style.opacity = 1 - k; });
      }
      fade.style.opacity = 0; S.here = s; S.say(s.t, s.d); S.floor(s.floor); dots();
      S.root.dispatchEvent(new CustomEvent('tour:stop', { detail: id, bubbles: true }));
    }
    function dots() {
      const i = order.indexOf(S.here.id), L = [];
      STOPS.forEach((s, j) => { if (j === i) return; if (s.floor === f) L.push({ pos: V(s.p, .95), label: s.t, go: () => go(s.id) }); });
      const st = { g: [3.3, 1.3, 3.1], '1.5': [3.3, L15 + 1.2, 5.75], 2: [3.3, F2 + 1.3, U + 4.4], 3: [3.3, F3 + 1.3, U + 4.4] }[f], n = FLOORS.findIndex(x => x.id === f);
      if (st && n > 0) L.push({ pos: new T.Vector3(...st), label: 'Stairs up to ' + FLOORS[n - 1].name, go: () => go(FLOORS[n - 1].at), kind: 'up' });
      S.spots(L);
    }
    const ray = new T.Raycaster();
    S.ontap = (x, y) => { /* walk to the tapped spot on the floor */
      ray.setFromCamera({ x, y }, S.cam); const h = ray.intersectObjects(G.children, false).find(o => o.object.material && o.object.material.opacity === 1 && o.object.geometry.type !== 'CircleGeometry'); if (!h) return;
      const q = h.point; let b = null, bd = 1e9; for (const [x0, x1, z0, z1] of WALK[f]) { const X = Math.max(x0, Math.min(x1, q.x)), Z = Math.max(z0, Math.min(z1, q.z)), d = Math.hypot(X - q.x, Z - q.z); if (d < bd) { bd = d; b = [X, Z]; } }
      if (!b || bd > 1.6) return; const c0 = S.cam.position.clone(), l = Math.hypot(b[0] - c0.x, b[1] - c0.z); if (l < .2) return; S.spots([]);
      S.tween(400 + l * 260, k => { S.cam.position.x = c0.x + (b[0] - c0.x) * k; S.cam.position.z = c0.z + (b[1] - c0.z) * k; const g = ground(f, S.cam.position.x, S.cam.position.z) + EYE; S.cam.position.y += (g - S.cam.position.y) * .18; if (k === 1) S.cam.position.y = g; }).then(dots);
    };
    S.floors(FLOORS, id => { if (id !== f) go(FLOORS.find(x => x.id === id).at); });
    const step = n => () => go(order[(order.indexOf(S.here.id) + n + order.length) % order.length]); S.steps(step(-1), step(1));
    S.go = go; go(start || 'door', true); return S;
  };
  window.Tour73.stops = STOPS;
})();
