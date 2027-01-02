// director.js — macht aus plan.json (Zeilen + Wortzeiten) zu jeder Sekunde t ein Bild. Deterministisch.
let PL, LN, KEYS, C, G
const mins = s => s.split(':').reduce((a, b) => a * 60 + +b, 0), GROUND = 1330
const norm = s => s.replace(/[^\wäöüÄÖÜß.]/g, '').replace(/\.$/, '').toLowerCase()
async function init(plan, scale) {
  PL = plan; KEYS = plan.keys.map(norm); C = document.getElementById('c'); C.width = 1080 * scale; C.height = 1920 * scale; G = C.getContext('2d'); G.scale(scale, scale); await document.fonts.load('800 40px Poppins')
  let st = { tension: 1, cast: [], scene: null }, dl = null; LN = plan.lines
  LN.forEach((l, i) => {
    for (const k of ['scene', 'cast', 'tension']) if (l[k] !== undefined) st[k] = l[k]; Object.assign(l, { scene: st.scene, cast: st.cast, tension: st.tension }); l.sceneStart = i === 0 || LN[i - 1].scene !== l.scene
    const on = w => w === undefined ? l.t0 : (l.words.find(q => norm(q[0]) === norm(w)) || (console.error(`Zeile ${i + 1}: Wort "${w}" nicht gefunden`), l.words[0]))[1]
    if (l.card) { const c = l.card; c.t = c.hold ? l.t0 - 9 : on(c.on ?? c.onA); if (c.kind === 'choice') { c.tA = c.onA ? on(c.onA) : c.t; c.tB = c.onB ? on(c.onB) : c.t } if (c.circle) c.circleOn = on(c.circle) }
    if (l.deadline) { l.deadline.t = l.deadline.on ? on(l.deadline.on) : l.t0 }
  })
  // Uhr läuft zwischen den Szenen durch
  const ks = LN.filter(l => l.clock).map(l => [l.t0, mins(l.clock)]); ks.push([PL.duration, ks.at(-1)[1] + 2]); PL.clock = t => { let i = ks.findLastIndex(k => k[0] <= t); i = clamp(i, 0, ks.length - 2); const [a, b] = [ks[i], ks[i + 1]], end = b[1] - a[1] > 4 ? a[1] + Math.min(b[1] - a[1], 8) * .5 : b[1] - .02; return lerp(a[1], end, clamp((t - a[0]) / (b[0] - a[0]))) }
}
function state(name, i) { let f = 'neutral', p = 'down'; const sc = LN[i].scene; for (let k = i; k >= 0 && LN[k].scene === sc; k--) if (LN[k].face?.[name]) { f = LN[k].face[name]; break } for (let k = i; k >= 0 && LN[k].scene === sc; k--) if (LN[k].pose?.[name]) { p = LN[k].pose[name]; break } return [f, p] }
function layout(l) { const n = l.cast.length; if (n === 1) return [{ name: l.cast[0], x: 540, s: 1.18, dir: 1 }]; const xs = n === 2 ? [290, 790] : [200, 540, 880]; return l.cast.map((c, i) => ({ name: c, x: xs[i], s: (n === 2 ? 1.18 : 1.0) * (c === 'mia' ? .72 : 1), dir: n === 2 ? (i ? -1 : 1) : i === 0 ? 1 : i === 2 ? -1 : 0 })) }
function drawCaption(g, l, t) { // 1-3 Wörter, aktives Wort hervorgehoben
  if (!l.groups) { l.groups = []; let cur = []; l.words.forEach((w, i) => { cur.push(w); const len = cur.reduce((a, q) => a + q[0].length + 1, 0), nx = l.words[i + 1]; if (!nx || /[.!?,]$/.test(w[0]) || cur.length === 3 || len + nx[0].length > 17) { l.groups.push(cur); cur = [] } }) }
  let gi = l.groups.findLastIndex(q => q[0][1] <= t + .03); if (gi < 0) gi = 0; const gr = l.groups[gi]; if (t > l.t1 + .25) return
  g.font = '800 74px Poppins'; let sp = 20, ws = gr.map(w => g.measureText(w[0]).width), W = ws.reduce((a, b) => a + b, 0) + sp * (gr.length - 1), k = Math.min(1, 900 / W), pop = lerp(.82, 1, outBack((t - gr[0][1]) / .14))
  const act = Math.max(0, gr.findLastIndex(w => w[1] <= t + .02)); g.save(); g.translate(540, 1452); g.scale(k * pop, k * pop); rr(g, -W / 2 - 34, -60, W + 68, 120, 26, '#17141c', 0); let x = -W / 2
  gr.forEach((w, i) => { const hot = KEYS.includes(norm(w[0])); if (i === act) { rr(g, x - 14, -50, ws[i] + 28, 100, 18, hot ? '#ffd034' : '#e2502f', 0) } text(g, w[0], x + ws[i] / 2, 4, 74, i === act ? (hot ? INK : '#fff') : hot ? '#ffd034' : '#fff'); x += ws[i] + sp }); g.restore()
}
function pill(g, x, y, s, size, bg, fg) { g.font = `800 ${size}px Poppins`; const w = g.measureText(s).width + size * 1.2; rr(g, x - w / 2, y - size * .85, w, size * 1.7, size * .5, bg, 7); text(g, s, x, y + size * .06, size, fg) }
function hud(g, t, i) {
  let d = null; for (const l of LN.slice(0, i + 1)) if (l.deadline && l.deadline.t <= t) d = l.deadline
  if (d && !d.off) {
    const k = outBack((t - d.t) / .3), now = PL.clock(t); g.save(); g.translate(540, 196); g.scale(k, k)
    if (d.text) { rr(g, -330, -64, 660, 128, 28, d.label === 'GERICHT' ? '#17324a' : '#c8322a', 9); text(g, d.label, 0, -27, 33, '#ffffffcc'); text(g, d.text, 0, 24, 54, '#fff') }
    else if (d.done) { rr(g, -300, -56, 600, 112, 28, '#2f8f6b', 9); text(g, '✓ ' + d.label, 0, 4, 58, '#fff') }
    else {
      const tg = mins(d.target || '18:00'), left = Math.max(0, Math.ceil(tg - now)), hot = left <= 20 || d.target, pulse = hot ? 1 + .025 * Math.max(0, Math.sin(t * 7)) : 1; g.scale(pulse, pulse); rr(g, -330, -64, 660, 128, 28, hot ? '#c8322a' : '#17324a', 9); text(g, d.label, 0, -27, 33, '#ffffffcc')
      const h = Math.floor(left / 60); text(g, 'NOCH ' + (h ? `${h} STD ${left % 60} MIN` : left + (left === 1 ? ' MINUTE' : ' MINUTEN')), 0, 24, 54, '#fff')
    } g.restore()
  }
  const b = LN.slice(0, i + 1).findLast(l => l.badge); if (b && (b === LN[i] || (b === LN[0] && t < 3.3))) { const [a, c] = b.badge.split('|'), last = b === LN.at(-1), k = outBack((t - b.t0 - (last ? .9 : -.4)) / .3); if (t >= b.t0 + (last ? .9 : 0)) { g.save(); g.translate(540, last ? 400 : 196); g.scale(k, k); g.font = '800 56px Poppins'; const wa = g.measureText(a).width + 44, wc = g.measureText(c).width + 56, W = wa + wc; rr(g, -W / 2, -56, W, 112, 24, '#17324a', 9); rr(g, -W / 2 + 12, -42, wa, 84, 16, '#ffd034', 0); text(g, a, -W / 2 + 12 + wa / 2, 4, 56, INK); text(g, c, -W / 2 + wa + wc / 2 + 4, 4, 56, '#fff'); g.restore() } }
  const s = LN.slice(0, i + 1).findLast(l => l.sceneStart); if (s && s.place && t - s.t0 < 1.7) pill(g, 540, 1590, `${s.clock} UHR · ${s.place}`, 40, '#fffaf0', INK)
}
function frameAt(t) {
  const g = G; let i = LN.findLastIndex(l => l.t0 <= t + 1e-6); i = Math.max(0, i); const l = LN[i], u = t - l.t0, dur = l.end - l.t0, sh = layout(l), solo = sh.find(c => c.name === l.shot), view = { sky: [430, 560, 1.15, 760], swing: [240, 900, 1.6, 900], house: [830, 880, 1.7, 900], stuhl: [540, 760, 1.45, 900], laden: [560, 800, 1.02, 960], bagger: [900, 800, 1.45, 940], tresor: [880, 850, 1.75, 900], spind: [770, 740, 1.4, 960], tuer: [540, 820, 1.6, 980], tisch: [520, 830, 1.55, 960], pult: [540, 800, 1.4, 960], zuege: [540, 900, 1, 1010], gleis: [540, 760, 1.1, 960], fenster: [435, 700, 1.9, 1000], ort: [500, 800, 1.05, 960], amt: [540, 760, 1.02, 960], schild: [540, 700, 2.3, 900], lade: [930, 760, 1.5, 960], schiff: [640, 800, 1.1, 960], stein: [540, 850, 1.72, 900] }[l.shot], calm = PL.style?.calm
  const env = PL.env[Math.min(PL.env.length - 1, Math.round(t * PL.fps))] || 0, mouth = t <= l.t1 ? clamp((env - .012) / .16) ** .7 : 0
  // Kamera: harter Schnitt, dann langsames Heranfahren; "zoom" gibt einen Stoß am Anfang
  let z = solo ? 1.36 : 1, cx = 540, cy = 960, tx = 540, ty = 960; z *= 1 + .045 * ease(u / Math.max(dur, 2)); if (l.zoom) z *= 1 + .13 * ease(u / .35)
  if (view) { [cx, cy, , ty] = view; z = view[2] * (1 + .06 * ease(u / Math.max(dur, 2))) }
  if (solo && solo.name === 'mia') z *= 1.22
  if (solo) { cx = solo.x; cy = GROUND - 468 * solo.s; ty = 940 }
  if (solo && l.sit === solo.name) cy += 112 * solo.s
  if (l.ring) { const k = ease((u - .25) / .5); z *= 1 + .3 * k; cx += solo.dir * 40 * k; cy += 90 * k } // auf das Handgelenk zu
  const hit = l.zoom && u < .4 ? Math.sin(u * 60) * 7 * (1 - u / .4) : 0
  g.save(); g.fillStyle = '#000'; g.fillRect(0, 0, 1080, 1920); g.translate(tx + hit, ty); g.scale(z, z); g.translate(-cx, -cy); g.lineCap = g.lineJoin = 'round'
  SCENES[l.scene](g, t, PL.clock(t), /^(park|laden|spind|regal|geheim|bahnhof|hafen|postamt|steg|friedhof)/.test(l.scene) ? { shot: l.shot, u, line: l, mouth } : solo, { judge: false })
  const spx = sh.find(c => c.name === l.who)?.x
  for (const c of sh) {
    if (view || solo && c !== solo) continue // Einzelbild: nur die Hauptfigur, keine angeschnittenen Nachbarn
    const [f, p] = state(c.name, i), prev = i && LN[i - 1].scene === l.scene ? state(c.name, i - 1) : [f, p], talking = c.name === l.who, seed = c.name.length * 1.37 + c.x * .01, bt = (t + seed) % 3.1
    const tgt = talking ? (l.look && l.look !== 'cam' ? sh.find(q => q.name === l.look).x : (sh.length === 2 ? sh.find(q => q !== c).x : c.dir ? 540 : 200)) : spx ?? c.x + c.dir * 200, dir = l.dir?.[c.name] || c.dir || (p === 'call' ? 1 : Math.sign(tgt - c.x) || 1), k = ease(u / .12), A = FACES[prev[0]], B = FACES[f]
    drawChar(g, { name: c.name, x: c.x, y: GROUND, s: c.s, dir, f: A.map((v, q) => lerp(v, B[q], k)), pose: [prev[1], p, clamp(u / .24)], mouth: talking && !l.phoneVoice ? mouth : 0, round: talking && Math.sin(t * 13) > .75, blink: bt < .13 ? Math.sin(bt / .13 * Math.PI) : 0, look: [clamp((l.look === 'cam' ? 0 : Math.sign(tgt - c.x)) * .75 + Math.sin(t * .9 + seed) * .12, -1, 1), Math.sin(t * .7 + seed) * .12], t, talk: talking && mouth > .1 ? 1 : 0, cry: f === 'cry', sit: l.sit === c.name, sweat: ['scared', 'worried'].includes(f), pack: l.scene === 'markt', jolt: u < .3 && ['shock', 'scared'].includes(f) && prev[0] !== f ? -Math.sin(u / .3 * Math.PI) * 22 : 0, tilt: { sad: .05, cry: .05, think: -.04, smug: .03 }[f] * dir || 0 })
  }
  if (l.ring && u > .7) { g.strokeStyle = '#ff4338'; g.lineWidth = 10; g.beginPath(); g.ellipse(solo.x + solo.dir * 78 * solo.s, GROUND - 316 * solo.s, 74, 66, 0, -1.5, -1.5 + 6.6 * ease((u - .7) / .25)); g.stroke() }
  g.restore()
  if (l.dunkel) { const a = l.hell !== undefined ? 1 - ease((u - l.hell) / .5) : 1; g.fillStyle = `rgba(8,10,34,${.62 * a})`; g.fillRect(0, 0, 1080, 1920) }
  if (l.stopp && t > l.t0 + .05) { // Standbild: entfärbt, Pause-Zeichen
    g.save(); g.globalCompositeOperation = 'saturation'; g.fillStyle = '#808080'; g.fillRect(0, 0, 1080, 1920); g.restore(); g.fillStyle = '#0a0a1455'; g.fillRect(0, 0, 1080, 1920); const q = outBack((u - .05) / .3); g.save(); g.translate(540, 470); g.scale(q, q); ell(g, 0, 0, 170, 170, '#c8322a', 16); for (const x of [-72, 22]) rr(g, x, -78, 50, 156, 12, '#fff', 0); g.restore() }
  // Spannung: dunkler/roter Rand; ruhige Momente dunkeln leicht ab
  const v = g.createRadialGradient(540, 900, 560, 540, 960, 1180), a = l.quiet ? .5 : l.tension >= 4 ? .42 + .1 * Math.sin(t * 7) : .16; v.addColorStop(0, '#0000'); v.addColorStop(1, l.tension >= 4 && !l.quiet ? `rgba(130,10,10,${a * .75})` : `rgba(15,10,30,${a})`); g.fillStyle = v; g.fillRect(0, 0, 1080, 1920)
  g.lineCap = g.lineJoin = 'round'
  // sanfte Blende zwischen den Schauplätzen
  const fd = PL.style?.fade; if (fd) { const nx = LN[i + 1], a0 = l.sceneStart && i && l.scene !== 'park2' ? 1 - ease(u / fd) : 0, a1 = nx?.sceneStart && nx.scene !== 'park2' ? ease((t - l.end + fd) / fd) : 0, a2 = Math.max(a0, a1); if (a2) { g.fillStyle = `rgba(10,8,20,${a2})`; g.fillRect(0, 0, 1080, 1920) } }
  if (l.card && t >= l.card.t) { const c = l.card, k = c.hold ? 1 : outBack((t - c.t) / .26); if (c.kind === 'call') c.mouth = mouth; g.save(); g.translate(540, 300 + CARD_H[c.kind] / 2); g.scale(k, k); card(g, c, t, t - (c.hold && c.focus && !(LN[i - 1].card?.focus === c.focus) ? l.words.find(w => norm(w[0]) === norm(c.on || l.words[0][0]))[1] : c.t)); g.restore() }
  if (l.card?.timer && t > l.t1 + .1 && t < l.end) { // Mitmach-Pause: 3, 2, 1
    const T = l.card.timer, e = (t - l.t1 - .1) / (l.end - l.t1 - .1), n = Math.max(1, Math.ceil(T * (1 - e))), f = (T * e) % 1; g.save(); g.translate(540, 1452); const q = 1 + .18 * (1 - ease(f * 3)); g.scale(q, q); ell(g, 0, 0, 86, 86, '#17141c', 0); g.strokeStyle = '#ffd034'; g.lineWidth = 14; g.beginPath(); g.arc(0, 0, 74, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * (1 - e)); g.stroke(); text(g, String(n), 0, 6, 92, '#fff'); g.restore() }
  drawCaption(g, l, t); hud(g, t, i)
  const cv = PL.style?.cover; if (cv && t < cv.dur) { const q = clamp((t - cv.dur + .28) / .28), e = q * q; G.save(); G.globalAlpha = 1 - e; G.translate(540, 960); G.scale(1 + .5 * e, 1 + .5 * e); G.translate(-540, -960); G.drawImage(COVER ||= coverBild(cv), 0, 0); G.restore() }
}

