// scenes.js — Kulissen (Welt 1080 breit, Boden ab y=1060) und Karten/Anzeigen.
const FLOOR = 1060
const mixc = (a, b, k) => { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), x = h(a), y = h(b); return `rgb(${x.map((v, i) => Math.round(lerp(v, y[i], k))).join()})` }
function sky(g, x, y, w, h, min) { // Tageszeit am Himmel: 17:15 golden -> 18:05 dunkel
  const k = clamp((min - 1035) / 50), gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, mixc('#6fb7dd', '#1b2450', k)); gr.addColorStop(1, mixc('#ffd08a', '#7a4a86', k))
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.fillStyle = gr; g.fillRect(x, y, w, h)
  ell(g, x + w * .7, y + h * lerp(.35, 1.05, k), 34, 34, mixc('#fff1b0', '#ff8a5c', k), 0)
  for (let i = 0; i < 9; i++) { const bw = 62, bx = x - 20 + i * 58, bh = 90 + ((i * 53) % 90); g.fillStyle = mixc(i % 2 ? '#7f9fb5' : '#6b8aa5', i % 2 ? '#2b2f5c' : '#23264d', k); g.fillRect(bx, y + h - bh, bw, bh); for (let q = 0; q < 6; q++) { g.fillStyle = (i * 7 + q * 5) % 3 ? mixc('#a9c3d2', '#3b3f70', k) : mixc('#cfe2ea', '#ffd873', k); g.fillRect(bx + 10 + (q % 2) * 24, y + h - bh + 14 + (q >> 1) * 28, 14, 16) } }
  if (k > .6) { g.globalAlpha = (k - .6) * 2.2; for (let i = 0; i < 14; i++) ell(g, x + (i * 97) % w, y + (i * 41) % (h * .5), 2.5, 2.5, '#fff', 0); g.globalAlpha = 1 } g.restore()
}
function floor(g, col, ln, kind) {
  g.fillStyle = col; g.fillRect(-400, FLOOR, 1900, 1100); g.strokeStyle = ln; g.lineWidth = 5
  for (let i = -14; i < 26; i++) { g.beginPath(); g.moveTo(540 + (i - 5) * 120, FLOOR); g.lineTo(540 + (i - 5) * 290, 2000); g.stroke() }
  if (kind === 'tile') for (let i = 1; i < 8; i++) { const y = FLOOR + i * i * 17 + i * 32; g.beginPath(); g.moveTo(-400, y); g.lineTo(1500, y); g.stroke() }
  else for (let i = 0; i < 40; i++) { const y = FLOOR + 30 + (i * 137) % 860, x = 540 + ((i * 5) % 14 - 7) * (120 + (y - FLOOR) * .18); g.beginPath(); g.moveTo(x, y); g.lineTo(x + 120 + (y - FLOOR) * .18, y); g.stroke() }
  const gr = g.createLinearGradient(0, FLOOR, 0, FLOOR + 90); gr.addColorStop(0, '#0005'); gr.addColorStop(1, '#0000'); g.fillStyle = gr; g.fillRect(-400, FLOOR, 1900, 90)
}
function wall(g, a, b, trim, dado) {
  const gr = g.createLinearGradient(0, 0, 0, FLOOR); gr.addColorStop(0, a); gr.addColorStop(1, b); g.fillStyle = gr; g.fillRect(-400, -400, 1900, FLOOR + 400)
  if (dado) { g.fillStyle = dado; g.fillRect(-400, 860, 1900, 200); line(g, 'M-400,860 H1500', INK, 8); for (let x = -380; x < 1500; x += 120) line(g, `M${x},890 h86 v130 h-86 Z`, '#0003', 6) }
  g.fillStyle = trim; g.fillRect(-400, 1024, 1900, 36); line(g, 'M-400,1024 H1500 M-400,1060 H1500', INK, 8)
}
function wallClock(g, x, y, r, min) {
  ell(g, x + 6, y + 8, r, r, '#0003', 0); ell(g, x, y, r, r, '#fdfbf3', 11); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; line(g, `M${x + Math.sin(a) * r * .8},${y - Math.cos(a) * r * .8} L${x + Math.sin(a) * r * .68},${y - Math.cos(a) * r * .68}`, INK, i % 3 ? 5 : 9) }
  const h = min / 720 * 2 * Math.PI, m = (min % 60) / 60 * 2 * Math.PI, s = (min * 60 % 60) / 60 * 2 * Math.PI
  line(g, `M${x},${y} L${x + Math.sin(h) * r * .45},${y - Math.cos(h) * r * .45}`, INK, 12); line(g, `M${x},${y} L${x + Math.sin(m) * r * .66},${y - Math.cos(m) * r * .66}`, INK, 8); line(g, `M${x},${y} L${x + Math.sin(s) * r * .7},${y - Math.cos(s) * r * .7}`, '#d2382f', 4); ell(g, x, y, 7, 7, '#d2382f', 0)
}
const SCENES = {
  buero(g, t, min) {
    wall(g, '#f3dfb8', '#ecc994', '#8a5a3c', '#b98457')
    sky(g, 40, 330, 380, 420, min); line(g, 'M40,330 h380 v420 h-380 Z M230,330 v420 M40,540 h380', INK, 26); line(g, 'M40,330 h380 v420 h-380 Z M230,330 v420 M40,540 h380', '#fdf6e6', 11); rr(g, 14, 748, 432, 28, 6, '#fdf6e6')
    for (let i = 0; i < 4; i++) rr(g, 28, 300 + i * 17, 404, 13, 4, '#d9b183', 5)
    wallClock(g, 560, 420, 78, min)
    // Chef lobt sich selbst
    rr(g, 690, 330, 200, 236, 6, '#8a5a3c'); rr(g, 710, 350, 160, 196, 2, '#fff6df', 6); text(g, 'CHEF DES JAHRES', 790, 372, 15, INK); g.save(); g.translate(790, 462); g.scale(.36, .36); hairBack(g, 'brandt'); face(g, CAST.brandt, { name: 'brandt', f: FACES.smug, dir: 1, look: [0, 0], blink: 0, mouth: 0, t: 0 }); g.restore()
    // Tresor, offen und leer
    rr(g, 730, 700, 300, 330, 14, '#6e7686'); rr(g, 756, 726, 248, 278, 8, '#22252f', 8); line(g, 'M760,862 H1000', '#555c6b', 12); rr(g, 786, 838, 34, 20, 3, '#8ed391', 5)
    shape(g, 'M1030,706 L1160,672 L1160,1052 L1030,1024 Z', '#858da0'); ell(g, 1098, 862, 34, 42, '#c9ced9', 8); line(g, 'M1098,826 V898 M1068,862 H1128', INK, 8); text(g, 'LEER!', 880, 930, 44, '#f04b3e')
    floor(g, '#c98f5e', '#a56d42')
    // Schreibtisch
    rr(g, -160, 890, 330, 46, 8, '#8a4f33'); rr(g, -140, 936, 290, 200, 4, '#a5633f'); rr(g, 20, 960, 110, 56, 6, '#8a4f33', 7); ell(g, 75, 988, 9, 9, '#ffd34d', 5); rr(g, 20, 744, 138, 104, 10, '#2b2f3c'); rr(g, 34, 758, 110, 76, 4, '#7fd3e6', 0); line(g, 'M88,848 V886 M54,888 H124', INK, 16)
  },
  umkleide(g, t, min) {
    wall(g, '#cfe3e1', '#a9cdca', '#4c6b70')
    for (let i = 0; i < 8; i++) { const x = -170 + i * 172; rr(g, x, 330, 166, 690, 8, i % 3 === 1 ? '#e79a56' : '#4d9a9c'); g.globalAlpha = .13; g.fillStyle = '#000'; g.fillRect(x + 128, 334, 34, 682); g.globalAlpha = 1; for (let q = 0; q < 4; q++) line(g, `M${x + 44},${380 + q * 20} h78`, '#0006', 8); rr(g, x + 44, 486, 78, 34, 4, '#fff9e8', 6); text(g, ['OLGA', 'TOM', 'EMRE', 'LEO', 'SANDRA', 'JULE', 'KAI', 'PIA'][i], x + 83, 505, 18, INK); ell(g, x + 134, 690, 11, 11, '#dfe5ea', 6) }
    rr(g, 250, 210, 580, 34, 10, '#fffbe3'); line(g, 'M340,210 V-400 M740,210 V-400', INK, 7); const gl = g.createLinearGradient(0, 244, 0, 700); gl.addColorStop(0, '#fffbd055'); gl.addColorStop(1, '#fffbd000'); g.fillStyle = gl; g.fill(P('M250,244 H830 L1000,700 H80 Z'))
    shape(g, 'M610,520 q14,28 44,28 l10,150 q-52,20 -104,0 l10,-150 q30,0 40,-28', null, 0)
    floor(g, '#b9b2bd', '#948c9b', 'tile'); rr(g, 330, 1010, 420, 36, 10, '#c98f5e'); line(g, 'M380,1046 V1120 M700,1046 V1120', INK, 20); rr(g, 640, 944, 84, 66, 14, '#e2653b'); line(g, 'M660,944 q22,-34 44,0', INK, 8)
  },
  markt(g, t, min, solo) {
    wall(g, '#f7e9cf', '#f1d6a9', '#a8432f')
    const col = ['#e2653b', '#f2c14e', '#4d9a9c', '#8ed391', '#c65b83', '#7a8fd6']
    rr(g, -140, 420, 660, 600, 6, '#8a5a3c'); for (let r = 0; r < 4; r++) { g.fillStyle = '#5f3b27'; g.fillRect(-128, 434 + r * 146, 636, 132); for (let i = 0; i < 9; i++) { const x = -112 + i * 69, h = 78 + ((i * 31 + r * 17) % 34), y = 562 + r * 146 - h; if ((i + r) % 3) { rr(g, x, y, 52, h, 6, col[(i + r * 2) % 6], 6); rr(g, x + 8, y + h * .36, 36, h * .32, 3, '#fff8e5', 0) } else { rr(g, x + 15, y - 6, 22, 24, 4, '#fff', 5); rr(g, x + 4, y + 14, 44, h - 14, 14, col[(i * 2 + r) % 6], 6) } } rr(g, -140, 562 + r * 146, 660, 18, 3, '#b98457', 7) }
    sky(g, 580, 400, 470, 622, min); const bl = Math.sin(t * 11) > 0; g.globalAlpha = .24; g.fillStyle = bl ? '#2d6bff' : '#ff3b3b'; g.fillRect(580, 400, 470, 622); g.globalAlpha = 1
    // Streifenwagen draußen
    rr(g, 690, 900, 330, 96, 22, '#f4f6fa'); shape(g, 'M750,904 L790,840 H920 L966,904 Z', '#bfe0ee'); g.fillStyle = '#2458c9'; g.fillRect(694, 938, 322, 24); text(g, 'POLIZEI', 855, 951, 22, '#fff'); rr(g, 826, 816, 34, 24, 6, bl ? '#3b7bff' : '#1b3a86', 6); rr(g, 860, 816, 34, 24, 6, bl ? '#8c1f1f' : '#ff4a4a', 6); ell(g, 760, 1000, 28, 28, '#2b2b33'); ell(g, 950, 1000, 28, 28, '#2b2b33')
    line(g, 'M580,400 h470 v622 h-470 Z M815,400 v622', INK, 28); line(g, 'M580,400 h470 v622 h-470 Z M815,400 v622', '#dfe5ea', 12)
    if (!solo) { line(g, 'M320,280 V-400 M760,280 V-400', INK, 7); rr(g, 240, 280, 600, 108, 18, '#a8432f'); rr(g, 254, 293, 572, 82, 10, null, 5); text(g, 'MARKTKORB', 540, 337, 70, '#fff3d0') }
    floor(g, '#d8cfc0', '#b3a794', 'tile')
    rr(g, -200, 926, 300, 40, 8, '#5b6170'); rr(g, -190, 966, 280, 200, 6, '#a8432f'); rr(g, 6, 830, 76, 92, 8, '#2b2f3c'); rr(g, 16, 842, 56, 40, 4, '#8ed391', 0)
  },
}
// ---------- Karten ----------
function frame(g, w, h, head, col = '#17324a') { rr(g, -w / 2 + 8, -h / 2 + 12, w, h, 22, '#0004', 0); rr(g, -w / 2, -h / 2, w, h, 22, '#fffaf0', 10); if (head) { g.save(); const p = new Path2D(); p.roundRect(-w / 2, -h / 2, w, 62, [22, 22, 0, 0]); g.fillStyle = col; g.fill(p); g.restore(); line(g, `M${-w / 2},${-h / 2 + 62} H${w / 2}`, INK, 8); rr(g, -w / 2, -h / 2, w, h, 22, null, 10); text(g, head, 0, -h / 2 + 34, 33, '#fff') } }
function cctv(g, w, h, t, focus, k, frozen) { // Aufnahme: Person von hinten in Leos Jacke, goldene Uhr am Handgelenk
  g.save(); const p = new Path2D(); p.roundRect(-w / 2, -h / 2, w, h, 12); g.clip(p); g.fillStyle = '#20302e'; g.fillRect(-w / 2, -h / 2, w, h); g.save()
  const z = focus ? lerp(1, focus === 'watch' ? 3.1 : 2.5, ease(k)) : 1, [fx, fy] = focus === 'watch' ? [77, 16] : [-15, 27]; g.scale(z, z); if (focus) g.translate(-fx * ease(k), -fy * ease(k))
  g.fillStyle = '#6f8f86'; g.fillRect(-400, -300, 800, 390); g.fillStyle = '#4b6660'; g.fillRect(-400, 90, 800, 300); rr(g, 84, -60, 170, 170, 8, '#93a7a4', 6); rr(g, 98, -46, 142, 142, 5, '#1c2625', 5); for (let i = 0; i < 3; i++) rr(g, 128, 58 - i * 18, 66, 18, 3, '#a8dba0', 4)
  // Person: Kapuze tief, Gesicht nicht zu sehen
  const b = frozen ? 0 : Math.sin(t * 4) * 2; g.translate(0, b)
  line(g, 'M-34,100 V165 M4,100 V165', INK, 26); shape(g, 'M-58,-14 C-68,40 -64,104 -58,112 H28 C34,100 38,40 28,-14 Z', '#2f8f6b', 7); line(g, 'M16,2 Q50,34 70,18', INK, 32); line(g, 'M16,2 Q50,34 70,18', '#2f8f6b', 20)
  g.save(); g.translate(77, 16); g.rotate(-.4); rr(g, -6, -13, 11, 26, 3, '#f5b921', 3.5); ell(g, 0, 0, 8, 8, '#fff6d8', 3.5); line(g, 'M0,0 V-5 M0,0 H4', INK, 2); g.restore(); ell(g, 93, 10, 13, 12, '#eeb594', 5)
  shape(g, 'M-68,-46 C-72,-116 42,-116 38,-46 C36,-6 -64,-6 -68,-46 Z', '#256f54', 7); shape(g, 'M6,-84 C34,-76 34,-26 8,-20 C-8,-36 -8,-68 6,-84 Z', '#0e1514', 6)
  rr(g, -36, 16, 42, 20, 3, '#fff', 3.5); text(g, 'LEO', -15, 27, 14, INK); g.restore()
  g.globalAlpha = .1; g.fillStyle = '#000'; for (let y = -h / 2; y < h / 2; y += 7) g.fillRect(-w / 2, y, w, 3); g.globalAlpha = 1
  if (Math.sin(t * 7) > -.3) ell(g, -w / 2 + 34, -h / 2 + 32, 10, 10, '#ff4338', 0); text(g, 'REC', -w / 2 + 54, -h / 2 + 33, 25, '#fff', 'left'); text(g, '06:12', w / 2 - 22, -h / 2 + 33, 25, '#fff', 'right')
  if (focus && k > .6) { g.lineWidth = 9; g.strokeStyle = '#ff4338'; g.beginPath(); g.ellipse(0, 0, focus === 'watch' ? 84 : 96, 74, 0, 0, 7 * clamp((k - .6) / .4)); g.stroke() } g.restore(); rr(g, -w / 2, -h / 2, w, h, 12, null, 8)
}
const CARD_H = { money: 236, photo: 330, list: 300, envelope: 290, cctv: 400, deleted: 400, phonecam: 380, bank: 280, call: 250 }
function card(g, c, t, k) { // k: Sekunden seit Erscheinen
  if (c.kind === 'money') { frame(g, 540, 236, c.title); text(g, c.big, 0, 12, 88, '#c8322a'); text(g, c.sub, 0, 82, 29, '#5a5563') }
  if (c.kind === 'photo') { g.translate(0, -26); g.scale(.84, .84); g.rotate(-.035); rr(g, -142, -157, 300, 330, 8, '#0004', 0); rr(g, -150, -165, 300, 330, 8, '#fffdf7', 10); g.save(); const p = new Path2D(); p.rect(-128, -143, 256, 232); g.clip(p); g.fillStyle = '#9fd8ef'; g.fillRect(-128, -143, 256, 232); ell(g, 78, -98, 30, 30, '#ffe07a', 0); ell(g, 0, 140, 260, 90, '#8ed391', 0); drawChar(g, { name: 'mia', x: 0, y: 240, s: .56, dir: 1, f: FACES.happy, pose: ['down', 'down', 1], mouth: .5, blink: 0, look: [0, 0], t: 1 }); g.restore(); rr(g, -128, -143, 256, 232, 2, null, 7); text(g, c.title, 0, 128, 42, INK) }
  if (c.kind === 'list') { frame(g, 640, 300, c.title); [['06:30', 'LEO', 0], ['06:05', 'SANDRA', 1]].forEach(([z, n, hot], i) => { const y = -36 + i * 96; if (hot && k > .7) rr(g, -296, y - 40, 592, 82, 12, '#ffe07a', 7); text(g, z, -268, y, 46, '#5a5563', 'left'); text(g, n, -90, y, 52, hot && k > .7 ? '#c8322a' : INK, 'left'); line(g, `M196,${y + 6} l16,16 l34,-40`, '#2f8f6b', 12) }) }
  if (c.kind === 'envelope') { rr(g, -262, -133, 540, 290, 16, '#0004', 0); rr(g, -270, -145, 540, 290, 16, '#fff3d0', 10); line(g, 'M-262,-138 L0,-20 L262,-138', INK, 8); shape(g, 'M0,-46 c-40,-40 -70,6 0,52 c70,-46 40,-92 0,-52 Z', '#e2424f', 7); text(g, c.title, 0, 48, 58, INK); if (c.sub) text(g, c.sub, 0, 106, 48, '#2f8f6b') }
  if (c.kind === 'cctv') cctv(g, 660, 400, t, c.focus, clamp((k - .1) / .5), c.focus === 'watch')
  if (c.kind === 'deleted') { const off = k < .22; if (off) cctv(g, 660, 400, t, null, 0); else { rr(g, -330, -200, 660, 400, 12, '#15151b', 8); g.globalAlpha = .12; for (let i = 0; i < 60; i++) { g.fillStyle = '#fff'; g.fillRect(-320 + ((i * 97 + t * 900) % 560), -190 + (i * 53) % 370, 80, 4) } g.globalAlpha = 1; g.save(); g.rotate(-.07); rr(g, -270, -62, 540, 124, 14, '#c8322a', 9); text(g, c.big, 0, 4, 84, '#fff'); g.restore() } }
  if (c.kind === 'phonecam') { rr(g, -318, -178, 652, 380, 44, '#0004', 0); rr(g, -326, -190, 652, 380, 44, '#22222c', 9); g.save(); g.translate(-10, 0); g.scale(.86, .86); cctv(g, 610, 390, t, null, 0); g.restore(); ell(g, 290, 0, 15, 15, '#fff', 0); rr(g, -190, 108, 360, 56, 12, '#2f8f6b', 7); text(g, c.title, -10, 137, 34, '#fff') }
  if (c.kind === 'bank') { frame(g, 640, 280, c.title, '#2f6f57'); text(g, c.big, 0, 0, 92, '#2c8a4d'); text(g, c.sub, 0, 90, 44, '#c8322a') }
  if (c.kind === 'call') { rr(g, -312, -113, 640, 250, 44, '#0004', 0); rr(g, -320, -125, 640, 250, 44, '#22222c', 9); g.save(); const p = new Path2D(); p.arc(-205, 0, 84, 0, 7); g.fillStyle = '#9fd8ef'; g.fill(p); g.clip(p); drawChar(g, { name: 'mia', x: -205, y: 300, s: .62, dir: 1, f: FACES.scared, pose: ['down', 'down', 1], mouth: c.mouth || 0, blink: 0, look: [0, 0], t: 1 }); g.restore(); ell(g, -205, 0, 84, 84, null, 8); text(g, c.title, -90, -28, 70, '#fff', 'left'); text(g, c.sub, -90, 36, 34, '#b9b6c6', 'left'); g.save(); g.translate(246, 0); g.rotate(Math.sin(t * 30) * .12); ell(g, 0, 0, 42, 42, '#3dbb6b', 7); line(g, 'M-15,-12 C-12,8 -4,16 14,16', '#fff', 13); g.restore() }
}
