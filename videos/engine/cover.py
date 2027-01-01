# Titelbild: python ../engine/cover.py "ZEILE 1" "ZEILE 2" ["unten"]   roh/cover.jpg -> cover.png (1080x1920). Alles Wichtige liegt in der Mitte, weil TikTok im Profil oben und unten abschneidet.
import sys,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets/LilitaOne-Regular.ttf'); im=Image.open('roh/cover.jpg').convert('RGB').resize((1080,1920),Image.LANCZOS); im=ImageEnhance.Color(im).enhance(1.12)
def zeile(t,y,farbe,mx=980,g0=210,dreh=0):
    g=g0
    while ImageFont.truetype(FT,g).getlength(t)>mx-60: g-=4
    f=ImageFont.truetype(FT,g); L=Image.new('RGBA',(1080,g+160),(0,0,0,0)); d=ImageDraw.Draw(L); c=(540,(g+160)//2); s=max(12,g//9); d.text((c[0],c[1]+g//14),t,font=f,anchor='mm',fill=(0,0,0,255),stroke_width=s,stroke_fill=(0,0,0,255)); d.text(c,t,font=f,anchor='mm',fill=farbe,stroke_width=s,stroke_fill=(12,12,16,255)); L=L.rotate(dreh,Image.BICUBIC); sh=L.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda a:int(a*.45)); im.paste((0,0,0),(0,int(y-L.height/2)+12),sh); im.paste(L,(0,int(y-L.height/2)),L); return g
a=sys.argv[1:]; g=zeile(a[0],345,(255,255,255,255),dreh=2); g2=zeile(a[1],345+g*.62+95,(255,216,40,255),dreh=2)
if len(a)>2: zeile(a[2],1545,(255,255,255,255),900,130,-2)
im.save('cover.png')
