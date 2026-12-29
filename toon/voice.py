# voice.py — Stimmen (Microsoft Edge, kostenlos) + Wortzeiten + Zeitplan für ein 2D-Dialogvideo.
#   uv run -q --with edge-tts --with numpy python toon/voice.py <story-dir>
# Liest toon.json, schreibt out/voice.wav und out/plan.json. Jede Zeile wird nach Inhalt zwischengespeichert.
import asyncio, hashlib, json, os, pathlib, re, subprocess, sys, wave
import numpy as np, edge_tts
from edge_tts import communicate
ca = os.environ.get('SSL_CERT_FILE') or os.environ.get('REQUESTS_CA_BUNDLE')
if ca and os.path.exists(ca): communicate.SSL_CTX.load_verify_locations(ca)  # hinter einem Firmen-/Cloud-Proxy
SR, FPS = 44100, 30
D = pathlib.Path(sys.argv[1]); OUT = D / 'out'; C = OUT / 'voice'; C.mkdir(parents=True, exist_ok=True)
S = json.load(open(D / 'toon.json')); L = S['lines']

def key(l):
    v = S['voices'][l['who']]
    return hashlib.sha1(json.dumps([l['say'], v['voice'], v.get('rate'), v.get('pitch')]).encode()).hexdigest()[:12]
async def speak(l, sem):
    k = key(l); mp3, js = C / f'{k}.mp3', C / f'{k}.json'
    if js.exists() and mp3.stat().st_size: return
    v = S['voices'][l['who']]
    async with sem:
        for n in range(4):
            try:
                words, audio = [], b''
                async for ch in edge_tts.Communicate(l['say'], v['voice'], rate=v.get('rate', '+0%'), pitch=v.get('pitch', '+0Hz'), boundary='WordBoundary').stream():
                    if ch['type'] == 'audio': audio += ch['data']
                    elif ch['type'] == 'WordBoundary': words.append([ch['text'], ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7])
                mp3.write_bytes(audio); js.write_text(json.dumps(words)); return
            except Exception as e:
                if n == 3: raise
                await asyncio.sleep(2 ** n)
async def all_():
    sem = asyncio.Semaphore(6); await asyncio.gather(*(speak(l, sem) for l in L))
asyncio.run(all_())

def pcm(p, af):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-af', af, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], check=True, capture_output=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float32) / 32768
norm = lambda s: re.sub(r'[^\wäöüß.]', '', s.lower()).strip('.')
t, chunks, lines = 0.0, [], []
for i, l in enumerate(L):
    k = key(l); x = pcm(C / f'{k}.mp3', 'highpass=f=350,lowpass=f=3200' if l.get('phoneVoice') else 'highpass=f=70')
    words = json.load(open(C / f'{k}.json'))
    loud = np.where(np.abs(x) > 0.012)[0]; a = max(0, loud[0] - int(.03 * SR)); b = min(len(x), loud[-1] + int(.06 * SR))
    x = x[a:b].copy(); x *= 0.11 / (np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) + 1e-6)
    x[:200] *= np.linspace(0, 1, 200); x[-900:] *= np.linspace(1, 0, 900)
    # Pausen im Satz kürzen (Tempo), Wortzeiten mitziehen
    keep = 0.30 if l.get('quiet') else 0.15; h = int(.01 * SR)
    e = np.array([np.max(np.abs(x[q:q + h])) for q in range(0, len(x), h)]) < 0.014; cuts = []; q = 0
    while q < len(e):
        r = q
        while r < len(e) and e[r]: r += 1
        if r > q and (r - q) * h > (keep + .05) * SR: cuts.append((q * h + int(keep * SR / 2), r * h - int(keep * SR / 2)))
        q = max(r, q + 1)
    mask = np.ones(len(x), bool)
    for c0, c1 in cuts: mask[c0:c1] = False
    def tm(sec):
        p = sec * SR - a; return max(0.0, (p - sum(max(0, min(p, c1) - c0) for c0, c1 in cuts)) / SR)
    x = x[mask]; d = len(x) / SR; toks = l['say'].split(); W = []; j = 0
    # geschriebene Wörter (mit Satzzeichen) auf die Wortzeiten legen; die Stimme fasst manche zusammen ("4.800 Euro")
    for w, s0, s1 in words:
        n = len(w.split()); part = toks[j:j + n]; j += n; tot = sum(len(z) for z in part) or 1; c = 0
        if norm(''.join(part)) != norm(''.join(w.split())): print('  ! Wort passt nicht:', part, w)
        s0, s1 = tm(s0), tm(s1)
        for z in part: W.append([z, s0 + (s1 - s0) * c / tot, s0 + (s1 - s0) * (c + len(z)) / tot]); c += len(z)
    if j != len(toks): print('  ! Wörter übrig:', toks[j:])
    gap = l.get('gap', 0.13)
    lines.append({**l, 't0': t, 't1': t + d, 'end': t + d + gap, 'words': [[w[0], round(t + max(0, w[1]), 3), round(t + w[2], 3)] for w in W]})
    chunks += [x, np.zeros(int(round((t + d + gap) * SR)) - int(round(t * SR)) - len(x), np.float32)]; t += d + gap
v = np.concatenate(chunks); n = int(t * FPS)
hop = SR / FPS; env = [float(np.sqrt(np.mean(v[int(f * hop):int((f + 1) * hop)] ** 2) + 1e-12)) for f in range(n)]
with wave.open(str(OUT / 'voice.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump({'title': S['title'], 'keys': S['keys'], 'fps': FPS, 'frames': n, 'duration': t, 'env': [round(e, 4) for e in env], 'lines': lines}, open(OUT / 'plan.json', 'w'), ensure_ascii=False)
print(f'{len(L)} Zeilen, {t:.1f} s, {sum(len(l["words"]) for l in lines) / t * 60:.0f} Wörter/min')
