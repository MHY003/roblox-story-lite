# mix.py — Musik und Ton für ein 2D-Dialogvideo, komplett im Code erzeugt.
#   uv run -q --with numpy --with scipy python toon/mix.py <story-dir>
# Die Spannung ("tension" 0-4) je Zeile steuert die Musik; "quiet" nimmt sie vor einer Wendung raus.
# Es gelten die Tonregeln aus SKILL.md: kein Ton auf Schnitten oder Text, nichts Knallendes, alles weich ein- und ausgeblendet.
import json, pathlib, subprocess, sys, wave
import numpy as np
from scipy.ndimage import uniform_filter1d
SR = 44100; D = pathlib.Path(sys.argv[1]); O = D / 'out'
P = json.load(open(O / 'plan.json')); L = P['lines']; N = int(P['duration'] * SR)
with wave.open(str(O / 'voice.wav')) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
v = np.pad(v, (0, max(0, N - len(v))))[:N]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def note(m, d, kind, vel):
    t = np.arange(int(d * SR)) / SR; f = hz(m); s = lambda k: np.sin(2 * np.pi * f * k * t)
    if kind == 'pad': x = (s(1) + .4 * s(2.003) + .25 * s(.5)); a, r = .5, .9
    elif kind == 'pulse': x = (s(1) + .3 * s(2)) * np.exp(-t * 7); a, r = .012, .05
    elif kind == 'pluck': x = (s(1) + .3 * s(2) + .08 * s(3)) * np.exp(-t * 6); a, r = .008, .05
    elif kind == 'bell': x = (s(1) + .35 * s(2.76) * np.exp(-t * 5)) * np.exp(-t * 3); a, r = .008, .15
    elif kind == 'boom': x = np.sin(2 * np.pi * np.cumsum(42 + 34 * np.exp(-t * 7)) / SR) * np.exp(-t * 2.6); a, r = .03, .3
    e = np.ones(len(t)); na, nr = int(a * SR), int(r * SR); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return x * e * vel
def put(b, x, at):
    i = int(at * SR)
    if i < len(b): x = x[:len(b) - i]; b[i:i + len(x)] += x
T, tens = [], 1
for l in L: tens = l.get('tension', tens); T.append(tens)
def at(t):
    i = max(i for i, l in enumerate(L) if l['t0'] <= t + 1e-6); return T[i], L[i].get('quiet', False)
m = np.zeros(N + SR * 6); calm = (P.get('style') or {}).get('calm'); beat = 60 / (72 if calm else 104); prog = [(50, 53, 57), (46, 50, 53), (43, 46, 50), (45, 49, 52)]; maj = [(53, 57, 60), (48, 52, 55)]
for b in range(int(P['duration'] / (4 * beat)) + 1):
    t0 = b * 4 * beat; k, _ = at(t0); ch = maj[b % 2] if k == 0 else prog[b % 4]
    for n in ch: put(m, note(n, 4 * beat + .8, 'pad', .10), t0)
    for q in range(8):
        t = t0 + q * beat / 2
        if t >= P['duration']: break
        k, quiet = at(t)
        if quiet: continue
        ch = maj[b % 2] if k == 0 else prog[b % 4]
        put(m, note(ch[[0, 1, 2, 1][q % 4]] + 12, 1.1 if calm else .5, 'bell' if calm else 'pluck', .07 if calm else .10 + .015 * k), t)
        if calm and q in (0, 5): put(m, note(ch[[2, 1][q > 0]] + 24, 1.6, 'bell', .05), t)
        if k >= (3 if calm else 2): put(m, note(ch[0] - 12, .4, 'pulse', .20 + .04 * k), t)
        if k >= 3 and not calm: put(m, note(ch[[2, 0, 1, 2][q % 4]] + 24, .4, 'pluck', .06), t + beat / 4)
        if k >= 4 and q % 4 in (0, 1): put(m, note(33, .5, 'pulse', .5), t)
        if k == 0: put(m, note(ch[q % 3] + 24, .8, 'bell', .08), t)
fx = np.zeros(len(m))
for i, l in enumerate(L):
    if l.get('quiet') and not (i and L[i - 1].get('quiet')) and not l.get('phoneVoice'): put(fx, note(33, 1.6, 'boom', .16), l['t0'])
    if l.get('phoneVoice'):  # sanftes Klingeln vor dem Anruf
        for r in range(4): put(fx, note(81 + 5 * (r % 2), .5, 'bell', .07), l['t0'] - .52 + r * .13)
m, fx = m[:N], fx[:N]
ohne = (P.get('style') or {}).get('musik') is False
if ohne:  # nur Stimmen: keine Musik, keine Effekte; ein kaum hörbares Raumrauschen, damit Pausen nicht wie Aussetzer wirken
    r = uniform_filter1d(np.random.default_rng(1).standard_normal(N), 60); m = r / np.std(r); fx = np.zeros(N)
duck = 1 - .3 * np.clip(uniform_filter1d(np.abs(v), int(1.2 * SR)) / .04, 0, 1)  # träge, damit die Musik nicht pumpt
m = m * 10 ** (-66 / 20) if ohne else m / np.max(np.abs(m)) * .17 * duck; end = np.ones(N); end[-int(.5 * SR):] = np.linspace(1, 0, int(.5 * SR)); mix = (v + (m + fx) * 1) * end
raw = O / '_raw.wav'
with wave.open(str(raw), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
# EINE feste Verstärkung fürs ganze Video (-14 LUFS); die dynamische loudnorm-Regelung macht Zeilen verschieden laut
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(raw), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
gain = -14 - float(r.rsplit('I:', 1)[1].split('LUFS')[0])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(raw), '-af', f'volume={gain:.2f}dB,alimiter=limit=0.84:attack=4:release=80:level=0', '-ar', str(SR), '-ac', '2', str(O / 'mix.wav')], check=True); raw.unlink()
va = np.sqrt(np.mean(v[np.abs(v) > .02] ** 2)); print(f'mix.wav  Stimme/{"Raumrauschen (ohne Musik)" if ohne else "Musik"} {20 * np.log10(va / np.sqrt(np.mean(m ** 2))):.0f} dB')
