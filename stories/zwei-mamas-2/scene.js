// "Zwei Mamas" Part 2 - every frame is a pure function of time: window.seek(t)
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const q = new URLSearchParams(location.search), W = +(q.get('w') || 720), H = Math.round(W * 16 / 9);
const TL = await (await fetch('timeline.json')).json(); await document.fonts.load('80px Pop');
const S = (id) => TL.segs[id][0], E = (id) => TL.segs[id][1], DUR = TL.duration;
const sm = (x) => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x), lerp = (a, b, k) => a + (b - a) * k, sin = Math.sin;
const R3 = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
const wordAt = (seg, i) => TL.words.filter((w) => w.seg === seg)[i].t;

const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setSize(W, H); ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFShadowMap; ren.toneMapping = THREE.ACESFilmicToneMapping; document.body.append(ren.domElement);
const cap = document.createElement('canvas'); cap.width = W; cap.height = H; document.body.append(cap); const g = cap.getContext('2d');
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(35, W / H, .1, 400);
const amb = new THREE.HemisphereLight('#fff', '#888', 1), key = new THREE.DirectionalLight('#fff', 1), pt = new THREE.PointLight('#fff', 0, 40, 1.3), pt2 = new THREE.PointLight('#fff', 0, 40, 1.3);
key.castShadow = true; key.shadow.mapSize.set(1536, 1536); key.shadow.bias = -.0005; key.shadow.normalBias = .03; Object.assign(key.shadow.camera, { left: -14, right: 14, top: 14, bottom: -14, near: 1, far: 70 });
scene.add(amb, key, key.target, pt, pt2);

// ---------- building blocks ----------
const mat = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: .7, ...o });
const glow = (c, i = 1) => new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i) });
function box(p, w, h, d, c, x = 0, y = 0, z = 0, r = .06) { const m = new THREE.Mesh(r ? new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)) : new THREE.BoxGeometry(w, h, d), c.isMaterial ? c : mat(c)); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; p.add(m); return m; }
function ball(p, r, c, x, y, z) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 24, 16), c.isMaterial ? c : mat(c)); m.position.set(x, y, z); m.castShadow = true; p.add(m); return m; }
function canvasTex(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }
const grp = (p, x = 0, y = 0, z = 0) => { const o = new THREE.Group(); o.position.set(x, y, z); p.add(o); return o; };
function heartMesh(p, x, y, z, s) { const h = new THREE.Shape(); h.moveTo(0, -.9); h.bezierCurveTo(-1.5, .1, -.9, 1.1, 0, .45); h.bezierCurveTo(.9, 1.1, 1.5, .1, 0, -.9); const m = new THREE.Mesh(new THREE.ExtrudeGeometry(h, { depth: .5, bevelEnabled: true, bevelSize: .12, bevelThickness: .12, bevelSegments: 3 }), mat('#ffd21f', { emissive: '#c98a00', emissiveIntensity: .55, roughness: .35 })); m.scale.setScalar(s); m.position.set(x, y, z); p.add(m); return m; }

