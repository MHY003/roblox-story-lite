# 3D-Bilder (roh/f/*.jpg, 24/s) + Untertitel, Versuchszähler, Stempel, Folgen-Knopf, Ton -> mp4.  python ../engine/fertig3d.py szenenliste.json name.mp4 | bild t...
import json,sys,os,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Process
import film as A; from film import lege,W,H,FT
J=json.load(open('overlay.json')); P=json.load(open('roh/plan.json')); F=P.get('F',24); D,SCH,WO=P['D'],P['SCH'],P['W']
cap=[]
for s in WO:
    g=[]
    for x,a in s:
        if g and len(g)<2 and len(g[0][0]+x)<11 and (g[-1][0][-1] not in '.,!?:' or g[-1][0]=='St.'): g.append((x,a))
        else:
            if g: cap.append(g)
            g=[(x,a)]
    cap.append(g)
cap=[(g[0][1]-.04,' '.join(x for x,_ in g)) for g in cap]; cap=[(a,b,x) for (a,x),b in zip(cap,[c[0] for c in cap[1:]]+[D])]
VS=[(WO[i-1][0][1]-.05,x) for i,x in J.get('versuche',[])]; UE=[WO[i-1][j][1]+.12 for i,j in J.get('ueberlebt',[])]; FA=[(WO[a-1][b][1]-.05,WO[c-1][e][1]+.1,x,k) for (a,b),(c,e),x,k in J.get('fragen',[])]   # offene Frage: von, gelöst ab, Text, Art (0 bleibt offen, 1 gelöst, 2 nein); ENDE=WO[min(len(WO),J.get('ende',13))-1][0][1]-.1
SE=[(max(0,WO[a-1][b][1]-.05),WO[c-1][d][1],x) for (a,b),(c,d),x in J.get('serie',[])]
FO=[s['t'] for s in SCH if s['n'] in J['folgen']]; C={}; FREI=[(s['t'],s['e']) for s in SCH if s['n'] in J.get('frei',[])]
def bild_(k,fn):
    if k not in C: C[k]=np.array(fn()).astype(np.float32)[...,[2,1,0,3]]
    return C[k]
