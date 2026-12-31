// profil.mjs — Profilbild (1080x1080, für runden Zuschnitt): node toon/profil.mjs <ziel.png>
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url'
const { chromium } = createRequire(import.meta.url)('playwright'), here = path.dirname(fileURLToPath(import.meta.url)), exe = '/opt/pw-browsers/chromium'
const b = await chromium.launch(fs.existsSync(exe) ? { executablePath: exe } : {}), p = await b.newPage(); await p.goto(pathToFileURL(path.join(here, 'index.html')).href)
const s = await p.evaluate(async () => {
  await document.fonts.load('800 40px Poppins')
  const c = document.getElementById('c'); c.width = c.height = 1080; const g = c.getContext('2d'); g.lineCap = g.lineJoin = 'round'
  const bg = g.createRadialGradient(540, 480, 60, 540, 540, 780); bg.addColorStop(0, '#ffe27a'); bg.addColorStop(1, '#f59a23'); g.fillStyle = bg; g.fillRect(0, 0, 1080, 1080)
  g.save(); g.translate(540, 560); g.fillStyle = '#ffffff2e'; for (let i = 0; i < 14; i++) { g.rotate(Math.PI / 7); g.beginPath(); g.moveTo(0, 0); g.lineTo(-90, -900); g.lineTo(90, -900); g.fill() } g.restore()
  // weiße Kontur um die Figur, damit sie auch winzig erkennbar bleibt
  const f = document.createElement('canvas'); f.width = f.height = 1080; const h = f.getContext('2d'); h.lineCap = h.lineJoin = 'round'
  drawChar(h, { name: 'leo', x: 540, y: 1440, s: 2.12, dir: 1, f: FACES.happy, pose: ['down', 'down', 1], mouth: .45, blink: 0, look: [.25, 0], t: 1.2, talk: 0 })
  // großer Schlüssel quer davor
  h.save(); h.translate(540, 872); h.rotate(-.16); const d = 'M-120,0 H292 M196,0 V84 M272,0 V104'; line(h, d, INK, 82); line(h, d, '#f5bd35', 48); line(h, 'M-90,-13 H288', '#ffe08a', 10)
  const ring = (r, lw, col) => { h.strokeStyle = col; h.lineWidth = lw; h.beginPath(); h.arc(-206, 0, r, 0, 7); h.stroke() }; ring(74, 84, INK); ring(74, 50, '#f5bd35'); h.strokeStyle = '#ffe08a'; h.lineWidth = 10; h.beginPath(); h.arc(-206, 0, 84, 3.5, 5.2); h.stroke(); h.restore()
  const w = document.createElement('canvas'); w.width = w.height = 1080; const q = w.getContext('2d'); for (let i = 0; i < 48; i++) q.drawImage(f, Math.cos(i * Math.PI / 24) * 17, Math.sin(i * Math.PI / 24) * 17); q.globalCompositeOperation = 'source-in'; q.fillStyle = '#fff'; q.fillRect(0, 0, 1080, 1080)
  g.drawImage(w, 0, 0); g.drawImage(f, 0, 0); return c.toDataURL('image/png').slice(22)
}); fs.writeFileSync(process.argv[2] || 'profil.png', Buffer.from(s, 'base64')); await b.close()