// ---------- faces ----------
function drawFace(c, f, iris, mum) {
  c.clearRect(0, 0, 512, 480); c.lineCap = c.lineJoin = 'round';
  for (const s of [-1, 1]) {
    const x = 256 + s * 84, y = 190, o = f.open ?? 1; // eye
    c.save(); c.beginPath(); c.ellipse(x, y, 44, Math.max(2, 38 * o), 0, 0, 7); c.clip(); c.fillStyle = '#eef0f6'; c.fillRect(x - 60, y - 60, 120, 120);
    const ix = x + (f.lx || 0) * 16, iy = y + (f.ly || 0) * 12, ir = f.tiny ? 17 : 27;
    c.fillStyle = iris; c.beginPath(); c.arc(ix, iy, ir, 0, 7); c.fill(); c.fillStyle = '#0a0a0e'; c.beginPath(); c.arc(ix, iy, ir * .5, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(ix + 10, iy - 11, 7, 0, 7); c.fill(); c.restore();
    c.strokeStyle = '#0c0c10'; c.lineWidth = 11; c.beginPath(); c.ellipse(x, y + 4, 47, Math.max(3, 42 * o), 0, Math.PI * 1.06, Math.PI * 1.94); c.stroke();
    if (mum) for (const k of [0, 1]) { c.lineWidth = 7; c.beginPath(); c.moveTo(x + s * (38 - k * 14), y - 22 * o - k * 12); c.lineTo(x + s * (58 - k * 14), y - 36 * o - k * 14); c.stroke(); }
    c.strokeStyle = 'rgba(40,40,60,.55)'; c.lineWidth = 4; c.beginPath(); c.ellipse(x, y, 43, 38 * o, 0, .3, Math.PI - .3); c.stroke();
    const t = f.brow ?? -14, by = 112 - (f.lift || 0); // brow: negative = worried
    c.strokeStyle = mum ? '#4a2a14' : '#0c0c10'; c.lineWidth = mum ? 12 : 15; c.beginPath(); c.moveTo(x - s * 46, by + t); c.quadraticCurveTo(x, by - 14, x + s * 46, by - t * .8); c.stroke();
  }
  c.strokeStyle = 'rgba(60,50,60,.6)'; c.lineWidth = 6; c.beginPath(); c.moveTo(254, 236); c.lineTo(246, 286); c.lineTo(272, 288); c.stroke();
  const m = f.mouth || 'o', a = f.talk || 0, my = 366;
  if (m === 'smile' || m === 'grin') { // grin grows from a friendly smile into a far too wide one
    const w = lerp(52, 128, f.wide || 0), d = lerp(26, 62, f.wide || 0), up = lerp(6, 44, f.wide || 0);
    c.fillStyle = '#1a0508'; c.strokeStyle = mum ? '#8f2436' : '#0c0c10'; c.lineWidth = 9; c.beginPath(); c.moveTo(256 - w, my - up); c.quadraticCurveTo(256, my + d, 256 + w, my - up);
    if (m === 'grin' || a > .1) { c.quadraticCurveTo(256, my + d + 26 + a * 60 + 44 * (f.wide || 0), 256 - w, my - up); c.closePath(); c.fill(); c.stroke(); if (m === 'grin') { c.save(); c.clip(); c.strokeStyle = '#f1ede2'; c.lineWidth = 15 + 13 * (f.wide || 0); c.beginPath(); c.moveTo(256 - w, my - up + 4); c.quadraticCurveTo(256, my + d + 12, 256 + w, my - up + 4); c.stroke(); c.restore(); } } else c.stroke();
  } else if (m === 'flat') { c.strokeStyle = '#0c0c10'; c.lineWidth = 9; c.beginPath(); c.moveTo(222, my); c.lineTo(290, my); c.stroke(); }
  else { const rx = 34 + a * 10 + (f.shock || 0) * 6, ry = 15 + a * 26 + (f.shock || 0) * 30; c.fillStyle = '#080507'; c.beginPath(); c.ellipse(256, my, rx, ry, 0, 0, 7); c.fill(); if (ry > 27) { c.save(); c.clip(); c.fillStyle = '#b5434d'; c.beginPath(); c.ellipse(256, my + ry * .85, rx * .7, ry * .42, 0, 0, 7); c.fill(); c.restore(); } if (mum) { c.strokeStyle = '#8f2436'; c.lineWidth = 8; c.beginPath(); c.ellipse(256, my, rx, ry, 0, 0, 7); c.stroke(); } }
}
// ---------- people ----------
function person(o = {}) {
  const root = new THREE.Group(), body = grp(root), P = {}, dark = o.dark && mat('#050507', { roughness: 1 });
  const M = (c) => dark || mat(c), skin = M(o.skin || '#e3b795'), shirt = M(o.shirt || '#c8202a'), pants = M(o.pants || '#1f4fae'), shoe = M(o.shoe || '#f2f2f4'), hairM = M(o.hair || '#5a3218');
  const inner = grp(body); if (o.mirror) inner.scale.x = 1; const f = o.mirror ? -1 : 1;
  for (const s of [-1, 1]) { const hip = grp(inner, s * .5, 2.05, 0); box(hip, .94, 1.0, .94, pants, 0, -.45, 0, .12); const knee = grp(hip, 0, -.95, 0); box(knee, .92, .8, .92, pants, 0, -.38, 0, .12); box(knee, .98, .34, 1.12, shoe, 0, -.93, .08, .08); P[s < 0 ? 'legL' : 'legR'] = hip; P[s < 0 ? 'kneeL' : 'kneeR'] = knee; }
  const torso = grp(inner, 0, 2.05, 0); P.torso = torso; box(torso, 2, 2, 1.05, shirt, 0, 1, 0, .13);
  if (o.skirt) { const sk = box(inner, 2.12, .95, 1.2, shirt, 0, 1.75, 0, .12); P.skirt = sk; }
  for (const s of [-1, 1]) { const sh = grp(torso, s * 1.42, 1.78, 0); box(sh, .78, .95, .86, shirt, 0, -.32, 0, .13); const el = grp(sh, 0, -.82, 0); box(el, .76, .62, .84, shirt, 0, -.28, 0, .12); const hand = box(el, .74, .5, .8, skin, 0, -.84, 0, .12); P[s < 0 ? 'armL' : 'armR'] = sh; P[s < 0 ? 'elL' : 'elR'] = el; P[s < 0 ? 'handL' : 'handR'] = hand; }
  const head = grp(torso, 0, 2.02, 0); P.head = head; box(head, 1.74, 1.6, 1.5, skin, 0, .8, 0, .17);
  // hair: slab on top, one fringe block on one side (mirrors with the person)
  box(head, 1.94, .52, 1.74, hairM, 0, 1.58, 0, .1); box(head, .86, .3, .2, hairM, -f * .42, 1.43, .84, .05); box(head, 1.86, 1.1, .3, hairM, 0, 1.0, -.76, .1);
  if (o.long) { for (const s of [-1, 1]) box(head, .3, 1.95, 1.2, hairM, s * .95, .72, -.22, .1); box(head, 2.0, 2.0, .34, hairM, 0, .62, -.8, .12); }
  if (o.dark) { const e = glow('#ff7a3a', 2.4); for (const s of [-1, 1]) { const b = ball(head, .05, e, s * .29, .98, .77); b.castShadow = false; } }
  const C = { root, body, P };
  if (!o.dark) { const cv = document.createElement('canvas'); cv.width = 512; cv.height = 480; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; const pl = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.594), new THREE.MeshStandardMaterial({ map: tx, transparent: true, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2 })); pl.position.set(0, .8, .757); head.add(pl); let k = '';
    C.face = (f) => { const n = JSON.stringify(f); if (n === k) return; k = n; drawFace(cv.getContext('2d'), f, o.iris || '#4d8268', o.long); tx.needsUpdate = true; }; }
  if (o.brooch) { heartMesh(torso, f * .55, 1.45, .56, .2); const col = mat('#f4e6ef'); for (const s of [-1, 1]) { const c = box(torso, .55, .2, .1, col, s * .27, 1.88, .53, .05); c.rotation.z = s * .3; } }
  return C;
}
const D2R = Math.PI / 180;
function pose(C, p = {}, t = 0, seed = 0) {
  const P = C.P, b = sin(t * 1.9 + seed), L = p.armL || [2, 4], R = p.armR || [2, 4], LL = p.legL || [0, 0], RR = p.legR || [0, 0], h = p.head || [0, 0, 0], T = p.torso || [0, 0, 0];
  P.armL.rotation.set(-(L[0] + b * 1.6) * D2R, 0, -(L[1] + b) * D2R); P.elL.rotation.set(-(L[2] || 6) * D2R, 0, (L[3] || 0) * D2R);
  P.armR.rotation.set(-(R[0] - b * 1.6) * D2R, 0, (R[1] + b) * D2R); P.elR.rotation.set(-(R[2] || 6) * D2R, 0, -(R[3] || 0) * D2R);
  P.legL.rotation.x = -LL[0] * D2R; P.kneeL.rotation.x = LL[1] * D2R; P.legR.rotation.x = -RR[0] * D2R; P.kneeR.rotation.x = RR[1] * D2R;
  P.head.rotation.set((h[0] + b * 1.2) * D2R, (h[1] + sin(t * .8 + seed) * 2.5) * D2R, (h[2] + sin(t * 1.1 + seed) * 1.6) * D2R, 'YXZ'); P.torso.rotation.set(T[0] * D2R, T[1] * D2R, (T[2] + b * .5) * D2R);
  C.body.position.y = (p.lift || 0) + Math.abs(b) * .015;
}
const walk = (t, a = 30) => { const k = sin(t); return { legL: [k * a, Math.max(0, -k) * a * 1.1], legR: [-k * a, Math.max(0, k) * a * 1.1], armL: [-k * a * .9, 5, 14], armR: [k * a * .9, 5, 14] }; };
const at = (C, x, y, z, ry = 0, s = 1) => { C.root.position.set(x, y, z); C.root.rotation.set(0, ry * D2R, 0); C.root.scale.setScalar(s); C.root.visible = true; };

const boy = person({}), MUM = { shirt: '#7a3fa0', pants: '#2c2f45', shoe: '#e9d8dc', hair: '#8a4b22', long: true, brooch: true, iris: '#5b7fae', skin: '#e9c0a0', skirt: true };
const real = person(MUM), fake = person({ ...MUM, mirror: true }), shadowMum = person({ dark: true, long: true }), mirrorMum = person({ dark: true, long: true });
const boyM = person({ mirror: true }), mirrorBoy = person({}), mirrorFake = person({ ...MUM, mirror: true }); // boyM: looks normal in the mirrored part
const KID = .8; const people = [boy, boyM, real, fake, shadowMum]; for (const p of people) scene.add(p.root);

