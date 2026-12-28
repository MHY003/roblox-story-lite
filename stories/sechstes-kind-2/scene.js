// "Das sechste Kind" Part 2 - every frame is a pure function of time: window.seek(t)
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

const COVER = .4; // the video itself opens on its cover
const at0 = (seg, w) => TL.words.find((x) => x.seg === seg && x.w.startsWith(w)).t;
const NIGHT = { ...LK.bedDark, amb: .72, k: .95 };
const DAY = { sky: '#fff4e4', gnd: '#8a7a70', amb: 1.0, key: '#fff0d8', k: 2.6, pos: [-8, 10, 13], bg: '#2a2430' };
const EVE = { ...DAY, sky: '#b9b4e6', amb: .8, key: '#ffd9b0', k: 2.0 };

// ---------- the class. Number 4 is the one who does not belong: he casts no shadow, and his jacket is missing ----------
const KD = [
  { shirt: '#f2b91d', pants: '#3a5fb0', hair: '#e8bf5a', long: true, iris: '#4f86c0' },
  { shirt: '#2f9a48', pants: '#4a4038', hair: '#17151a', iris: '#6a4a2c', glasses: '#17151a' },
  null, // the narrator
  { shirt: '#1fa3a8', pants: '#39405e', hair: '#a8743c', iris: '#5a7a9a' },
  { shirt: '#e85a98', pants: '#5a3f8a', hair: '#1c1412', skin: '#9a6440', long: true, iris: '#4a2c18' },
  { shirt: '#ee7424', pants: '#2f4a3a', hair: '#c4501c', iris: '#3f8a5a', cap: '#2f4fc4' },
];
const kids = KD.map((o) => { if (!o) return boy; const C = person(o); const h = C.P.head;
  if (o.glasses) { for (const s of [-1, 1]) for (const [w, hh, x, y] of [[.56, .07, 0, .27], [.56, .07, 0, -.27], [.07, .56, -.26, 0], [.07, .56, .26, 0]]) box(h, w, hh, .07, o.glasses, s * .31 + x, .97 + y, .82, .02); box(h, .14, .07, .07, o.glasses, 0, 1.0, .82, .02); }
  if (o.cap) { box(h, 2.0, .62, 1.84, o.cap, 0, 1.68, 0, .16); box(h, 1.7, .14, .9, o.cap, 0, 1.46, 1.2, .06); }
  scene.add(C.root); people.push(C); return C; });
const ghost = kids[3]; ghost.root.traverse((o) => { if (o.isMesh) o.castShadow = false; });
const teacher = person({ shirt: '#3f6f8f', pants: '#2c2f45', shoe: '#3a2a2a', hair: '#8d8a92', long: true, iris: '#5a6a5a', skirt: true }); for (const s of [-1, 1]) for (const [w, hh, x, y] of [[.56, .06, 0, .25], [.56, .06, 0, -.25], [.06, .5, -.26, 0], [.06, .5, .26, 0]]) box(teacher.P.head, w, hh, .07, '#7a1f2a', s * .31 + x, .97 + y, .82, .02); scene.add(teacher.root); people.push(teacher);

