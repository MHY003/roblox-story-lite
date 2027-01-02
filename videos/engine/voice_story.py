# Kostenlose Erzählerstimme für ganze Videos (Qwen3-TTS Base, Apache-2.0), immer gleiche Stimme aus stimmen/erzaehler.flac
# Im Videoordner: MODEL=/pfad/zu/Qwen3-TTS-12Hz-1.7B-Base python ../engine/voice_story.py [Fassungen]  -> voice/story.wav + voice/story.words.json
# Das Skript wird in Abschnitten (2-3 Sätze) im Stapel gesprochen, per Spracherkennung geprüft, die beste Fassung gewinnt.
import torch,numpy as np,soundfile as sf,sys,re,json,os,difflib,time,librosa,subprocess
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
E=os.path.dirname(os.path.abspath(__file__)); K=int(sys.argv[1]) if len(sys.argv)>1 else 3
S=[s['text'] for s in json.loads(subprocess.run(['node','-e','import(process.cwd()+"/script.mjs").then(m=>console.log(JSON.stringify(m.default)))'],capture_output=True,text=True,check=True).stdout)]
Z=eval(re.search(r'^Z=(\{.*\})',open(E+'/voice.py').read(),re.M).group(1))
def n(t):
    t=t.lower()
    for a,b in sorted(Z.items(),key=lambda z:-len(z[0])): t=t.replace(a.lower(),b.lower())
    return re.sub(r'[^a-zäöüß]','',t)
sp=lambda t:re.sub(r'\d+',lambda m:Z.get(m[0],m[0]),' '.join(Z.get(k,k) for k in t.split(' ')))
G=[];c=[]
for s in S:
    c.append(s)
    if len(' '.join(c))>=85: G.append(c); c=[]
if c: G.append(c)
json.dump(G,open('voice/story-gruppen.json','w'),ensure_ascii=False)
os.makedirs('voice/st',exist_ok=True); torch.set_num_threads(4); key=lambda g,k:f'voice/st/{g}-{k}'
todo=[(g,k) for k in range(K) for g in range(len(G)) if not (os.path.exists(key(g,k)+'.txt') and open(key(g,k)+'.txt').read()==' '.join(G[g]))]
if todo:
    m=Qwen3TTSModel.from_pretrained(os.environ['MODEL'],device_map='cpu',dtype=torch.bfloat16 if re.search('avx512_bf16|amx_bf16',open('/proc/cpuinfo').read()) else torch.float32)   # ohne bf16-Befehle ist bfloat16 zigfach langsamer
    ref=m.create_voice_clone_prompt(ref_audio=E+'/stimmen/erzaehler.flac',ref_text=open(E+'/stimmen/erzaehler.txt').read().strip())
    ST=int(os.environ.get('STAPEL',9))   # ohne bf16 braucht es doppelt so viel Speicher: STAPEL=3
    for i in range(0,len(todo),ST):
        b=todo[i:i+ST]; torch.manual_seed(int(os.environ.get("SAAT",40))+b[0][1]*7+i); t=time.time()
        ws,sr=m.generate_voice_clone(text=[' '.join(map(sp,G[g])) for g,k in b],language=['German']*len(b),voice_clone_prompt=ref*len(b),max_new_tokens=260)
        for (g,k),w in zip(b,ws): sf.write(key(g,k)+'.wav',np.asarray(w,np.float32),sr); open(key(g,k)+'.txt','w').write(' '.join(G[g]))
        print('Stapel',i,round(time.time()-t),'s',flush=True)
    del m
asr=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
class Wort:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def hoer(y):  # Wortteile ohne Leerzeichen davor (z. B. "19"+"47") gehören zum vorigen Wort
    o=[]
    for s in asr.transcribe(y,language='de',word_timestamps=True)[0]:
        for v in s.words:
            if o and not v.word.startswith(' '): o[-1].word+=v.word; o[-1].end=v.end
            else: o.append(Wort(v.word,v.start,v.end))
    return o
