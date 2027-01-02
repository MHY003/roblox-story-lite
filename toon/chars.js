// chars.js — Figuren: große Köpfe, dicke Konturen, dünne Beine. Alles Vektor auf Canvas.
const INK = '#17141c', LW = 9
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k
const outBack = k => { k = clamp(k); const c = 1.6; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2 }
const ease = k => { k = clamp(k); return k * k * (3 - 2 * k) }
const P = s => new Path2D(s)
function shape(g, p, fill, lw = LW) { if (typeof p === 'string') p = P(p); if (fill) { g.fillStyle = fill; g.fill(p) } if (lw) { g.strokeStyle = INK; g.lineWidth = lw; g.stroke(p) } }
function ell(g, x, y, rx, ry, fill, lw = LW, rot = 0) { const p = new Path2D(); p.ellipse(x, y, rx, ry, rot, 0, 7); shape(g, p, fill, lw); return p }
function rr(g, x, y, w, h, r, fill, lw = LW) { const p = new Path2D(); p.roundRect(x, y, w, h, r); shape(g, p, fill, lw); return p }
function line(g, d, col = INK, lw = 6) { g.strokeStyle = col; g.lineWidth = lw; g.stroke(typeof d === 'string' ? P(d) : d) }
function text(g, s, x, y, size, col, align = 'center', max) { g.font = `800 ${size}px Poppins`; g.fillStyle = col; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(s, x, y, max) }

