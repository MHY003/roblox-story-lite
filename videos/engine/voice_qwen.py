# Kostenlose Stimme mit Regieanweisung (Qwen3-TTS VoiceDesign, Apache-2.0)
# MODEL=/pfad/zum/modell python ../engine/voice_qwen.py rollen.json voice/take.wav [Anzahl Fassungen]
# rollen.json = {"rollen":{"soldat":"Beschreibung von Stimme und Gefühl", ...}, "zeilen":[["soldat","Satz",Pause danach s], ...]}
# Jede Rolle spricht alle ihre Zeilen am Stück (gleiche Stimme), danach wird an den Satzgrenzen getrennt. Rollen einzeln: ROLLE=soldat
import torch,numpy as np,soundfile as sf,sys,re,json,os,difflib,time,librosa
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
E=os.path.dirname(os.path.abspath(__file__)); J=json.load(open(sys.argv[1])); out=sys.argv[2]; K=int(sys.argv[3]) if len(sys.argv)>3 else 4
Z=eval(re.search(r'^Z=(\{.*\})',open(E+'/voice.py').read(),re.M).group(1)); base=re.sub(r'\.wav$','',out)
def n(t):
    t=t.lower()
    for a,b in sorted(Z.items(),key=lambda z:-len(z[0])): t=t.replace(a,b.lower())
    return re.sub(r'[^a-zäöüß]','',t)
sp=lambda t:' '.join(Z.get(k,k) for k in t.split(' '))
torch.set_num_threads(4); m=None; asr=WhisperModel('small',device='cpu',compute_type='int8')
def hear(w,sr): return [v for s in asr.transcribe(librosa.resample(w.astype(np.float32),orig_sr=sr,target_sr=16000),language='de',word_timestamps=True)[0] for v in s.words]
def leben(w,sr):  # Tonumfang in Halbtönen: Maß für Lebendigkeit
    f,v,_=librosa.pyin(w,fmin=65,fmax=600,sr=sr,frame_length=2048); f=f[v]; return float(np.percentile(12*np.log2(f),92)-np.percentile(12*np.log2(f),8)) if len(f)>20 else 0
for r,desc in J['rollen'].items():
    if os.environ.get('ROLLE',r)!=r: continue
    text=' '.join(sp(z[1]) for z in J['zeilen'] if z[0]==r)
    for k in range(K):
        p=f'{base}-{r}-{k}'
        if os.path.exists(p+'.json') and json.load(open(p+'.json'))['text']==text+desc: continue
        if m is None: m=Qwen3TTSModel.from_pretrained(os.environ['MODEL'],device_map='cpu',dtype=torch.bfloat16)
        torch.manual_seed(100+k); t=time.time(); w,sr=m.generate_voice_design(text=text,language='German',instruct=desc); w=np.asarray(w[0],np.float32); ws=hear(w,sr)
        q=difflib.SequenceMatcher(None,n(text),n(''.join(v.word for v in ws))).ratio(); a=leben(w,sr); sf.write(p+'.wav',w,sr)
        json.dump(dict(text=text+desc,q=q,a=a,w=[[v.word,float(v.start),float(v.end)] for v in ws]),open(p+'.json','w'),ensure_ascii=False)
        print(r,k,'Text',round(q,2),'Umfang',round(a,1),'HT',round(len(w)/sr,1),'s in',round(time.time()-t),'s |',''.join(v.word for v in ws),flush=True)
if 'ROLLE' in os.environ: sys.exit()
cut={}
for r in J['rollen']:
    c=[(json.load(open(f'{base}-{r}-{k}.json')),k) for k in range(K)]; ok=[x for x in c if x[0]['q']>.97] or c
    j,k=J.get('wahl',{}).get(r) is not None and c[J['wahl'][r]] or max(ok,key=lambda x:(x[0]['q']>.97,x[0]['a'])); w,sr=sf.read(f'{base}-{r}-{k}.wav'); print('gewählt',r,k)
    ch=[a+(b-a)*i/len(n(t)) for t,a,b in j['w'] if n(t) for i in range(len(n(t)))]; pos=0; Zs=[z for z in J['zeilen'] if z[0]==r]; st=[]
    for z in Zs: st.append(pos); pos+=len(n(z[1]))
    e=np.array([np.sqrt(np.mean(w[i:i+240]**2)) for i in range(0,len(w),240)]); fs=240/sr
    lim=[0]
    for i in st[1:]:  # leiseste Stelle rund um den Satzanfang
        c0=ch[min(i,len(ch)-1)]; a=int(max(0,c0-.6)/fs); b=int((c0+.12)/fs); s=np.convolve(e,np.ones(6)/6,'same'); lim.append((a+int(np.argmin(s[a:b])))*fs)
    lim.append(len(w)/sr); cut[r]=[]
    for i,z in enumerate(Zs):
        a,b=int(lim[i]*sr),int(lim[i+1]*sr); y=w[a:b].copy(); h=np.where(np.abs(y)>.012)[0]; o=max(0,h[0]-int(.02*sr)); y=y[o:h[-1]+int(.06*sr)]; y[-400:]*=np.linspace(1,0,len(y[-400:]))
        ts=[];k0=st[i]
        for t in z[1].split(' '): ts.append(ch[min(k0,len(ch)-1)]-(a+o)/sr); k0+=len(n(t))
        ts[0]=.02; cut[r].append((y,[max(.02,x) for x in ts]))
T=0;P=[];W=[]
for r,t,p in J['zeilen']:
    y,ts=cut[r].pop(0); y=y*(.12/np.sqrt(np.mean(y[np.abs(y)>.02]**2))); L=len(y)/sr
    W+=[{'text':u,'start':T+a,'end':T+b} for u,a,b in zip(t.split(' '),ts,ts[1:]+[L-.04])]; P+=[y,np.zeros(int(p*sr))]; T+=L+int(p*sr)/sr
x=np.concatenate(P); sf.write(base+'.wav',librosa.resample(x/np.abs(x).max()*.95,orig_sr=sr,target_sr=44100),44100); json.dump(W,open(base+'.words.json','w'),ensure_ascii=False); print(round(T,2),'s')
