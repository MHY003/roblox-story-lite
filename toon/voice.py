# voice.py — Stimmen (Microsoft Edge, kostenlos) + Wortzeiten + Zeitplan für ein 2D-Dialogvideo.
#   uv run -q --with edge-tts --with numpy --with scipy python toon/voice.py <story-dir>
# Liest toon.json, schreibt out/voice.wav und out/plan.json. Jede Zeile wird nach Inhalt zwischengespeichert.
import asyncio, hashlib, json, os, pathlib, re, subprocess, sys, wave
import numpy as np, edge_tts
from scipy.signal import lfilter
from edge_tts import communicate
ca = os.environ.get('SSL_CERT_FILE') or os.environ.get('REQUESTS_CA_BUNDLE')
if ca and os.path.exists(ca): communicate.SSL_CTX.load_verify_locations(ca)  # hinter einem Firmen-/Cloud-Proxy
SR, FPS = 44100, 30
D = pathlib.Path(sys.argv[1]); OUT = D / 'out'; C = OUT / 'voice'; C.mkdir(parents=True, exist_ok=True)
S = json.load(open(D / 'toon.json')); L = S['lines']

# Aufeinanderfolgende Zeilen einer Figur werden zusammen gesprochen: natürliche Satzmelodie statt Einzelsätze
G = []
for i, l in enumerate(L):
    if G and L[i - 1]['who'] == l['who'] and 'scene' not in l and (S.get('engine') != 'qwen' or L[i - 1].get('gap', .1) < .55 and len(G[-1]['say'].split()) < 24): G[-1]['say'] += ' ' + l['say']; G[-1]['parts'].append(l)
    else: G.append({'who': l['who'], 'say': l['say'], 'parts': [l]})
SPK = S.get('speak', {})  # Aussprachehilfe: Untertitel zeigt das Original
spoken = lambda z: re.sub(r'[\wäöüÄÖÜß]+', lambda m: SPK.get(m[0], m[0]), z)
def key(l):
    v = S['voices'][l['who']]
    if S.get('engine') == 'qwen': return hashlib.sha1(json.dumps([l['say'], v, S.get('takes', {}).get(l['say'])]).encode()).hexdigest()[:12]
    return hashlib.sha1(json.dumps([spoken(l['say']), v['voice'], v.get('rate'), v.get('pitch')]).encode()).hexdigest()[:12]
async def speak(l, sem):
    k = key(l); mp3, js = C / f'{k}.mp3', C / f'{k}.json'
    if js.exists() and mp3.stat().st_size: return
    v = S['voices'][l['who']]
    async with sem:
        for n in range(4):
            try:
                words, audio = [], b''
                async for ch in edge_tts.Communicate(spoken(l['say']), v['voice'], rate=v.get('rate', '+0%'), pitch=v.get('pitch', '+0Hz'), boundary='WordBoundary').stream():
                    if ch['type'] == 'audio': audio += ch['data']
                    elif ch['type'] == 'WordBoundary': words.append([ch['text'], ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7])
                mp3.write_bytes(audio); js.write_text(json.dumps(words)); return
            except Exception as e:
                if n == 3: raise
                await asyncio.sleep(2 ** n)
async def all_():
    sem = asyncio.Semaphore(6); await asyncio.gather(*(speak(l, sem) for l in G))