// ---------- places ----------
const PL = {}; const place = (n, i) => { const o = grp(scene, i * 100, 0, 0); PL[n] = o; o.visible = false; return o; };
function windowFrame(p, x, y, z, w, h, pane) { box(p, w + .34, h + .34, .14, '#e9e4ea', x, y, z, .03); const m = box(p, w, h, .16, pane, x, y, z + .01, 0); m.castShadow = false; box(p, .1, h, .2, '#e9e4ea', x, y, z + .02, 0); box(p, w, .1, .2, '#e9e4ea', x, y, z + .02, 0); return m; }
const roomBox = (p, w, h, d, wall, floor, ceil) => { box(p, w, .4, d + 10, floor, 0, -.2, 3, 0); box(p, w, h, .4, wall, 0, h / 2, -d / 2, 0); box(p, .4, h, d + 10, wall, -w / 2, h / 2, 3, 0); box(p, .4, h, d + 10, wall, w / 2, h / 2, 3, 0); box(p, w, .3, d + 10, ceil || wall, 0, h, 3, 0).castShadow = false; };
let hot, blueWin;
{ // house
  const p = place('house', 0); box(p, 160, .4, 160, '#5c9a2c', 0, -.2, 0, 0); const wall = mat('#f7c98a');
  box(p, 9, 8, 6, wall, 0, 4, 0, .1); box(p, 9.3, .7, 6.3, '#b98a62', 0, .35, 0, .05);
  const sh = new THREE.Shape(); sh.moveTo(-5.4, 0); sh.lineTo(5.4, 0); sh.lineTo(0, 4.2); sh.closePath(); const roof = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 7, bevelEnabled: false }), mat('#d8481a')); roof.position.set(0, 7.9, -3.5); roof.castShadow = true; p.add(roof);
  const darkP = mat('#0b1638', { roughness: .2 }); windowFrame(p, -2.4, 5.9, 3.02, 1.5, 1.5, darkP); windowFrame(p, 2.2, 2.6, 3.02, 1.5, 1.5, darkP); hot = windowFrame(p, 2.2, 5.9, 3.02, 1.5, 1.5, glow('#ffe58a', 1.6)); hot.material.transparent = false;
  box(p, 1.9, 3.1, .16, '#e8b887', -2.4, 1.9, 3.02, .03); box(p, 1.6, 2.85, .2, '#2a6fb0', -2.4, 1.85, 3.04, .03); ball(p, .1, '#f0b429', -1.85, 1.8, 3.2); box(p, 2.4, .35, 1.3, '#b98a62', -2.4, .17, 3.8, .04);
  const path = box(p, 2.2, .06, 14, '#c49a6c', -3.1, .03, 10, 0); path.rotation.y = -.14;
  for (let x = -.6; x < 13; x += 1.25) box(p, .28, 1.5, .2, '#d6a47a', x, .75, 9.5, .05); box(p, 14, .2, .14, '#d6a47a', 6.1, .95, 9.5, .04); box(p, .42, 2.0, .42, '#d6a47a', -.95, 1, 9.5, .05);
  const tr = grp(p, 7.4, 0, 2.2); box(tr, .7, 4, .7, '#7a4a2a', 0, 2, 0, .1); for (const [x, y, z, r] of [[0, 5, 0, 2], [-1, 4.2, .6, 1.4], [1.1, 4.4, .3, 1.5], [.2, 6.4, 0, 1.3]]) ball(tr, r, '#3f9a2e', x, y, z);
  const pts = []; for (let i = 0; i < 260; i++) pts.push((R3() - .5) * 160, 14 + R3() * 70, -60); const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3)); p.add(new THREE.Points(sg, new THREE.PointsMaterial({ color: '#c9d2ff', size: W / 300, sizeAttenuation: false, fog: false })));
}
function photoFrame(p, x, y, z, w, tex) { const h = w * 1.25, f = grp(p, x, y, z); box(f, w + .4, h + .4, .16, '#b98a3a', 0, 0, 0, .06); box(f, w + .18, h + .18, .18, '#f3ead8', 0, 0, .01, .02); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex, emissive: '#fff', emissiveMap: tex, emissiveIntensity: .28, roughness: .5 })); m.position.z = .11; f.add(m); return f; }
// family photo: taken once in daylight with the REAL mama (heart + fringe on their true sides)
const photoRT = new THREE.WebGLRenderTarget(768, 960, { samples: 4, type: THREE.HalfFloatType });
let doorPivot, doorGlow, cloth, clothFloor, mirrorMat, mirrorGhost = mirrorMum, feet = [], bedDoor;
{ // bedroom: boy's room. door on the left wall side of the back wall
  const p = place('bed', 1); roomBox(p, 17, 9.5, 12, '#8d86cf', '#8a6248', '#b9b6d8'); box(p, 17, .4, .2, '#6d66ad', 0, .2, -5.75, 0);
  blueWin = windowFrame(p, 4.9, 5.2, -5.76, 3.1, 3.4, glow('#8fb4ff', .95)); box(p, 5.2, .16, .16, '#6b4024', 4.9, 7.4, -5.5, .05); for (const s of [-1, 1]) box(p, .75, 3.9, .24, '#2b55b8', 4.9 + s * 2.2, 5.35, -5.5, .1);
  box(p, 4.4, .24, 1.8, '#8b5a38', 4.9, 2.4, -4.8, .05); for (const s of [-1, 1]) box(p, .24, 2.4, .24, '#8b5a38', 4.9 + s * 2, 1.2, -4.3, .04); for (const [i, c] of ['#c23a3a', '#2f8f45', '#3558cf'].entries()) box(p, .55, [.8, 1.05, .6][i], .5, c, 4.1 + i * .7, 2.52 + [.4, .52, .3][i], -4.8, .06);
  const bed = grp(p, -5.6, 0, 1.2); box(bed, 4, .7, 6.6, '#8b5a38', 0, .6, 0, .06); box(bed, 3.8, .55, 6.4, '#eeeef4', 0, 1.15, 0, .15); box(bed, 3.9, .3, 4.4, '#2f8aa0', 0, 1.4, 1, .12); box(bed, 2.6, .45, 1.2, '#fff', 0, 1.6, -2.4, .18); box(bed, 4, 2.6, .3, '#8b5a38', 0, 1.3, -3.4, .06);
  // door with a lit hallway behind it
  box(p, 3.5, 6.9, .3, '#efeaf2', -2.6, 3.45, -5.72, .04); box(p, 2.9, 6.4, .34, glow('#ffd9a0', .8), -2.6, 3.2, -5.7, 0).castShadow = false; doorPivot = grp(p, -4.05, 0, -5.5); bedDoor = box(doorPivot, 2.9, 6.4, .2, '#d9d6ea', 1.45, 3.25, 0, .04); box(doorPivot, 2.1, 2.2, .24, '#c9c5de', 1.45, 4.7, 0, .05); box(doorPivot, 2.1, 2.2, .24, '#c9c5de', 1.45, 1.8, 0, .05); ball(doorPivot, .15, '#d8a92f', 2.6, 3.0, .22);
  const poster = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 3.1), new THREE.MeshStandardMaterial({ map: canvasTex(384, 496, (c, w, h) => { c.fillStyle = '#1b2a66'; c.fillRect(0, 0, w, h); c.fillStyle = '#ffd21f'; c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 48 : 112; c.lineTo(w / 2 + r * Math.cos(a), 205 + r * Math.sin(a)); } c.fill(); c.fillStyle = '#fff'; c.font = '62px Pop'; c.textAlign = 'center'; c.fillText('SUPER', w / 2, 420); }), roughness: .9 })); poster.position.set(1.1, 5.6, -5.78); p.add(poster);
}
{ // hallway with grandma's mirror
  const p = place('hall', 2); roomBox(p, 16, 9.5, 8, '#d8d2dd', '#7a5640', '#aaa6c0'); box(p, 16, .07, 4.4, '#7a1f46', 0, .02, .4, 0); box(p, 16, .4, .2, '#efeaf2', 0, .2, -3.75, 0);
  const m = grp(p, 0, 1.0, -3.7); const wood = mat('#6a3417', { roughness: .45 }), gold = mat('#d2a243', { roughness: .35, metalness: .3 }); box(m, 4.1, 6.5, .35, wood, 0, 3.1, 0, .12); box(m, 3.5, 5.9, .4, gold, 0, 3.1, .02, .1); box(m, 2.4, .6, .5, wood, 0, 6.5, .02, .1); box(m, 1.2, .5, .55, gold, 0, 6.85, .02, .12); box(m, 4.4, .4, .6, wood, 0, -.1, .1, .1);
  mirrorMat = new THREE.MeshStandardMaterial({ map: canvasTex(256, 512, (c, w, h) => { const G = c.createLinearGradient(0, 0, w, h); G.addColorStop(0, '#8fa3c4'); G.addColorStop(.35, '#3e4d70'); G.addColorStop(.5, '#7689ad'); G.addColorStop(.62, '#2c3856'); G.addColorStop(1, '#141b30'); c.fillStyle = G; c.fillRect(0, 0, w, h); }), roughness: .25 }); const gl = new THREE.Mesh(new THREE.PlaneGeometry(3.1, 5.5), mirrorMat); gl.position.set(0, 3.1, .24); m.add(gl);
  mirrorGhost.root.scale.set(.8, .8, .015); mirrorGhost.root.position.set(0, .42, .27); m.add(mirrorGhost.root); for (const C of [mirrorBoy, mirrorFake]) { m.add(C.root); C.root.visible = false; C.root.traverse((o) => { if (o.isMesh) o.castShadow = false; }); } mirrorGhost.root.traverse((o) => { if (o.isMesh) { o.castShadow = false; o.material = o.material.clone(); o.material.transparent = true; o.renderOrder = 5; } });
  const cm = mat('#a33b52', { side: THREE.DoubleSide, roughness: .95 }); const cg = new THREE.PlaneGeometry(4.7, 7.3, 60, 60), a = cg.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i), y = a.getY(i), k = sm((3.4 - y) / 3); a.setZ(i, .16 * sin(x * 5 + sin(y * 1.2)) * (.25 + k) + .07 * sin(x * 11 + y) * k); if (y < -3.4) a.setY(i, y + .12 * sin(x * 4)); } cg.computeVertexNormals(); cloth = new THREE.Mesh(cg, cm); cloth.position.set(0, 2.98, .9); cloth.castShadow = true; m.add(cloth);
  const fg = new THREE.PlaneGeometry(5, 3, 70, 50), b = fg.attributes.position; for (let i = 0; i < b.count; i++) { const x = b.getX(i), y = b.getY(i), e = Math.max(0, 1 - (x / 2.5) ** 2 - (y / 1.5) ** 2); b.setX(i, x * (1 + .08 * sin(y * 6))); b.setZ(i, Math.sqrt(e) * (.42 + .22 * sin(x * 4 + y * 2) + .13 * sin(x * 9 - y * 5) + .1 * sin(y * 11))); } fg.computeVertexNormals(); clothFloor = new THREE.Mesh(fg, cm); clothFloor.rotation.x = -Math.PI / 2; clothFloor.position.set(p.position.x * 0 + 1.3, .04, -1.2); clothFloor.castShadow = clothFloor.receiveShadow = true; p.add(clothFloor);
  photoFrame(p, 4.6, 5, -3.7, 1.9, photoRT.texture); for (const s of [-1, 1]) { box(p, 2.9, 6.6, .2, '#efeaf2', s * 6.6 - (s > 0 ? -.4 : .4), 3.3, -3.74, .04); }
  const cord = box(p, .06, 1.1, .06, '#222', -3, 8.9, -.6, 0); ball(p, .42, glow('#fff0cf', 1.5), -3, 8.1, -.6).castShadow = false;
}
const STEP = { n: 9, h: .5, d: .95 };
{ // stairs: the camera stands at the top (z=0) and looks down to -z
  const p = place('stairs', 3); const hgt = STEP.n * STEP.h; box(p, 12, .4, 8, '#7a5640', 0, hgt - .2, 4, 0); for (let i = 0; i < STEP.n; i++) { const y = hgt - (i + 1) * STEP.h; box(p, 5, y + .5, STEP.d, '#8a5c3c', 0, y / 2 - .25, -(i + .5) * STEP.d, .03); box(p, 2.8, .05, STEP.d + .06, '#7a1f46', 0, y + .02, -(i + .5) * STEP.d, 0); }
  box(p, 14, .4, 14, '#7a5640', 0, -.2, -15.5, 0); box(p, .4, 16, 34, '#b9b3cf', -2.7, 6, -6, 0); box(p, .4, 16, 34, '#b9b3cf', 2.7, 6, -6, 0); box(p, 14, 16, .4, '#e0cfae', 0, 6, -19, 0); box(p, 5, .4, 34, '#8d89ab', 0, hgt + 7, -6, 0);
  box(p, 2.6, 5.6, .2, glow('#ffd590', 1.15), 0, 2.8, -18.75, 0); p.children.slice(-6).forEach((m) => (m.castShadow = false));
}
{ // the crack under the bedroom door, seen from inside
  const p = place('crack', 4); box(p, 30, .4, 20, '#5a4538', 0, -.2, 5, 0); box(p, 30, 14, .3, '#8d86cf', 0, 7.42, -.3, 0); box(p, 7.4, 14, .3, '#efeaf2', 0, 7.4, -.12, .04); box(p, 6.4, 13, .3, '#d9d6ea', 0, 6.95, .02, .04); box(p, 4.6, 3.6, .1, '#c9c5de', 0, 3.4, .16, .06); ball(p, .32, '#d8a92f', 2.6, 5.2, .5); const st = box(p, 6.4, .5, .12, glow('#ffe7b0', 1.35), 0, .24, .02, 0); st.castShadow = false;
  for (const s of [-1, 1]) { const f = box(p, 1.15, .5, .06, new THREE.MeshBasicMaterial({ color: '#07060a' }), s, .24, .12, 0); f.castShadow = false; feet.push(f); }
}
let phone, phoneTex, phoneCtx, handPhone;
{ // bedside table + phone
  const p = place('table', 5); roomBox(p, 16, 10, 8, '#8d86cf', '#6d4f3c'); box(p, 4.6, .3, 3.2, '#7a4a2a', 0, 2.6, 0, .06); for (const x of [-1, 1]) for (const z of [-1, 1]) box(p, .3, 2.6, .3, '#7a4a2a', x * 2, 1.3, z * 1.3, .04);
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 1024; phoneCtx = cv.getContext('2d'); phoneTex = new THREE.CanvasTexture(cv); phoneTex.colorSpace = THREE.SRGBColorSpace; phoneTex.anisotropy = 8;
  const mk = (pp) => { const o = grp(pp); box(o, 1.3, 2.5, .16, '#14151c', 0, 0, 0, .1); const s = new THREE.Mesh(new THREE.PlaneGeometry(1.16, 2.32), new THREE.MeshBasicMaterial({ map: phoneTex, toneMapped: false })); s.position.z = .085; o.add(s); return o; };
  phone = mk(p); handPhone = mk(boy.P.head); handPhone.scale.setScalar(.6); handPhone.position.set(-1.06, .72, .42); handPhone.rotation.set(0, -1.05, .12); handPhone.visible = false;
  const lamp = grp(p, -1.6, 2.75, -.9); box(lamp, .7, .16, .7, '#d2a243', 0, .08, 0, .05); box(lamp, .14, 1.3, .14, '#d2a243', 0, .7, 0, .03); box(lamp, 1.2, .95, 1.2, glow('#ffcf8a', 1.0), 0, 1.7, 0, .1).castShadow = false;
}
function drawPhone(t) { const c = phoneCtx, w = 512, k = .5 + .5 * sin(t * 7); const G = c.createLinearGradient(0, 0, 0, 1024); G.addColorStop(0, '#3a2a63'); G.addColorStop(1, '#10121f'); c.fillStyle = G; c.fillRect(0, 0, w, 1024); c.textAlign = 'center'; c.fillStyle = '#cfd3ee'; c.font = '38px Pop'; c.fillText('03:07', w / 2, 70); c.strokeStyle = `rgba(255,180,220,${.7 * (1 - k)})`; c.lineWidth = 8; c.beginPath(); c.arc(w / 2, 330, 118 + 40 * k, 0, 7); c.stroke(); c.fillStyle = '#7a3fa0'; c.beginPath(); c.arc(w / 2, 330, 112, 0, 7); c.fill(); c.fillStyle = '#fff'; c.font = '130px Pop'; c.fillText('M', w / 2, 378); c.font = '104px Pop'; c.fillText('Mama', w / 2, 590); c.font = '40px Pop'; c.fillStyle = '#c4c8e6'; c.fillText('ruft an …', w / 2, 655); for (const [x, col] of [[130, '#e0342f'], [382, '#2fb35a']]) { c.fillStyle = col; c.beginPath(); c.arc(x, 860, 72, 0, 7); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 17; c.lineCap = 'round'; c.beginPath(); if (x < 200) c.arc(x, 890, 42, Math.PI * 1.2, Math.PI * 1.8); else c.arc(x + 22, 838, 44, Math.PI * .55, Math.PI * 1.05); c.stroke(); } phoneTex.needsUpdate = true; }
{ const p = place('photo', 6); box(p, 40, 30, .3, '#8fd0ff', 0, 8, -9, 0); box(p, 40, .4, 30, '#7bc24f', 0, -.2, 0, 0); for (const x of [-5, 5]) ball(p, 2.4, '#4fa83c', x, 3.6, -5); }
{ const p = place('wall', 7); box(p, 30, 30, .4, '#d8d2dd', 0, 0, -.3, 0); photoFrame(p, 0, 0, 0, 3.2, photoRT.texture); }

