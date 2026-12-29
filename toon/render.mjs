// render.mjs — Bilder rendern: node toon/render.mjs <story-dir> [sheet | stills 1.2,3.4 | video] [--draft]
import { createRequire } from 'module'; import { spawn, execFileSync } from 'child_process'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url'; import os from 'os'
const { chromium } = createRequire(import.meta.url)('playwright')
const here = path.dirname(fileURLToPath(import.meta.url)), a = process.argv.slice(2), dir = a[0], mode = a[1]?.startsWith('--') ? 'video' : a[1] || 'video', draft = a.includes('--draft'), out = path.join(dir, 'out')
const plan = JSON.parse(fs.readFileSync(path.join(out, 'plan.json'))), exe = [process.env.CHROMIUM_PATH, '/opt/pw-browsers/chromium'].find(p => p && fs.existsSync(p))
const open = async scale => { const b = await chromium.launch(exe ? { executablePath: exe } : {}), p = await b.newPage(); p.on('console', m => m.type() === 'error' && console.log('  !', m.text())); p.on('pageerror', e => { console.error(e); process.exit(1) }); await p.goto(pathToFileURL(path.join(here, 'index.html')).href); await p.evaluate(([q, s]) => init(q, s), [plan, scale]); return [b, p] }
const grab = (p, t, q = .94) => p.evaluate(([t, q]) => { frameAt(t); return C.toDataURL('image/jpeg', q).slice(23) }, [t, q]).then(s => Buffer.from(s, 'base64'))
if (mode === 'video') {
  const n = plan.frames, W = Math.max(1, Math.min(4, os.cpus().length)), t0 = Date.now(); let done = 0
  await Promise.all([...Array(W).keys()].map(async w => {
    const [b, p] = await open(draft ? .5 : 1), s = Math.floor(n * w / W), e = Math.floor(n * (w + 1) / W)
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', plan.fps, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '1', path.join(out, `_p${w}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] }), end = new Promise((r, j) => ff.on('close', c => c ? j(Error('ffmpeg ' + c)) : r()))
    for (let f = s; f < e; f++) { if (!ff.stdin.write(await grab(p, f / plan.fps))) await new Promise(r => ff.stdin.once('drain', r)); if (++done % 600 === 0) console.log(`${done}/${n} Bilder, ${((Date.now() - t0) / 1000).toFixed(0)} s`) }
    ff.stdin.end(); await end; await b.close()
  }))
  const list = path.join(out, '_l.txt'); fs.writeFileSync(list, [...Array(W).keys()].map(w => `file '_p${w}.mp4'`).join('\n')); const name = path.join(out, path.basename(path.resolve(dir)) + (draft ? '-draft' : '') + '.mp4')
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-i', list, '-i', path.join(out, 'mix.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', name], { stdio: 'inherit' })
  for (let w = 0; w < W; w++) fs.unlinkSync(path.join(out, `_p${w}.mp4`)); fs.unlinkSync(list); console.log(name, ((Date.now() - t0) / 1000).toFixed(0) + ' s')
} else { // sheet: ein Bild je Zeile, kurz nach dem Erscheinen der Karte
  const ts = mode === 'stills' ? a[2].split(',').map(Number) : plan.lines.map(l => l.t0 + (l.t1 - l.t0) * .8), [b, p] = await open(.5), d = path.join(out, mode); fs.rmSync(d, { recursive: true, force: true }); fs.mkdirSync(d)
  for (let i = 0; i < ts.length; i++) fs.writeFileSync(path.join(d, String(i).padStart(3, '0') + '.jpg'), await grab(p, ts[i])); await b.close()
  const cols = mode === 'stills' ? Math.min(4, ts.length) : 8; execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', path.join(d, '%03d.jpg'), '-vf', `scale=${mode === 'stills' ? 480 : 250}:-1,tile=${cols}x${Math.ceil(ts.length / cols)}:padding=6`, '-frames:v', '1', path.join(out, mode + '.jpg')]); console.log(path.join(out, mode + '.jpg'))
}