def qwen():  # Stimmen entwerfen, dann alle fehlenden Sätze sprechen (QWEN_PY: Python mit qwen-tts und faster-whisper)
    py = os.environ.get('QWEN_PY', 'uv run -q --python 3.12 --with qwen-tts --with faster-whisper --with soundfile python').split(); tool = str(pathlib.Path(__file__).with_name('qwen_voice.py')); refs = {}
    for w, v in S['voices'].items(): refs[w] = C / ('ref_' + w + '_' + hashlib.sha1(json.dumps(v).encode()).hexdigest()[:8] + '.wav')
    d = [{'text': v['ref'], 'instruct': v['design'], 'seed': v.get('seed', 7), 'out': str(refs[w])} for w, v in S['voices'].items() if not refs[w].exists()]
    s = [{'text': spoken(g['say']), 'check': g['say'], 'ref': str(refs[g['who']]), 'ref_text': S['voices'][g['who']]['ref'], 'seed': S.get('takes', {}).get(g['say'], 7), 'out': str(C / (key(g) + '.wav'))} for g in G if not (C / (key(g) + '.json')).exists()]
    for mode, jobs in (('design', d), ('speak', s)):
        if not jobs: continue
        N = min(int(os.environ.get('QWEN_JOBS', 1)), len(jobs)); ps = []
        for n in range(N):
            f = C / f'_{mode}{n}.json'; f.write_text(json.dumps(jobs[n::N])); ps.append(subprocess.Popen([*py, tool, mode, str(f)], env={**os.environ, 'QWEN_THREADS': str(max(1, (os.cpu_count() or 4) // N))}))
        if any([p.wait() for p in ps]): sys.exit('Stimme fehlgeschlagen')
if S.get('engine') == 'qwen': qwen()
else: asyncio.run(all_())
EXT = 'wav' if S.get('engine') == 'qwen' else 'mp3'; ST = S.get('style', {})

def pcm(p, af):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-af', af, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], check=True, capture_output=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float32) / 32768
def loudness(x):  # gehörte Lautheit (K-Bewertung wie LUFS, 44,1 kHz), Pausen zählen nicht
    y = lfilter([1.5308412300, -2.6509799952, 1.1690790799], [1, -1.6636551132, 0.7125954281], x); y = lfilter([1, -2, 1], [1, -1.9891696736, 0.9891990358], y)
    h = int(.1 * SR); e = np.array([np.mean(y[i:i + h] ** 2) for i in range(0, max(1, len(y) - h), h // 2)]); return 10 * np.log10(np.mean(e[e > e.max() * .03]) + 1e-12)
norm = lambda s: re.sub(r'[^\wäöüß.]', '', s.lower()).strip('.')
t, chunks, lines = 0.0, [], []
segs = []
for g in G:
    k = key(g); x = pcm(C / f'{k}.{EXT}', ('highpass=f=220,lowpass=f=5200' if g['parts'][0].get('phoneVoice') else 'highpass=f=70') + ',acompressor=threshold=-26dB:ratio=' + ('2' if S.get('engine') == 'qwen' else '3') + ':attack=6:release=140:knee=6')
    x *= 0.11 / (np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) + 1e-6)  # Lautstärke je Atemzug, nicht je Satz
    words = json.load(open(C / f'{k}.json')); q = 0; s0 = 0.0
    for n, l in enumerate(g['parts']):
        need = len(l['say'].split()); mine = []
        while q < len(words) and sum(len(w[0].split()) for w in mine) < need: mine.append(words[q]); q += 1
        s1 = len(x) / SR if q >= len(words) else (mine[-1][2] + words[q][1]) / 2
        if q < len(words):  # an der leisesten Stelle zwischen den Sätzen trennen
            c = range(int(mine[-1][2] * SR) - 1500, int(words[q][1] * SR) + 1500, 220); s1 = min(c, key=lambda z: np.sum(x[z - 400:z + 400] ** 2)) / SR
        segs.append((l, x[int(s0 * SR):int(s1 * SR)], [[w, p - s0, e - s0] for w, p, e in mine])); s0 = s1
for l, x, words in segs:
    loud = np.where(np.abs(x) > 0.008)[0]; a = max(0, loud[0] - int(.04 * SR)); b = min(len(x), loud[-1] + int(.12 * SR))
    x = x[a:b].copy(); x[:300] *= np.linspace(0, 1, 300); r = min(len(x), int(.06 * SR)); x[-r:] *= np.linspace(1, 0, r)
    # Pausen im Satz kürzen (Tempo), Wortzeiten mitziehen
    keep = ST.get('pause') and ST['pause'] + .15 * bool(l.get('quiet')) or (0.45 if l.get('quiet') else 0.24); h = int(.01 * SR)
    e = np.array([np.max(np.abs(x[q:q + h])) for q in range(0, len(x), h)]) < 0.008; cuts = []; q = 0
    while q < len(e):
        r = q
        while r < len(e) and e[r]: r += 1
        if r > q and (r - q) * h > (keep + .05) * SR: cuts.append((q * h + int(keep * SR / 2), r * h - int(keep * SR / 2)))
        q = max(r, q + 1)
    mask = np.ones(len(x), bool)
    for c0, c1 in cuts: mask[c0:c1] = False
    def tm(sec):
        p = sec * SR - a; return max(0.0, (p - sum(max(0, min(p, c1) - c0) for c0, c1 in cuts)) / SR)
    f = int(.008 * SR)  # Schnitte in der Stille weich überblenden
    for c0, c1 in cuts: x[c0 - f:c0] *= np.linspace(1, 0, f); x[c1:c1 + f] *= np.linspace(0, 1, f)
    x = x[mask]; x *= 10 ** ((-19 - loudness(x)) / 20)  # jede Zeile gleich laut
    d = len(x) / SR; toks = l['say'].split(); W = []; j = 0
    # geschriebene Wörter (mit Satzzeichen) auf die Wortzeiten legen; die Stimme fasst manche zusammen ("4.800 Euro")
    for w, s0, s1 in words:
        n = len(w.split()); part = toks[j:j + n]; j += n; tot = sum(len(z) for z in part) or 1; c = 0
        if norm(spoken(''.join(part))) != norm(''.join(w.split())): print('  ! Wort passt nicht:', part, w)
        s0, s1 = tm(s0), tm(s1)
        for z in part: W.append([z, s0 + (s1 - s0) * c / tot, s0 + (s1 - s0) * (c + len(z)) / tot]); c += len(z)
    if j != len(toks): print('  ! Wörter übrig:', toks[j:])
    gap = l.get('gap', 0.10)
    lines.append({**l, 't0': t, 't1': t + d, 'end': t + d + gap, 'words': [[w[0], round(t + max(0, w[1]), 3), round(t + w[2], 3)] for w in W]})
    chunks += [x, np.zeros(int(round((t + d + gap) * SR)) - int(round(t * SR)) - len(x), np.float32)]; t += d + gap
v = np.concatenate(chunks); n = int(t * FPS)
hop = SR / FPS; env = [float(np.sqrt(np.mean(v[int(f * hop):int((f + 1) * hop)] ** 2) + 1e-12)) for f in range(n)]
with wave.open(str(OUT / 'voice.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump({'style': ST, 'title': S['title'], 'keys': S['keys'], 'fps': FPS, 'frames': n, 'duration': t, 'env': [round(e, 4) for e in env], 'lines': lines}, open(OUT / 'plan.json', 'w'), ensure_ascii=False)
print(f'{len(L)} Zeilen, {t:.1f} s, {sum(len(l["words"]) for l in lines) / t * 60:.0f} Wörter/min')
