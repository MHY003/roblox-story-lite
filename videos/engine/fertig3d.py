# 3D-Bilder (roh/f/*.jpg, 24/s) + Untertitel, Versuchszähler, Stempel, Folgen-Knopf, Ton -> mp4.  python ../engine/fertig3d.py szenenliste.json name.mp4 | bild t...
import json,sys,os,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Process
import film as A; from film import lege,W,H,FT
F=24; J=json.load(open('overlay.json')); P=json.load(open('roh/plan.json')); D,SCH,WO=P['D'],P['SCH'],P['W']
cap=[]
for s in WO:
    g=[]
    for x,a in s:
        if g and len(g)<2 and len(g[0][0]+x)<11 and g[-1][0][-1] not in '.,!?:': g.append((x,a))
        else:
            if g: cap.append(g)
            g=[(x,a)]
    cap.append(g)
cap=[(g[0][1]-.04,' '.join(x for x,_ in g)) for g in cap]; cap=[(a,b,x) for (a,x),b in zip(cap,[c[0] for c in cap[1:]]+[D])]
VS=[(WO[i-1][0][1]-.05,x) for i,x in J['versuche']]; UE=[WO[i-1][j][1]+.12 for i,j in J['ueberlebt']]; ENDE=WO[J.get('ende',13)-1][0][1]-.1
FO=[s['t'] for s in SCH if s['n'] in J['folgen']]; C={}; FREI=[(s['t'],s['e']) for s in SCH if s['n'] in J.get('frei',[])]
def bild_(k,fn):
    if k not in C: C[k]=np.array(fn()).astype(np.float32)[...,[2,1,0,3]]
    return C[k]
def pille(t):
    f=ImageFont.truetype(FT,78); w=int(f.getlength(t))+110; im=Image.new('RGBA',(w+20,150),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((10,18,w+10,142),40,fill=(0,0,0,120)); d.rounded_rectangle((10,8,w+10,132),40,fill=(214,38,38,255),outline=(255,255,255,255),width=7); d.text((w/2+10,69),t,font=f,anchor='mm',fill=(255,255,255,255)); return im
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
def frame(i):
    t=i/F; im=cv2.imread(f'roh/f/{i:05d}.jpg'); fr=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(fr,(0,0),1.6); fr=cv2.addWeighted(fr,1.35,b,-.35,0)
    if VS[0][0]<=t<ENDE and not any(a+.95<=t<b for a,b in FREI):
        a,x=[v for v in VS if v[0]<=t][-1]; u=t-a; n=sum(z<=t for z in UE); lege(fr,bild_(x,lambda:pille(x)),W/2,235,1+.7*math.exp(-u*11)*math.cos(u*20),0); un=min([t-z for z in UE if z<=t] or [9]); lege(fr,bild_(('p',n),lambda:punkte(n,0)),W/2,350,1+.18*math.exp(-un*6),0)
        for z in UE:
            v=t-z
            if 0<=v<min(.95,max(.3,min([a for a,_ in FREI if a>z] or [99])-z)): q=min(1,v/.12); lege(fr,bild_('st',stempel),W/2,505,(1+1.6*(1-q)**2)*(1 if v<.8 else max(.05,1-(v-.8)/.15)),7)
    for a,b_,x in cap:
        if a<=t<b_: q=min(1,(t-a)/.1); lege(fr,A.schrift(x.upper().rstrip('.,:'),any(k in x for k in J['gelb'])),W/2,1400,1+.28*(1-q)**2,0)
    for a in FO:
        u=t-a; e=[s['e'] for s in SCH if s['t']==a][0]
        if .2<u and t<e: q=min(1,(u-.2)/.18); lege(fr,kn(None,u>1.15),W/2,J.get('knopf',1210),(.4+.6*q*(2-q))*(1-.12*math.exp(-((u-1.15)/.07)**2)),0)
    return fr
def teil(a,b,o):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-threads','1','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    if sys.argv[1]=='bild': [cv2.imwrite(f'roh/u_{float(t):05.2f}.jpg',frame(int(float(t)*F))) for t in sys.argv[2:]]
    else:
        N=int(D*F); c=[N*i//4 for i in range(5)]; Q=[Process(target=teil,args=(c[i],c[i+1],f'roh/t{i}.mp4')) for i in range(4)]; [p.start() for p in Q]; [p.join() for p in Q]; assert all(p.exitcode==0 for p in Q)
        open('roh/l.txt','w').write(''.join(f"file 't{i}.mp4'\n" for i in range(4))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','roh/l.txt','-i','assets/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[1]],check=True); print('fertig',N/F)
