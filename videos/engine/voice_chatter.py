# Kostenlose Stimme mit Ausdruck (Chatterbox, Vorlagen: Thorsten-Voice CC0)
# python ../engine/voice_chatter.py regie.json take.wav [tempo 1.09] [tonhöhe 1.07]   -> take.wav + take.words.json
# regie.json = [[text, "amuesiert"|"ueberrascht", ausdruck 0-1, cfg (kleiner = ruhiger), pause danach s], ...]
import torch,hashlib,pickle,numpy as np,soundfile as sf,sys,re,json,os,subprocess,difflib
_l=torch.load
torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from faster_whisper import WhisperModel
E=os.path.dirname(os.path.abspath(__file__)); src,out=sys.argv[1:3]; TE,PI=[float(x) for x in (sys.argv[3:5]+['1.09','1.07'][len(sys.argv)-3:])]
Z=eval(re.search(r'^Z=(\{.*\})',open(E+'/voice.py').read(),re.M).group(1)); R=json.load(open(src)); base=re.sub(r'\.wav$','',out)
def n(t):
    t=t.lower()
    for a,b in sorted(Z.items(),key=lambda z:-len(z[0])): t=t.replace(a,b.lower())
    return re.sub(r'[^a-zäöüß]','',t)
torch.manual_seed(5); m=C.from_pretrained(device='cpu'); asr=WhisperModel('small',device='cpu',compute_type='int8'); parts=[];W=[];T=0;cur=None
for t,ref,x,c,p in R:
    if ref!=cur: m.prepare_conditionals(f'{E}/stimmen/thorsten-{ref}.flac',exaggeration=x); cur=ref
    toks=t.split(' '); say=[Z.get(k,k) for k in toks]; best=(-1,)
    cf='voice/cache-'+hashlib.md5(repr((t,ref,x,c)).encode()).hexdigest()[:10]+'.pkl'   # gute Sätze wiederverwenden
    if os.path.exists(cf): best=pickle.load(open(cf,'rb'))
    for _ in range(0 if best[0]>.995 else 5):
        w=m.generate(' '.join(say),language_id='de',exaggeration=x,cfg_weight=c).squeeze().numpy(); sf.write(base+'.tmp.wav',w,m.sr)
        ws=[v for s in asr.transcribe(base+'.tmp.wav',language='de',word_timestamps=True)[0] for v in s.words]
        q=difflib.SequenceMatcher(None,n(' '.join(say)),n(''.join(v.word for v in ws))).ratio()
        if q>best[0]: best=(q,w,ws)
        if q>.995: pickle.dump(best,open(cf,'wb')); break
    q,w,ws=best; e=np.where(np.abs(w)>.012)[0]; a=max(0,e[0]-480); w=w[a:e[-1]+1900].copy(); w[-900:]*=np.linspace(1,0,900)
    print('ok' if q>.995 else 'PRÜFEN',round(q,2),round(len(w)/m.sr,2),''.join(v.word for v in ws),flush=True)
    ch=[v.start+(v.end-v.start)*j/len(n(v.word)) for v in ws if n(v.word) for j in range(len(n(v.word)))]
    k=0; ts=[]
    for s in say: ts.append(max(0,ch[min(k,len(ch)-1)]-a/m.sr)); k+=len(n(s))
    ts[0]=0.02; L=len(w)/m.sr
    W+=[{'text':u,'start':(T+b)/TE,'end':(T+f)/TE} for u,b,f in zip(toks,ts,ts[1:]+[L-.05])]
    parts+=[w,np.zeros(int(p*m.sr))]; T+=L+int(p*m.sr)/m.sr
sf.write(base+'.tmp.wav',np.concatenate(parts),m.sr); json.dump(W,open(base+'.words.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-v','error','-y','-i',base+'.tmp.wav','-af',f'aresample=44100,rubberband=tempo={TE}:pitch={PI}:pitchq=quality',out],check=True); os.remove(base+'.tmp.wav'); print(round(T/TE,2),'s')
