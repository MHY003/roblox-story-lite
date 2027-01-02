# Profilfoto: roh/profil.jpg (sz_profil) -> ../kanal/profilfoto.png (1080x1080) + Vorschau im Kreis, auch winzig.  python ../engine/profil.py <oberkante>
import sys,os; from PIL import Image,ImageDraw
y=int(sys.argv[1]); q=Image.open('roh/profil.jpg').convert('RGB').crop((0,y,1080,y+1080)); os.makedirs('../kanal',exist_ok=True); q.save('../kanal/profilfoto.png')
def rund(n): m=Image.new('L',(n*4,n*4),0); ImageDraw.Draw(m).ellipse((0,0,n*4-1,n*4-1),fill=255); o=Image.new('RGB',(n,n),'white'); o.paste(q.resize((n,n),Image.LANCZOS),(0,0),m.resize((n,n))); return o
o=Image.new('RGB',(900,740),'white'); o.paste(rund(700),(20,20)); o.paste(rund(110),(750,60)); o.paste(rund(48),(780,220)); o.save('roh/profil-vorschau.jpg')