// ---------- light looks: [sky, ground, amount, key colour, key amount, key position, exposure, background, fog] ----------
const O = (n) => PL[n].position.x;
function light(n, l) { amb.color.set(l.sky); amb.groundColor.set(l.gnd || '#40384c'); amb.intensity = l.amb; key.color.set(l.key); key.intensity = l.k; const x = O(n); key.position.set(x + l.pos[0], l.pos[1], l.pos[2]); key.target.position.set(x, l.ty ?? 2, 0); key.target.updateMatrixWorld(); pt.intensity = pt2.intensity = 0; if (l.pt) { pt.color.set(l.pt[0]); pt.intensity = l.pt[1]; pt.position.set(x + l.pt[2], l.pt[3], l.pt[4]); } if (l.p2) { pt2.color.set(l.p2[0]); pt2.intensity = l.p2[1]; pt2.position.set(x + l.p2[2], l.p2[3], l.p2[4]); } ren.toneMappingExposure = l.exp || 1; scene.background = new THREE.Color(l.bg || '#10132a'); scene.fog = l.fog ? new THREE.Fog(l.fog[0], l.fog[1], l.fog[2]) : null; }
const LK = {
  night: { sky: '#8d9be0', gnd: '#2c3a20', amb: 1.0, key: '#ffcf9a', k: 1.5, pos: [6, 14, 18], bg: '#141a36' },
  dusk: { sky: '#b4c1ec', gnd: '#4a5a2a', amb: 1.3, key: '#ffcf9a', k: 2.2, pos: [8, 14, 16], bg: '#3b4770' },
  bed: { sky: '#dcd9ff', amb: 1.35, key: '#ffeedd', k: 1.9, pos: [3, 9, 13], pt: ['#8fb4ff', 22, 4.5, 6, -3.4] },
  bedDark: { sky: '#8f92e6', amb: .8, key: '#c9ccff', k: 1.15, pos: [-4, 8, 12], pt: ['#8fb4ff', 26, 4.5, 6, -3.2] },
  hall: { sky: '#e6e2f2', amb: 1.25, key: '#fff0de', k: 1.5, pos: [-3, 9, 9], pt: ['#ffe2b0', 26, -3, 7.6, .4] },
  hallDark: { sky: '#7f86c9', amb: .85, key: '#b9c2ff', k: 1.0, pos: [4, 9, 9], pt: ['#ffb27a', 9, -3, 7.6, .4] },
  stairs: { sky: '#8a8cc4', amb: .75, key: '#c9ccff', k: .45, pos: [1, 16, 9], pt: ['#ffd08a', 60, 0, 6.2, -12.5], bg: '#0b0c18' },
  crack: { sky: '#8f92e6', amb: .7, key: '#aeb4ff', k: .7, pos: [-4, 8, 12], pt: ['#ffd9a0', 2.2, 0, .5, 1.6] },
  photo: { sky: '#fff', gnd: '#cfe8b0', amb: 1.9, key: '#fff6e0', k: 2.4, pos: [5, 12, 14] },
  wall: { sky: '#fff6ea', amb: 1.4, key: '#fff0de', k: 1.2, pos: [-4, 6, 12], ty: 0, bg: '#201820' },
};
const env = (t) => { const f = t * 100, i = f | 0; return lerp(TL.env[i] || 0, TL.env[i + 1] || 0, f - i); };
const said = (who, t) => { const w = TL.words.find((w) => t >= w.t - .02 && t < w.e); return w && w.who === who ? Math.min(1, env(t) * 1.1) : 0; };
const blink = (t, s) => { const k = (t + s) % 3.3; return k < .12 ? .06 : 1; };
const bf = (t, o = {}) => ({ open: blink(t, .4) * (o.big ? 1.12 : 1), mouth: 'o', talk: +said('ich', t).toFixed(1), ...o });
const mf = (t, o = {}) => ({ open: blink(t, 1.9), mouth: 'smile', brow: 2, talk: +said('mama', t).toFixed(1), ...o });
function look(n, x, y, z, tx, ty, tz, fov, c = cam) { const o = O(n); c.fov = fov; c.position.set(o + x, y, z); c.lookAt(o + tx, ty, tz); c.updateProjectionMatrix(); }
const sit = { legL: [84, 78], legR: [84, 78], armL: [34, 6, 38], armR: [34, 6, 38], lift: -.42 };

