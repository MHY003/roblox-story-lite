# qwen_voice.py — gefühlvolle Stimmen mit Qwen3-TTS (Apache 2.0, läuft lokal auf der CPU). Wird von voice.py aufgerufen.
#   python toon/qwen_voice.py design <jobs.json>   Stimme nach Beschreibung entwerfen (eine Referenz je Figur)
#   python toon/qwen_voice.py speak  <jobs.json>   Sätze mit dieser Referenz sprechen
# Jeder Satz wird mit Whisper zurückgelesen: falsch gesprochen -> neuer Versuch; die Wortzeiten kommen auch daher.
import difflib, json, os, pathlib, re, sys, time
import numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
mode, J = sys.argv[1], json.load(open(sys.argv[2]))
if os.environ.get('QWEN_THREADS'): torch.set_num_threads(int(os.environ['QWEN_THREADS']))
cpu = open('/proc/cpuinfo').read() if os.path.exists('/proc/cpuinfo') else ''
dt = torch.bfloat16 if 'avx512_bf16' in cpu or 'amx_bf16' in cpu else torch.float32
W = WhisperModel('small', compute_type='int8', cpu_threads=4)
n_ = lambda s: re.sub(r'[^\wäöüß]', '', s.lower())
def check(x, sr, text):
    y = np.interp(np.arange(0, len(x), sr / 16000), np.arange(len(x)), x).astype(np.float32)
    ws = [w for s in W.transcribe(y, language='de', beam_size=2, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
    toks = text.split(); A = [n_(t) for t in toks]; B = [n_(w.word) for w in ws]
    score = difflib.SequenceMatcher(None, ''.join(A), ''.join(B)).ratio(); T = [None] * len(toks)
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == 'insert' or a0 == a1: continue
        if op == 'equal':
            for k in range(a1 - a0): T[a0 + k] = [ws[b0 + k].start, ws[b0 + k].end]
        elif op == 'replace':  # anders geschrieben: Zeitraum nach Wortlänge aufteilen
            s, e = ws[b0].start, ws[b1 - 1].end; L = [max(1, len(z)) for z in A[a0:a1]]; c = 0
            for k, l in enumerate(L): T[a0 + k] = [s + (e - s) * c / sum(L), s + (e - s) * (c + l) / sum(L)]; c += l
    for i, v in enumerate(T):
        if v is None: p = T[i - 1][1] if i else 0.0; q = next((z[0] for z in T[i + 1:] if z), len(x) / sr); T[i] = [p, max(p + .05, q)]
    return score, [[t, *map(float, v)] for t, v in zip(toks, T)], ' '.join(w.word.strip() for w in ws)
size = '1.7B-VoiceDesign' if mode == 'design' else '1.7B-Base'
from huggingface_hub import snapshot_download
try: path = snapshot_download(f'Qwen/Qwen3-TTS-12Hz-{size}', local_files_only=True)  # schon geladen: ohne Netz
except Exception: path = snapshot_download(f'Qwen/Qwen3-TTS-12Hz-{size}')
m = Qwen3TTSModel.from_pretrained(path, device_map='cpu', dtype=dt); prompts = {}
for j in J:
    best = None
    for n in range(j.get('tries', 2)):
        torch.manual_seed(j.get('seed', 7) + n * 101); t = time.time(); cap = int(len(j['text'].split()) * 9 + 50)
        if mode == 'design': w, sr = m.generate_voice_design(text=j['text'], language='German', instruct=j['instruct'], max_new_tokens=cap)
        else:
            if j['ref'] not in prompts: prompts[j['ref']] = m.create_voice_clone_prompt(ref_audio=j['ref'], ref_text=j['ref_text'])
            w, sr = m.generate_voice_clone(text=j['text'], language='German', voice_clone_prompt=prompts[j['ref']], max_new_tokens=cap)
        x = np.asarray(w[0], np.float32); score, words, heard = check(x, sr, j.get('check', j['text']))
        print(f"{pathlib.Path(j['out']).stem[:14]} v{n + 1} {len(x) / sr:.1f}s in {time.time() - t:.0f}s  Treffer {score:.2f} | {heard}", flush=True)
        if best is None or score > best[0]: best = (score, x, words)
        if score > .93: break
    sf.write(j['out'], best[1], sr); json.dump(best[2], open(os.path.splitext(j['out'])[0] + '.json', 'w'))