// Titelbild, das schon im ersten Bild des Videos steht (style.cover: { dur, zeilen, unten }); Wichtiges liegt zwischen y 260 und 1660, damit es im Profilraster nicht abgeschnitten wird
let COVER
function coverBild(cv) {
  const mk = () => { const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; const g = c.getContext('2d'); g.lineCap = g.lineJoin = 'round'; return [c, g] }, [C, g] = mk()
  const naht = 'M560,-20 L520,300 L575,520 L515,760 L572,960 L512,1180 L570,1400 L520,1640 L560,1940', links = P(naht + ' L-20,1940 L-20,-20 Z'), rechts = P(naht + ' L1100,1940 L1100,-20 Z')
  const seite = (clip, a, b, ray, name, f) => { const [S, h] = mk(); h.clip(clip); const bg = h.createRadialGradient(540, 1080, 60, 540, 1080, 1150); bg.addColorStop(0, a); bg.addColorStop(1, b); h.fillStyle = bg; h.fillRect(0, 0, 1080, 1920); h.save(); h.translate(540, 1080); h.fillStyle = ray; for (let i = 0; i < 16; i++) { h.rotate(Math.PI / 8); h.beginPath(); h.moveTo(0, 0); h.lineTo(-170, -1700); h.lineTo(170, -1700); h.fill() } h.restore()
    const [F, q] = mk(), [W, w] = mk(); drawChar(q, { name, x: 540, y: 2480, s: 2.85, dir: 1, f: FACES[f], pose: ['down', 'down', 1], mouth: 0, blink: 0, look: [0, 0], t: 1.2, talk: 0 }); for (let i = 0; i < 48; i++) w.drawImage(F, Math.cos(i * Math.PI / 24) * 16, Math.sin(i * Math.PI / 24) * 16); w.globalCompositeOperation = 'source-in'; w.fillStyle = '#fff'; w.fillRect(0, 0, 1080, 1920); h.drawImage(W, 0, 0); h.drawImage(F, 0, 0); g.drawImage(S, 0, 0) }
  seite(links, '#ffe27a', '#f2901c', '#ffffff30', cv.links, cv.fl); seite(rechts, '#6a3f8f', '#1a1533', '#ffffff12', cv.rechts, cv.fr); line(g, naht, INK, 34); line(g, naht, '#fff', 14)
  const gr = g.createLinearGradient(0, 200, 0, 720); gr.addColorStop(0, '#0a0814cc'); gr.addColorStop(.75, '#0a081499'); gr.addColorStop(1, '#0a081400'); g.fillStyle = gr; g.fillRect(0, 0, 1080, 720)
  cv.zeilen.forEach((z, i) => { let s = i ? 190 : 120; g.font = `800 ${s}px Poppins`; s = Math.min(s, s * 960 / g.measureText(z).width); g.font = `800 ${s}px Poppins`; g.textAlign = 'center'; g.textBaseline = 'middle'; const y = [330, 490][i]; g.strokeStyle = INK; g.lineWidth = 40; g.strokeText(z, 540, y); g.fillStyle = i ? '#ffd034' : '#fff'; g.fillText(z, 540, y) })
  if (cv.unten) { g.font = '800 62px Poppins'; const w = g.measureText(cv.unten).width + 90; g.save(); g.translate(540, 1590); g.rotate(-.03); rr(g, -w / 2, -62, w, 124, 26, '#c8322a', 12); text(g, cv.unten, 0, 4, 62, '#fff'); g.restore() }
  return C
}