const MID = { ...LK.bedDark, amb: .95, k: 1.3 }, HALLN = { ...LK.hallDark, amb: 1.05, k: 1.25 };
const FLASH = TL.segs.a10[1] + .05; // from here on the whole picture is mirrored (only the boy is not)
const bigT = (seg, w) => TL.words.find((x) => x.seg === seg && x.w.startsWith(w)).t;
const hallBase = (l, open = true) => { use('hall'); light('hall', l); cloth.visible = !open; clothFloor.visible = open; };
// the boy (or B) trapped behind the glass
function trapped(C, te, t, s = .62, x = 0) { C.root.visible = true; C.root.position.set(x, .5, .33); C.root.scale.set(s, s, .05); C.root.rotation.set(0, 0, 0); }
const runner = (C, x, z, t, s, sp = 10, ph = 0) => { at(C, O('hall') + x, 0, z, 62, s); pose(C, { ...walk(t * sp + ph, 34), torso: [6, 0, 0], head: [0, -26, 0] }, t); };
const shots = [
  [0, (te, t) => { use('bed'); light('bed', { ...LK.bedDark, amb: .72, k: .95 }); const w = t > wordAt('r1', 5); at(boy, O('bed') + .3, 0, 2.6, -4, KID); handPhone.visible = true; pose(boy, { armL: [128, 14, 28, -4], armR: [6, 6, 20], head: [2, 6, 4] }, t); boy.face(bf(t, { brow: -24, big: 1, tiny: w, shock: w ? .9 : 0, lx: w ? .9 : 0 })); const c = sm((t - wordAt('r1', 5)) / 1.2); at(fake, O('bed') + 3.0, 0, -2.6 + .7 * c, -12); pose(fake, { head: [12 - 8 * c, -6, 12 * c] }, t * .4, 2); fake.face({ mouth: 'grin', wide: .1 + .8 * c, open: 1.05, brow: 8 * c, lx: -.3 }); look('bed', .9, 4.4, 12 - te * .4, 1.25, 3.9, 0, 35); }],
  [S('a1') - .2, (te, t) => split(te, t, 0)],
  [S('a2') - .15, (te, t) => { use('wall'); light('wall', LK.wall); const k = sm((t - bigT('a2', 'Mama')) / .7); look('wall', lerp(0, .42, k), lerp(.1, -.1, k), lerp(11.2, 6.2, k), lerp(0, .42, k), lerp(-.2, -.35, k), 0, 34); }],
  [S('a3') - .15, (te, t) => { hallBase(HALLN); trapped(mirrorFake, te, t, .7); const c = sm((te - .6) / 1.2); pose(mirrorFake, { head: [0, 0, 10 * c] }, t * .5, 2); mirrorFake.face({ mouth: 'grin', wide: c * .9, open: 1.05, brow: 8 * c }); look('hall', .3 - te * .1, 5.0, 8.8 - te * .7, 0, 4.7, -3.5, 40); }],
  [S('m1') - .15, (te, t) => { use('bed'); light('bed', LK.bedDark); at(fake, O('bed') + 1.2, 0, te * .5, -3); const k = sm(te / .3); pose(fake, { armR: [60 * k, 10, 50 * k, 10], armL: [60 * k, 10, 50 * k, 10], head: [8, 0, 5], torso: [6, 0, 0] }, t, 2); fake.face(mf(t, { mouth: 'o', brow: 14, big: 1 })); look('bed', 1.2, 4.9, 9.8 - te * .5, 1.2, 4.1, 0, 36); }],
  [S('a4') - .12, (te, t) => { use('bed'); light('bed', MID); const k = Math.min(te, 1.75), o = sm((t - bigT('a4', 'Tür')) / .45); doorPivot.rotation.y = -100 * D2R * o; at(boy, O('bed') + 1.4 - k * 1.35, 0, 2.6 - k * 3.0, 206, KID); pose(boy, te < 1.75 ? { ...walk(te * 11, 40), torso: [8, 0, 0] } : { armR: [80, 4, 10], armL: [10, 8, 20] }, t); if (o > .02) { at(real, O('bed') - 2.6, 0, -5.05, 8, .9); pose(real, {}, t); real.face(mf(t, { mouth: 'o', brow: -12 })); } look('bed', .4, 5, 11.6 - te * .8, -1.6, 3.2, -3, 37); }],
  [S('a5') - .2, (te, t) => { use('bed'); light('bed', { ...MID, pt: ['#ffd9a0', 26, -2.6, 5.4, -2] }); doorPivot.rotation.y = -100 * D2R; at(real, O('bed') - 2.6, 0, -4.7 + .5 * sm(te / 1.2), 4, .92); pose(real, { armL: [48, 20, 30], armR: [48, 20, 30], head: [6, 4, -3], torso: [5, 0, 0] }, t, 1); real.face(mf(t, { mouth: 'smile', brow: -12, big: 1 })); look('bed', -2.1, 4.4, 5.8 - te * .5, -2.55, 3.95, -4, 36); }],
  [S('a6') - .15, (te, t) => { hallBase(HALLN); const x = -3.6 + te * 1.75; runner(boy, x + 1.7, 1.6, t, KID, 13); boy.face(bf(t, { brow: -26, big: 1, lx: -.9 })); runner(real, x - .9, .2, t, 1, 12, 1.5); real.face(mf(t, { mouth: 'o', brow: -14, big: 1, lx: -.6 })); const f = lerp(-6.5, -1.5, sm((te - 1.5) / 1.9)); if (te > 1.4) { runner(fake, f, -.4, t, 1, 12 + te, .7); fake.face({ mouth: 'grin', wide: .9, open: 1.1, brow: 12, tiny: 1 }); } look('hall', -.9 + te * .35, 4.6, 14.4 - te * .2, -.9 + te * .35, 3.6, 0, 41); }],
  [S('a7') - .12, (te, t) => { hallBase(LK.hallDark); look('hall', lerp(1.2, 0, sm(te / 2)), 4.9, 12 - te * 1.5, 0, 4.2, -3.5, 42); }],
  [bigT('a8', 'Da') - .16, (te, t) => { hallBase(LK.hallDark); const j = sm(te / .1), sh = Math.max(0, 1 - te / .5) * .1, o = O('hall'); at(boy, o + .2, 0, .6, 0, KID); pose(boy, { armL: [30 * j, 24, 60], armR: [6 * j, 2, 20], torso: [-7 * j, 0, 5 * j], head: [-6 * j, te > .5 ? 20 * sm((te - .5) / .2) : 0, -4] }, t); boy.face(bf(t, { big: 1, brow: -26, lift: 14, shock: 1, tiny: 1, lx: te > .4 ? 1 : 0 })); at(fake, o + 2.6, 0, -.7, -12); pose(fake, { armL: [lerp(100, 66, j), -2, 4, 0], head: [6, -8, 8] }, t, 2); fake.face({ mouth: 'grin', wide: 1, open: 1.12, brow: 14, tiny: 1, lx: -.6 }); look('hall', .95 + sin(t * 60) * sh, 4.5 + sin(t * 47) * sh, 11.6 - te * .5, 1.15, 3.9, 0, 37); }],
  [S('a9') - .1, (te, t) => { const k = sm(te / 2.4), o = O('hall'), gl = sm((te - 1) / 1.6), j = sin(t * 34) * .05 * k; hallBase({ ...LK.hallDark, pt: ['#9fd0ff', 8 + 60 * gl, 0, 4.4, -2.2] }); mirrorMat.emissive.set('#9fd0ff'); mirrorMat.emissiveIntensity = gl * 1.1; at(boy, o - 2.0 - .3 * k + j, 0, .6 - .9 * k, 74, KID); pose(boy, { armL: [84, 0, 4], armR: [84, 0, 4], legL: [24, 6], legR: [-26, 4], torso: [-16, 0, 0], head: [6, -34, 0] }, t); boy.face(bf(t, { brow: 16, big: 1 })); at(fake, o + 1.55 - 1.0 * k + j, 0, .5 - 1.2 * k, -72); pose(fake, { armL: [80, 0, 4], armR: [80, 0, 4], legL: [20, 4], legR: [-20, 4], torso: [14, 0, 0], head: [-6, 34, 0] }, t, 2); fake.face({ mouth: 'o', talk: .8, shock: .5, open: 1.12, brow: 14, tiny: 1, lx: .3 }); look('hall', -.45, 4.8, 15.2 - te * .7, -.55, 3.9, -1.5, 39); }],
  [S('a10') - .1, (te, t) => { hallBase({ ...LK.hallDark, pt: ['#bfe2ff', 90, 0, 4.4, -1.6] }); mirrorMat.emissive.set('#bfe2ff'); mirrorMat.emissiveIntensity = 1.5; trapped(mirrorFake, te, t, .7); pose(mirrorFake, { armL: [150, 24, 10], armR: [150, 24, 10] }, t * 3); mirrorFake.face({ mouth: 'o', shock: 1, talk: 1, open: 1.15, brow: 14, tiny: 1 }); const sh = .07; look('hall', sin(t * 60) * sh, 4.7 + sin(t * 47) * sh, 9.5 - te * 1.4, 0, 4.4, -3.5, 40); }],
  // ---------- mirrored from here ----------
  [FLASH + .12, (te, t) => { hallBase(HALLN); const o = O('hall'); at(boyM, o - 1.0, 0, 1.2, 10, KID); pose(boyM, { armL: [16, 12, 30], armR: [16, 12, 30], head: [2, te > .9 ? 18 * sm((te - .9) / .5) : 0, 0] }, t * 2); boyM.face(bf(t, { brow: -18, big: 1, lx: te > .9 ? .7 : 0 })); at(real, o + 1.5, 0, .3, -8); pose(real, { armL: [40, 4, 20], head: [6, -14, 3] }, t, 2); real.face(mf(t, { lx: -.5, ly: .3 })); look('hall', .3, 4.6, 14 - te * .5, .35, 3.9, 0, 38); }],
  [S('a12') - .12, (te, t) => { hallBase(HALLN, false); const k = sm((te - .45) / .5); cloth.position.y = lerp(9.4, 2.98, k * k); cloth.scale.x = 1 + .05 * sin(te * 9) * (1 - k); at(boyM, O('hall') - 1.5, 0, -1.0, 168, KID); const u = sm(te / .35) * (1 - sm((te - .75) / .3)); pose(boyM, { armL: [12 + 150 * u, 8, 14], armR: [12 + 150 * u, 8, 14], head: [-14 * u, 0, 0] }, t); look('hall', .2, 5, 13 - te * .4, 0, 4.4, -3, 41); }],
  [S('a13') - .1, (te, t) => { hallBase(LK.hall, false); at(boyM, O('hall') + .2, 0, .6, 4, KID); pose(boyM, { head: [te < .5 ? 10 : 10 - 14 * sm((te - .5) / .4), 0, 0], armL: [8, 10, 30], armR: [8, 10, 30] }, t); boyM.face(te < .55 ? { mouth: 'o', open: .06, brow: -8, talk: .1 } : { mouth: 'smile', brow: 2, talk: +said('ich', t).toFixed(1), open: blink(t, .4) }); look('hall', .2, 4.1, 9 - te * .3, .2, 3.7, 0, 36); }],
  [S('a14') - .2, (te, t) => { use('bed'); light('bed', LK.bed); const o = O('bed'); at(boyM, o - 3.4, .72, .7, 40, KID); pose(boyM, { ...sit, head: [0, 6, 4] }, t); boyM.face({ mouth: 'smile', brow: 2, talk: +said('ich', t).toFixed(1), open: blink(t, .4) }); at(real, o - .7, 0, -.7, -4); pose(real, { armL: [30, 34, 20], head: [8, -24, 4] }, t, 2); real.face(mf(t, { lx: -.6, ly: .3 })); look('bed', -.6 - te * .1, 4.8, 14 - te * .4, -2.0, 3.6, 0, 38); }],
  [S('a15') - .15, (te, t) => { use('bed'); light('bed', MID); const k = sm((t - bigT('a15', 'das')) / .9); at(boyM, O('bed') - .9, 0, .4, 200, KID); pose(boyM, { head: [-12 * k, 0, 0] }, t); look('bed', lerp(-.5, .5, k), lerp(4.2, 4.9, k), 10.4 - te * .6, lerp(.3, .9, k), lerp(3.7, 4.7, k), -3, 38); }],
  [S('a16') - .12, (te, t) => { use('bed'); light('bed', MID); const j = Math.max(0, 1 - te / .3) * .04; look('bed', 1.1 + sin(t * 60) * j, 4.95, 2.4 - te * .75, 1.1, 4.85, -5.7, 34); }],
  [S('a17') - .5, (te, t) => { use('bed'); const k = sm((te - .5) / 1.5); light('bed', { ...LK.bedDark, amb: .5, k: .45, pt: ['#8fb4ff', 24, 4.5, 6, -3.2], p2: ['#ff9a8a', 3 + 3 * k, 1.2, 2.6, 3] }); at(real, O('bed') + 1.2, 0, 0, 0); pose(real, { head: [lerp(22, -2, sm(te / 1.1)), 0, 13 * k] }, te * .5, 0); real.face({ mouth: 'grin', wide: k, open: 1.12, brow: lerp(2, 12, k), ly: lerp(-.8, 0, k), tiny: k > .5 }); look('bed', 1.2, 4.75, 9.4 - te * .8, 1.2, 4.2, 0, 33); }],
  // ---------- outside again: the real hallway, the boy is behind the glass ----------
  [S('a18') - .15, (te, t) => { hallBase({ ...LK.hallDark, pt: ['#c4d4ff', 6, 0, 5, 1] }); clothFloor.visible = false; trapped(mirrorBoy, te, t, .68); const h = [S('a18') + .45, S('a18') + 1].reduce((m, a) => Math.max(m, 1 - Math.abs(t - a) / .12), 0); pose(mirrorBoy, { armL: [150 + 12 * h, 10, 12], armR: [150 + 12 * h, 10, 12], head: [0, 0, 0] }, t); mirrorBoy.face(bf(t, { brow: -28, big: 1, tiny: 1, lift: 8, shock: .4 })); look('hall', 0, 4.5, 5.6 + te * 1.5, 0, 4.3, -3.5, 42); }],
  [S('m2') - .15, (te, t) => { hallBase(HALLN, false); const h = [S('m2') + 1, S('m2') + 1.3].reduce((m, a) => Math.max(m, 1 - Math.abs(t - a) / .13), 0); cloth.position.z = .9 + .22 * h; at(real, O('hall') + 1.0 - te * .2, 0, 1.2, -16); pose(real, { ...walk(te * 4, 10), armR: [100, 34, 70, 0], head: [0, -8 + 26 * sin(te * 1.6), 0] }, t, 1); real.face(mf(t, { mouth: 'o', brow: -16, big: 1, lx: sin(te * 2) })); look('hall', .3, 4.7, 13.2 - te * .4, .25, 4.2, 0, 38); }],
  [S('a19') - .15, (te, t) => { ending(te, t, 6.9 - te * .5); }],
  [S('a20') - .12, (te, t) => { ending(te, t, 8.4 - te * .12); }],
];
function ending(te, t, d) { hallBase({ ...LK.hallDark, amb: 1, pt: ['#c4d4ff', 7, 0, 5, 1] }); clothFloor.visible = false; trapped(mirrorBoy, te, t, .68); const c = t > S('a21'); pose(mirrorBoy, c ? { armL: [96, 26, 60, 10], armR: [96, 26, 60, 10], head: [0, 0, 4 * sin(te * 2)] } : { armL: [150 + 5 * sin(t * 9), 10, 12], armR: [150 - 5 * sin(t * 9), 10, 12], head: [0, 0, 4 * sin(te * 2)] }, t); mirrorBoy.face(bf(t, { brow: -26, big: 1, lift: 6 })); look('hall', .1 * sin(te * .6), 4.6, d, 0, 4.3, -3.5, 42); }
let views = null;
function use(n) { for (const k in PL) PL[k].visible = k === n; }
function split(te, t, z) { const an = sm((t - bigT('a1', 'A!')) / .35); views = [real, fake].map((C, i) => () => { hallBase(i && an > .3 ? { ...LK.hall, amb: .55, k: .5, pt: ['#ff9a8a', 10, -5.2, 5, 5] } : LK.hall); clothFloor.visible = false; for (const p of people) p.root.visible = false; at(C, O('hall') - 5.2, 0, .5, 0); pose(C, { head: [0, 0, i ? 9 * an : 0] }, t, i * 2); C.face(i && an > .05 ? { mouth: 'grin', wide: an * .8, open: 1.05, brow: 8 * an } : mf(t, { open: blink(t, i ? .2 : 1.4) })); look('hall', -5.2, 4.2, 13.6 - te * .4, -5.2, 3.75, .5, 40, cam); }); }

