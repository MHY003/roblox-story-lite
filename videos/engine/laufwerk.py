# Gemeinsamer Start für szenen.py:  plan | probe <spalten> <szenen|alle> <anteile...> (-> roh/p.jpg) | film i/n
import sys,os,json,time
def los(G):
    import cv2,numpy as np; from schnell3d import Maler
    a=sys.argv; SCH,D,F,bild=G['SCH'],G['D'],G['F'],G['bild']; os.makedirs('roh/f',exist_ok=True); nn=list(dict.fromkeys(s['n'] for s in SCH))
    if a[1]=='plan': json.dump(dict(D=D,SCH=SCH,W=G['W'],F=F),open('roh/plan.json','w')); print(D); print(' '.join(f"{s['n']}:{s['t']:.2f}/{s['e']-s['t']:.2f}" for s in SCH)); return
    g=float(os.environ.get('GROB',1 if a[1]=='cover' else .8 if a[1]=='film' else .35)); m=Maler(G['sc'],int(1080*g)//4*4,int(1920*g)//4*4)
    if a[1]=='cover':   # Titelbild aus sz_cover -> roh/cover.jpg
        SCH[:]=[dict(t=0,e=3.,n='cover')]; bild(.5); cv2.imwrite('roh/cover.jpg',m.bild(),[1,96]); return
    if a[1]=='probe':
        B=[]
        for s in SCH:
            if a[3]!='alle' and s['n'] not in a[3].split(','): continue
            for q in a[4:]: t=s['t']+(s['e']-s['t'])*float(q); bild(t); b=m.bild().copy(); cv2.putText(b,f"{s['n']} {q} {t:.1f}",(6,22),0,.6,(0,255,255),2); B.append(b)
        c=int(a[2]); B+=[B[0]*0]*(-len(B)%c); cv2.imwrite(os.environ.get('AUS','roh/p.jpg'),np.vstack([np.hstack(B[k:k+c]) for k in range(0,len(B),c)]),[1,88])
    else:
        i,n=map(int,a[2].split('/')); N=int(D*F); L=[k for k in range(N) if not os.path.exists(f'roh/f/{k:05d}.jpg')]; L=L[len(L)*i//n:len(L)*(i+1)//n]; z=time.time()
        for k in L: bild(k/F); cv2.imwrite(f'roh/f/{k:05d}.tmp.jpg',m.bild(),[1,95]); os.replace(f'roh/f/{k:05d}.tmp.jpg',f'roh/f/{k:05d}.jpg')
        print('fertig',i,len(L),'Bilder',round(time.time()-z),'s')
