# Wortzeiten einer durchgehenden Aufnahme bestimmen: DTW gegen die edge-tts-Referenz aus voice.py (NN.wav + timings.json)
# python ../engine/align.py aufnahme.wav [tempo]   -> voice/words.json, voice/full_src.wav
import json,subprocess,sys,wave,numpy as np,re
from numba import njit
src,tempo=sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else 1.
S=json.loads(subprocess.run(['node','-e','import(process.cwd()+"/script.mjs").then(m=>console.log(JSON.stringify(m.default)))'],capture_output=True,text=True,check=True).stdout)
SR=16000; H=160
def load(p,f=''):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,*(['-af',f] if f else []),'-ar',str(SR),'-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.int16)/32768
subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-af',f'atempo={tempo}','-ar','44100','-ac','1','voice/full_src.wav'],check=True)
ref=json.load(open('voice/ref.json')); parts=[];rw=[];t=0
for i,r in enumerate(ref):
    x=load(f'voice/{i+1:02d}.wav'); parts+= [x,np.zeros(int(.3*SR))]; rw.append([t+v for v in r['w']]+[t+r['d']-.08]); t+=(len(x)+int(.3*SR))/SR
A=np.concatenate(parts); B=load('voice/full_src.wav')
def mel(n=26,N=512):
    f=lambda h:700*(10**(h/2595)-1); m=lambda z:2595*np.log10(1+z/700)
    p=np.floor((N+1)*f(np.linspace(m(80),m(7000),n+2))/SR).astype(int); F=np.zeros((n,N//2+1))
    for k in range(n):
        F[k,p[k]:p[k+1]]=np.linspace(0,1,p[k+1]-p[k],endpoint=False); F[k,p[k+1]:p[k+2]]=np.linspace(1,0,p[k+2]-p[k+1],endpoint=False)
    return F
MF=mel(); D=np.cos(np.pi/26*(np.arange(26)+.5)[None]*np.arange(14)[:,None])
def feat(x):
    x=np.append(x[0],x[1:]-.97*x[:-1]); n=1+(len(x)-400)//H; fr=np.stack([x[i*H:i*H+400] for i in range(n)])*np.hamming(400)
    E=np.log(np.abs(np.fft.rfft(fr,512))**2@MF.T+1e-7); c=E@D.T; e=c[:,:1]; c=(c-c.mean(0))/(c.std(0)+1e-6); c[:,0]*=2
    d=np.gradient(c,axis=0); return np.hstack([c,d*1.5])
a,b=feat(A),feat(B)
@njit
def dtw(a,b):
    n,m=len(a),len(b); C=np.full((n+1,m+1),1e18); C[0,0]=0; P=np.zeros((n+1,m+1),np.int8)
    for i in range(1,n+1):
        c=int(i*m/n); 
        for j in range(max(1,c-900),min(m,c+900)+1):
            s=0.
            for k in range(a.shape[1]): s+=(a[i-1,k]-b[j-1,k])**2
            s=s**.5; x=(C[i-1,j-1]+s*1.4,C[i-1,j]+s,C[i,j-1]+s); q=0
            if x[1]<x[q]: q=1
            if x[2]<x[q]: q=2
            C[i,j]=x[q];P[i,j]=q
    i,j=n,m; mp=np.zeros(n)
    while i>0 and j>0:
        mp[i-1]=j-1; q=P[i,j]
        if q!=2:i-=1
        if q!=1:j-=1
    return mp,C[n,m]/(n+m)
mp,cost=dtw(a,b); at=lambda t:mp[min(len(mp)-1,max(0,int(t*100)))]/100
e=np.array([np.sqrt(np.mean(B[i*H:i*H+400]**2)) for i in range(len(b))]); db=20*np.log10(e/e.max()+1e-6)
# Stille-Abschnitte; Satzanfänge auf das Ende der nächstliegenden Pause einrasten
q=db<-38; sil=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=9: sil.append((i/100,j/100))
        i=j
    i+=1
out=[]
for i,s in enumerate(S):
    tk=s['text'].split(' '); ts=[at(v) for v in rw[i]]
    c=min(sil,key=lambda z:abs(z[1]-ts[0])); snap=abs(c[1]-ts[0])<.7
    print(i+1,f'{ts[0]:.2f}',f'-> {c[1]:.2f} (Pause {c[1]-c[0]:.2f})' if snap else 'KEINE PAUSE',' '.join(f'{x}@{y:.2f}' for x,y in zip(tk,ts)))
    if snap: ts[0]=c[1]
    for k in range(1,len(ts)): ts[k]=max(ts[k],ts[k-1]+.06)
    out+= [{'text':x,'start':float(ts[k]),'end':float(ts[k+1])} for k,x in enumerate(tk)]
json.dump(out,open('voice/words.json','w')); print('DTW-Kosten',round(cost,3),'Länge',round(len(B)/SR,2))