// ---------- text ----------
function txt(s, x, y, size, fill, a = 1, k = 1) { g.save(); g.globalAlpha = a; g.translate(x, y); g.scale(k, k); g.font = `${size}px Pop`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; const mw = W * .92, w = g.measureText(s).width; if (w > mw) g.scale(mw / w, mw / w); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = size * .12; g.shadowOffsetY = size * .06; g.lineWidth = size * .26; g.strokeStyle = '#121212'; g.strokeText(s, 0, 0); g.shadowColor = 'transparent'; g.fillStyle = fill; g.fillText(s, 0, 0); g.restore(); }
const YEL = '#ffe81f';
function badge(L, x, y, r, col, te) { const k = .6 + .4 * sm(te / .18); g.save(); g.translate(x, y); g.scale(k, k); g.fillStyle = '#121212'; g.beginPath(); g.arc(0, 0, r * 1.14, 0, 7); g.fill(); g.fillStyle = col; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.fillStyle = '#fff'; g.font = `${r * 1.35}px Pop`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(L, 0, r * .1); g.restore(); }
const pr = (n, x, y, z) => { const v = new THREE.Vector3(O(n) + x, y, z).project(cam); return [(v.x * .5 + .5) * W, (-v.y * .5 + .5) * H]; };
function mark(ok, x, y, s, k) { g.save(); g.translate(x, y); g.scale(k, k); g.lineCap = g.lineJoin = 'round'; for (const [c, w] of [['#121212', .34], [ok ? '#35d04a' : '#ff3b30', .2]]) { g.strokeStyle = c; g.lineWidth = s * w; g.beginPath(); if (ok) { g.moveTo(-s * .5, 0); g.lineTo(-s * .12, s * .4); g.lineTo(s * .55, -s * .45); } else { g.moveTo(-s * .42, -s * .42); g.lineTo(s * .42, s * .42); g.moveTo(s * .42, -s * .42); g.lineTo(-s * .42, s * .42); } g.stroke(); } g.restore(); }
function overlay(t, te, i) {
  g.clearRect(0, 0, W, H); const G = g.createRadialGradient(W / 2, H * .48, H * .28, W / 2, H * .5, H * .68), scary = i === 0 || t > S('a17') - .5; G.addColorStop(0, 'rgba(0,0,0,0)'); G.addColorStop(1, `rgba(0,0,8,${scary ? .58 : .4})`); g.fillStyle = G; g.fillRect(0, 0, W, H);
  if (window.CLEAN) return;
  if (views) { g.fillStyle = '#121212'; g.fillRect(W / 2 - W * .008, 0, W * .016, H); badge('A', W * .25, H * .2, W * .075, '#2f7de1', te); badge('B', W * .75, H * .2, W * .075, '#e0342f', te - .12); const a = bigT('a1', 'A!'); if (t > a) { const k = sm((t - a) / .18) * (1 + .25 * Math.max(0, 1 - Math.abs(t - a - .2) / .12)); mark(1, W * .25, H * .58, W * .26, k); mark(0, W * .75, H * .58, W * .26, k); } }
  if (i === 0) { txt('PART 2/2', W / 2, H * .128, W * .036, '#fff'); txt('A oder B? Die Auflösung!', W / 2, H * .172, W * .066, YEL, 1, .9 + .1 * sm(t / .25)); }
  if (i === 2) { const k = sm((t - bigT('a2', 'Herz')) / .25); if (k > 0) { const [x, y] = pr('wall', HEART[0], HEART[1], .12); g.lineCap = 'round'; for (const [c, w] of [['#121212', .034], ['#ff3b30', .019]]) { g.strokeStyle = c; g.lineWidth = W * w; g.beginPath(); g.arc(x, y, W * .115, -1.2, -1.2 + 6.4 * k); g.stroke(); } } }
  if (t > S('a20') - .12) { txt('Ab welcher Sekunde', W / 2, H * .128, W * .066, YEL); txt('war ich im Spiegel?', W / 2, H * .17, W * .066, YEL); }
  if (t > E('a21') + .15) txt('Willst du Part 3?', W / 2, H * .725, W * .066, '#fff', sm((t - E('a21') - .15) / .3));
  const w = TL.words.find((w) => t >= w.t - .03 && t < w.e - .03); if (w) { const k = .72 + .28 * sm((t - w.t + .03) / .1); txt(w.w.replace(/[,.]$/, ''), W / 2, H * .725, W * .088, w.who === 'mama' ? '#ff9ad5' : YEL, 1, k); }
  const fl = t < FLASH ? sm((t - FLASH + .5) / .42) : 1 - sm((t - FLASH - .12) / .9); if (fl > 0) { g.fillStyle = `rgba(240,248,255,${fl})`; g.fillRect(0, 0, W, H); }
  if (t > DUR - .35) { g.fillStyle = `rgba(0,0,0,${sm((t - DUR + .35) / .33)})`; g.fillRect(0, 0, W, H); }
}
const HEART = [1.03, -.44];
const reset = () => { for (const p of people) p.root.visible = false; mirrorFake.root.visible = mirrorBoy.root.visible = false; handPhone.visible = false; mirrorGhost.root.visible = false; mirrorMat.emissiveIntensity = 0; doorPivot.rotation.y = 0; feet.forEach((f) => (f.visible = false)); cloth.scale.x = 1; cloth.position.set(0, 2.98, .9); views = null; };
const flip = (on) => { ren.domElement.style.transform = on ? 'scaleX(-1)' : ''; };
window.seek = (t) => {
  t = Math.min(DUR - .001, Math.max(0, t)); let i = shots.length - 1; while (shots[i][0] > t) i--; const te = t - shots[i][0];
  reset(); flip(t >= FLASH && t < S('a18') - .15); shots[i][1](te, t);
  if (views) { ren.setScissorTest(true); views.forEach((f, k) => { cam.aspect = W / 2 / H; f(); ren.setViewport(k * W / 2, 0, W / 2, H); ren.setScissor(k * W / 2, 0, W / 2, H); ren.render(scene, cam); }); ren.setScissorTest(false); ren.setViewport(0, 0, W, H); cam.aspect = W / H; cam.updateProjectionMatrix(); }
  else { cam.aspect = W / H; cam.updateProjectionMatrix(); ren.render(scene, cam); }
  overlay(t, te, i);
};
// ---------- covers: everything important stays inside the middle 3:4 (profile grid crop) ----------
window.cover = (n) => {
  reset(); flip(false); window.CLEAN = 1; cam.aspect = W / H; const o = O('bed');
  if (n === 1) { use('bed'); light('bed', { ...LK.bed, amb: 1.05, k: 1.7, p2: ['#ff5a4a', 16, 4.6, 5, 2.5] }); at(boy, o + 1.1, 0, 2.6, 0, KID); pose(boy, { armL: [60, 0, 62, 26], armR: [60, 0, 62, 26] }, 0); boy.face({ mouth: 'o', shock: 1, open: 1.15, brow: -28, lift: 12, tiny: 1 }); at(real, o - .75, 0, -.4, 8); pose(real, { head: [6, 4, 0] }, 0); real.face({ mouth: 'flat', brow: -16, open: 1.1 }); at(fake, o + 2.95, 0, -.4, -8); pose(fake, { head: [2, -4, 8] }, 0); fake.face({ mouth: 'grin', wide: 1, open: 1.12, brow: 12, tiny: 1 }); look('bed', 1.1, 4.9, 14.2, 1.1, 4.5, 0, 36); }
  else { hallBase({ ...LK.hallDark, amb: 1.35, k: 1.7, pt: ['#c4d4ff', 9, 0, 5, 1], p2: ['#fff0dc', 22, 1, 5, 6] }); clothFloor.visible = false; trapped(mirrorFake, 0, 0, .78); pose(mirrorFake, { armL: [150, 10, 12], armR: [150, 10, 12], head: [0, 0, 9] }, 0); mirrorFake.face({ mouth: 'grin', wide: 1, open: 1.12, brow: 12, tiny: 1 }); at(boy, O('hall') - .9, 0, 2.2, 14, .74); pose(boy, { armL: [60, 0, 62, 26], armR: [60, 0, 62, 26] }, 0); boy.face({ mouth: 'o', shock: 1, open: 1.15, brow: -28, lift: 12, tiny: 1, lx: .8 }); look('hall', 0, 4.6, 9.6, 0, 4.7, -3, 42); }
  ren.render(scene, cam); overlay(0, 0, 0); window.CLEAN = 0; const L = (y, s, z, c, r) => { g.save(); g.translate(W / 2, y * H); g.rotate(r); txt(s, 0, 0, z * W, c); g.restore(); };
  if (n === 1) { L(.195, 'WELCHE MAMA', .118, '#fff', -.03); L(.262, 'IST ECHT?', .15, YEL, -.03); L(.80, 'PART 1', .085, '#fff', 0); const a = pr('bed', -1.5, 1.7, -.4), b = pr('bed', 3.75, 1.7, -.4); badge('A', W * .17, H * .69, W * .085, '#2f7de1', 1); badge('B', W * .83, H * .69, W * .085, '#e0342f', 1); }
  else { L(.195, 'WAS IST', .118, '#fff', -.03); L(.262, 'MAMA B?!', .15, YEL, -.03); L(.80, 'PART 2', .085, '#fff', 0); }
};
{ // take the family photo
  for (const p of people) p.root.visible = false; use('photo'); light('photo', LK.photo); const x = O('photo'); at(real, x + .95, 0, 0, -4); pose(real, { armL: [2, 3], head: [2, 4, 3] }, 0, 0); real.face({ mouth: 'smile', brow: 2 }); at(boy, x - 1.55, 0, .7, 8, KID); pose(boy, { head: [0, 4, -4] }, 0); boy.face({ mouth: 'smile', brow: 2 }); cam.aspect = .8; look('photo', -.1, 4.6, 11.5, -.1, 4.15, 0, 31); ren.toneMapping = THREE.ACESFilmicToneMapping; ren.setRenderTarget(photoRT); ren.render(scene, cam); ren.setRenderTarget(null);
}
window.SHOTS = shots.map((s) => s[0]); window.DUR = DUR; seek(0); window.READY = true;
