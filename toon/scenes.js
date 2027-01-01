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
function nightSky(g, t) {
  const gr = g.createLinearGradient(0, -100, 0, FLOOR); gr.addColorStop(0, '#121a3c'); gr.addColorStop(1, '#3d3f78'); g.fillStyle = gr; g.fillRect(-400, -400, 1900, FLOOR + 400)
  for (let i = 0; i < 46; i++) { g.globalAlpha = .5 + .5 * Math.sin(t * 1.5 + i); ell(g, -200 + (i * 173) % 1500, -200 + (i * 97) % 800, i % 5 ? 3 : 5, i % 5 ? 3 : 5, '#fff', 0) } g.globalAlpha = 1
}
function lamp(g, x) { const gl = g.createRadialGradient(x, 560, 10, x, 560, 330); gl.addColorStop(0, '#ffe9a0aa'); gl.addColorStop(1, '#ffe9a000'); g.fillStyle = gl; g.fillRect(x - 340, 220, 680, 680); line(g, `M${x},1066 V590`, INK, 24); line(g, `M${x},1066 V590`, '#5b6170', 10); shape(g, `M${x - 40},590 L${x - 28},520 H${x + 28} L${x + 40},590 Z`, '#fff1b8', 9) }
function tree(g, x, s, col = '#24524a') { g.save(); g.translate(x, 1066); g.scale(s, s); rr(g, -22, -240, 44, 244, 6, '#5a3b2c'); const p = new Path2D(); for (const [a, b, r] of [[0, -400, 120], [-90, -310, 96], [90, -310, 96], [0, -280, 110]]) { p.moveTo(a + r, b); p.arc(a, b, r, 0, 7) } g.strokeStyle = INK; g.lineWidth = 18; g.stroke(p); g.fillStyle = col; g.fill(p); g.restore() }
function plane(g, x, y, s, t) { g.save(); g.translate(x, y); g.scale(s, s); shape(g, 'M-190,6 C-190,-30 -150,-34 -110,-34 H120 C176,-34 206,-8 206,8 C206,26 170,34 120,34 H-130 C-170,34 -190,26 -190,6 Z', '#f4f6fa'); shape(g, 'M-184,-10 L-214,-92 H-172 L-118,-32 Z', '#c8322a'); shape(g, 'M10,12 L-60,86 H-18 L74,14 Z', '#c9ced9'); for (let i = 0; i < 8; i++) ell(g, -88 + i * 30, -8, 7, 8, '#ffe07a', 4); shape(g, 'M150,-20 q30,4 40,18 h-44 Z', '#7fd3e6', 5); if (Math.sin(t * 6) > 0) ell(g, -10, 40, 9, 9, '#ff4338', 0); g.restore() }
function suitcase(g, x, y, col) { rr(g, x - 26, y - 206, 52, 60, 10, null, 9); rr(g, x - 58, y - 160, 116, 146, 16, col); line(g, `M${x - 24},${y - 146} v116 M${x + 24},${y - 146} v116`, '#0004', 8); ell(g, x - 36, y - 6, 12, 12, '#2b2b33', 6); ell(g, x + 36, y - 6, 12, 12, '#2b2b33', 6) }
function park(g, t, min, o) {
  nightSky(g, t); ell(g, 800, 250, 74, 74, '#fff3c9', 0); ell(g, 772, 234, 14, 14, '#ecdca6', 0); ell(g, 826, 276, 20, 20, '#ecdca6', 0)
  if (o.shot === 'sky') plane(g, 120 + o.u * 90, 560 - o.u * 34, 1, t)
  for (let i = 0; i < 9; i++) ell(g, -240 + i * 200, 1000, 170, 150 + (i * 37) % 60, '#1c3440', 0)
  tree(g, 480, 1.2); tree(g, -120, 1.25, '#1e463f'); tree(g, 1190, 1.2, '#1e463f'); lamp(g, 560)
  floor(g, '#3f6b4c', '#33593f', 'none'); g.fillStyle = '#b79c72'; g.fill(P('M420,1060 H640 L860,2000 H120 Z'))
  // Schaukel, leer, bewegt sich
  line(g, 'M30,1090 L90,650 H390 L450,1090 M90,650 L60,1060 M390,650 L420,1060', INK, 30); line(g, 'M30,1090 L90,650 H390 L450,1090', '#d98a3c', 14); g.save(); g.translate(240, 656); g.rotate(Math.sin(t * 1.9) * .24); line(g, 'M-52,0 V330 M52,0 V330', '#d9dde6', 6); rr(g, -74, 326, 148, 24, 6, '#c8322a'); g.restore()
  // rotes Spielhaus
  rr(g, 690, 770, 320, 310, 8, '#c8322a'); for (let i = 1; i < 5; i++) line(g, `M700,${770 + i * 62} H1000`, '#9e2620', 6); shape(g, 'M650,780 L850,610 L1050,780 Z', '#7d2a24'); rr(g, 884, 900, 96, 182, 8, '#5a2018'); rr(g, 722, 842, 124, 112, 8, '#1b1626'); ell(g, 850, 716, 26, 26, '#ffd34d', 7)
  if (o.line.peek) { const k = outBack((o.u - .1) / .5); g.save(); const c = new Path2D(); c.rect(726, 700, 116, 250); g.clip(c); g.translate(784, 1010 - 100 * k); g.scale(.44, .44); g.lineCap = g.lineJoin = 'round'; hairBack(g, 'mia'); face(g, CAST.mia, { name: 'mia', f: FACES.worried, dir: -1, look: [-.7, 0], blink: 0, mouth: o.mouth, t }); g.restore() }
  line(g, 'M722,842 h124 v112 h-124 Z', INK, 10); rr(g, 712, 948, 144, 20, 5, '#7d2a24', 7)
}
function tag(g, t, gericht) { // Straße bei Tag; mit gericht: Säulengebäude
  const gr = g.createLinearGradient(0, -100, 0, FLOOR); gr.addColorStop(0, '#7cc4ea'); gr.addColorStop(1, '#ffe3b3'); g.fillStyle = gr; g.fillRect(-400, -400, 1900, FLOOR + 400); ell(g, 190, 330, 62, 62, '#fff1b0', 0)
  for (const [x, y, s] of [[700, 250, 1], [120, 480, .8], [1040, 420, .9]]) { const q = x + (t * 5) % 60; for (const [a, b, r] of [[0, 0, 44], [50, -16, 54], [104, 0, 42]]) ell(g, q + a * s, y + b * s, r * s * 1.2, r * s * .8, '#fff', 0) }
  for (let i = 0; i < 7; i++) { const h = 300 + (i * 83) % 210; g.fillStyle = i % 2 ? '#b9cfd8' : '#a9c2d0'; g.fillRect(-300 + i * 250, FLOOR - h, 230, h) }
  if (gericht) {
    rr(g, 130, 640, 820, 420, 4, '#efe4cf'); shape(g, 'M90,640 L540,450 L990,640 Z', '#e2d3b6'); rr(g, 100, 636, 880, 62, 4, '#f7efdf'); text(g, 'AMTSGERICHT', 540, 668, 44, '#5a4a3c'); ell(g, 540, 570, 34, 34, '#d9b45b', 7); line(g, 'M540,550 V592 M518,558 H562', INK, 5)
    rr(g, 476, 800, 128, 262, 4, '#7a4a35'); line(g, 'M540,800 V1060', INK, 6); for (const x of [180, 300, 420, 624, 744, 864]) { rr(g, x, 700, 40, 340, 4, '#fffaf0'); rr(g, x - 8, 1030, 56, 24, 3, '#efe4cf', 7) } tree(g, 20, .8, '#5f9e62'); tree(g, 1080, .86, '#5f9e62')
  } else { for (let i = 0; i < 4; i++) { const x = -160 + i * 330; rr(g, x, 540 + (i % 2) * 70, 300, 520 - (i % 2) * 70, 4, ['#e9b48a', '#cfd8b0', '#e7c9d0', '#bcd3dc'][i]); for (let q = 0; q < 4; q++) rr(g, x + 44 + (q % 2) * 130, 660 + (q >> 1) * 150, 80, 92, 4, '#8fc7d6', 7) } tree(g, 500, .9, '#5f9e62'); tree(g, 1010, .8, '#5f9e62') }
  floor(g, '#c9c4bd', '#aaa49c', 'tile'); line(g, 'M-400,1062 H1500', INK, 10)
}
function laden(g, t, min, o) { // Marktkorb von außen bei Tag, davor der Bagger
  tag(g, t, false); const run = o?.line?.motor !== false, sh = run ? Math.sin(t * 38) * 1.6 : 0
  rr(g, -60, 470, 800, 590, 6, '#f1d6a9'); rr(g, -90, 440, 860, 130, 14, '#a8432f'); rr(g, -74, 455, 828, 100, 8, null, 5); text(g, 'MARKTKORB', 340, 506, 92, '#fff3d0')
  rr(g, -20, 690, 290, 290, 6, '#bfe0ee'); rr(g, 470, 690, 230, 290, 6, '#bfe0ee'); rr(g, 300, 660, 140, 400, 4, '#7a4a35'); rr(g, 318, 690, 104, 200, 4, '#bfe0ee', 7); ell(g, 418, 900, 9, 9, '#ffd34d', 5)
  for (const [x, w] of [[-20, 290], [470, 230]]) for (let i = 0; i < w / 58 - .5; i++) rr(g, x + 12 + i * 56, 890, 44, 78, 8, ['#e2653b', '#f2c14e', '#4d9a9c', '#8ed391', '#c65b83'][i % 5], 6)
  for (let i = 0; i < 14; i++) shape(g, `M${-68 + i * 58},572 h58 v66 q-29,30 -58,0 Z`, i % 2 ? '#fff6e2' : '#d2503c', 6)
  g.save(); g.translate(585, 792); g.rotate(-.05); rr(g, -104, -62, 208, 124, 6, '#fff6b8', 7); text(g, o?.line?.gerettet ? 'BLEIBT!' : 'ABRISS', 0, -20, 46, o?.line?.gerettet ? '#2f8f6b' : '#c8322a'); text(g, o?.line?.gerettet ? '♥' : 'HEUTE 12:00', 0, 28, 28, INK); g.restore()
  // Bagger
  g.save(); g.translate(0, sh); line(g, 'M960,800 L870,560 L740,700', INK, 60); line(g, 'M960,800 L870,560 L740,700', '#f5b921', 42); line(g, 'M930,740 L880,620', '#8b8f9a', 14); shape(g, 'M700,690 L786,690 L776,790 L700,806 L664,760 Z', '#6e7686'); for (let i = 0; i < 3; i++) line(g, `M${676 + i * 22},${776 + i * 12} l-10,24`, INK, 12)
  rr(g, 900, 800, 380, 170, 20, '#f5b921'); rr(g, 960, 640, 170, 180, 14, '#f5b921'); rr(g, 980, 660, 126, 110, 8, '#8fd0f0', 7); line(g, 'M905,900 H1270', '#c98a12', 10); rr(g, 1180, 730, 30, 76, 6, '#4a4656', 7); g.restore()
  rr(g, 880, 970, 420, 100, 50, '#3a3a45'); for (let i = 0; i < 5; i++) ell(g, 934 + i * 78, 1020, 27, 27, '#8b8f9a', 7)
  if (run) for (let i = 0; i < 4; i++) { const q = (t * .6 + i / 4) % 1; g.globalAlpha = .45 * (1 - q); ell(g, 1195 + q * 40, 720 - q * 190, 18 + q * 44, 18 + q * 44, '#8c8a94', 0) } g.globalAlpha = 1
}
function altesRegal(g, x) { // das große Regal, das die Tür verdeckt
  const col = ['#e2653b', '#f2c14e', '#4d9a9c', '#8ed391', '#c65b83', '#7a8fd6']; rr(g, x, 420, 580, 650, 6, '#8a5a3c')
  for (let r = 0; r < 4; r++) { g.fillStyle = '#5f3b27'; g.fillRect(x + 12, 434 + r * 152, 556, 138); for (let i = 0; i < 8; i++) { const q = x + 26 + i * 67, h = 78 + ((i * 31 + r * 17) % 34), y = 566 + r * 152 - h; if ((i + r) % 3) { rr(g, q, y, 52, h, 6, col[(i + r * 2) % 6], 6); rr(g, q + 8, y + h * .36, 36, h * .32, 3, '#fff8e5', 0) } else { rr(g, q + 15, y - 6, 22, 24, 4, '#fff', 5); rr(g, q + 4, y + 14, 44, h - 14, 14, col[(i * 2 + r) % 6], 6) } } rr(g, x, 566 + r * 152, 580, 18, 3, '#b98457', 7) }
}
function rotTuer(g, x, y, k = 1) { g.save(); g.translate(x, y); g.scale(k, k); rr(g, -118, -500, 236, 500, 6, '#7a4a35'); rr(g, -98, -480, 196, 480, 4, '#c8322a'); rr(g, -72, -450, 144, 170, 4, '#a82820', 6); rr(g, -72, -220, 144, 180, 4, '#a82820', 6); ell(g, 0, -366, 42, 42, '#ffd98a', 6); text(g, '7', 0, -363, 58, INK); ell(g, 74, -250, 15, 15, '#e0ac40', 6); ell(g, 74, -212, 6, 8, INK, 0); g.restore() }
function zugSeite(g, x, col, t, star) { // langer Zug von der Seite
  g.save(); g.translate(x, 0); rr(g, -700, 520, 2300, 500, 40, '#eef1f5'); g.fillStyle = col; g.fillRect(-694, 850, 2288, 110); line(g, 'M-694,850 H1594 M-694,960 H1594', INK, 7)
  for (let i = 0; i < 7; i++) { const q = -640 + i * 320; if (i % 3 === 1) { rr(g, q, 580, 190, 430, 14, col); rr(g, q + 24, 610, 60, 210, 8, '#ffe7ae', 7); rr(g, q + 106, 610, 60, 210, 8, '#ffe7ae', 7); line(g, `M${q + 95},580 V1010`, INK, 7) } else rr(g, q, 600, 230, 200, 22, '#ffe7ae', 9) }
  if (star) { const a = Math.sin(t * 2.4) * .12; g.save(); g.translate(435, 604); g.rotate(a); line(g, 'M0,0 V62', INK, 5); stern(g, 0, 92, 34, 6); g.restore(); g.globalAlpha = .25 + .2 * Math.sin(t * 5); ell(g, 435, 696, 66, 66, '#fff3b0', 0); g.globalAlpha = 1 }
  g.restore()
}
function zugFront(g, x, col, name, star, t) { g.save(); g.translate(x, 0); rr(g, -210, 560, 420, 480, 70, '#eef1f5'); g.fillStyle = col; g.fillRect(-205, 860, 410, 90); line(g, 'M-205,860 H205 M-205,950 H205', INK, 7); rr(g, -160, 640, 320, 180, 30, '#2b3350', 9); rr(g, -120, 576, 240, 50, 8, '#1a1f30', 6); text(g, name, 0, 602, 34, '#ffd34d'); for (const s of [-1, 1]) ell(g, s * 140, 905, 24, 24, '#fff6cf', 7); rr(g, -150, 975, 300, 40, 10, '#4a4f5e', 7); line(g, 'M-118,790 L-50,670', '#ffffff44', 16)
  if (star) { g.save(); g.translate(104, 648); g.rotate(Math.sin(t * 2.4) * .16); line(g, 'M0,0 V40', '#c9ced9', 4); stern(g, 0, 58, 20, 4); g.restore() } g.restore() }
