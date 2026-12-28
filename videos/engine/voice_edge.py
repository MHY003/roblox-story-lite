# Kostenlose Stimme mit Regie (edge-tts): python ../engine/voice_edge.py regie.json take.wav [staerke]
# regie.json = [[text, tempo %, tonhöhe Hz, lautstärke %, pause danach s], ...]; staerke skaliert Tempo/Tonhöhe/Lautstärke
# Schreibt take.wav + take.words.json ([{text,start,end}]) – passend für voice11.py
import asyncio,json,os,re,subprocess,sys,numpy as np,wave,edge_tts,edge_tts.communicate as _c
if os.environ.get('SSL_CERT_FILE') and hasattr(_c,'_SSL_CTX'): _c._SSL_CTX.load_verify_locations(os.environ['SSL_CERT_FILE'])
VOICE=os.environ.get('VOICE','de-AT-JonasNeural'); SR=44100
Z=eval(re.search(r'^Z=(\{.*\})',open(os.path.join(os.path.dirname(__file__),'voice.py')).read(),re.M).group(1))
n=lambda x:re.sub(r'[^0-9a-zäöüß]','',x.lower())
src,out=sys.argv[1:3]; K=float(sys.argv[3]) if len(sys.argv)>3 else 1
R=json.load(open(src))
async def seg(t,r,p,v):
    toks=t.split(' '); say=[Z.get(x,x) for x in toks]; W=[]; a=b''
    f=lambda x,u:f'{round(x*K):+d}{u}'
    async for c in edge_tts.Communicate(' '.join(say),VOICE,rate=f(r,'%'),pitch=f(p,'Hz'),volume=f(v,'%'),boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY') or None).stream():
        if c['type']=='audio': a+=c['data']
        elif c['type']=='WordBoundary': W.append((c['text'],c['offset']/1e7,c['duration']/1e7))
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-ar',str(SR),'-ac','1','-f','s16le','-'],input=a,capture_output=True,check=True).stdout,np.int16)/32768
    # am hörbaren Anfang/Ende schneiden, Ausklang stehen lassen
    e=np.array([np.abs(x[i:i+441]).max() for i in range(0,len(x),441)]); h=np.where(e>.008)[0]
    a0=max(0,h[0]*441-int(.02*SR)); a1=min(len(x),(h[-1]+1)*441+int(.06*SR)); x=x[a0:a1].copy()
    k=int(.012*SR); x[:k]*=np.linspace(0,1,k); k=int(.05*SR); x[-k:]*=np.linspace(1,0,k)
    ch=[s+d*j/len(n(w)) for w,s,d in W for j in range(len(n(w)))]
    q=0; ts=[]
    for y in say: ts.append(max(0,ch[min(q,len(ch)-1)]-a0/SR)); q+=len(n(y))
    if q!=len(ch): print('ZEITEN PRÜFEN',t)
    return x,toks,ts
async def main():
    res=await asyncio.gather(*[seg(t,r,p,v) for t,r,p,v,_ in R]); T=0; parts=[]; words=[]
    for (x,toks,ts),(*_,pause) in zip(res,R):
        L=len(x)/SR; en=ts[1:]+[L-.05]
        words+=[{'text':w,'start':round(T+a,3),'end':round(T+b,3)} for w,a,b in zip(toks,ts,en)]
        parts+=[x,np.zeros(int(pause*SR))]; T+=(len(x)+int(pause*SR))/SR
    y=np.concatenate(parts); y*=.89/np.abs(y).max()
    with wave.open(out,'wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((y*32767).astype(np.int16).tobytes())
    json.dump(words,open(re.sub(r'\.wav$','',out)+'.words.json','w'),ensure_ascii=False); print(out,round(T,2),'s')
asyncio.run(main())