def pille(t):
    f=ImageFont.truetype(FT,78); w=int(f.getlength(t))+110; im=Image.new('RGBA',(w+20,150),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((10,18,w+10,142),40,fill=(0,0,0,120)); d.rounded_rectangle((10,8,w+10,132),40,fill=(214,38,38,255),outline=(255,255,255,255),width=7); d.text((w/2+10,69),t,font=f,anchor='mm',fill=(255,255,255,255)); return im
def frage(t,k):   # Schild mit offener Frage, k: 0 offen, 1 gelöst, 2 nein
    g=62
    while ImageFont.truetype(FT,g).getlength(t)>790: g-=2
    f=ImageFont.truetype(FT,g); w=int(f.getlength(t))+190; im=Image.new('RGBA',(w+20,160),(0,0,0,0)); d=ImageDraw.Draw(im); c=[(24,24,32,235),(30,132,58,245),(196,34,34,245)][k]; q=[(255,206,46,255),(255,255,255,255),(255,255,255,255)][k]
    d.rounded_rectangle((10,20,w+10,150),65,fill=(0,0,0,110)); d.rounded_rectangle((10,8,w+10,138),65,fill=c,outline=(255,255,255,255),width=6); d.ellipse((26,24,124,122),fill=q); d.text((144,74),t,font=f,anchor='lm',fill=(255,255,255,255))
    if k==0: d.text((75,74),'?',font=ImageFont.truetype(FT,78),anchor='mm',fill=(24,24,32,255))
    if k==1: d.line([(50,74),(69,95),(101,52)],fill=c,width=15,joint='curve')
    if k==2: [d.line(z,fill=c,width=15) for z in([(55,53),(95,93)],[(95,53),(55,93)])]
    return im
def serie(t):
    f=ImageFont.truetype(FT,66); w=int(f.getlength(t))+100; im=Image.new('RGBA',(w+20,150),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((10,18,w+10,142),34,fill=(0,0,0,120)); d.rounded_rectangle((10,8,w+10,132),34,fill=(255,206,46,255),outline=(24,20,40,255),width=8); d.text((w/2+10,70),t,font=f,anchor='mm',fill=(24,20,40,255)); return im
def punkte(n,neu):
    im=Image.new('RGBA',(620,100),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in range(7):
        x=55+i*85; an=i<n; d.ellipse((x-31,19,x+31,81),fill=(46,160,67,255) if an else (20,20,24,170),outline=(255,255,255,255),width=5)
        if an: d.line([(x-14,51),(x-4,62),(x+15,38)],fill=(255,255,255,255),width=9,joint='curve')
        else: d.text((x,50),str(i+1),font=ImageFont.truetype(FT,34),anchor='mm',fill=(255,255,255,255))
    return im
def stempel():
    f=ImageFont.truetype(FT,120); im=Image.new('RGBA',(860,240),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((14,14,846,226),30,fill=(16,60,26,215),outline=(74,222,104,255),width=13); d.text((430,118),'ÜBERLEBT!',font=f,anchor='mm',fill=(110,245,135,255)); return im
kn=A.Film.__dict__['knopf']
COV=cv2.imread('cover.png') if os.path.exists('cover.png') else None
def frame(i):
    if i<2 and COV is not None: return COV   # Titelbild als Startbild: TikTok nimmt es von selbst als Cover
    t=i/F; im=cv2.imread(f'roh/f/{i:05d}.jpg'); fr=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(fr,(0,0),1.6); fr=cv2.addWeighted(fr,1.25,b,-.25,0)
    for j,(a,z,x,k) in enumerate(FA):
        e=z+(.95 if k else 0); e=min(e,FA[j+1][0]) if j+1<len(FA) else e
        if a<=t<e+.12:
            u=t-a; v=t-z if k and t>=z else None; g=(1+.5*math.exp(-u*11)*math.cos(u*20)) if v is None else 1+.3*math.exp(-v*9)*math.cos(v*18); g*=max(.05,1-(t-e)/.12) if t>e else 1; q=bild_((x,k if v is not None else 0),lambda:frage(x,k if v is not None else 0)); lege(fr,q,W/2,245,min(g*(1+.012*math.sin(t*7)),1050/q.shape[1]),0)
    if VS and VS[0][0]<=t<ENDE and not any(a+.95<=t<b for a,b in FREI):
        a,x=[v for v in VS if v[0]<=t][-1]; u=t-a; n=sum(z<=t for z in UE); lege(fr,bild_(x,lambda:pille(x)),W/2,235,1+.7*math.exp(-u*11)*math.cos(u*20),0); un=min([t-z for z in UE if z<=t] or [9]); lege(fr,bild_(('p',n),lambda:punkte(n,0)),W/2,350,1+.18*math.exp(-un*6),0)
        for z in UE:
            v=t-z
            if 0<=v<min(.95,max(.3,min([a for a,_ in FREI if a>z] or [99])-z)): q=min(1,v/.12); lege(fr,bild_('st',stempel),W/2,505,(1+1.6*(1-q)**2)*(1 if v<.8 else max(.05,1-(v-.8)/.15)),7)
    for j,(a,z,x) in enumerate(SE):   # Serien-Aufkleber (Kanalname, Folge, Ausblick)
        if a<=t<z: u=t-a; q=bild_(('serie',x),lambda:serie(x)); lege(fr,q,W/2,245,(1+.5*math.exp(-u*11)*math.cos(u*20))*max(.05,min(1,(z-t)/.12)),-1.5)
    for a,b_,x in cap:
        if a<=t<b_: q=min(1,(t-a)/.1); lege(fr,A.schrift(x.upper().rstrip('.,:'),any(k in x for k in J['gelb'])),W/2,1400,1+.28*(1-q)**2,0)
    for a in FO:
        u=t-a; e=[s['e'] for s in SCH if s['t']==a][0]
        if .2<u and t<e: q=min(1,(u-.2)/.18); lege(fr,kn(None,u>1.15),W/2,J.get('knopf',1210),(.4+.6*q*(2-q))*(1-.12*math.exp(-((u-1.15)/.07)**2)),0)
    return fr
def teil(a,b,o):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    if sys.argv[1]=='bild': [cv2.imwrite(f'roh/u_{float(t):05.2f}.jpg',frame(int(float(t)*F))) for t in sys.argv[2:]]
    else:
        N=int(D*F); c=[N*i//4 for i in range(5)]; Q=[Process(target=teil,args=(c[i],c[i+1],f'roh/t{i}.mp4')) for i in range(4)]; [p.start() for p in Q]; [p.join() for p in Q]; assert all(p.exitcode==0 for p in Q)
        open('roh/l.txt','w').write(''.join(f"file 't{i}.mp4'\n" for i in range(4))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','roh/l.txt','-i','assets/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[1]],check=True); print('fertig',N/F)
