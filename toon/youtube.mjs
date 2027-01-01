// youtube.mjs — Kanalbilder für YouTube: node toon/youtube.mjs <ordner>
//   youtube-banner.png (2560x1440, alles Wichtige im sicheren Bereich 1546x423 in der Mitte) und youtube-profilbild.png (800x800, rund zugeschnitten)
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url'
const { chromium } = createRequire(import.meta.url)('playwright'), here = path.dirname(fileURLToPath(import.meta.url)), exe = '/opt/pw-browsers/chromium', out = process.argv[2] || 'out'
const b = await chromium.launch(fs.existsSync(exe) ? { executablePath: exe } : {}), p = await b.newPage(); await p.goto(pathToFileURL(path.join(here, 'index.html')).href)
const r = await p.evaluate(async () => {
  await document.fonts.load('800 40px Poppins')
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.lineCap = g.lineJoin = 'round'; return [c, g] }
  const strahlen = (g, w, h, x, y, n) => { const R = Math.hypot(w, h), bg = g.createRadialGradient(x, y, 40, x, y, R * .6); bg.addColorStop(0, '#ffe27a'); bg.addColorStop(1, '#f2901c'); g.fillStyle = bg; g.fillRect(0, 0, w, h); g.save(); g.translate(x, y); g.fillStyle = '#ffffff2b'; for (let i = 0; i < n; i++) { g.rotate(2 * Math.PI / n); g.beginPath(); g.moveTo(0, 0); g.lineTo(-R * Math.tan(Math.PI / n / 2), -R); g.lineTo(R * Math.tan(Math.PI / n / 2), -R); g.fill() } g.restore() }
  const sticker = (g, w, h, rand, zeichne) => { const [f, a] = mk(w, h), [k, q] = mk(w, h); zeichne(a); for (let i = 0; i < 48; i++) q.drawImage(f, Math.cos(i * Math.PI / 24) * rand, Math.sin(i * Math.PI / 24) * rand); q.globalCompositeOperation = 'source-in'; q.fillStyle = '#fff'; q.fillRect(0, 0, w, h); g.drawImage(k, 0, 0); g.drawImage(f, 0, 0) }
  const fig = (g, name, x, y, s, dir, f, pose, look = [.5, 0], mouth = 0) => drawChar(g, { name, x, y, s, dir, f: FACES[f], pose: [pose, pose, 1], mouth, blink: 0, look, t: 1.2, talk: 0 })
  const [B, g] = mk(2560, 1440); strahlen(g, 2560, 1440, 1280, 720, 22)
  for (const [x, y, s, a] of [[300, 210, 260, -.2], [800, 250, 170, .15], [1290, 190, 250, -.08], [1800, 260, 180, .2], [2260, 200, 270, .1], [820, 1230, 260, .14], [1290, 1270, 170, -.16]]) { g.save(); g.translate(x, y); g.rotate(a); text(g, '?', 0, 0, s, '#ffffff66'); g.restore() }
  sticker(g, 2560, 1440, 12, a => { fig(a, 'polizei', 75, 1290, 1.12, 1, 'worried', 'down'); fig(a, 'anwalt', 335, 1290, 1.12, 1, 'smug', 'cross'); fig(a, 'nico', 2500, 1290, 1.12, -1, 'smug', 'down', [-.5, 0]); fig(a, 'mutter', 2262, 1290, 1.12, -1, 'evil', 'key', [-.5, 0]); fig(a, 'leo', 1835, 1290, 1.16, -1, 'scared', 'open', [-.5, 0], .25) })
  const um = (s, x, y, z, col, lw) => { g.font = `800 ${z}px Poppins`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.strokeStyle = INK; g.lineWidth = lw; g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y) }
  const X = 1085; rr(g, X - 415, 526, 830, 74, 37, INK, 0); text(g, 'LEO STECKT IN DER KLEMME', X, 565, 48, '#ffd34d'); um('Was würdest du tun?', X, 672, 97, '#fff', 26)
  const karte = (x, L, col, a) => { g.save(); g.translate(x, 822); g.rotate(a); rr(g, -110, -76, 228, 166, 26, '#0004', 0); rr(g, -116, -84, 232, 166, 26, col, 12); text(g, L, 0, 6, 138, '#fff'); g.restore() }; karte(X - 215, 'A', '#2f6fb0', -.05); karte(X + 215, 'B', '#c8322a', .05); um('oder', X, 824, 64, '#fff', 20)
  const [Q, h] = mk(1600, 1600); strahlen(h, 1600, 1600, 800, 800, 14); sticker(h, 1600, 1600, 26, a => { fig(a, 'leo', 800, 2800, 4.15, 1, 'shock', 'down', [0, 0], .55) })
  const [K, k] = mk(800, 800); k.imageSmoothingQuality = 'high'; k.drawImage(Q, 0, 0, 800, 800)
  // Kontrollbild: Handy/Computer-Ausschnitt und rundes Profilbild, groß und winzig
  const [V, v] = mk(1600, 1010); v.fillStyle = '#fff'; v.fillRect(0, 0, 1600, 1010); v.drawImage(B, 0, 508, 2560, 423, 0, 0, 1600, 264); v.drawImage(B, 507, 508, 1546, 423, 0, 280, 1100, 301); v.drawImage(B, 0, 0, 2560, 1440, 0, 600, 720, 405)
  for (const [x, y, d] of [[1180, 300, 380], [800, 640, 98], [940, 660, 48]]) { v.save(); v.beginPath(); v.arc(x + d / 2, y + d / 2, d / 2, 0, 7); v.clip(); v.imageSmoothingQuality = 'high'; v.drawImage(K, x, y, d, d); v.restore() }
  return [B, K, V].map(c => c.toDataURL('image/png').slice(22))
}); fs.mkdirSync(out, { recursive: true }); ['youtube-banner.png', 'youtube-profilbild.png', '_yt-vorschau.png'].forEach((n, i) => fs.writeFileSync(path.join(out, n), Buffer.from(r[i], 'base64'))); await b.close()