function meer(g, t, y) { const gr = g.createLinearGradient(0, -100, 0, y); gr.addColorStop(0, '#8fb7d6'); gr.addColorStop(1, '#f6dcc4'); g.fillStyle = gr; g.fillRect(-400, -400, 1900, y + 400); ell(g, 830, 470, 56, 56, '#fff3cf', 0); g.fillStyle = '#4f8aa8'; g.fillRect(-400, y, 1900, 1200); line(g, `M-400,${y} H1500`, INK, 7); g.lineCap = 'round'; for (let i = 0; i < 26; i++) { const x = -380 + (i * 173 + t * 14) % 1860, q = y + 30 + (i * 61) % 330; line(g, `M${x},${q} q20,-10 40,0 t40,0`, '#a9d2e2', 5) } }
function moewe(g, x, y, t) { const w = 12 * Math.sin(t * 5 + x); line(g, `M${x - 34},${y - w} Q${x - 14},${y - 16} ${x},${y} Q${x + 14},${y - 16} ${x + 34},${y - w}`, INK, 6) }
function leuchtturm(g, x, y, k) { g.save(); g.translate(x, y); g.scale(k, k); shape(g, 'M-190,0 Q-120,-60 0,-54 Q130,-60 200,0 Z', '#7a6a62'); shape(g, 'M-62,-50 L-40,-430 H40 L62,-50 Z', '#fffaf0'); for (const [a, b, p, q] of [[-130, -210, 57, 52], [-290, -370, 48, 43]]) shape(g, `M${-p},${a} L${-q},${b} H${q} L${p},${a} Z`, '#d2503c', 6); rr(g, -56, -452, 112, 24, 4, '#4a4f5e', 6); rr(g, -34, -520, 68, 70, 4, '#ffe9a0', 7); shape(g, 'M-48,-518 L0,-566 L48,-518 Z', '#d2503c', 7); g.restore() }
function schnee(g, t) { for (let i = 0; i < 46; i++) { const y = -60 + (i * 137 + t * (60 + i % 5 * 12)) % 1500, x = -120 + (i * 211) % 1340 + Math.sin(t * .8 + i) * 24; g.globalAlpha = .85; ell(g, x, y, 4 + i % 3 * 2, 4 + i % 3 * 2, '#fff', 0) } g.globalAlpha = 1 }
function schiff(g, x, y, t, k = 1) { g.save(); g.translate(x, y + Math.sin(t * 1.3) * 5); g.scale(k, k); for (let i = 0; i < 4; i++) { const q = (t * .35 + i / 4) % 1; g.globalAlpha = .5 * (1 - q); ell(g, 70 - q * 90, -352 - q * 170, 20 + q * 46, 18 + q * 40, '#f4f1ee', 0) } g.globalAlpha = 1; rr(g, 40, -330, 66, 110, 6, '#d2503c'); rr(g, 40, -300, 66, 24, 0, '#fffaf0', 6); rr(g, -150, -236, 330, 76, 10, '#fffaf0'); rr(g, -200, -166, 430, 76, 10, '#fffaf0'); for (let i = 0; i < 6; i++) ell(g, -150 + i * 66, -128, 15, 15, '#7fc3dd', 6); for (let i = 0; i < 4; i++) rr(g, -124 + i * 74, -218, 48, 34, 6, '#7fc3dd', 6); shape(g, 'M-300,-94 H310 L262,30 H-232 Z', '#2f4a70'); line(g, 'M-282,-52 H292', '#fffaf0', 10); text(g, 'NORDSTERN', 20, -14, 38, '#fffaf0'); g.restore() }
function schrift(g, s, x, y, size, col, align = 'center') { g.save(); g.translate(x, y); g.transform(1, -.03, -.28, 1, 0, 0); text(g, s, 0, 0, size, col, align); g.restore() }
function brieflein(g, x, y, a, k = 1) { g.save(); g.translate(x, y); g.rotate(a); g.scale(k, k); rr(g, -50, -33, 100, 66, 4, '#fff8df', 6); line(g, 'M-48,-31 L0,6 L48,-31', INK, 5); ell(g, 0, 4, 10, 10, '#a8322a', 4); g.restore() }
const SCENES = {
  hafen(g, t) { // verschneiter Hafenort mit dem alten Postamt
    meer(g, t, 900); leuchtturm(g, 930, 910, .72); schiff(g, 700, 960, t, .46); for (const [x, y] of [[620, 330], [760, 270], [860, 380]]) moewe(g, x + Math.sin(t * .5 + x) * 30, y, t)
    for (const [x, w, h, c] of [[-330, 250, 420, '#c9826a'], [-90, 560, 480, '#e6c878']]) { rr(g, x, FLOOR - h, w, h, 4, c); shape(g, `M${x - 34},${FLOOR - h + 6} L${x + w / 2},${FLOOR - h - 170} L${x + w + 34},${FLOOR - h + 6} Z`, '#8a4a3a'); shape(g, `M${x - 34},${FLOOR - h + 6} L${x + w / 2},${FLOOR - h - 170} L${x + w + 34},${FLOOR - h + 6} L${x + w - 30},${FLOOR - h - 14} Q${x + w * .7},${FLOOR - h - 40} ${x + w / 2},${FLOOR - h - 112} Q${x + w * .3},${FLOOR - h - 40} ${x + 30},${FLOOR - h - 14} Z`, '#fbfdff', 7) }
    rr(g, -20, 640, 420, 84, 10, '#ffd034'); text(g, 'POSTAMT', 190, 684, 60, INK); rr(g, 130, 780, 130, 280, 6, '#7a4a35'); rr(g, 148, 804, 94, 110, 4, '#ffe7ae', 6); for (const x of [-50, 300]) { rr(g, x, 790, 130, 130, 4, '#ffe7ae'); line(g, `M${x + 65},790 v130 M${x},855 h130`, INK, 6); rr(g, x - 10, 916, 150, 20, 8, '#fbfdff', 6) }
    floor(g, '#e9eff5', '#c9d5e0', 'tile'); rr(g, 418, 900, 66, 130, 10, '#ffd034', 8); rr(g, 430, 926, 42, 10, 3, INK, 0); line(g, 'M451,1030 V1076', INK, 14); schnee(g, t)
  },
  postamt(g, t, min, o) { // Hinweise: Blume auf dem Schild, Briefecke in der Schublade
    const l = o?.line || {}, auf = l.offen ? ease((o.u - .6) / .7) : 0, auf2 = l.offen ? ease((o.u - 1.9) / .7) : 0, auf3 = l.offen ? ease((o.u - 3) / .7) : 0
    wall(g, '#dfe6cf', '#c6d2b2', '#6b4a35', '#a97a55'); rr(g, 250, 300, 560, 290, 8, '#8a5a3c'); for (let i = 0; i < 24; i++) { const x = 266 + i % 8 * 67, y = 314 + (i >> 3) * 90; rr(g, x, y, 58, 78, 3, '#5a3826', 5); if ((i * 7) % 5 < 3) { rr(g, x + 14, y + 22, 30, 54, 2, ['#fff', '#fff6b8', '#cfe6f2'][i % 3], 4) } }
    // Schild mit der kleinen Blume
    line(g, 'M470,640 L540,600 L610,640', INK, 6); rr(g, 432, 640, 216, 176, 8, '#fffaf0', 9); schrift(g, 'Bitte', 540, 684, 46, '#6a3fa0'); schrift(g, 'klingeln', 536, 734, 44, '#6a3fa0'); blume(g, 540, 784, 19)
    // Schrank mit Schubladen
    rr(g, 850, 420, 330, 640, 10, '#9a6a45'); for (let i = 0; i < 5; i++) { const y = 440 + i * 122, k = [0, auf2, auf, auf3, auf][i], v = k * 34; if (k > .02) { g.fillStyle = '#4a2f20'; g.fillRect(870, y, 290, 60); for (let q = 0; q < 7; q++) brieflein(g, 896 + q * 40, y + 22 - k * (18 + (q * 13) % 22), (q % 3 - 1) * .22, .72) } else if (i === 2) brieflein(g, 1000, y + 8, .16, .5); rr(g, 866 - v * .3, y + v, 298 + v * .6, 104, 6, '#b98457'); rr(g, 984, y + v + 44, 62, 18, 8, '#e0ac40', 6) }
    // Landkarte und Glocke links
    rr(g, -130, 360, 300, 230, 6, '#cfe6f2'); shape(g, 'M-110,420 q60,-50 110,-10 q50,40 90,0 q40,-20 60,30 l0,120 h-250 Z', '#a9cf9a', 6); ell(g, 60, 470, 10, 10, '#d2382f', 5)
    floor(g, '#b98a63', '#946b49'); rr(g, -260, 880, 420, 50, 8, '#8a5a3c'); rr(g, -240, 930, 380, 220, 4, '#a5703f'); shape(g, 'M20,880 q0,-52 50,-52 q50,0 50,52 Z', '#ffd034', 8); ell(g, 70, 826, 8, 8, '#e0ac40', 5)
  },
  steg(g, t, min, o) { // Anleger mit Schiff und Leuchtturm
    const l = o?.line || {}, f = l.fahrt !== undefined ? Math.max(0, o.u - l.fahrt) : 0; meer(g, t, 830); leuchtturm(g, 110, 850, .8); if (l.schiff !== 'weg') schiff(g, 720 + f * f * 26 + f * 30, 960 - Math.min(f * 6, 50), t, Math.max(.45, 1 - f * .07)); else schiff(g, 860, 850, t, .3); for (const [x, y] of [[380, 330], [520, 260], [300, 420]]) moewe(g, x + Math.sin(t * .5 + x) * 30, y, t)
    floor(g, '#a67c58', '#7b5a3f'); for (let i = 0; i < 9; i++) { const y = FLOOR + i * i * 12 + i * 26; line(g, `M-400,${y} H1500`, '#7b5a3f', 6) } line(g, 'M-400,1060 H1500', INK, 10); for (const x of [-60, 330, 750, 1140]) { rr(g, x - 26, 980, 52, 130, 8, '#7b5a3f'); rr(g, x - 32, 966, 64, 26, 10, '#fbfdff', 7) } line(g, 'M-34,1020 Q148,1070 304,1020 M356,1020 Q540,1070 724,1020 M776,1020 Q950,1070 1114,1020', INK, 15); line(g, 'M-34,1020 Q148,1070 304,1020 M356,1020 Q540,1070 724,1020 M776,1020 Q950,1070 1114,1020', '#e6c99a', 6); if (l.koffer !== false) suitcase(g, 540, 1290, '#8a5a3c'); schnee(g, t)
  },
  laden3: (g, t, min, o) => laden(g, t, min, { line: { motor: false } }),
  wache(g, t, min) { // Polizeiwache, der Schreibtisch ist leer geräumt
    wall(g, '#dbe5ee', '#bfd0de', '#2f4a70', '#a9bccd'); sky(g, 60, 340, 300, 360, min); line(g, 'M60,340 h300 v360 h-300 Z M210,340 v360', INK, 24); line(g, 'M60,340 h300 v360 h-300 Z M210,340 v360', '#f4f7fa', 10); wallClock(g, 540, 430, 74, min)
    rr(g, 690, 340, 330, 250, 8, '#c9975e'); rr(g, 706, 356, 298, 218, 3, '#e0b67c', 5); for (const [x, y, c, a] of [[740, 380, '#fff', -.05], [850, 376, '#fff6b8', .06], [750, 480, '#cfe6f2', .04], [880, 474, '#fff', -.04]]) { g.save(); g.translate(x + 45, y + 38); g.rotate(a); rr(g, -45, -38, 90, 76, 3, c, 5); line(g, 'M-28,-12 H28 M-28,8 H16', '#0005', 5); ell(g, 0, -34, 7, 7, '#d2382f', 3); g.restore() }
    rr(g, 380, 258, 330, 74, 12, '#2f4a70'); text(g, 'POLIZEI', 545, 297, 50, '#fff')
    floor(g, '#b8bfca', '#99a2b0', 'tile')
    rr(g, 180, 900, 720, 46, 8, '#8a6a4c'); rr(g, 214, 946, 190, 200, 4, '#a37f5c'); rr(g, 676, 946, 190, 200, 4, '#a37f5c'); ell(g, 310, 1040, 10, 10, '#ffd34d', 5); ell(g, 770, 1040, 10, 10, '#ffd34d', 5)
    rr(g, 450, 700, 180, 200, 30, '#3a4664'); g.save(); g.translate(520, 890); g.rotate(-.08); rr(g, -70, -16, 140, 26, 3, '#fff8df', 6); g.restore(); rr(g, 690, 800, 130, 100, 6, '#c9975e'); line(g, 'M690,830 H820', INK, 6); text(g, 'STELLA', 755, 866, 26, INK)
  },
  bahnhof(g, t, min, o) {
    const l = o?.line || {}; wall(g, '#93a7c4', '#c9b7c0', '#5b6478'); for (let i = 0; i < 6; i++) { const x = -260 + i * 300; line(g, `M${x},560 V140 Q${x + 150},-60 ${x + 300},140`, INK, 26); line(g, `M${x},560 V140 Q${x + 150},-60 ${x + 300},140`, '#5d6a86', 12) }
    g.fillStyle = '#7f8a9e'; g.fillRect(-400, 880, 1900, 180); line(g, 'M-400,990 H1500 M-400,1030 H1500', '#4a4f5e', 10)
    if (l.shot === 'zuege') { zugFront(g, 270, '#2f6fb0', 'HAMBURG', false, t); zugFront(g, 810, '#c8322a', 'MÜNCHEN', true, t) }
    else if (l.zug !== 'keiner') { const f = l.fahrt !== undefined ? Math.max(0, o.u - l.fahrt) : 0; if (l.zug === 'weg') 0; else zugSeite(g, f * f * 190, l.zug === 'blau' ? '#2f6fb0' : '#c8322a', t, l.zug !== 'blau') }
    rr(g, 340, 250, 400, 120, 14, '#1a1f30'); text(g, l.zug === 'blau' ? 'GLEIS 3' : l.shot === 'zuege' ? 'GLEIS 3 | 4' : 'GLEIS 4', 540, 292, 50, '#fff'); text(g, l.zug === 'keiner' ? 'BITTE WARTEN' : l.zug === 'weg' ? 'ABGEFAHREN' : 'ABFAHRT 17:45', 540, 342, 34, '#ffd34d'); line(g, 'M400,250 V-400 M680,250 V-400', INK, 8)
    floor(g, '#c9c6cf', '#a9a5b2', 'tile'); g.fillStyle = '#ffffffcc'; g.fillRect(-400, 1084, 1900, 16)
  },
  laden: (g, t, min, o) => laden(g, t, min, o), laden2: (g, t, min, o) => laden(g, t, min, o),
  buero2: (g, t, min) => SCENES.buero(g, t, min, null, { zu: true }),
  spind(g, t, min, o) {
    SCENES.umkleide(g, t, min); const l = o?.line, k = l?.offen ? 1 : l?.oeffnet ? ease((o.u - l.oeffnet) / .9) : 0
    rr(g, 688, 326, 170, 700, 8, '#8b8f9a'); if (k > .02) { rr(g, 702, 342, 142, 668, 4, '#2a2832', 6); line(g, 'M704,560 H842', '#5b5868', 10); g.save(); g.translate(770, 968); g.rotate(-.12); rr(g, -46, -34, 92, 66, 3, '#fffdf4', 6); rr(g, -36, -26, 72, 46, 2, '#d9b98d', 0); g.restore() }
    const w = 170 * lerp(1, .22, k), y = 26 * k; shape(g, `M858,326 L${858 + (k > .5 ? 1 : -1) * w * (k > .5 ? .9 : 1)},${326 - y} V${1026 + y} L858,1026 Z`, k > .5 ? '#7d818c' : '#9aa0ab')
    if (k < .5) { const x = 858 - w / 2, q = w / 170; for (let i = 0; i < 4; i++) line(g, `M${x - 38 * q},${380 + i * 20} h${76 * q}`, '#0006', 8); ell(g, x, 520, 44 * q, 44, '#ffd98a', 6); g.save(); g.translate(x, 523); g.scale(q, 1); text(g, '7', 0, 0, 58, INK); g.restore(); ell(g, x - 52 * q, 690, 11 * q, 14, INK, 0); line(g, `M${x - 20 * q},940 q${20 * q},14 ${44 * q},-6`, '#b5764a', 8) }
  },
  regal(g, t, min, o) { // Verkaufsraum bei Tag; hinter dem Regal die rote Tür
    const l = o?.line, m = l?.regal, k = m === 'weg' ? 1 : m === 'schiebt' ? (ease((o.u - 1.4) / .9) * .28 + ease((o.u - 3) / 1.2) * .72) : 0, auf = l?.tuer ? ease((o.u - l.tuer) / 1.2) : 0
    wall(g, '#f7e9cf', '#f1d6a9', '#a8432f'); sky(g, -190, 400, 330, 480, min); line(g, 'M-190,400 h330 v480 h-330 Z M-25,400 v480', INK, 26); line(g, 'M-190,400 h330 v480 h-330 Z M-25,400 v480', '#fdf6e6', 11)
    g.fillStyle = '#e8c48f'; g.fillRect(250, 420, 580, 640); rotTuer(g, 540, 1060)
    if (auf) { g.fillStyle = '#ffe3a1'; const w = 196 * auf; g.fillRect(638 - w, 580, w, 480); shape(g, `M442,580 L${442 + 0 * w},580 L${442 + 196 * (1 - auf) + 1},${580 - 16 * auf} V${1060 + 16 * auf} L442,1060 Z`, '#a82820'); g.globalAlpha = .35 * auf; g.fillStyle = '#ffe3a1'; g.fill(P('M442,1060 H638 L820,1560 H260 Z')); g.globalAlpha = 1 }
    line(g, 'M320,280 V-400 M760,280 V-400', INK, 7); rr(g, 240, 280, 600, 108, 18, '#a8432f'); text(g, 'MARKTKORB', 540, 337, 70, '#fff3d0')
    floor(g, '#d8cfc0', '#b3a794', 'tile'); if (auf) { g.globalAlpha = .5 * auf; g.fillStyle = '#ffe3a1'; g.fill(P('M442,1060 H638 L800,1560 H280 Z')); g.globalAlpha = 1 }
    altesRegal(g, 250 + 600 * k + (k > 0 && k < 1 ? Math.sin(t * 40) * 2 : 0))
  },
  geheim(g, t, min, o) { // Opas vergessenes Büro
    wall(g, '#8a6a52', '#7a5b45', '#4e382c', '#5f4536'); const li = g.createRadialGradient(330, 700, 40, 330, 700, 760); li.addColorStop(0, '#ffdf9acc'); li.addColorStop(1, '#ffdf9a00'); g.fillStyle = li; g.fillRect(-400, -200, 1900, 1300)
    rr(g, 770, 420, 230, 260, 6, '#d9a53a'); rr(g, 792, 442, 186, 216, 2, '#f3dfb8', 6); g.save(); g.beginPath(); g.rect(792, 442, 186, 216); g.clip(); g.translate(885, 574); g.scale(.46, .46); hairBack(g, 'opa'); face(g, CAST.opa, { name: 'opa', f: FACES.happy, dir: -1, look: [0, 0], blink: 0, mouth: 0, t: 0 }); g.restore()
    rr(g, 60, 420, 270, 24, 4, '#5f4030'); for (let i = 0; i < 7; i++) rr(g, 74 + i * 35, 330 + (i * 23) % 26, 30, 90 - (i * 23) % 26, 3, ['#8f3b32', '#3f6b63', '#b98a3a', '#54507e'][i % 4], 6)
    for (const [x, d] of [[-60, 1], [1130, -1]]) { g.strokeStyle = '#ffffff55'; g.lineWidth = 4; for (let i = 1; i < 5; i++) { g.beginPath(); g.moveTo(x, 200 + i * 50); g.quadraticCurveTo(x + d * i * 26, 200 + i * 26, x + d * i * 50, 200); g.stroke() } }
    floor(g, '#7d5a40', '#62442f')
    rr(g, 130, 900, 820, 48, 8, '#a5633f'); rr(g, 170, 948, 200, 210, 4, '#8a4f33'); rr(g, 710, 948, 200, 210, 4, '#8a4f33'); ell(g, 270, 1040, 10, 10, '#ffd34d', 5); ell(g, 810, 1040, 10, 10, '#ffd34d', 5)
    line(g, 'M330,896 V770', INK, 22); line(g, 'M330,896 V770', '#c9a24a', 9); shape(g, 'M268,776 L296,690 H364 L392,776 Z', '#3f8f6b'); rr(g, 288, 884, 84, 20, 6, '#c9a24a', 7)
    g.save(); g.translate(560, 890); g.rotate(-.04); rr(g, -96, -22, 192, 34, 3, '#fff8df', 7); ell(g, 0, -6, 13, 11, '#a8322a', 5); g.restore(); rr(g, 760, 856, 110, 44, 4, '#54507e', 7); rr(g, 770, 826, 90, 32, 4, '#8f3b32', 7)
    for (let i = 0; i < 26; i++) { const x = 60 + (i * 173 + t * (6 + i % 5)) % 960, y = 300 + (i * 97 + t * (9 + i % 4)) % 700; g.globalAlpha = .28 + .2 * Math.sin(t + i); ell(g, x, y, 4, 4, '#fff0c4', 0) } g.globalAlpha = 1
  },
  strasse_tag: (g, t) => tag(g, t, false), gehweg: (g, t) => tag(g, t, true), gehweg2: (g, t) => tag(g, t, true),
  gericht(g, t, min, solo, o) {
    wall(g, '#d9b98d', '#c69f6f', '#5a3426', '#8a5539'); for (const x of [-60, 900]) { sky(g, x, 330, 220, 400, 540); line(g, `M${x},330 h220 v400 h-220 Z M${x + 110},330 v400`, INK, 24); line(g, `M${x},330 h220 v400 h-220 Z M${x + 110},330 v400`, '#fff6e2', 10) }
    ell(g, 540, 400, 86, 86, '#e6c25c', 9); line(g, 'M540,346 V448 M490,368 H590 M510,448 H570', INK, 9); for (const s of [-1, 1]) shape(g, `M${540 + s * 50 - 28},410 h56 q-28,34 -56,0 Z`, '#fff3d0', 5)
    // Richterstuhl und Bank
    rr(g, 430, 520, 220, 330, 30, '#7d2a24'); rr(g, 456, 548, 168, 240, 20, '#a8432f', 6); for (const x of [452, 628]) ell(g, x, 524, 16, 16, '#e6c25c', 6)
    if (!o || !o.judge) { rr(g, 190, 800, 700, 46, 8, '#8a4f33'); rr(g, 220, 846, 640, 214, 4, '#6d3d28'); for (let i = 0; i < 4; i++) rr(g, 246 + i * 152, 876, 130, 150, 4, '#7f4a31', 6); rr(g, 700, 778, 90, 22, 4, '#5a3426', 6); g.save(); g.translate(744, 762); g.rotate(-.5); rr(g, -8, -10, 90, 14, 4, '#a5633f', 5); rr(g, -34, -26, 46, 44, 6, '#8a4f33', 6); g.restore() }
    floor(g, '#a8683f', '#8a5231')
  },
  fest(g, t, min, solo) { // Wohnzimmer der Mutter, Geburtstagsfest
    wall(g, '#f1dcc6', '#e3c1a3', '#7a4a3a', '#cfa184'); sky(g, 60, 340, 250, 370, min); line(g, 'M60,340 h250 v370 h-250 Z M185,340 v370', INK, 24); line(g, 'M60,340 h250 v370 h-250 Z M185,340 v370', '#fffaf0', 10); for (const [x, s] of [[30, 1], [340, -1]]) { g.save(); g.translate(x, 0); g.scale(s, 1); shape(g, 'M-30,310 H66 C60,470 30,600 50,760 H-40 Z', '#a8415a'); g.restore() }
    const col = ['#e2424f', '#ffd34d', '#4d8fd0', '#58a55c', '#f08fb0']; line(g, 'M-400,150 Q-60,330 280,190 Q560,330 840,190 Q1120,330 1480,150', INK, 6); for (let i = 0; i < 24; i++) { const x = -330 + i * 72, q = ((x + 280) % 560 + 560) % 560 / 560, y = 192 + 74 * Math.sin(q * Math.PI); shape(g, `M${x - 24},${y} h48 l-24,54 Z`, col[i % 5], 6) }
    rr(g, 450, 400, 190, 150, 6, '#b98a3a'); rr(g, 468, 418, 154, 114, 2, '#dff0f6', 5); for (const [x, s, c] of [[505, 1, '#a3264f'], [545, .75, '#4d8fd0'], [585, .75, '#2f8f6b']]) { ell(g, x, 470 + (1 - s) * 40, 15 * s, 16 * s, '#f3c6a0', 4); shape(g, `M${x - 17 * s},530 v${-30 * s} q${17 * s},${-18 * s} ${34 * s},0 v${30 * s} Z`, c, 4) }
    for (const [x, n, c] of [[720, '6', '#e2424f'], [830, '0', '#ffd34d']]) { const y = 440 + Math.sin(t * 1.3 + x) * 8; line(g, `M${x},${y + 70} Q${x + 14},${y + 190} ${x - 6},${y + 340}`, INK, 4); ell(g, x, y, 60, 72, c); text(g, n, x, y + 4, 84, '#fff') }
    rr(g, 660, 850, 440, 34, 8, '#fffaf0'); shape(g, 'M676,884 H1084 L1070,1120 H690 Z', '#f7ece0'); rr(g, 770, 790, 220, 60, 12, '#f3a9bf'); rr(g, 810, 744, 140, 48, 12, '#fff3e6'); for (let i = 0; i < 4; i++) { const x = 832 + i * 32; line(g, `M${x},742 v-24`, INK, 13); line(g, `M${x},742 v-24`, col[i], 6); ell(g, x, 706 + Math.sin(t * 9 + i) * 2, 6, 11, '#ffb52e', 3) }
    floor(g, '#9a6a4a', '#7d5238')
  },
  einfahrt(g, t, min, solo) { // vor dem Haus, es ist dunkel geworden
    nightSky(g, t); shape(g, 'M160,470 L560,210 L960,470 Z', '#5a3446'); rr(g, 210, 470, 700, 596, 4, '#c9b5b0'); for (const [x, y] of [[270, 540], [680, 540], [270, 790], [680, 790]]) { rr(g, x, y, 170, 170, 4, '#ffd873'); line(g, `M${x + 85},${y} v170 M${x},${y + 85} h170`, INK, 8) }
    for (const [x, q] of [[320, 0], [390, 1.4], [740, 2.2]]) { g.save(); g.beginPath(); g.rect(274, 544, 572, 162); g.clip(); ell(g, x, 650 + Math.sin(t * 3 + q) * 3, 22, 24, '#8a5f3c', 0); ell(g, x, 716, 34, 46, '#8a5f3c', 0); g.restore() }
    rr(g, 490, 760, 140, 306, 6, '#6a2f2f'); ell(g, 606, 920, 9, 9, '#ffd34d', 5); for (let i = 0; i < 12; i++) if (i < 3 || i > 7) ell(g, -260 + i * 150, 1010, 100, 90, '#1f4a40'); lamp(g, 990); floor(g, '#5d6076', '#4c4f63', 'tile')
  },
  strasse(g, t, min) {
    nightSky(g, t); for (let i = 0; i < 6; i++) { const x = -260 + i * 270, h = 380 + (i * 83) % 190; rr(g, x, FLOOR - h, 250, h, 4, ['#4a4a72', '#5a4568', '#3f5270'][i % 3]); for (let q = 0; q < 8; q++) rr(g, x + 34 + (q % 2) * 110, FLOOR - h + 40 + (q >> 1) * 92, 68, 54, 4, (i * 5 + q * 3) % 4 < 2 ? '#ffd873' : '#2f3354', 6) }
    rr(g, 580, 500, 560, 566, 8, '#e9d3a6'); rr(g, 640, 820, 210, 180, 6, '#ffeeb0'); rr(g, 890, 810, 130, 252, 6, '#8fc7d6'); line(g, 'M745,820 v180', INK, 8); rr(g, 600, 540, 330, 84, 12, '#a8432f'); text(g, 'MARKTKORB', 765, 585, 48, '#fff3d0')
    lamp(g, 150); floor(g, '#6b6d80', '#5a5c6e', 'tile'); line(g, 'M-400,1062 H1500', INK, 12)
  },
  wohnung(g, t, min) {
    wall(g, '#69708f', '#565b7c', '#3a3e58'); sky(g, 90, 360, 300, 330, 1100); line(g, 'M90,360 h300 v330 h-300 Z M240,360 v330', INK, 24); line(g, 'M90,360 h300 v330 h-300 Z M240,360 v330', '#cfd3e4', 10)
    // offene Tür mit Licht aus dem Flur
    rr(g, 740, 420, 270, 640, 4, '#ffe3a1'); shape(g, 'M740,420 L650,470 V1100 L740,1060 Z', '#8a5a3c'); ell(g, 668, 780, 10, 10, '#ffd34d', 5); g.fillStyle = '#ffe3a133'; g.fill(P('M740,1060 H1010 L1200,1500 H520 Z'))
    rr(g, 470, 330, 120, 150, 6, '#fff6df'); text(g, 'MIA', 530, 360, 30, INK); ell(g, 530, 420, 32, 32, '#ffd34d', 6); line(g, 'M516,424 q14,16 28,0', INK, 5)
    floor(g, '#77637a', '#5f4d63'); g.fillStyle = '#ffe3a144'; g.fill(P('M740,1060 H1010 L1200,1560 H560 Z'))
    rr(g, -120, 900, 440, 40, 8, '#a5633f'); line(g, 'M-60,940 V1170 M270,940 V1170', INK, 34); line(g, 'M-60,940 V1166 M270,940 V1166', '#8a4f33', 18); g.save(); g.translate(90, 888); g.rotate(-.1); rr(g, -56, -14, 112, 24, 3, '#fffdf4', 6); g.restore(); rr(g, 176, 872, 100, 22, 3, '#8fd0f0', 6)
  },
  flughafen(g, t, min) {
    wall(g, '#dfe6ee', '#c3cfdc', '#53617a'); g.save(); g.beginPath(); g.rect(-400, 470, 1900, 480); g.clip(); nightSky(g, t); g.fillStyle = '#2b3048'; g.fillRect(-400, 850, 1900, 120); for (let i = 0; i < 12; i++) ell(g, -300 + i * 160, 880, 8, 8, i % 2 ? '#7fd3e6' : '#ffd34d', 0); plane(g, 560, 780, 1.5, t); g.restore()
    line(g, 'M-400,470 H1500 M-400,950 H1500 M100,470 V950 M540,470 V950 M980,470 V950', INK, 26); line(g, 'M-400,470 H1500 M-400,950 H1500 M100,470 V950 M540,470 V950 M980,470 V950', '#eef2f7', 11)
    rr(g, 170, 286, 740, 160, 12, '#1a1f30'); text(g, 'LISSABON', 210, 334, 46, '#ffd34d', 'left'); text(g, '20:15', 870, 334, 46, '#ffd34d', 'right'); text(g, 'LETZTER AUFRUF', 210, 402, 40, Math.sin(t * 5) > -.4 ? '#ff6a5c' : '#5b2a30', 'left'); text(g, 'GATE 7', 870, 402, 40, '#fff', 'right'); line(g, 'M260,286 V-400 M820,286 V-400', INK, 8)
    floor(g, '#d5dae3', '#b4bccb', 'tile'); suitcase(g, 985, 1300, '#e2653b'); suitcase(g, 1090, 1322, '#4d9a9c')
  },
  park, park2: park,
  buero(g, t, min, solo, o) {
    wall(g, '#f3dfb8', '#ecc994', '#8a5a3c', '#b98457')
    sky(g, 40, 330, 380, 420, min); line(g, 'M40,330 h380 v420 h-380 Z M230,330 v420 M40,540 h380', INK, 26); line(g, 'M40,330 h380 v420 h-380 Z M230,330 v420 M40,540 h380', '#fdf6e6', 11); rr(g, 14, 748, 432, 28, 6, '#fdf6e6')
    for (let i = 0; i < 4; i++) rr(g, 28, 300 + i * 17, 404, 13, 4, '#d9b183', 5)
    wallClock(g, 560, 420, 78, min)
    // Chef lobt sich selbst
    rr(g, 690, 330, 200, 236, 6, '#8a5a3c'); rr(g, 710, 350, 160, 196, 2, '#fff6df', 6); text(g, 'CHEF DES JAHRES', 790, 372, 15, INK); g.save(); g.translate(790, 462); g.scale(.36, .36); hairBack(g, 'brandt'); face(g, CAST.brandt, { name: 'brandt', f: FACES.smug, dir: 1, look: [0, 0], blink: 0, mouth: 0, t: 0 }); g.restore()
    // Tresor, offen und leer
    if (o?.zu) { rr(g, 730, 700, 310, 330, 14, '#6e7686'); rr(g, 754, 724, 262, 282, 10, '#858da0', 8); ell(g, 880, 850, 62, 62, '#c9ced9', 8); line(g, 'M880,796 V904 M826,850 H934', INK, 12); ell(g, 880, 850, 20, 20, '#8b8f9a', 6); ell(g, 966, 950, 15, 15, '#e0ac40', 6); ell(g, 966, 950, 5, 7, INK, 0); for (const y of [770, 940]) rr(g, 742, y, 18, 44, 4, '#5b6170', 6) }
    else { rr(g, 730, 700, 300, 330, 14, '#6e7686'); rr(g, 756, 726, 248, 278, 8, '#22252f', 8); line(g, 'M760,862 H1000', '#555c6b', 12); rr(g, 786, 838, 34, 20, 3, '#8ed391', 5)
    shape(g, 'M1030,706 L1160,672 L1160,1052 L1030,1024 Z', '#858da0'); ell(g, 1098, 862, 34, 42, '#c9ced9', 8); line(g, 'M1098,826 V898 M1068,862 H1128', INK, 8); text(g, 'LEER!', 880, 930, 44, '#f04b3e') }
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
const CARD_H = { money: 236, photo: 330, list: 300, envelope: 290, cctv: 400, deleted: 400, phonecam: 380, bank: 280, call: 250, ticket: 280, key: 320, note: 330, follow: 250, opafoto: 400, urkunde: 400, stern: 320, zug: 270, leer: 2, nacht: 400, anzeige: 400, familie: 400, mann: 400, rueck: 400, stempel: 340, zahl: 300, buch: 400, verdacht: 400, datum: 400, drawing: 360, choice: 260 }
function card(g, c, t, k) { // k: Sekunden seit Erscheinen
  if (c.kind === 'money') { frame(g, 540, 236, c.title); text(g, c.big, 0, 12, 88, '#c8322a'); text(g, c.sub, 0, 82, 29, '#5a5563') }
  if (c.kind === 'photo') { g.translate(0, -26); g.scale(.84, .84); g.rotate(-.035); rr(g, -142, -157, 300, 330, 8, '#0004', 0); rr(g, -150, -165, 300, 330, 8, '#fffdf7', 10); g.save(); const p = new Path2D(); p.rect(-128, -143, 256, 232); g.clip(p); g.fillStyle = '#9fd8ef'; g.fillRect(-128, -143, 256, 232); ell(g, 78, -98, 30, 30, '#ffe07a', 0); ell(g, 0, 140, 260, 90, '#8ed391', 0); drawChar(g, { name: 'mia', x: 0, y: 240, s: .56, dir: 1, f: FACES.happy, pose: ['down', 'down', 1], mouth: .5, blink: 0, look: [0, 0], t: 1 }); g.restore(); rr(g, -128, -143, 256, 232, 2, null, 7); text(g, c.title, 0, 128, 42, INK) }
  if (c.kind === 'list') { frame(g, 640, 300, c.title); [['06:30', 'LEO', 0], ['06:05', 'SANDRA', 1]].forEach(([z, n, hot], i) => { const y = -36 + i * 96; if (hot && k > .7) rr(g, -296, y - 40, 592, 82, 12, '#ffe07a', 7); text(g, z, -268, y, 46, '#5a5563', 'left'); text(g, n, -90, y, 52, hot && k > .7 ? '#c8322a' : INK, 'left'); line(g, `M196,${y + 6} l16,16 l34,-40`, '#2f8f6b', 12) }) }
  if (c.kind === 'envelope') { rr(g, -262, -133, 540, 290, 16, '#0004', 0); rr(g, -270, -145, 540, 290, 16, '#fff3d0', 10); line(g, 'M-262,-138 L0,-20 L262,-138', INK, 8); shape(g, 'M0,-46 c-40,-40 -70,6 0,52 c70,-46 40,-92 0,-52 Z', '#e2424f', 7); text(g, c.title, 0, 48, 58, INK); if (c.sub) text(g, c.sub, 0, 106, 48, '#2f8f6b') }
  if (c.kind === 'cctv') cctv(g, 660, 400, t, c.focus, clamp((k - .1) / .5), c.focus === 'watch')
  if (c.kind === 'deleted') { const off = k < .22; if (off) cctv(g, 660, 400, t, null, 0); else { rr(g, -330, -200, 660, 400, 12, '#15151b', 8); g.globalAlpha = .12; for (let i = 0; i < 60; i++) { g.fillStyle = '#fff'; g.fillRect(-320 + ((i * 97 + t * 900) % 560), -190 + (i * 53) % 370, 80, 4) } g.globalAlpha = 1; g.save(); g.rotate(-.07); rr(g, -270, -62, 540, 124, 14, '#c8322a', 9); text(g, c.big, 0, 4, 84, '#fff'); g.restore() } }
  if (c.kind === 'phonecam') { rr(g, -318, -178, 652, 380, 44, '#0004', 0); rr(g, -326, -190, 652, 380, 44, '#22222c', 9); g.save(); g.translate(-10, 0); g.scale(.86, .86); cctv(g, 610, 390, t, null, 0); g.restore(); ell(g, 290, 0, 15, 15, '#fff', 0); rr(g, -190, 108, 360, 56, 12, '#2f8f6b', 7); text(g, c.title, -10, 137, 34, '#fff') }
  if (c.kind === 'key') { rr(g, -252, -150, 520, 320, 20, '#0004', 0); rr(g, -260, -160, 520, 320, 20, '#f3dfb8', 10); g.save(); g.rotate(-.12 + Math.sin(t * 2) * .03); const kx = d => { line(g, d, INK, 44); line(g, d, '#d9a53a', 24) }; kx('M-40,0 H170 M110,0 V52 M160,0 V64'); g.strokeStyle = INK; g.lineWidth = 48; g.beginPath(); g.arc(-96, 0, 56, 0, 7); g.stroke(); g.strokeStyle = '#d9a53a'; g.lineWidth = 28; g.stroke(); line(g, 'M-126,-28 q14,-22 38,-22', '#ffe7a3', 8); g.restore() }
  if (c.kind === 'key' && c.num) { g.save(); g.rotate(-.12 + Math.sin(t * 2) * .03); ell(g, -96, 0, 42, 42, '#fff6df', 6); text(g, c.num, -96, 4, 64, '#c8322a'); g.restore() }
  if (c.kind === 'opafoto') { // altes Foto: Opa und der kleine Leo; dahinter die rote Tür, ganz am Rand noch ein Kind
    g.rotate(-.015); rr(g, -322, -188, 660, 400, 6, '#0004', 0); rr(g, -330, -200, 660, 400, 6, '#fffdf4', 9); g.save(); g.beginPath(); g.rect(-306, -178, 612, 332); g.clip(); g.fillStyle = '#ecd3a2'; g.fillRect(-306, -178, 612, 332); for (let i = 0; i < 8; i++) { g.fillStyle = '#e3c58d'; g.fillRect(-306 + i * 84, -178, 42, 332) }
    g.save(); g.translate(-330, -240); g.scale(.36, .36); altesRegal(g, 20); g.restore(); rotTuer(g, 118, 146, .5); g.fillStyle = '#b98f63'; g.fillRect(-306, 130, 612, 40)
    const F = (n, x, s, y, f, p, d = 1) => drawChar(g, { name: n, kind: true, x, y, s, dir: d, f: FACES[f], pose: [p, p, 1], mouth: 0, blink: 0, look: [0, 0], t: 1 }); F('sandra', 312, .3, 160, 'happy', 'down', -1); F('opa', -96, .5, 160, 'happy', 'down'); F('leo', 18, .29, 162, 'happy', 'down'); g.fillStyle = '#c98a3a2e'; g.fillRect(-306, -178, 612, 332); g.restore(); rr(g, -306, -178, 612, 332, 2, null, 7); text(g, 'Marktkorb, 1998', 0, 178, 30, '#7a6a55')
    if (c.circleOn && t > c.circleOn) { const [x, y, a, b] = c.ring === 'kind' ? [276, 60, 58, 116] : [118, 20, 82, 142]; g.strokeStyle = '#ff4338'; g.lineWidth = 11; g.beginPath(); g.ellipse(x, y, a, b, 0, -1.5, -1.5 + 6.6 * ease((t - c.circleOn) / .5)); g.stroke() } }
  if (c.kind === 'nacht') { // Nachtaufnahme: Schatten vor der roten Tür, nur die rote Brille schimmert
    rr(g, -322, -188, 660, 400, 12, '#0004', 0); g.save(); g.beginPath(); g.roundRect(-330, -200, 660, 400, 12); g.clip(); g.fillStyle = '#1f2b3d'; g.fillRect(-330, -200, 660, 400); g.fillStyle = '#17202e'; g.fillRect(-330, 120, 660, 100); g.save(); g.filter = 'brightness(.42) saturate(.7)'; g.translate(-330, -250); g.scale(.4, .4); altesRegal(g, 30); g.restore(); g.save(); g.filter = 'brightness(.5)'; rotTuer(g, 190, 128, .58); g.restore()
    g.save(); g.filter = 'brightness(.13)'; drawChar(g, { name: 'dame', x: 20, y: 270, s: .72, dir: 1, f: FACES.neutral, pose: ['key', 'key', 1], mouth: 0, blink: 0, look: [0, 0], t: 1 }); g.restore()
    const hell = c.circleOn && t > c.circleOn ? 1 : .55 + .2 * Math.sin(t * 3); g.save(); g.translate(20 + 11.5, 270 - 468 * .72); g.scale(.72, .72); g.globalAlpha = hell; g.strokeStyle = '#e23a30'; g.lineWidth = 8; for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 53, 0, 48, 0, 7); g.stroke() } g.restore()
    g.globalAlpha = .1; for (let i = 0; i < 40; i++) { g.fillStyle = '#fff'; g.fillRect(-330, -200 + i * 10 + (t * 20) % 10, 660, 2) } g.globalAlpha = 1; if (Math.sin(t * 5) > -.3) ell(g, -296, -166, 11, 11, '#ff4338', 0); text(g, 'REC  03:07', -272, -164, 32, '#fff', 'left'); g.restore(); rr(g, -330, -200, 660, 400, 12, null, 10)
    if (c.circleOn && t > c.circleOn) { g.strokeStyle = '#ffd034'; g.lineWidth = 11; g.beginPath(); g.ellipse(32, -67, 104, 60, 0, -1.5, -1.5 + 6.6 * ease((t - c.circleOn) / .5)); g.stroke() } }
  if (c.kind === 'anzeige') { rr(g, -302, -188, 620, 400, 4, '#0004', 0); rr(g, -310, -200, 620, 400, 4, '#fffdf4', 9); text(g, 'ANZEIGE', 0, -140, 62, '#c8322a'); text(g, 'gegen die Richterin', 0, -78, 38, '#5a5563'); for (let i = 0; i < 2; i++) line(g, `M-250,${-34 + i * 34} H${i ? 120 : 250}`, '#c9c4d2', 7); line(g, 'M-230,164 H230', '#5a5563', 5)
    if (k > (c.wait ?? .5)) { const q = ease((k - (c.wait ?? .5)) / 1.3); g.save(); g.beginPath(); g.rect(-190, 30, 380 * q, 150); g.clip(); line(g, 'M-150,146 L-138,58 L-104,112 L-72,54 L-58,148', '#7a5bd0', 15); line(g, 'M-6,84 L0,146', '#e2653b', 15); ell(g, -8, 56, 8, 8, '#e2653b', 0); line(g, 'M56,148 L92,56 L132,142 M70,114 H122', '#2f8f6b', 15); g.restore() } }
  if (c.kind === 'familie') { // Familienfoto: rechts abgeschnitten, nur eine Hand mit Armband ist übrig
    const f = c.focus ? ease((k - .15) / .7) : 0; rr(g, -302, -188, 620, 400, 8, '#0004', 0); rr(g, -310, -200, 620, 400, 8, '#b98a3a', 9); g.save(); g.beginPath(); g.rect(-284, -174, 568, 348); g.clip(); g.scale(1 + 1.3 * f, 1 + 1.3 * f); g.translate(-165 * f, -62 * f); g.fillStyle = '#bfe3ef'; g.fillRect(-284, -174, 568, 348); ell(g, 0, 210, 460, 120, '#8fcf92', 0)
    const ch = (name, x, y, s, fc) => drawChar(g, { name, x, y, s, dir: 1, f: FACES[fc], pose: ['down', 'down', 1], mouth: 0, blink: 0, look: [0, 0], t: 1, kind: 'foto' }); ch('mutter', -176, 268, .62, 'happy'); ch('nico', -20, 262, .44, 'smug'); ch('leo', 110, 262, .44, 'sad')
    const a = P('M300,10 C250,30 220,80 168,118'); line(g, a, INK, 40); line(g, a, '#5f7fb0', 26); g.save(); g.translate(186, 104); g.rotate(2.5); band(g); g.translate(28, 0); for (const r of [-.7, -.2, .3]) { const q = P(`M0,0 L${Math.cos(r) * 30},${Math.sin(r) * 30}`); line(g, q, INK, 20); line(g, q, '#eab892', 10) } ell(g, 0, 0, 17, 16, '#eab892', 6); g.restore()
    shape(g, 'M262,-190 l10,40 l-14,44 l12,46 l-12,50 l14,46 l-10,50 l10,100 h40 v-376 Z', '#fffdf4', 5); g.restore()
    if (c.circleOn && t > c.circleOn && !c.focus) { g.strokeStyle = '#ff4338'; g.lineWidth = 11; g.beginPath(); g.ellipse(176, 108, 74, 60, 0, -1.5, -1.5 + 6.6 * ease((t - c.circleOn) / .5)); g.stroke() } }
  if (c.kind === 'mann' || c.kind === 'rueck') { // Kinderbilder: der Mann am Briefkasten / die Rückseite der Anzeige
    const cr = (d, col, w = 9) => { line(g, d, col, w); g.save(); g.translate(2, 3); g.globalAlpha = .5; line(g, d, col, w * .6); g.restore() }
    if (c.kind === 'mann') { g.rotate(-.02); rr(g, -302, -188, 620, 400, 6, '#0004', 0); rr(g, -310, -200, 620, 400, 6, '#fffdf4', 9)
      cr('M-290,172 q40,-14 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', '#58a55c', 10); cr('M182,168 V60', '#7a4a2b', 15); g.fillStyle = '#f2c14e'; g.fillRect(128, -22, 112, 84); cr('M128,-22 h112 v84 h-112 Z M150,6 h68', '#c98f1d', 8); text(g, 'POST', 184, 38, 28, '#7a4a2b')
      cr('M-250,-150 h10 M-236,-176 l6,8 M-212,-184 v10', '#ffc21a'); ell(g, -212, -146, 22, 22, '#ffd34d', 0)
      g.fillStyle = '#9aa0ad'; g.fill(P('M-74,-46 L34,-46 L46,92 L-86,92 Z')); cr('M-74,-46 L34,-46 L46,92 L-86,92 Z', '#6c7280', 9); cr('M-48,94 V166 h-20 M8,94 V166 h22', '#5d6373', 13); cr('M34,-32 L122,14', '#6c7280', 13); cr('M-74,-32 L-122,40', '#6c7280', 13)
      cr('M-20,-44 V30', '#7a5bd0', 15); cr('M-28,-44 h16', '#7a5bd0', 12); ell(g, -20, -102, 54, 52, '#f0c29a', 0); cr('M-74,-102 a54,52 0 1 0 108,0 a54,52 0 1 0 -108,0', '#b97f55', 7)
      cr('M-74,-112 q4,-50 54,-52 q50,2 54,52 M-62,-132 q40,-24 86,0 M-50,-146 h62', '#1d1a22', 15); ell(g, -40, -106, 6, 7, INK, 0); ell(g, 0, -106, 6, 7, INK, 0); cr('M-42,-80 q24,12 44,-6', '#b8202c', 6); cr('M-26,-62 h12', '#1d1a22', 12)
      g.fillStyle = '#5a3a28'; g.fillRect(-172, 42, 92, 62); cr('M-172,42 h92 v62 h-92 Z M-142,42 v-16 h32 v16', '#3a2418', 8); rr(g, 104, -4, 50, 34, 2, '#fff', 5) }
    else { const q = ease((k - (c.wait ?? 1)) / .7), back = q > .5; g.scale(Math.max(.03, Math.abs(Math.cos(q * Math.PI))), 1); rr(g, -302, -188, 620, 400, 4, '#0004', 0); rr(g, -310, -200, 620, 400, 4, '#fffdf4', 9)
      if (!back) { text(g, 'ANZEIGE', 0, -140, 62, '#c8322a'); text(g, 'gegen die Richterin', 0, -78, 38, '#5a5563'); for (let i = 0; i < 2; i++) line(g, `M-250,${-34 + i * 34} H${i ? 120 : 250}`, '#c9c4d2', 7); line(g, 'M-230,164 H230', '#5a5563', 5); line(g, 'M-150,146 L-138,58 L-104,112 L-72,54 L-58,148', '#7a5bd0', 15); line(g, 'M-6,84 L0,146', '#e2653b', 15); ell(g, -8, 56, 8, 8, '#e2653b', 0); line(g, 'M56,148 L92,56 L132,142 M70,114 H122', '#2f8f6b', 15) }
      else { g.fillStyle = '#e2424f'; g.fill(P('M0,58 C-150,-40 -128,-168 -50,-166 C-16,-164 0,-138 0,-118 C0,-138 16,-164 50,-166 C128,-168 150,-40 0,58 Z')); cr('M0,58 C-150,-40 -128,-168 -50,-166 C-16,-164 0,-138 0,-118 C0,-138 16,-164 50,-166 C128,-168 150,-40 0,58 Z', '#b8202c', 9)
        for (const [x, h, col] of [[-212, 86, '#2f8f6b'], [-158, 54, '#f06fa0']]) { const y = 92; ell(g, x, y - h - 20, 17, 17, '#ffe3cc', 4); cr(`M${x},${y - h} V${y - 28} M${x},${y - 28} l-12,28 M${x},${y - 28} l12,28`, col, 8) } cr('M-212,26 L-158,50', '#5a5563', 6)
        const col = ['#7a5bd0', '#e2653b', '#2f8f6b', '#2f6fb0', '#e2424f', '#c98f1d']; [...'FÜR PAPA'].forEach((ch, i) => { g.save(); g.translate(-196 + i * 56, 142 + (i % 2 ? 5 : -5)); g.rotate((i % 3 - 1) * .09); text(g, ch, 0, 0, 76, col[i % 6]); g.restore() }); cr('M206,-60 v60 M176,-30 h60 M185,-51 l42,42 M227,-51 l-42,42', '#ffc21a', 9) } } }
  if (c.kind === 'stempel') { rr(g, -272, -158, 560, 340, 6, '#0004', 0); rr(g, -280, -170, 560, 340, 6, '#fff8df', 10); text(g, 'An Leo', -236, 96, 54, '#2f3b66', 'left'); rr(g, 150, -146, 104, 126, 4, '#ffd034', 6); blume(g, 202, -84, 0.01); text(g, '1 €', 202, -82, 38, INK); g.save(); g.rotate(-.14); g.strokeStyle = '#2f3b66'; g.lineWidth = 8; for (const r of [104, 84]) { g.beginPath(); g.arc(-30, -40, r, 0, 7); g.stroke() } rr(g, -166, -74, 272, 68, 6, '#fff8df', 0); text(g, 'NORDHAFEN', -30, -38, 42, '#c8322a'); g.restore(); line(g, 'M76,-92 q30,-20 60,0 t60,0 M76,-60 q30,-20 60,0 t60,0', '#2f3b66', 6) }
  if (c.kind === 'zahl') { frame(g, 660, 300, c.title); text(g, c.big, 0, -4, 118, INK); if (k > (c.wait ?? .8)) { g.save(); const q = outBack((k - (c.wait ?? .8)) / .3); g.translate(0, 98); g.scale(q, q); text(g, c.sub, 0, 0, 46, '#c8322a'); g.restore() } }
  if (c.kind === 'buch') { rr(g, -322, -188, 660, 400, 14, '#0004', 0); rr(g, -330, -200, 660, 400, 14, '#7a4a35', 10); rr(g, -310, -182, 620, 364, 4, '#fff8df', 6); text(g, 'ABGEHOLT', -286, -146, 34, '#7a2f24', 'left'); [['Fr, früh', 1], ['letzten Fr', 0], ['davor', 0], ['davor', 0]].forEach(([d, n], i) => { const y = -84 + i * 70; line(g, `M-290,${y + 34} H290`, '#d9c79a', 4); text(g, i ? d : 'heute', -286, y, 38, '#5a5563', 'left'); if (n && c.nass) { const q = ease((k - .3) / .7); g.globalAlpha = .55; for (let z = 0; z < 6; z++) ell(g, 110 + z * 20 * q, y + 6 + z % 2 * 5, 20, 13, '#8c6bc0', 0); g.globalAlpha = 1 } schrift(g, 'Leo', 70, y, 58, '#6a3fa0'); blume(g, 168, y + 2, 21) }); if (c.circleOn && t > c.circleOn) { g.strokeStyle = '#ff4338'; g.lineWidth = 11; g.beginPath(); g.ellipse(168, -10, 48, 48, 0, -1.5, -1.5 + 6.6 * ease((t - c.circleOn) / .5)); g.stroke() } }
  if (c.kind === 'verdacht') { rr(g, -172, -188, 360, 400, 8, '#0004', 0); rr(g, -180, -200, 360, 400, 8, '#fffdf4', 10); g.save(); g.beginPath(); g.rect(-158, -178, 316, 286); g.clip(); g.fillStyle = c.gitter ? '#8b8f9a' : '#e9b48a'; g.fillRect(-158, -178, 316, 286); g.translate(0, -16); g.scale(.86, .86); hairBack(g, 'brandt'); face(g, CAST.brandt, { name: 'brandt', f: c.gitter ? FACES.angry : FACES.smug, dir: 1, look: [0, 0], blink: 0, mouth: 0, t: 0 }); g.restore(); if (c.gitter) { const q = c.gitterOn && t < c.gitterOn ? 0 : c.gitterOn ? ease((t - c.gitterOn) / .3) : 1; for (let i = 0; i < 6; i++) { const x = -132 + i * 53, d = `M${x},-178 V${-178 + 286 * q}`; line(g, d, INK, 24); line(g, d, '#c9ced9', 11) } } rr(g, -158, -178, 316, 286, 2, null, 7); text(g, 'BRANDT', 0, 152, 52, INK) }
  if (c.kind === 'stern') { rr(g, -252, -150, 520, 320, 20, '#0004', 0); rr(g, -260, -160, 520, 320, 20, '#2b3350', 10); line(g, 'M-190,-152 Q-90,-40 0,-24 Q90,-40 190,-152', INK, 16); line(g, 'M-190,-152 Q-90,-40 0,-24 Q90,-40 190,-152', '#ffd98a', 7); g.save(); g.translate(0, -20); g.rotate(Math.sin(t * 2) * .08); stern(g, 0, 76, 78, 9); g.restore() }
  if (c.kind === 'zug') { frame(g, 660, 270, 'FAHRPLAN', '#2f4a70'); text(g, 'GLEIS 4', -290, 0, 62, INK, 'left'); text(g, '17:45', 290, 0, 76, '#c8322a', 'right'); text(g, 'Einfache Fahrt', -290, 84, 40, '#5a5563', 'left') }
  if (c.kind === 'datum') { rr(g, -302, -188, 620, 400, 4, '#0004', 0); rr(g, -310, -200, 620, 400, 4, '#fff8df', 9); for (let i = 0; i < 5; i++) line(g, `M-270,${-60 + i * 56} H270`, '#d9c79a', 4); text(g, '21. Dezember', 268, -140, 46, '#2f3b66', 'right'); text(g, 'Mein lieber Leo,', -268, -82, 44, '#2f3b66', 'left'); text(g, 'wenn du das liest,', -268, -26, 44, '#2f3b66', 'left'); text(g, 'bist du groß.', -268, 30, 44, '#2f3b66', 'left'); text(g, 'Dein Opa Karl', 268, 142, 46, '#2f3b66', 'right'); if (c.circleOn && t > c.circleOn) { g.strokeStyle = '#ff4338'; g.lineWidth = 11; g.beginPath(); g.ellipse(124, -140, 172, 46, 0, -1.5, -1.5 + 6.6 * ease((t - c.circleOn) / .5)); g.stroke() } }
  if (c.kind === 'urkunde') { rr(g, -302, -188, 620, 400, 6, '#0004', 0); rr(g, -310, -200, 620, 400, 6, '#fdf3d6', 9); rr(g, -288, -178, 576, 356, 4, null, 4); text(g, 'URKUNDE', 0, -128, 62, '#7a2f24'); text(g, 'Der Marktkorb gehört', 0, -62, 38, '#5a4a3c'); text(g, 'LEO', 0, 10, 76, INK); ell(g, 226, 122, 38, 38, '#a8322a', 7); text(g, '★', 226, 124, 36, '#ffd98a')
    if (c.voll) { text(g, 'und  STELLA', -40, 84, 58, INK); if (k > .5) { const q = clamp((k - .5) / .9); g.save(); g.beginPath(); g.rect(-250, 110, 400 * q, 80); g.clip(); line(g, 'M-230,160 q26,-54 40,-10 t36,-6 t34,6 t40,-10 t30,8 q60,-20 130,-8', '#2f3b9a', 8); g.restore() } }
    if (c.zwei) { const q = ease((k - .5) / .5); g.globalAlpha = q; text(g, 'und  S', -56, 100, 62, INK); for (let i = 0; i < 5; i++) ell(g, 82 + i * 22, 102 + (i % 2) * 6, 22, 17, '#8d7f9a', 0); ell(g, 118, 108, 60, 15, '#8d7f9a99', 0); g.globalAlpha = 1 } }
  if (c.kind === 'note') { g.rotate(-.02); rr(g, -322, -154, 660, 330, 4, '#0004', 0); rr(g, -330, -165, 660, 330, 4, '#fff8df', 9); for (let i = 0; i < 4; i++) line(g, `M-290,${-62 + i * 60} H290`, '#d9c79a', 4); const [n1, n2, n3] = c.text || ['Der Marktkorb hat', 'mir nie gehört.', 'Er gehört dir, Leo.']; text(g, n1, 0, -92, 50, '#2f3b66'); text(g, n2, 0, -30, 50, '#2f3b66'); if (k > (c.wait ?? 1.5)) text(g, n3, 0, 62, 58, '#c8322a') }
  if (c.kind === 'follow') { const p = 1 + .02 * Math.sin(t * 5); rr(g, -322, -113, 660, 250, 40, '#0004', 0); rr(g, -330, -125, 660, 250, 40, '#fffaf0', 10); g.save(); g.beginPath(); g.arc(-216, 0, 80, 0, 7); g.fillStyle = '#ffd98a'; g.fill(); g.clip(); g.translate(-216, 18); g.scale(.5, .5); hairBack(g, 'leo'); face(g, CAST.leo, { name: 'leo', f: FACES.happy, dir: 1, look: [0, 0], blink: 0, mouth: 0, t }); g.restore(); ell(g, -216, 0, 80, 80, null, 9); text(g, 'Team Leo', 92, -52, 50, INK); g.save(); g.translate(92, 42); g.scale(p, p); rr(g, -190, -46, 380, 92, 30, '#e2424f', 8); text(g, k > 1.4 ? '♥ FOLGEN' : '+ FOLGEN', 0, 5, 50, '#fff'); g.restore() }
  if (c.kind === 'ticket') { rr(g, -322, -128, 660, 280, 26, '#0004', 0); rr(g, -330, -140, 660, 280, 26, '#fffaf0', 10); g.save(); const p = new Path2D(); p.roundRect(-330, -140, 660, 70, [26, 26, 0, 0]); g.fillStyle = '#2f6fb0'; g.fill(p); g.restore(); rr(g, -330, -140, 660, 280, 26, null, 10); text(g, 'BORDKARTE', -290, -103, 34, '#fff', 'left'); g.setLineDash([12, 12]); line(g, 'M150,-66 V136', INK, 6); g.setLineDash([]); text(g, 'NACH', -290, -34, 28, '#8a8494', 'left'); text(g, c.title, -290, 20, 62, INK, 'left'); text(g, 'NUR HINFLUG', -290, 92, 38, '#c8322a', 'left'); text(g, '20:15', 240, 0, 54, INK); text(g, 'GATE 7', 240, 70, 36, '#5a5563') }
  if (c.kind === 'drawing') { // Kinderzeichnung mit Wachsmalstiften; unten rechts versteckt: drei Menschen Hand in Hand
    const s = c.big ? 1.12 : .98; g.scale(s, s); if (c.big) g.translate(0, 24); g.rotate(-.02); rr(g, -292, -168, 600, 360, 6, '#0004', 0); rr(g, -300, -180, 600, 360, 6, '#fffdf4', 9); const cr = (d, col, w = 9) => { line(g, d, col, w); g.save(); g.translate(2, 3); g.globalAlpha = .5; line(g, d, col, w * .6); g.restore() }
    ell(g, 236, -122, 28, 28, '#ffd34d', 0); cr('M236,-164 v-10 M194,-122 h-12 M206,-92 l-9,9 M266,-92 l9,9', '#ffc21a'); cr('M-290,138 q40,-16 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0', '#58a55c', 10)
    g.fillStyle = '#e2424f'; g.fill(P('M-240,-20 L-90,-26 L-86,130 L-236,132 Z')); cr('M-240,-20 L-90,-26 L-86,130 L-236,132 Z', '#b8202c'); g.fillStyle = '#8f2a1e'; g.fill(P('M-262,-18 L-166,-112 L-66,-26 Z')); cr('M-262,-18 L-166,-112 L-66,-26 Z', '#6e1d14'); g.fillStyle = '#ffe07a'; g.fillRect(-216, 10, 46, 42); cr('M-216,10 h46 v42 h-46 Z M-140,130 v-66 h36 v64', '#5a2018', 6)
    cr('M-6,134 V30', '#7a4a2b', 17); g.fillStyle = '#6fbf73'; for (const [x, y, r] of [[-6, -20, 44], [-38, 8, 32], [28, 6, 34]]) ell(g, x, y, r, r, '#6fbf73', 0); cr('M-60,14 q-10,-44 30,-54 q40,-40 70,6 q40,20 12,52', '#3f8f48', 7)
    cr('M66,134 L88,-10 H168 L188,134', '#d98a3c'); cr('M110,-8 L104,74 M146,-8 L148,74 M96,76 H156', '#5a5563', 6)
    for (const [x, h, col] of [[206, 60, '#a34a26'], [237, 40, '#f06fa0'], [270, 66, '#2f8f6b']]) { const y = 142; ell(g, x, y - h - 8, h > 50 ? 11 : 9, h > 50 ? 11 : 9, '#ffe3cc', 4); cr(`M${x},${y - h + 4} V${y - 18} M${x},${y - 18} l-8,18 M${x},${y - 18} l8,18`, col, 6) } cr('M206,108 L237,120 L270,106', '#5a5563', 5); text(g, 'MIA', -252, 160, 28, '#7a5bd0')
    if (c.circleOn && t > c.circleOn) { g.strokeStyle = '#ff4338'; g.lineWidth = 11; g.beginPath(); g.ellipse(238, 104, 64, 72, 0, -1.5, -1.5 + 6.6 * ease((t - c.circleOn) / .5)); g.stroke() } }
  if (c.kind === 'choice') { const box = (x, on, L, s, col) => { if (t < on) return; const q = outBack((t - on) / .3) * (c.win === L ? 1 + .04 * Math.sin(t * 6) : 1); g.save(); g.translate(x, 0); g.scale(q, q); if (c.win && c.win !== L) g.globalAlpha = .45; rr(g, -216, -118, 440, 250, 30, '#0004', 0); rr(g, -222, -128, 444, 250, 30, col, 10); if (c.letters !== false) text(g, c.win === L ? '✓ ' + L : L, 0, -42, 118, '#fff'); text(g, s, 0, c.letters === false ? 6 : 68, c.letters === false ? 60 : 46, '#fff', 'center', 410); g.restore() }; box(-240, c.tA, 'A', c.a, '#2f6fb0'); box(240, c.tB, 'B', c.b, '#c8322a') }
  if (c.kind === 'bank') { frame(g, 640, 280, c.title, '#2f6f57'); text(g, c.big, 0, 0, 92, '#2c8a4d'); text(g, c.sub, 0, 90, 44, '#c8322a') }
  if (c.kind === 'call') { rr(g, -312, -113, 640, 250, 44, '#0004', 0); rr(g, -320, -125, 640, 250, 44, '#22222c', 9); g.save(); const p = new Path2D(); p.arc(-205, 0, 84, 0, 7); g.fillStyle = '#9fd8ef'; g.fill(p); g.clip(p); drawChar(g, { name: 'mia', x: -205, y: 300, s: .62, dir: 1, f: FACES.scared, pose: ['down', 'down', 1], mouth: c.mouth || 0, blink: 0, look: [0, 0], t: 1 }); g.restore(); ell(g, -205, 0, 84, 84, null, 8); text(g, c.title, -90, -28, 70, '#fff', 'left'); text(g, c.sub, -90, 36, 34, '#b9b6c6', 'left'); g.save(); g.translate(246, 0); g.rotate(Math.sin(t * 30) * .12); ell(g, 0, 0, 42, 42, '#3dbb6b', 7); line(g, 'M-15,-12 C-12,8 -4,16 14,16', '#fff', 13); g.restore() }
}