const board = (p, x, y, z, w, h) => { box(p, w + .4, h + .4, .2, '#8b5a38', x, y, z, .05); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ roughness: .95, map: canvasTex(1024, Math.round(1024 * h / w), (c, W, H) => { c.fillStyle = '#1f4a3a'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,.05)'; for (let i = 0; i < 9; i++) c.fillRect(R3() * W, R3() * H, 260, 26); c.fillStyle = '#eef3ea'; c.textAlign = 'center'; c.font = '120px Pop'; c.fillText('Klasse 3b', W / 2, H * .36); c.font = '88px Pop'; c.fillText('5 Kinder', W / 2, H * .68); }) })); m.position.set(x, y, z + .12); m.receiveShadow = true; p.add(m); };
function chair(p, x, z) { const o = grp(p, x, 0, z); box(o, 1.5, .2, 1.4, '#d98a3a', 0, 1.5, 0, .06); box(o, 1.5, 1.3, .2, '#d98a3a', 0, 2.75, -.62, .08); for (const a of [-1, 1]) for (const b of [-1, 1]) box(o, .14, 1.5, .14, '#6a6f7c', a * .6, .75, b * .55, .03); for (const a of [-1, 1]) box(o, .14, 1.0, .12, '#6a6f7c', a * .6, 1.9, -.62, .03); return o; }
const chairX = [-4, -2, 0, 2, 4];
{ const p = place('class', 8); roomBox(p, 22, 10.5, 9, '#efdcae', '#a87648', '#e8e2d6'); box(p, 22, 2.2, .14, '#c98f4e', 0, 1.1, -4.28, 0); board(p, 0, 6.1, -4.25, 7.6, 3.9); for (const s of [-1, 1]) windowFrame(p, s * 7.8, 6.2, -4.24, 2.6, 3.2, glow('#bfe4ff', 1)); }
{ const p = place('chairs', 9); roomBox(p, 26, 10.5, 9, '#efdcae', '#a87648', '#e8e2d6'); box(p, 26, .4, .14, '#c98f4e', 0, .2, -4.28, 0); chairX.forEach((x) => chair(p, x, -1.8)); }
const JK = ['#f2b91d', '#2f9a48', '#c8202a', '#e85a98', '#ee7424'], jackX = [-3.6, -1.8, 0, 1.8, 3.6];
{ const p = place('hooks', 10); box(p, 30, 14, .4, '#efdcae', 0, 5, -.3, 0); box(p, 30, .4, 20, '#a87648', 0, -.2, 9, 0); box(p, 12.6, .5, .24, '#8b5a38', 0, 6.4, 0, .06); JK.forEach((c, i) => { const o = grp(p, jackX[i], 6.3, .3); box(o, .12, .3, .3, '#c9ccd6', 0, 0, -.05, .03); box(o, 1.0, 2.1, .4, c, 0, -1.35, .1, .14); for (const s of [-1, 1]) { const a = box(o, .32, 1.8, .36, c, s * .6, -1.35, .1, .12); a.rotation.z = s * .1; } box(o, .05, 1.9, .05, '#f4f1e8', 0, -1.4, .32, 0); box(o, .6, .3, .44, '#f4f1e8', 0, -.35, .1, .08); }); box(p, .12, .3, .3, '#c9ccd6', 5.4, 6.3, .25, .03); }
{ const p = place('line', 11); box(p, 60, .4, 24, '#a87648', 0, -.2, 8, 0); box(p, 60, 14, .4, '#efdcae', 0, 7, -1.75, 0); box(p, 60, .4, .14, '#c98f4e', 0, .2, -1.5, 0); }
{ const p = place('class photo', 12); box(p, 40, .4, 24, '#a87648', 0, -.2, 6, 0); box(p, 40, 24, .4, '#bcd8ea', 0, 10, -3.2, 0); box(p, 10.4, 1.9, 2.2, '#c98f4e', 0, .95, -1.6, .08); }

function drawChat(t) {
  const c = phoneCtx, w = 512; c.fillStyle = '#10131f'; c.fillRect(0, 0, w, 1024); c.fillStyle = '#1d2236'; c.fillRect(0, 0, w, 190); c.textAlign = 'center'; c.fillStyle = '#cfd3ee'; c.font = '34px Pop'; c.fillText('03:07', w / 2, 58); c.fillStyle = '#fff'; c.font = '56px Pop'; c.fillText('Unbekannt', w / 2, 145);
  const bub = (y, lines, me, a) => { if (a <= 0) return; c.save(); c.globalAlpha = Math.min(1, a * 1.5); const k = .8 + .2 * a, bw = me ? 424 : 440, bh = 50 + lines.length * 66, x = me ? w - bw - 26 : 26; c.translate(me ? w - 26 : 26, y); c.scale(k, k); c.translate(me ? -(w - 26) : -26, -y); c.fillStyle = me ? '#2f7de1' : '#e9ebf4'; c.beginPath(); c.roundRect(x, y, bw, bh, 38); c.fill(); c.fillStyle = me ? '#fff' : '#14151c'; c.font = '52px Pop'; c.textAlign = 'left'; lines.forEach((s, i) => c.fillText(s, x + 32, y + 74 + i * 66)); c.restore(); };
  const p = (a) => sm((t - a) / .22), ans = E('s12') + .4;
  bub(230, ['Hör auf', 'zu zählen.'], 0, p(S('s8') + .1)); bub(450, ['Wer bist du?'], 1, p(at0('s11', 'Wer')));
  if (t > at0('s12', 'Antwort') && t < ans) { c.fillStyle = '#e9ebf4'; c.beginPath(); c.roundRect(26, 610, 180, 96, 44); c.fill(); for (let i = 0; i < 3; i++) { c.fillStyle = '#6a7084'; c.beginPath(); c.arc(74 + i * 42, 658 - 9 * Math.max(0, sin(t * 9 - i * .9)), 13, 0, 7); c.fill(); } }
  bub(610, ['Ich sitze', 'jeden Tag', 'neben dir.'], 0, p(ans)); phoneTex.needsUpdate = true;
}
const kf = (i, t, o = {}) => ({ open: blink(t, i * .77 + .3), mouth: 'smile', brow: 2, ...o });
const lineX = (i) => (i - 2.5) * 3.05;
function lineup(t, f, p = () => ({})) { kids.forEach((C, i) => { at(C, O('line') + lineX(i), 0, 0, 0, KID); pose(C, p(i), t, i * 1.3); C.face(f(i)); }); }
// after the handshake the two swap: the ghost has a shadow, the narrator has none
const shadowOf = (C, on) => C.root.traverse((o) => { if (o.isMesh) o.castShadow = on; });
const boyMats = new Set(); boy.root.traverse((o) => { if (o.isMesh && o.material.isMeshStandardMaterial) boyMats.add(o.material); });
const fade = (a) => boyMats.forEach((m) => { const tr = a < 1 || !!m.map; if (m.transparent !== tr) { m.transparent = tr; m.needsUpdate = true; } m.opacity = a; });
const gf = (t, o = {}) => ({ open: blink(t, 1.1), mouth: 'smile', brow: 2, ...o });
const tf = (t, o = {}) => ({ open: blink(t, 1), mouth: 'o', brow: 4, talk: +said('lehrerin', t).toFixed(1), ...o });
const CELL = { sky: '#8f96c4', gnd: '#2a2230', amb: .75, key: '#ffd9a8', k: 1.5, pos: [-6, 10, 12], pt: ['#ffc27a', 26, 0, 7.4, 2], bg: '#0c0b14' };
const oldTex = new THREE.CanvasTexture(document.createElement('canvas'));
{ const p = place('cellar', 13); roomBox(p, 16, 9.5, 8, '#8a8794', '#4c474c', '#55525e'); for (let y = 0; y < 5; y++) for (let x = 0; x < 6; x++) if (R3() > .55) box(p, 1.6, .7, .1, '#7a7784', -6.4 + x * 2.6 + (y % 2) * 1.2, 1 + y * 1.8, -3.78, .04); box(p, .06, 1.2, .06, '#222', 0, 9, .5, 0); ball(p, .3, glow('#ffe0a8', 1.6), 0, 8.3, .5).castShadow = false; for (const [x, y, s] of [[-6, .8, 1.6], [-5.8, 2.2, 1.2], [6.1, .9, 1.8]]) box(p, s, s, s, '#9a7448', x, y, -2.4, .05); photoFrame(p, 0, 5.1, -3.7, 3, oldTex); }
const pair = (t, a, b, z = 0) => { at(boy, O('cellar') - 1.75, 0, z, 62, KID); at(ghost, O('cellar') + 1.75, 0, z, -62, KID); pose(boy, a, t); pose(ghost, b, t, 2); };
const five = [kids[0], kids[1], ghost, kids[4], kids[5]];
const HAND = E('a11') - .1;
const shots = [
  [0, (te, t) => grid(t, (i) => i === 2 ? bf(t, { brow: -18, big: 1 }) : i === 3 && t > at0('a1', 'Vier') ? { mouth: 'grin', wide: .5 * sm((t - at0('a1', 'Vier')) / .4), open: 1.05, brow: 5 } : kf(i, t))],
  [S('a2') - .15, (te, t) => { views = [kids[4], ghost].map((C, i) => [i / 2, 0, .5, 1, () => { use('line'); light('line', { ...DAY, pos: [-9, 9, 12] }); for (const p of people) p.root.visible = false; at(C, O('line'), 0, 0, 0, KID); pose(C, {}, t, i * 2); C.face(kf(i, t, i ? { mouth: 'grin', wide: .3 } : {})); look('line', .75, 3.6, 13 - te * .3, .75, 2.75, 0, 54); }]); }],
  [S('a3') - .15, (te, t) => { use('hooks'); light('hooks', { ...EVE, pos: [-6, 14, 12], ty: 5 }); const k = sm((t - at0('a3', 'Jacke')) / 1.2); look('hooks', lerp(0, 3.6, k), 5.7, lerp(14.6, 9.4, k), lerp(0, 3.9, k), lerp(4.8, 5.4, k), 0, 46); }],
  [S('a4') - .15, (te, t) => { use('class'); light('class', DAY); const k = sm((te - .3) / .3); at(boy, O('class') - 1.8, 0, .9, 72, KID); pose(boy, { armL: [92 * k, 0, 2], head: [0, -20, 0] }, t); boy.face(bf(t, { brow: -20, big: 1, lx: .6 })); at(ghost, O('class') + 1.7, 0, -.4, -8, KID); pose(ghost, {}, t, 2); ghost.face(gf(t)); look('class', 0, 4.6, 13.4 - te * .5, 0, 3.7, 0, 37); }],
  [S('t1') - .2, (te, t) => { use('class'); light('class', DAY); const w = t > at0('t1', 'Da'); at(teacher, O('class'), 0, 0, 4); pose(teacher, { head: [2, w ? 12 * sin(te * 5) : 0, w ? 0 : 8], armL: [20, 14, 50], armR: [20, 14, 50] }, t, 2); teacher.face(tf(t, { brow: w ? 4 : -10 })); look('class', 0, 4.9, 10.6 - te * .4, 0, 4.5, 0, 37); }],
  [S('a5') - .15, (te, t) => { use('class'); light('class', EVE); at(boy, O('class') - 1.3, 0, 1.2, 6, KID); pose(boy, { head: [0, 24 * sm((te - .3) / .4), 0] }, t); boy.face(bf(t, { brow: -24, big: 1, lx: te > .3 ? .9 : 0 })); at(ghost, O('class') + 1.6, 0, .2, -6, KID); pose(ghost, { head: [0, -26 * sm((te - .8) / .5), 0] }, t * .5, 2); ghost.face(gf(3, { open: 1, lx: te > .8 ? -.7 : 0 })); look('class', .1, 4.4, 11.6 - te * .6, .1, 3.7, 0, 36); }],
  [S('a6') - .15, (te, t) => { use('stairs'); light('stairs', { ...LK.stairs, amb: .95, k: .9, pos: [2, 15, 12] }); const A = STEP.n * STEP.h, go = (C, k, s) => { const i = Math.floor(k), f = k - i; at(C, O('stairs') + s, A - (i + sm(f * 1.6)) * STEP.h, -(k + .3) * STEP.d, 180, KID); const l = [40 * sin(f * Math.PI), 48 * sin(f * Math.PI)]; pose(C, i % 2 ? { legL: l } : { legR: l }, t); }; go(ghost, 4.6 + te * 1.5, .3); go(boy, Math.max(0, te * 1.35), -.35); look('stairs', .9, A + 5.6, 7.2 - te * .4, 0, A - .6, -5, 40); }],
  [S('a7') - .15, (te, t) => { use('cellar'); light('cellar', CELL); at(boy, O('cellar') - 1.5, 0, 1.4, 172, KID); pose(boy, { head: [-12, 0, 0] }, t); look('cellar', .6, 4.7, 12.6 - te * .7, .1, 4.6, -3, 38); }],
  [S('a8') - .15, (te, t) => { use('cellar'); light('cellar', { ...CELL, amb: 1.1 }); const k = sm(te / 1.1); look('cellar', OLD[0] * k, lerp(5.1, OLD[1], k), lerp(4.6, .2, k), OLD[0] * k, lerp(5.1, OLD[1], k), -3.7, 38); }],
  [S('a9') - .15, (te, t) => { use('cellar'); light('cellar', CELL); pair(t, { head: [0, -16, 0] }, { head: [16, 18, 0] }); boy.face(bf(t, { brow: -18 })); ghost.face({ mouth: 'flat', brow: -18, open: .8, ly: .6 }); look('cellar', 0, 4.5, 12.8 - te * .45, 0, 3.7, 0, 38); }],
  [S('a10') - .15, (te, t) => { use('cellar'); light('cellar', CELL); at(ghost, O('cellar') + .6, 0, 0, -14, KID); pose(ghost, { head: [16 - 12 * sm((te - .9) / .5), 0, 0] }, t, 2); const g1 = t > S('g1') - .1; ghost.face({ mouth: 'o', talk: +said('geist', t).toFixed(1), brow: -22, open: g1 ? 1.08 : .75, ly: g1 ? 0 : .7 }); look('cellar', .55, 4.1, 8.8 - te * .3, .55, 3.7, 0, 35); }],
  [S('a11') - .15, (te, t) => { use('cellar'); light('cellar', CELL); const k = sm((te - .25) / .5); shadowOf(ghost, t > HAND); shadowOf(boy, t <= HAND); pair(t, { armL: [72 * k, -4, 8], head: [0, -14, 0] }, { armR: [72 * k, -4, 8], head: [0, 14, 0] }); boy.face(bf(t, { brow: -12 })); ghost.face(gf(t, { brow: -10, open: 1 })); look('cellar', 0, 4.3, 12 - te * .5, 0, 3.6, 0, 37); }],
  [S('a12') - .12, (te, t) => { use('cellar'); light('cellar', CELL); shadowOf(ghost, true); at(ghost, O('cellar') + .4, 0, 0, -8, KID); pose(ghost, { head: [0, 0, 8 * sm((te - .3) / .8)] }, t, 2); ghost.face({ mouth: 'grin', wide: .75 * sm((te - .25) / .9), open: 1.05, brow: 6 * sm(te) }); look('cellar', .4, 4.1, 9.4 - te * .7, .4, 3.75, 0, 35); }],
  [S('a13') - .15, (te, t) => { use('class'); light('class', DAY); at(teacher, O('class') + .4, 0, 0, 8); pose(teacher, { armR: [70, 10, 40], head: [6, 14 * sin(te * 2), 0] }, t, 2); teacher.face(tf(t, { mouth: 'smile' })); look('class', .2, 5, 12 - te * .5, .2, 4.4, 0, 37); }],
  [S('t2') - .2, (te, t) => { use('line'); light('line', DAY); shadowOf(ghost, true); five.forEach((C, i) => { at(C, O('line') + (i - 2) * 3.05, 0, 0, 0, KID); pose(C, {}, t, i * 1.3); C.face(gf(t + i, i === 2 ? { mouth: 'grin', wide: .3 } : {})); }); { const n = TL.words.filter((w) => w.seg === 't2'); let x = -2; for (let k = 1; k < 5; k++) x += sm((t - n[k].t + .12) / .3); const z = sm((t - n[5].t + .15) / .5); x = lerp(x, 0, z) * 3.05; look('line', x, 4.4, lerp(13, 19, z), x, 3.3, 0, lerp(37, 56, z)); } }],
  [S('a14') - .15, (te, t) => { use('chairs'); light('chairs', DAY); shadowOf(ghost, true); at(ghost, O('chairs'), .62, -1.35, 0, KID); pose(ghost, { legL: [84, 82], legR: [84, 82], armL: [26, 4, 30], armR: [26, 4, 30], lift: -.5, head: [0, 0, 6 * sm(te - .8)] }, t, 2); ghost.face({ mouth: 'grin', wide: .7 * sm((te - .4) / 1), open: 1.06, brow: 6, tiny: te > 1 }); look('chairs', 0, 4.4, 12.4 - te * 1.1, 0, 3.4, -1.8, 38); }],
  [S('a15') - .15, (te, t) => { use('class'); light('class', EVE); shadowOf(boy, false); at(boy, O('class') + .1, 0, 1.6, 0, KID); pose(boy, { head: [26 * sm((te - .3) / .5), 0, 0], armL: [14, 12, 30], armR: [14, 12, 30] }, t); boy.face(bf(t, { brow: -26, big: 1, ly: .9 * sm((te - .2) / .4) })); look('class', .1, 4.2, 9.4 - te * .4, .1, 3.7, 1, 35); }],
  [S('a16') - .2, (te, t) => { use('line'); light('line', { ...DAY, amb: .85 }); shadowOf(boy, false); at(kids[1], O('line') - 1.85, 0, 0, 0, KID); pose(kids[1], {}, t); kids[1].face(gf(t)); at(boy, O('line') + 1.35, 0, 0, 0, KID); pose(boy, { head: [18, -22, 0], armL: [14, 14, 30], armR: [14, 14, 30] }, t); boy.face(bf(t, { brow: -28, big: 1, tiny: 1, lx: -.6, ly: .7 })); fade(lerp(1, .8, sm((te - 1) / 1.6))); look('line', -.1, 4.4, 14.6 - te * .4, -.1, 2.9, 0, 43); }],
  [S('a17') - .15, (te, t) => { use('line'); light('line', { ...EVE, amb: .8, k: 1.5 }); shadowOf(boy, false); fade(lerp(.8, .5, sm(te / 5.5))); at(boy, O('line') + .1, 0, 0, 0, KID); pose(boy, { armL: [62, 0, 60, 26], armR: [62, 0, 60, 26], head: [-3, 0, 4 * sin(te * 2)] }, t); boy.face(bf(t, { brow: -28, big: 1, lift: 6 })); look('line', .1, 4.3, 9.8 - te * .3, .1, 3.9, 0, 37); }],
];
// six equal pictures: same light, same distance. The only difference that matters is the missing shadow.
let views = null; const GR = { y: .262, h: .27 };
function grid(t, f, y = GR.y, h = GR.h) { views = kids.map((C, i) => [(i % 3) / 3, y + (i / 3 | 0) * h, 1 / 3, h, () => { use('line'); light('line', { ...DAY, pos: [-9, 9, 12] }); for (const p of people) p.root.visible = false; at(C, O('line'), 0, 0, 0, KID); pose(C, {}, t, i * 1.3); C.face(f(i)); look('line', .2, 3.4, 13.2, .2, 2.62, 0, 27.5); }]); }
function use(n) { for (const k in PL) PL[k].visible = k === n; }

// ---------- text ----------
function txt(s, x, y, size, fill, a = 1, k = 1) { g.save(); g.globalAlpha = a; g.translate(x, y); g.scale(k, k); g.font = `${size}px Pop`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; const mw = W * .92, w = g.measureText(s).width; if (w > mw) g.scale(mw / w, mw / w); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = size * .12; g.shadowOffsetY = size * .06; g.lineWidth = size * .26; g.strokeStyle = '#121212'; g.strokeText(s, 0, 0); g.shadowColor = 'transparent'; g.fillStyle = fill; g.fillText(s, 0, 0); g.restore(); }
const YEL = '#ffe81f';
function badge(L, x, y, r, col, te) { const k = .6 + .4 * sm(te / .18); g.save(); g.translate(x, y); g.scale(k, k); g.fillStyle = '#121212'; g.beginPath(); g.arc(0, 0, r * 1.14, 0, 7); g.fill(); g.fillStyle = col; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.fillStyle = '#fff'; g.font = `${r * 1.35}px Pop`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(L, 0, r * .1); g.restore(); }
const NC = ['#2f7de1', '#e0342f', '#8a45d6', '#f08a1c', '#22a35a', '#e0408f'];
const pr = (n, x, y, z) => { const v = new THREE.Vector3(O(n) + x, y, z).project(cam); return [(v.x * .5 + .5) * W, (-v.y * .5 + .5) * H]; };
function gridLines() { g.fillStyle = '#2a1c4d'; g.fillRect(0, 0, W, views[0][1] * H); g.fillRect(0, (views[5][1] + views[5][3]) * H, W, H); g.fillStyle = '#121212'; for (const [x, y, w, h] of views) { g.fillRect(x * W - W * .005, y * H, W * .01, h * H); g.fillRect(x * W, y * H - W * .005, w * W, W * .01); g.fillRect(x * W, (y + h) * H - W * .005, w * W, W * .01); } views.forEach(([x, y], i) => badge(String(i + 1), x * W + W * .062, y * H + W * .056, W * .038, NC[i], 1)); }
function ring(x, y, r, k, c = '#ff3b30') { if (k <= 0) return; g.lineCap = 'round'; for (const [col, w] of [['#121212', .034], [c, .019]]) { g.strokeStyle = col; g.lineWidth = W * w; g.beginPath(); g.ellipse(x, y, W * r[0], W * r[1], 0, -1.2, -1.2 + 6.4 * k); g.stroke(); } }
function overlay(t, te, i) {
  g.clearRect(0, 0, W, H); const G = g.createRadialGradient(W / 2, H * .48, H * .28, W / 2, H * .5, H * .68), scary = i >= 6 && i <= 12; G.addColorStop(0, 'rgba(0,0,0,0)'); G.addColorStop(1, `rgba(0,0,8,${scary ? .6 : .34})`); if (!views) { g.fillStyle = G; g.fillRect(0, 0, W, H); }
  let cy = .725;
  if (i === 0) { gridLines(); cy = .222; txt('PART 2/2', W / 2, H * .108, W * .036, '#fff'); txt('Wer war es? Die Auflösung!', W / 2, H * .15, W * .066, YEL); const k = sm((t - at0('a1', 'Vier')) / .25); if (k > 0) { views.forEach(([x, y, w, h], j) => { if (j !== 3) { g.fillStyle = `rgba(10,6,24,${.62 * k})`; g.fillRect(x * W, y * H, w * W, h * H); } }); const v = views[3]; g.strokeStyle = '#ff3b30'; g.lineWidth = W * .018 * k; g.strokeRect(v[0] * W + W * .009, v[1] * H, v[2] * W - W * .009, v[3] * H); } }
  if (i === 1) { g.fillStyle = '#121212'; g.fillRect(W / 2 - W * .006, 0, W * .012, H); badge('5', W * .25, H * .16, W * .07, NC[4], te); badge('4', W * .75, H * .16, W * .07, NC[3], te - .1); const k = sm((t - at0('a2', 'keinen')) / .3); txt('Schatten', W * .25, H * .235, W * .06, '#7dff8f', k); txt('???', W * .75, H * .235, W * .07, '#ff6a5e', k); ring(W * .915, H * .455, [.07, .15], k); }
  if (i === 2) { const [x, y] = pr('hooks', 5.4, 5.6, .3); ring(x, y, [.13, .2], sm((t - at0('a3', 'nie')) / .35)); }
  if (i === 14) [0, 1, 2, 3, 4].forEach((k) => { const a = TL.words.filter((w) => w.seg === 't2')[k].t; if (t > a) { const [x, y] = pr('line', (k - 2) * 3.05, 6.1, 0); badge(String(k + 1), x, y, W * .05, NC[k], t - a); } });
  if (i === shots.length - 1) { const k = .94 + .06 * sin(t * 5); txt('Schreib eine 6!', W / 2, H * .15, W * .105, YEL, 1, k); txt('Damit ihn jemand mitzählt', W / 2, H * .205, W * .05, '#fff'); }
  if (t > E('a18') + .15) txt('Folge mir für die nächste Story', W / 2, H * .725, W * .052, '#fff', sm((t - E('a18') - .15) / .3));
  const w = TL.words.find((w) => t >= w.t - .03 && t < w.e - .03); if (w) { const k = .72 + .28 * sm((t - w.t + .03) / .1); txt(w.w.replace(/[,.]$/, ''), W / 2, H * cy, W * .088, w.who === 'geist' ? '#8fe0ff' : w.who === 'lehrerin' ? '#ff9ad5' : i === 0 ? '#fff' : YEL, 1, k); }
  const fl = t > S('a13') - .55 && t < S('a13') + .5 ? 1 - Math.abs(t - S('a13') + .12) / .43 : 0; if (fl > 0) { g.fillStyle = `rgba(255,250,235,${sm(fl)})`; g.fillRect(0, 0, W, H); } // next morning
  if (t > DUR - .35) { g.fillStyle = `rgba(0,0,0,${sm((t - DUR + .35) / .33)})`; g.fillRect(0, 0, W, H); }
}
const OLD = [.02, 5.2]; // his face on the old photo
const reset = () => { for (const p of people) p.root.visible = false; mirrorFake.root.visible = mirrorBoy.root.visible = mirrorGhost.root.visible = false; shadowOf(ghost, false); shadowOf(boy, true); fade(1); handPhone.visible = false; doorPivot.rotation.y = 0; views = null; };
function draw() {
  if (views) { ren.setScissorTest(false); ren.setClearColor('#efdcae'); ren.setViewport(0, 0, W, H); use('line'); for (const p of people) p.root.visible = false; cam.aspect = W / H; look('line', 0, 9, 12, 0, 9, 0, 20); ren.render(scene, cam); ren.setScissorTest(true); for (const [x, y, w, h, f] of views) { cam.aspect = w * W / (h * H); f(); const a = [x * W, H - (y + h) * H, w * W, h * H]; ren.setViewport(...a); ren.setScissor(...a); ren.render(scene, cam); } ren.setScissorTest(false); ren.setViewport(0, 0, W, H); }
  else { cam.aspect = W / H; cam.updateProjectionMatrix(); ren.render(scene, cam); }
}
window.seek = (t) => {
  t = Math.min(DUR - .001, Math.max(0, t)); if (t < COVER) return window.cover(); let i = shots.length - 1; while (shots[i][0] > t) i--; const te = t - shots[i][0];
  reset(); shots[i][1](te, t); draw(); overlay(t, te, i);
};
const unknown = person({ dark: true }); unknown.root.traverse((o) => { if (o.isMesh && o.material.isMeshBasicMaterial) o.visible = false; }); scene.add(unknown.root); people.push(unknown);
window.cover = () => { // everything important stays inside the middle 3:4 (profile grid crop)
  reset(); use('line'); light('line', { ...DAY, amb: 1.2, k: 2.4, p2: ['#ff5a4a', 20, 2.4, 5, 2.5] }); const o = O('line'); at(unknown, o + 1.2, 0, -.2, -8, 1.06); pose(unknown, { armL: [70, 6, 10], head: [4, -4, 6] }, 0); at(boy, o - 1.0, 0, 2.2, 6, KID); pose(boy, { armL: [60, 0, 62, 26], armR: [60, 0, 62, 26] }, 0); boy.face({ mouth: 'o', shock: 1, open: 1.15, brow: -28, lift: 12, tiny: 1, lx: .7 }); look('line', .1, 4.8, 12.4, .1, 4.5, 0, 38); draw(); g.clearRect(0, 0, W, H); const q = pr('line', 1.2, 5.3, .5); txt('?', q[0], q[1], W * .3, '#ff3b30');
  const L = (y, s, z, c, r) => { g.save(); g.translate(W / 2, y * H); g.rotate(r); txt(s, 0, 0, z * W, c); g.restore(); }; L(.18, 'NUMMER 1 BIS 6:', .1, '#fff', -.03); L(.246, 'WER WAR ES?!', .145, YEL, -.03); L(.80, 'PART 2', .085, '#fff', 0);
};
{ // the very old class photo: other children, but the same boy in the middle
  for (const p of people) p.root.visible = false; use('class photo'); light('class photo', { ...DAY, amb: 1.3, k: 2.3, pos: [-7, 12, 14] }); const x = O('class photo');
  const old = [{ shirt: '#8a8a8a', hair: '#2a2624', long: true }, { shirt: '#5a5a5a', hair: '#c8b48a' }, { shirt: '#b0b0b0', hair: '#4a3a2a' }, { shirt: '#6a6a6a', hair: '#b09060', long: true }].map((o) => { const C = person(o); scene.add(C.root); return C; });
  [[old[0], 0, 1], [old[1], 1, 1], [old[2], 2, 1], [old[3], 0, 0], [ghost, 1, 0]].forEach(([C, c, b], i) => { at(C, x + (c - 1) * 3, b ? 1.9 : 0, b ? -1.4 : 1.3, 0, KID); pose(C, { armL: [2, 2], armR: [2, 2] }, 0, i); C.face({ mouth: C === ghost ? 'smile' : 'flat', brow: 2 }); });
  cam.aspect = .8; ren.setSize(768, 960, false); look('class photo', 0, 4.6, 19, 0, 3.7, 0, 31); ren.setViewport(0, 0, 768, 960); ren.render(scene, cam);
  const c = oldTex.image; c.width = 768; c.height = 960; const q = c.getContext('2d'); q.filter = 'grayscale(1) sepia(.75) contrast(.9) brightness(1.05)'; q.drawImage(ren.domElement, 0, 0, 768, 960); q.filter = 'none'; q.fillStyle = '#3a2a18'; q.font = '54px Pop'; q.textAlign = 'center'; q.fillText('Klasse 3b · vor 30 Jahren', 384, 915); for (let i = 0; i < 60; i++) { q.fillStyle = `rgba(255,240,210,${.08 + R3() * .2})`; q.fillRect(R3() * 768, R3() * 960, 1 + R3() * 3, 8 + R3() * 40); } oldTex.colorSpace = THREE.SRGBColorSpace; oldTex.needsUpdate = true;
  ren.setSize(W, H); old.forEach((C) => scene.remove(C.root));
}
window.SHOTS = shots.map((s) => s[0]); window.DUR = DUR; seek(1); window.READY = true;