const CAST = {
  leo: { skin: '#f3bd93', shade: '#d99a70', sleeve: '#2f8f6b', pants: '#33415f', shoe: '#e9e4da', brow: '#4a2c1b' },
  brandt: { skin: '#eeb594', shade: '#d08d6c', sleeve: '#3b4468', pants: '#2c3350', shoe: '#2a1d18', brow: '#6d6a70', watch: true, headW: 1.07 },
  sandra: { skin: '#a56a43', shade: '#854f2f', sleeve: '#2f8f6b', pants: '#5b3a63', shoe: '#f2c14e', brow: '#22161a', lash: true },
  polizei: { skin: '#f6cdaa', shade: '#dda67f', sleeve: '#27467f', pants: '#1f2d4d', shoe: '#1b1b22', brow: '#a8752c', lash: true },
  nadine: { skin: '#efc3a0', shade: '#d0977a', sleeve: '#8c3f55', pants: '#2f3547', shoe: '#5a2c38', brow: '#7a3a20', lash: true },
  helga: { skin: '#f6d0b4', shade: '#dba587', sleeve: '#7a5aa6', pants: '#4a4258', shoe: '#5a3140', brow: '#a5583a', lash: true, old: true },
  opa: { skin: '#f0c3a0', shade: '#d39b78', sleeve: '#8a6a45', pants: '#4a4f5e', shoe: '#3a2a22', brow: '#eceaf0', glasses: '#5a4a3c', old: true },
  dame: { skin: '#f3cdb2', shade: '#d9a486', sleeve: '#4d8fa3', pants: '#5a4a5e', shoe: '#6b3f35', brow: '#b9b4bb', lash: true, glasses: '#d2382f', old: true },
  richterin: { skin: '#f3cdb2', shade: '#d9a486', sleeve: '#26222e', pants: '#26222e', shoe: '#17141c', brow: '#b9b4bb', lash: true, glasses: '#d2382f', old: true },
  anwalt: { skin: '#d9a176', shade: '#b97f55', sleeve: '#7b8191', pants: '#5d6373', shoe: '#2a1d18', brow: '#1d1a22' },
  mutter: { skin: '#f4cfb2', shade: '#dba482', sleeve: '#a3264f', pants: '#3a2233', shoe: '#1d1a22', brow: '#a07a3c', lash: true },
  nico: { skin: '#f6cba6', shade: '#dca077', sleeve: '#f4f1ea', pants: '#26304f', shoe: '#b98a4a', brow: '#b07a2c', watch: true },
  vater: { skin: '#eab892', shade: '#c98d66', sleeve: '#fbfaf5', pants: '#22222c', shoe: '#17141c', brow: '#77706e', band: true, old: true },
  anna: { skin: '#f3bd93', shade: '#d99a70', sleeve: '#b58a5a', pants: '#4b4a5e', shoe: '#5a3a2a', brow: '#4a2c1b', lash: true, old: true },
  fremde: { skin: '#f0c9ae', shade: '#d3a283', sleeve: '#b8322f', pants: '#2c2733', shoe: '#17141c', brow: '#1d1a22', lash: true, old: true },
  theo: { skin: '#f3bd93', shade: '#d99a70', sleeve: '#2b2d3d', pants: '#1f2029', shoe: '#4a4d60', brow: '#4a2c1b' },
  richter: { skin: '#9a6444', shade: '#7c4d33', sleeve: '#26222e', pants: '#26222e', shoe: '#17141c', brow: '#a9a6b0', glasses: '#3a4a6a', old: true },
  mia: { skin: '#f3bd93', shade: '#d99a70', sleeve: '#f08fb0', pants: '#6a7fd0', shoe: '#fff', brow: '#4a2c1b', lash: true },
}
// Haare hinter dem Kopf
function blume(g, x, y, r) { for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * Math.PI * 2 / 5; ell(g, x + Math.cos(a) * r * .62, y + Math.sin(a) * r * .62, r * .46, r * .46, '#ff86b4', Math.max(2, r * .16)) } ell(g, x, y, r * .36, r * .36, '#ffd34d', Math.max(2, r * .14)) }
function band(g) { rr(g, -12, -19, 24, 38, 5, '#e2424f', 6); line(g, 'M-4,-15 L4,-5 M-4,-3 L4,7 M-4,9 L3,16', '#fff', 5) } // geflochtenes Armband, rot-weiß
function hairBack(g, n) {
  if (n === 'anna') { shape(g, 'M-128,-50 C-180,10 -172,130 -150,178 C-116,196 -76,186 -56,160 L56,160 C76,186 116,196 150,178 C172,130 180,10 128,-50 Z', '#6b3f25'); line(g, 'M-148,50 C-152,100 -146,140 -134,164 M148,50 C152,100 146,140 134,164', '#4f2d1a', 8); line(g, 'M-128,40 C-134,90 -130,130 -120,158', '#b9b3af', 6) }
  if (n === 'fremde') shape(g, 'M-130,-40 C-172,0 -164,70 -136,96 C-112,106 -90,96 -80,76 L80,76 C90,96 112,106 136,96 C164,70 172,0 130,-40 Z', '#211d28')
  if (n === 'mutter') shape(g, 'M-130,-40 C-176,10 -170,92 -140,128 C-112,142 -84,124 -70,96 L70,96 C84,124 112,142 140,128 C170,92 176,10 130,-40 Z', '#e8c272')
  if (n === 'helga') { ell(g, 0, -176, 62, 54, '#b5613c'); line(g, 'M-34,-190 q32,-28 66,-2 M-26,-168 q28,-20 54,0', '#8d4428', 6); shape(g, 'M-134,20 C-160,-90 -90,-160 0,-160 C90,-160 160,-90 134,20 L112,70 L-112,70 Z', '#b5613c') }
  if (n === 'dame' || n === 'richterin') { const p = new Path2D(); for (const [x, y, r] of [[-112, -40, 54], [112, -40, 54], [-126, 24, 44], [126, 24, 44], [-70, -112, 58], [70, -112, 58], [0, -136, 62], [-104, 74, 34], [104, 74, 34]]) { p.moveTo(x + r, y); p.arc(x, y, r, 0, 7) } g.strokeStyle = INK; g.lineWidth = LW * 2; g.stroke(p); g.fillStyle = '#eceaf0'; g.fill(p) }
  if (n === 'sandra') { const p = new Path2D(); for (const [x, y, r] of [[-120, -20, 58], [120, -20, 58], [-134, 50, 50], [134, 50, 50], [-100, -90, 62], [100, -90, 62], [0, -125, 72], [-55, -118, 62], [55, -118, 62], [-108, 102, 40], [108, 102, 40]]) { p.moveTo(x + r, y); p.arc(x, y, r, 0, 7) } g.strokeStyle = INK; g.lineWidth = LW * 2; g.stroke(p); g.fillStyle = '#2d1d23'; g.fill(p) }
  if (n === 'polizei') { shape(g, 'M-70,-60 C-190,-70 -215,40 -178,128 C-168,150 -150,120 -140,90 C-130,50 -120,20 -90,10 Z', '#e0a94a'); line(g, 'M-160,-10 C-178,30 -176,70 -166,100', '#b9822f') }
  if (n === 'nadine') { shape(g, 'M-128,-40 C-190,20 -176,150 -150,196 C-110,214 -70,200 -50,170 L50,170 C70,200 110,214 150,196 C176,150 190,20 128,-40 Z', '#a34a26'); line(g, 'M-146,60 C-150,110 -142,150 -128,176 M146,60 C150,110 142,150 128,176', '#7d3417', 8) }
  if (n === 'mia') for (const s of [-1, 1]) { g.save(); g.scale(s, 1); shape(g, 'M110,-40 C190,-90 222,10 180,92 C160,70 140,40 112,10 Z', '#6b3f25'); ell(g, 118, -24, 18, 18, '#ffd34d', 7); g.restore() }
}
function hairFront(g, n) {
  if (n === 'anna') { shape(g, 'M-130,40 C-160,-84 -116,-150 -58,-158 C-52,-182 -18,-196 2,-184 C-2,-176 0,-170 6,-166 C60,-184 156,-130 130,40 C124,-10 108,-46 84,-66 C60,-50 30,-60 4,-84 C-24,-54 -70,-44 -96,-50 C-116,-28 -126,4 -130,40 Z', '#6b3f25'); line(g, 'M-70,-128 C-50,-140 -30,-142 -12,-138 M30,-134 C54,-138 74,-126 86,-110', '#93603c', 8); line(g, 'M8,-96 C40,-110 78,-98 98,-64', '#b9b3af', 6) }
  if (n === 'fremde') { shape(g, 'M-130,30 C-156,-90 -90,-160 0,-160 C90,-160 156,-90 130,30 C126,-10 118,-38 104,-62 L-104,-62 C-118,-38 -126,-10 -130,30 Z', '#211d28'); line(g, 'M-76,-116 C-40,-138 20,-142 64,-124', '#4b4556', 8) }
  if (n === 'mutter') { shape(g, 'M-130,36 C-164,-84 -96,-166 6,-162 C100,-166 164,-84 130,36 C128,-16 112,-54 72,-88 C30,-60 -50,-44 -102,-52 C-118,-30 -126,2 -130,36 Z', '#e8c272'); line(g, 'M64,-98 C28,-128 -30,-138 -78,-116 M-104,-88 q-20,26 -22,58', '#f8e2a8', 8) }
  if (n === 'nico') { shape(g, 'M-126,-4 C-146,-76 -120,-130 -84,-140 C-70,-186 0,-204 70,-178 C124,-166 146,-100 126,-4 C118,-34 110,-58 98,-76 C50,-92 -10,-66 -70,-96 C-96,-76 -114,-40 -126,-4 Z', '#d9a441'); line(g, 'M-64,-138 C-20,-170 40,-172 86,-148 M-50,-116 C-10,-136 40,-140 90,-118', '#f3cd7a', 8) }
  if (n === 'vater') { shape(g, 'M-126,6 C-146,-84 -96,-150 -6,-152 C92,-154 146,-90 126,6 C118,-26 112,-54 92,-80 C50,-70 20,-92 -6,-88 C-40,-70 -70,-74 -92,-72 C-110,-50 -118,-24 -126,6 Z', '#8d8683'); line(g, 'M-72,-116 q32,-22 66,-20 M18,-132 q34,4 60,24', '#b9b3af', 7) }
  if (n === 'helga') { shape(g, 'M-130,10 C-150,-90 -80,-158 4,-156 C88,-158 150,-90 130,10 C116,-50 74,-84 6,-100 C-60,-84 -112,-50 -130,10 Z', '#b5613c'); line(g, 'M-92,-66 C-60,-104 -20,-122 4,-126 M96,-62 C70,-98 40,-116 16,-124', '#d98a5f', 7) }
  if (n === 'opa') { for (const s of [-1, 1]) { g.save(); g.scale(s, 1); shape(g, 'M118,34 C150,20 158,-34 136,-70 C122,-84 108,-80 104,-66 C112,-50 104,-14 112,34 Z', '#eceaf0'); g.restore() } shape(g, 'M-132,-62 C-146,-136 -70,-172 4,-170 C88,-168 142,-130 134,-66 C90,-96 -80,-98 -132,-62 Z', '#6d7f5a'); shape(g, 'M-60,-88 C10,-104 110,-96 164,-58 C130,-50 60,-66 -10,-66 Z', '#566647'); line(g, 'M-70,-140 q50,-18 110,-10', '#8fa179', 7) }
  if (n === 'dame' || n === 'richterin') { shape(g, 'M-128,-8 C-146,-96 -84,-152 0,-150 C84,-152 146,-96 128,-8 C120,-50 96,-62 84,-78 C64,-56 34,-62 22,-86 C2,-60 -32,-60 -44,-82 C-66,-58 -104,-54 -128,-8 Z', '#eceaf0'); line(g, 'M-84,-104 q22,-24 48,-20 M20,-126 q30,-2 48,20', '#c4c0cc', 7) }
  if (n === 'richter') { shape(g, 'M-128,4 C-146,-88 -98,-152 0,-154 C98,-152 146,-88 128,4 C116,-34 112,-62 90,-86 C40,-108 -40,-108 -90,-86 C-112,-62 -116,-34 -128,4 Z', '#b9b6c0'); line(g, 'M-74,-118 q34,-20 70,-20 M14,-138 q34,2 62,20', '#96929e', 7) }
  if (n === 'anwalt') { shape(g, 'M-128,4 C-150,-90 -104,-160 -10,-162 C84,-170 146,-104 128,4 C118,-30 114,-58 96,-82 C40,-100 -30,-98 -88,-74 C-108,-56 -118,-28 -128,4 Z', '#1d1a22'); line(g, 'M-70,-124 C-30,-144 30,-146 74,-122 M-84,-98 C-40,-120 40,-122 90,-100', '#4a4656', 7) }
  if (n === 'leo' || n === 'theo') {
    shape(g, 'M-126,-8 C-150,-92 -110,-150 -58,-158 C-52,-182 -18,-196 2,-184 C-2,-176 0,-170 6,-166 C50,-186 96,-160 110,-128 C140,-108 138,-40 124,-6 C116,-26 108,-44 96,-58 C84,-50 66,-52 52,-68 C36,-50 6,-48 -14,-66 C-34,-46 -62,-44 -78,-54 C-98,-44 -114,-28 -126,-8 Z', '#6b3f25')
    line(g, 'M-70,-128 C-50,-140 -30,-142 -12,-138', '#93603c', 8); line(g, 'M30,-134 C54,-138 74,-126 86,-110', '#93603c', 8)
  }
  if (n === 'brandt') {
    for (const s of [-1, 1]) { g.save(); g.scale(s, 1); shape(g, 'M118,34 C150,20 158,-34 136,-74 C128,-92 112,-96 104,-84 C112,-60 104,-20 112,34 Z', '#a9a6ab'); g.restore() }
    line(g, 'M-34,-126 C-10,-140 30,-140 52,-122', '#8d8a90', 7); line(g, 'M-20,-112 C4,-124 28,-124 44,-112', '#8d8a90', 6)
    line(g, 'M-64,-92 C-56,-98 -46,-100 -38,-98', '#fff8', 10)
  }
  if (n === 'sandra') {
    shape(g, 'M-124,-20 C-134,-80 -92,-140 0,-142 C92,-140 134,-80 124,-20 C104,-62 60,-84 0,-84 C-60,-84 -104,-62 -124,-20 Z', '#2d1d23')
    shape(g, 'M-128,-52 C-108,-124 -50,-154 0,-154 C50,-154 108,-124 128,-52 L112,-34 C92,-92 46,-114 0,-114 C-46,-114 -92,-92 -112,-34 Z', '#f2c14e')
    for (const [x, y] of [[-92, -92], [-50, -124], [0, -134], [50, -124], [92, -92]]) ell(g, x, y, 7, 7, '#e2653b', 0)
  }
  if (n === 'polizei') {
    shape(g, 'M-126,-6 C-140,-70 -110,-110 -60,-112 L70,-112 C118,-104 138,-60 124,-6 C112,-30 96,-52 70,-62 C30,-46 -40,-46 -86,-66 C-104,-50 -118,-30 -126,-6 Z', '#e0a94a')
    shape(g, 'M-128,-84 C-160,-150 -110,-196 0,-196 C110,-196 160,-150 128,-84 Z', '#27467f')
    shape(g, 'M-128,-84 C-60,-106 60,-106 128,-84 L122,-62 C60,-82 -60,-82 -122,-62 Z', '#16264a')
    shape(g, 'M-96,-70 C-40,-86 60,-86 104,-66 C112,-46 40,-50 0,-50 C-40,-50 -104,-48 -96,-70 Z', '#101a33')
    shape(g, 'M0,-166 L10,-146 L32,-144 L15,-129 L20,-108 L0,-119 L-20,-108 L-15,-129 L-32,-144 L-10,-146 Z', '#ffd34d', 6)
  }
  if (n === 'nadine') { shape(g, 'M-128,30 C-156,-90 -90,-160 10,-156 C100,-160 156,-90 128,30 C122,-20 104,-60 60,-92 C20,-58 -60,-40 -100,-48 C-114,-30 -122,0 -128,30 Z', '#a34a26'); line(g, 'M56,-98 C20,-124 -30,-134 -74,-116', '#d0703f', 8) }
  if (n === 'mia') shape(g, 'M-124,0 C-140,-100 -70,-148 0,-146 C70,-148 140,-100 124,0 C112,-40 90,-62 60,-66 C30,-50 -40,-50 -64,-64 C-92,-54 -112,-36 -124,0 Z', '#6b3f25')
}
const FACES = { // Lid 0-1, Brauen (innen, außen, Höhe), Mundkurve, Pupille
  neutral: [.22, 0, 0, 0, 0, 1], happy: [.06, -4, 0, -8, 1, 1.15], sad: [.30, -16, 8, 0, -.8, 1], cry: [.2, -20, 10, -4, -1, 1], worried: [.08, -18, 6, -6, -.6, .9], shock: [0, -10, -4, -26, -.2, .62],
  scared: [0, -20, 8, -16, -.7, .6], angry: [.24, 18, -8, 6, -.7, .9], smug: [.46, 6, -12, 0, .7, 1], evil: [.36, 20, -12, 4, 1, .85], think: [.26, 8, -10, -4, -.25, 1],
}
function face(g, c, o) {
  const F = o.f, d = o.dir * 16, look = o.look
  // Ohren
  for (const s of [-1, 1]) { ell(g, s * 124 * (c.headW || 1), 14, 24, 32, c.skin); line(g, `M${s * 122},2 C${s * 136},4 ${s * 136},22 ${s * 124},26`, c.shade, 6) }
  const head = new Path2D(), W = 126 * (c.headW || 1); head.moveTo(0, -136); head.bezierCurveTo(W * .82, -136, W * 1.06, -56, W * 1.02, 14); head.bezierCurveTo(W, 92, W * .56, 130, 0, 130); head.bezierCurveTo(-W * .56, 130, -W, 92, -W * 1.02, 14); head.bezierCurveTo(-W * 1.06, -56, -W * .82, -136, 0, -136)
  g.fillStyle = c.skin; g.fill(head); g.save(); g.clip(head); g.fillStyle = c.shade; g.globalAlpha = .55
  const sh = new Path2D(); sh.rect(-220, -220, 440, 440); sh.ellipse(-26, -24, 134, 150, 0, 0, 7); g.fill(sh, 'evenodd'); g.globalAlpha = 1; g.restore(); shape(g, head, null)
  hairFront(g, o.name)
  g.save(); g.translate(d, 0)
  // Wangen
  if (F[4] > .8 || o.name === 'mia') { g.globalAlpha = .35; ell(g, -74, 58, 22, 13, '#e8544a', 0); ell(g, 74, 58, 22, 13, '#e8544a', 0); g.globalAlpha = 1 }
  for (const s of [-1, 1]) {
    const x = s * 48, y = 6, big = F[5] < .7 ? 1.12 : 1, r = 41 * big
    const e = new Path2D(); e.ellipse(x, y, r, r * 1.04, 0, 0, 7); g.fillStyle = '#fff'; g.fill(e)
    g.save(); g.clip(e); ell(g, x + look[0] * 17, y + look[1] * 14, 14.5 * F[5], 15.5 * F[5], INK, 0); ell(g, x + look[0] * 17 + 4, y + look[1] * 14 - 5, 4.5 * F[5], 4.5 * F[5], '#fff', 0)
    const lid = Math.max(F[0], o.blink), ly = y - r * 1.05 + lid * r * 2.1
    g.fillStyle = c.skin; g.fillRect(x - 60, y - 70, 120, ly - y + 70); if (lid > .02) line(g, `M${x - 60},${ly + s * F[1] * -.25} L${x + 60},${ly + s * F[1] * .25}`, INK, 7)
    if (o.f[4] < -.5 && F[0] > .15) { g.fillStyle = c.skin; g.fillRect(x - 60, y + r * .82, 120, 40) } g.restore(); shape(g, e, null, 7)
    if (c.glasses) { g.strokeStyle = INK; g.lineWidth = 17; g.beginPath(); g.arc(x, y, 48, 0, 7); g.stroke(); g.strokeStyle = c.glasses; g.lineWidth = 9; g.stroke() }
    if (c.lash && !c.glasses) for (const [a, b] of [[34, -28], [42, -14]]) line(g, `M${x + s * a},${y + b} l${s * 13},-10`, INK, 6)
    // Brauen: innen tief = böse, innen hoch = traurig
    const by = -58 + F[3] - (F[5] < .7 ? 6 : 0); line(g, `M${s * 18},${by + F[1]} Q${s * 46},${by - 10 + (F[1] + F[2]) / 2} ${s * 80},${by + F[2]}`, c.brow, 13)
    if (o.cry) { const k = (o.t * .9 + (s > 0 ? .4 : 0)) % 1; ell(g, x + s * 14, 50 + k * 66, 8, 12, '#7fd0f5', 4) }
  }
  line(g, `M${o.dir * 6 - 5},40 q${o.dir * 14},12 -${o.dir > 0 ? 6 : -10},17`, c.shade, 7)
  if (c.old) line(g, 'M-92,66 q8,14 2,26 M92,66 q-8,14 -2,26', c.shade, 6)
  // Mund folgt der Lautstärke der Stimme
  const m = o.mouth, cv = F[4], my = 88
  if (o.name === 'brandt') g.translate(0, 6)
  if (m < .12) line(g, `M${-26},${my - cv * 5} Q0,${my + cv * 15} ${26 + cv * 4},${my - cv * 8}`, INK, 8)
  else {
    const w = lerp(20, o.round ? 21 : 37, clamp(m * 1.4)), h = lerp(7, F[5] < .7 ? 31 : 25, m), p = new Path2D()
    p.moveTo(-w, my - cv * 5); p.bezierCurveTo(-w * .6, my - h * (cv > 0 ? .45 : .95), w * .6, my - h * (cv > 0 ? .45 : .95), w, my - cv * 5); p.bezierCurveTo(w * .8, my + h * 1.15, -w * .8, my + h * 1.15, -w, my - cv * 5); p.closePath()
    g.fillStyle = '#5b1720'; g.fill(p); g.save(); g.clip(p); if (!o.round) { g.fillStyle = '#fff'; g.fillRect(-w, my - h - 6, w * 2, h * .3 + 11) } ell(g, 2, my + h * 1.05, w * .7, h * .6, '#e2606a', 0); g.restore(); shape(g, p, null, 7)
  }
  if (o.name === 'brandt' || o.name === 'opa') { g.translate(0, -6); shape(g, 'M0,64 C-22,50 -60,58 -64,86 C-44,80 -20,82 0,78 C20,82 44,80 64,86 C60,58 22,50 0,64 Z', o.name === 'opa' ? '#f4f2f7' : '#a9a6ab', 7) }
  if (o.name === 'vater') { g.save(); g.translate(0, my); for (let i = 0; i < 15; i++) { const a = -.15 + i * (Math.PI + .3) / 14; line(g, `M${Math.cos(a) * 66},${-6 + Math.sin(a) * 30} L${Math.cos(a) * 84},${-4 + Math.sin(a) * 42}`, '#8d8683', 8) } line(g, 'M-40,-26 Q-20,-38 0,-28 Q20,-38 40,-26', '#8d8683', 12); g.restore() }
  if (o.name === 'mutter') for (const s of [-1, 1]) ell(g, s * 122, 74, 11, 13, '#fbfaf5', 5)
  if (o.name === 'anwalt') shape(g, 'M-20,112 Q0,104 20,112 L12,130 Q0,136 -12,130 Z', '#1d1a22', 5)
  if (o.name === 'theo') line(g, 'M74,-84 L60,-40 M58,-70 l20,8', '#b8694a', 6)
  if (o.name === 'leo' || o.name === 'theo' || o.name === 'anna') for (const [x, y] of [[-84, 50], [-70, 60], [82, 50], [70, 60]]) ell(g, x, y, 3.5, 3.5, c.shade, 0)
  g.restore()
  if (o.name === 'sandra') for (const s of [-1, 1]) ell(g, s * 128, 62, 14, 14, '#ffd34d', 6)
  if (o.sweat) { const k = (o.t * .7) % 1; shape(g, `M${-o.dir * 100},${-62 + k * 50} c-14,20 -10,32 0,32 c10,0 14,-12 0,-32 Z`, '#8ad6f7', 5) }
}
const BODY = 'M-58,-338 C-84,-330 -94,-240 -88,-168 C-86,-140 -60,-128 0,-128 C60,-128 86,-140 88,-168 C94,-240 84,-330 58,-338 Z'
function stern(g, x, y, r, w = 5) { let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .46 : r; d += `${i ? 'L' : 'M'}${x + Math.cos(a) * q},${y + Math.sin(a) * q} ` } shape(g, d + 'Z', '#ffd034', w) }
function body(g, n, c, kind) {
  const p = P(BODY), base = { theo: '#8a90a6', anna: '#b58a5a', fremde: '#b8322f', mutter: '#a3264f', nico: '#f4f1ea', vater: '#22222c', helga: '#7a5aa6', opa: '#f3ede0', leo: '#f3ede0', brandt: '#3b4468', sandra: '#f6e7ef', polizei: '#27467f', nadine: '#8c3f55', dame: '#4d8fa3', richterin: '#26222e', richter: '#26222e', anwalt: '#7b8191', mia: '#f08fb0' }[n]
  g.fillStyle = base; g.fill(p); g.save(); g.clip(p)
  if (n === 'leo' || n === 'sandra') { // Marktweste
    shape(g, 'M-110,-350 L-34,-350 C-40,-270 -30,-200 -24,-110 L-110,-110 Z', '#2f8f6b', 7); shape(g, 'M110,-350 L34,-350 C40,-270 30,-200 24,-110 L110,-110 Z', '#2f8f6b', 7)
    shape(g, n === 'leo' ? 'M-30,-345 L0,-300 L30,-345 Z' : 'M-26,-345 L0,-318 L26,-345 Z', n === 'leo' ? '#e2653b' : c.skin, 6)
    line(g, 'M36,-196 h38', '#1f6a4e', 7)
  }
  if (n === 'brandt') {
    shape(g, 'M-34,-350 L0,-214 L34,-350 Z', '#fbfaf5', 7); shape(g, 'M-11,-330 L11,-330 L7,-306 L15,-246 L0,-226 L-15,-246 L-7,-306 Z', '#c23b3b', 6)
    line(g, 'M-36,-345 L-52,-290 L-34,-276 L0,-212 L34,-276 L52,-290 L36,-345', INK, 7); line(g, 'M0,-212 V-120', INK, 6); ell(g, 14, -186, 6, 6, '#ffd34d', 4); ell(g, 14, -156, 6, 6, '#ffd34d', 4)
    shape(g, 'M44,-262 l26,0 l-3,-14 l-9,6 l-6,-10 l-8,10 Z', '#fbfaf5', 5)
  }
  if (n === 'polizei') {
    shape(g, 'M-30,-350 L0,-316 L30,-350 Z', '#dfe8f7', 6); shape(g, 'M-7,-318 L7,-318 L11,-240 L0,-226 L-11,-240 Z', '#101a33', 5); g.fillStyle = '#101a33'; g.fillRect(-100, -178, 200, 26); rr(g, -18, -182, 36, 34, 5, '#ffd34d', 6); rr(g, 38, -290, 44, 20, 4, '#fff', 5); text(g, 'POLIZEI', 60, -279, 10, INK)
    shape(g, 'M-58,-296 l7,13 l15,2 l-11,10 l3,15 l-14,-7 l-14,7 l3,-15 l-11,-10 l15,-2 Z', '#ffd34d', 5)
  }
  if (n === 'mutter') { shape(g, 'M-44,-350 C-34,-292 34,-292 44,-350 Z', c.skin, 7); for (let i = 0; i < 7; i++) { const a = Math.PI * (.12 + i * .127); ell(g, Math.cos(a) * 46, -336 + Math.sin(a) * 42, 9, 9, '#fbfaf5', 4) } line(g, 'M-100,-190 H100', '#7c1838', 20); ell(g, 0, -190, 13, 13, '#ffd34d', 5) }
  if (n === 'nico') { shape(g, 'M-30,-350 L0,-262 L30,-350 Z', c.skin, 6); line(g, 'M-34,-345 L-50,-296 L0,-240 L50,-296 L34,-345 M0,-240 V-120', INK, 7); shape(g, 'M44,-262 l28,0 l-4,-16 l-9,7 l-6,-11 l-8,11 Z', '#3f7fd0', 5); line(g, 'M-22,-322 Q0,-276 22,-322', '#f5b921', 5) }
  if (n === 'vater') { shape(g, 'M-40,-350 L0,-196 L40,-350 Z', '#fbfaf5', 7); shape(g, 'M0,-326 L-32,-344 L-28,-308 Z M0,-326 L32,-344 L28,-308 Z', '#17141c', 5); for (const y of [-180, -150]) ell(g, 0, y, 6, 6, '#c9c4d2', 4) }
  if (n === 'anna' || n === 'fremde') { const s = n === 'anna' ? '#5f86a8' : '#211d28'; line(g, 'M0,-320 V-120', INK, 6); for (const y of [-238, -196, -154]) ell(g, 20, y, 8, 8, '#f2e3c6', 5); shape(g, 'M-70,-345 C-50,-290 50,-290 70,-345 L62,-316 C40,-268 -40,-268 -62,-316 Z', s, 7); shape(g, 'M-34,-294 L-50,-218 L-20,-224 L-12,-286 Z', s, 6) }
  if (n === 'theo') { shape(g, 'M-110,-350 L-30,-350 C-44,-270 -34,-200 -20,-110 L-110,-110 Z', '#2b2d3d', 7); shape(g, 'M110,-350 L30,-350 C44,-270 34,-200 20,-110 L110,-110 Z', '#2b2d3d', 7); for (const s of [-1, 1]) { shape(g, `M${s * 30},-350 L${s * 70},-318 L${s * 36},-262 Z`, '#3d4056', 6) } line(g, 'M-62,-214 l26,-8 M62,-214 l-26,-8', '#b9bdcc', 6); line(g, 'M27,-250 L22,-130', '#c9ceda', 5) }
  if (n === 'helga') { shape(g, 'M0,-322 L-52,-346 L-44,-296 Z M0,-322 L52,-346 L44,-296 Z', '#fbf3e4', 7); line(g, 'M0,-316 V-122', INK, 6); for (const y of [-270, -224, -178]) ell(g, 0, y, 7, 7, '#fbf3e4', 4); blume(g, 48, -262, 25) }
  if (n === 'opa') { for (const s of [-1, 1]) { g.save(); g.scale(s, 1); shape(g, 'M30,-350 L78,-340 L96,-120 L16,-120 Z', '#8a6a45', 7); g.restore() } shape(g, 'M0,-326 L-34,-344 L-30,-306 Z M0,-326 L34,-344 L30,-306 Z', '#b5402f', 5) }
  if (n === 'dame') { line(g, 'M0,-320 V-120', INK, 6); for (const y of [-250, -208, -166]) ell(g, 18, y, 8, 8, '#f2e3c6', 5); shape(g, 'M-70,-345 C-50,-292 50,-292 70,-345 L62,-318 C40,-272 -40,-272 -62,-318 Z', '#f2c14e', 7); shape(g, 'M-34,-296 L-52,-226 L-22,-232 L-14,-290 Z', '#f2c14e', 6) }
  if (n === 'richterin' || n === 'richter') { line(g, 'M-52,-330 C-40,-250 -44,-190 -40,-120 M52,-330 C40,-250 44,-190 40,-120', '#4a4456', 8); shape(g, 'M-26,-338 L26,-338 L34,-250 L12,-262 L0,-240 L-12,-262 L-34,-250 Z', '#fbfaf5', 7); line(g, 'M0,-332 V-262', '#c9c4d2', 5) }
  if (n === 'anwalt') { shape(g, 'M-34,-350 L0,-214 L34,-350 Z', '#fbfaf5', 7); shape(g, 'M-11,-330 L11,-330 L7,-306 L15,-246 L0,-226 L-15,-246 L-7,-306 Z', '#6a4fa3', 6); line(g, 'M-36,-345 L-52,-290 L-34,-276 L0,-212 L34,-276 L52,-290 L36,-345 M0,-212 V-120', INK, 7) }
  if (n === 'nadine') { shape(g, 'M-34,-350 L0,-270 L34,-350 Z', '#fbf3ea', 6); line(g, 'M-36,-345 L-56,-292 L0,-262 L56,-292 L36,-345', INK, 7); line(g, 'M0,-262 V-120', INK, 6); for (const y of [-232, -196]) { ell(g, -20, y, 6, 6, '#f2c14e', 4); ell(g, 20, y, 6, 6, '#f2c14e', 4) } line(g, 'M-100,-166 H100', '#6c2c40', 14) }
  if (n === 'mia') { ell(g, 0, -236, 28, 28, '#ffd34d', 6); text(g, '★', 0, -234, 34, '#e2653b') }
  g.globalAlpha = .16; g.fillStyle = '#000'; g.fill(P('M96,-350 L52,-350 C70,-270 66,-190 30,-120 L110,-110 Z')); g.fillRect(-100, -345, 200, 18); g.globalAlpha = 1; g.restore(); shape(g, p, null)
  if (n === 'polizei') { line(g, 'M-44,-338 Q-20,-284 0,-272 Q20,-284 44,-338', INK, 9); line(g, 'M-44,-338 Q-20,-284 0,-272 Q20,-284 44,-338', '#ffd034', 4); stern(g, 0, -252, 25, 6) }
  if (!kind && (n === 'leo' || n === 'sandra')) { rr(g, -52, -276, 58, 27, 5, '#fff', 5); text(g, n.toUpperCase(), -23, -261, n === 'leo' ? 18 : 12, INK) }
}
// Posen: [vordere Hand, hintere Hand] relativ zu den Füßen, x>0 = Blickrichtung. Handformen: fist open point
const POSES = {
  glas: [[128, -296, 'fist', 'glas'], [-104, -166]], koffer: [[104, -166, 'fist', 'koffer'], [-104, -166]],
  key: [[128, -300, 'fist', 'key'], [-104, -166]], push: [[196, -262, 'open'], [150, -216, 'open']],
  reach: [[186, -196, 'open'], [-104, -166]], teddy: [[34, -214, 'fist', 'teddy'], [-40, -206]],
  down: [[104, -166], [-104, -166]], point: [[196, -318, 'point'], [-92, -196]], open: [[176, -262, 'open'], [-176, -262, 'open']], heart: [[12, -252, 'flat'], [-104, -166]],
  cross: [[-46, -244], [46, -230]], watch: [[84, -318], [-92, -196]], paper: [[74, -262, 'fist', 'paper'], [-104, -166]], hide: [[34, -200, 'back'], [-34, -200, 'back']],
  envelope: [[58, -236, 'fist', 'envelope'], [-44, -226]], letter: [[58, -236, 'fist', 'letter'], [-44, -226]], finger: [[150, -352, 'up'], [-92, -196]], hands: [[178, -356, 'open'], [-178, -356, 'open']], cheer: [[196, -500], [-196, -500]],
  phone: [[132, -290, 'fist', 'phone'], [-92, -196]], call: [[140, -404, 'fist', 'phoneV'], [-104, -166]], cash: [[140, -318, 'fist', 'cash'], [-92, -196]], cuffs: [[160, -262, 'fist', 'cuffs'], [-92, -196]], wrist: [[70, -276], [-4, -318, 'point']],
}
function prop(g, k, t) {
  if (k === 'key') { g.rotate(.1); const d = 'M0,6 V-92 M0,-92 h26 M0,-66 h22'; line(g, d, INK, 26); line(g, d, '#e0ac40', 12); g.lineWidth = 27; g.strokeStyle = INK; g.beginPath(); g.arc(0, 26, 22, 0, 7); g.stroke(); g.lineWidth = 13; g.strokeStyle = '#e0ac40'; g.stroke() }
  if (k === 'glas') { shape(g, 'M-26,-84 L26,-84 L20,10 L-20,10 Z', '#e8f6fb', 7); shape(g, 'M-23,-54 L23,-54 L19,6 L-19,6 Z', '#8fd3ee', 0) }
  if (k === 'koffer') { rr(g, -26, -8, 52, 40, 10, null, 9); rr(g, -70, 26, 140, 112, 12, '#8a5a3c'); line(g, 'M-40,28 V136 M40,28 V136', '#5f3b26', 9) }
  if (k === 'teddy') { g.translate(-30, -10); for (const s of [-1, 1]) { ell(g, s * 34, -84, 17, 17, '#a86f3e', 7); ell(g, s * 46, 6, 18, 24, '#a86f3e', 7) } ell(g, 0, 12, 46, 48, '#b97f4a', 8); ell(g, 0, -52, 44, 40, '#b97f4a', 8); ell(g, 0, -40, 19, 14, '#ecd0a4', 5); for (const s of [-1, 1]) ell(g, s * 16, -62, 5, 6, INK, 0); ell(g, 0, -45, 6, 5, INK, 0) }
  if (k === 'paper') { g.rotate(.12); rr(g, -46, -96, 92, 112, 6, '#fffdf4', 7); for (let i = 0; i < 4; i++) line(g, `M-30,${-74 + i * 20} h${i % 2 ? 44 : 60}`, '#9a94a5', 6) }
  if (k === 'letter') { g.translate(-52, -4); rr(g, -84, -52, 168, 104, 6, '#d9c39a', 8); line(g, 'M-82,-48 L0,12 L82,-48', INK, 7); ell(g, 0, 8, 17, 17, '#7a1f2b', 6) }
  if (k === 'envelope') { g.translate(-52, -4); rr(g, -84, -52, 168, 104, 8, '#fff3d0', 8); line(g, 'M-82,-48 L0,12 L82,-48', INK, 7); shape(g, 'M0,2 c-18,-18 -32,2 0,24 c32,-22 18,-42 0,-24 Z', '#e2424f', 5) }
  if (k === 'phone' || k === 'phoneV') { g.rotate(k === 'phone' ? .16 : -.12); rr(g, -30, -78, 60, 104, 12, '#22222c', 7); if (k === 'phone') rr(g, -21, -66, 42, 78, 5, '#8fe0f2', 0) }
  if (k === 'cash') { g.rotate(-.1); for (let i = 2; i >= 0; i--) rr(g, -74 + i * 5, -62 - i * 12, 148, 70, 6, i % 2 ? '#74c078' : '#8ed391', 7); ell(g, 0, -27, 21, 21, '#d9f3d3', 6); text(g, '€', 0, -26, 30, '#2c7a44') }
  if (k === 'cuffs') { for (const s of [-1, 1]) { g.lineWidth = 22; g.strokeStyle = INK; g.beginPath(); g.arc(s * 34, 44, 27, 0, 7); g.stroke(); g.lineWidth = 10; g.strokeStyle = '#d5dae2'; g.stroke() } line(g, 'M-10,16 H10', INK, 14) }
}
function arm(g, c, sx, sy, h, side, t) {
  // Ellbogen nach außen/unten, Ärmel mit Kontur
  const [x, y, kind = 'fist'] = h, dx = x - sx, dy = y - sy, L = Math.hypot(dx, dy), out = clamp((178 - L) / 100, .1, 1) * 78, nx = side * Math.abs(dy) / (L || 1), ex = sx + dx * .45 + (nx || side) * out * .8 + side * 10, ey = sy + dy * .45 + (y < -330 ? 26 : 16) + out * .35
  const p = new Path2D(); p.moveTo(sx, sy); p.quadraticCurveTo(ex, ey, x, y); line(g, p, INK, 40); line(g, p, c.sleeve, 24)
  if (kind === 'back') return; const a = Math.atan2(y - ey, x - ex)
  g.save(); g.translate(x, y); g.save(); g.rotate(a)
  if (c.watch && side === h.front) { g.translate(-18, 0); rr(g, -13, -27, 26, 54, 7, '#f5b921', 6); ell(g, 0, 0, 23, 23, '#f5b921', 6); ell(g, 0, 0, 13, 13, '#fff6d8', 3); line(g, 'M0,0 V-8 M0,0 H6', INK, 3.5); g.translate(18, 0) }
  if (c.band && side === h.front) { g.save(); g.translate(-22, 0); band(g); g.restore() }
  g.translate(12, 0)
  if (kind === 'point') { line(g, 'M8,-6 H46', INK, 27); line(g, 'M8,-6 H46', c.skin, 13) }
  if (kind === 'open' || kind === 'flat') for (const r of [-.75, -.25, .25, .8]) { const q = P(`M0,0 L${Math.cos(r) * 37},${Math.sin(r) * 37}`); line(g, q, INK, 24); line(g, q, c.skin, 11) }
  g.restore(); if (kind === 'up') { line(g, 'M0,-6 V-50', INK, 27); line(g, 'M0,-6 V-50', c.skin, 13) }
  g.rotate(a); ell(g, 12, 0, 23, 21, c.skin, 7); if (kind !== 'fist') ell(g, 12, 0, 17, 15, c.skin, 0); else line(g, 'M20,-10 q7,3 6,8 M22,2 q6,3 3,8', INK, 4); g.restore()
}
const mixPose = (a, b, k) => [0, 1].map(i => { const h = [lerp(a[i][0], b[i][0], k), lerp(a[i][1], b[i][1], k), b[i][2], b[i][3]]; return h })
// o: {name,x,y,s,dir,f,pose:[a,b,k],mouth,blink,look,t,talk}
function drawChar(g, o) {
  const c = CAST[o.name], d = o.dir; let h = mixPose(POSES[o.pose[0]], POSES[o.pose[1]], outBack(o.pose[2])).map(q => { q[0] *= d; return q })
  if (o.talk) { const b = Math.sin(o.t * 9) * 7 * o.talk; h[0][1] += b; if (h[1][2] === 'open') h[1][1] += b }
  if (o.pose[1] === 'cheer') { h[0][1] += Math.sin(o.t * 13) * 14; h[1][1] -= Math.sin(o.t * 13) * 14 }
  h[0].front = h[1].front = d
  g.save(); g.translate(o.x, o.y); g.scale(o.s, o.s); g.lineCap = g.lineJoin = 'round'
  g.globalAlpha = .2; ell(g, 14, 2, 118, 20, '#000', 0); g.globalAlpha = 1
  if (o.sit) { // sitzt gestürzt auf dem Boden, Beine nach vorn
    g.translate(0, 112); for (const s of [1, -1]) { const q = `M${s * 34},-138 C${s * 34 + d * 60},-150 ${d * 110 + s * 20},-96 ${d * 150 + s * 20},${-40 + s * 18}`; line(g, q, INK, 38); line(g, q, c.pants, 22); ell(g, d * 164 + s * 20, -34 + s * 18, 24, 32, c.shoe, 7) } }
  else for (const s of [-1, 1]) { line(g, `M${s * 38},-140 L${s * 42},-14`, INK, 36); line(g, `M${s * 38},-140 L${s * 42},-14`, c.pants, 20); g.save(); g.translate(s * 42 + d * 10, 0); shape(g, 'M-32,2 C-34,-30 -8,-34 6,-28 C32,-26 40,-10 38,2 Z'.replace(/x/g, ''), c.shoe, 7); g.restore() }
  const br = Math.sin(o.t * 2.6 + o.x) * 3, hb = br + (o.mouth > .12 ? -o.mouth * 9 : 0) + (o.jolt || 0)
  if (o.name === 'leo' && o.pack) { shape(g, `M${-d * 40},-326 C${-d * 150},-336 ${-d * 148},-150 ${-d * 126},-140 L${-d * 40},-136 Z`, '#e2653b'); line(g, `M${-d * 128},-226 h${d * 34}`, INK, 6) }
  g.save(); g.translate(0, -468 + hb); g.rotate((o.tilt || 0) + Math.sin(o.t * 1.7 + o.x) * .012); hairBack(g, o.name); g.restore()
  const cross = o.pose[1] === 'cross', back = h[0][2] === 'back'
  if (o.pose[1] === 'hide') { g.save(); g.translate(-d * 86, -196); g.rotate(-.25 * d); rr(g, -60, -40, 120, 80, 8, '#fff3d0', 8); g.restore() }
  if (back) { arm(g, c, d * 70, -304, h[0], d, o.t); arm(g, c, -d * 70, -304, h[1], -d, o.t) }
  g.save(); g.translate(0, br * .5); body(g, o.name, c, o.kind); g.restore()
  if (o.name === 'leo' && o.pack) { line(g, `M${-d * 62},-334 C${-d * 50},-280 ${-d * 54},-220 ${-d * 84},-190`, INK, 22); line(g, `M${-d * 62},-334 C${-d * 50},-280 ${-d * 54},-220 ${-d * 84},-190`, '#c24f28', 10) }
  g.save(); g.translate(0, -468 + hb); g.rotate((o.tilt || 0) + Math.sin(o.t * 1.7 + o.x) * .012); face(g, c, { ...o }); g.restore()
  if (!back) {
    arm(g, c, -d * 74, -302, h[1], -d, o.t)
    if (h[0][3] && !cross) { g.save(); g.translate(h[0][0], h[0][1]); if (h[0][3] === 'envelope' || h[0][3] === 'letter') g.scale(d, 1); prop(g, h[0][3], o.t); g.restore() }
    arm(g, c, d * 74, -302, h[0], d, o.t)
  }
  g.restore()
}
