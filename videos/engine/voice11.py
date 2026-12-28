# Durchgehende ElevenLabs-Aufnahme übernehmen: python ../engine/voice11.py aufnahme.mp3 woerter.json
# woerter.json = [{text,start,end}]. Szenengrenzen liegen in den Sprechpausen, der Ton wird nicht zerschnitten.
import json,re,subprocess,sys
mp3,wj=sys.argv[1:3]
S=json.loads(subprocess.run(['node','-e','import(process.cwd()+"/script.mjs").then(m=>console.log(JSON.stringify(m.default)))'],capture_output=True,text=True,check=True).stdout)
W=[];tag=False
for w in json.load(open(wj)):
    t=w['text']
    if t.startswith('['): tag=True
    if not tag: W.append(w)
    if t.endswith(']'): tag=False
n=lambda x:re.sub(r'[^0-9a-zäöüß]','',x.lower())
toks=[(i,t) for i,s in enumerate(S) for t in s['text'].split(' ')]
assert len(toks)==len(W),(len(toks),len(W))
for (i,t),w in zip(toks,W): assert n(t)==n(w['text']),(i+1,t,w['text'])
lead=max(0,W[0]['start']-.06); first=[]; k=0
for s in S: first.append(k); k+=len(s['text'].split(' '))
cut=[lead]+[max(W[f-1]['end'],W[f]['start']-.12) for f in first[1:]]+[W[-1]['end']+.1]
out=[]
for i,s in enumerate(S):
    c=len(s['text'].split(' ')); out.append({'d':round(cut[i+1]-cut[i],3),'w':[round(max(0,w['start']-cut[i]),3) for w in W[first[i]:first[i]+c]]})
json.dump(out,open('voice/timings.json','w'))
subprocess.run(['ffmpeg','-y','-v','error','-i',mp3,'-ss',str(lead),'-t',str(cut[-1]-lead+.3),'-af','highpass=f=70','-ar','44100','-ac','1','voice/full.wav'],check=True)
print('Sprache',round(cut[-1]-lead,2),'s'); print(' '.join(f'{i+1}:{o["d"]}' for i,o in enumerate(out)))