def kurz(w,sr,mx=.42):  # zu lange Pausen kürzen, Ränder abschneiden
    f=int(.01*sr); e=np.array([np.abs(w[i:i+f]).max() for i in range(0,len(w)-f,f)])>.012; ix=np.where(e)[0]; e=e[ix[0]:ix[-1]+5]; w=w[ix[0]*f:]; o=[];r=0
    for i,v in enumerate(e):
        r=0 if v else r+1
        if r<=mx*100: o.append(w[i*f:i*f+f])
    return np.concatenate(o)
T=.0;P=[];W=[]
for g,ss in enumerate(G):
    B=[]
    for k in range(K):
        w,sr=sf.read(key(g,k)+'.wav')
        if np.abs(w).max()<.05 or len(w)<sr: B.append((False,-1.,k,w,[],0)); print(g,k,'stumm, übersprungen'); continue
        w=kurz(w,sr); y=librosa.resample(w,orig_sr=sr,target_sr=16000).astype(np.float32)
        ws=hoer(y); q=difflib.SequenceMatcher(None,n(' '.join(ss)),n(''.join(v.word for v in ws))).ratio()
        f,v,_=librosa.pyin(y,fmin=65,fmax=500,sr=16000); h=12*np.log2(f[v]); a=float(np.percentile(h,92)-np.percentile(h,8)); B.append((q>.98,q if q<=.98 else a,k,w,ws,round(float(np.median(f[v])))))
        print(g,k,'Text',round(q,3),'Umfang',round(a,1),'Ton',B[-1][5],'Hz',round(len(w)/sr,1),'s',''if q>.98 else '| PRÜFEN: '+''.join(v.word for v in ws),flush=True)
    wahl=json.load(open('voice/wahl.json')).get(str(g)) if os.path.exists('voice/wahl.json') else None
    ok,_,k,w,ws,_=B[wahl] if wahl is not None else max(B,key=lambda b:b[:2]); print('  gewählt',g,k,flush=True)
    ch=[v.start+(v.end-v.start)*i/len(n(v.word)) for v in ws if n(v.word) for i in range(len(n(v.word)))]; full=n(' '.join(ss)); hr=''.join(n(v.word) for v in ws); mp={}
    for a,b,l in difflib.SequenceMatcher(None,full,hr,autojunk=False).get_matching_blocks():
        for i in range(l): mp[a+i]=ch[b+i]
    pos=0;ts=[]
    for t in ' '.join(ss).split(' '): ts.append(next((mp[i] for i in range(pos,len(full)) if i in mp),len(w)/sr-.1)); pos+=len(n(t))
    f=int(.01*sr); e=np.array([np.abs(w[i:i+f]).max() for i in range(0,len(w)-f,f)])<.02; st=[];b=None
    for i,v in enumerate(list(e)+[False]):  # Pausen ab 0,1 s
        if v and b is None: b=i
        if not v and b is not None: st+=[(b/100,i/100)] if i-b>=10 else []; b=None
    for i in range(1,len(ts)):  # Wortanfang hinter die Pause setzen
        nx=ts[i+1] if i+1<len(ts) else len(w)/sr
        for a,b in st:
            if ts[i]-.05<=a<=ts[i]+.2 and b<nx-.03 or a<=ts[i]<b<nx-.03: ts[i]=b-.02
    L=len(w)/sr; w=w*(.12/np.sqrt(np.mean(w[np.abs(w)>.02]**2))); w[-300:]*=np.linspace(1,0,300)
    W+=[{'text':t,'start':T+a,'end':T+max(a+.05,min(b-.03,a+.09*len(t)+.12))} for t,a,b in zip(' '.join(ss).split(' '),ts,ts[1:]+[L])]
    p=.34; P+=[w,np.zeros(int(p*sr))]; T+=L+int(p*sr)/sr
x=np.concatenate(P); sf.write('voice/story.wav',librosa.resample(x/np.abs(x).max()*.95,orig_sr=sr,target_sr=44100),44100); json.dump(W,open('voice/story.words.json','w'),ensure_ascii=False); print(round(T,2),'s gesamt')
