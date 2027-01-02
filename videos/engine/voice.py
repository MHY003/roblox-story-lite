import asyncio, json, re, subprocess, edge_tts, os
import edge_tts.communicate as _c
if os.environ.get('SSL_CERT_FILE') and hasattr(_c,'_SSL_CTX'): _c._SSL_CTX.load_verify_locations(os.environ['SSL_CERT_FILE'])
VOICE=os.environ.get('VOICE','de-DE-FlorianMultilingualNeural')
js=subprocess.run(['node','-e','import(process.cwd()+"/script.mjs").then(m=>console.log(JSON.stringify([m.default,m.rate||"+18%"])))'],capture_output=True,text=True,check=True).stdout
os.makedirs('voice',exist_ok=True); S,RATE=json.loads(js); n=lambda x:re.sub(r'[^0-9a-zäöüß]','',x.lower())
Z={'2012.':'zweitausendzwölf.','2012':'zweitausendzwölf','1995':'neunzehnhundertfünfundneunzig','1995.':'neunzehnhundertfünfundneunzig.','42':'zweiundvierzig','1982':'neunzehnhundertzweiundachtzig','1964':'neunzehnhundertvierundsechzig','Reg':'Redsch','1964.':'neunzehnhundertvierundsechzig.','63':'dreiundsechzig','Strychnin.':'Strüchnien.','32':'zweiunddreißig','1904':'neunzehnhundertvier','St.':'Sänt','Louis,':'Luis,','Brandy':'Brändi','22':'zweiundzwanzig','Roy':'Roi','Sullivan,':'Sallivan,','Truck!':'Track!','Ranger':'Reindscher','1933':'neunzehnhundertdreiunddreißig','70':'siebzig','1':'eins','2':'zwei','3':'drei','8':'acht','1970':'neunzehnhundertsiebzig','1942':'neunzehnhundertzweiundvierzig','1944':'neunzehnhundertvierundvierzig','Wojtek':'Woitek','1945':'neunzehnhundertfünfundvierzig','1947':'neunzehnhundertsiebenundvierzig','897':'achthundertsiebenundneunzig','4.500':'viertausendfünfhundert','4500':'viertausendfünfhundert','25':'fünfundzwanzig','18':'achtzehn','1978':'Neunzehnhundertachtundsiebzig','16':'sechzehn','1518':'fünfzehnhundertachtzehn','30':'dreißig','400':'vierhundert','1925':'Neunzehnhundertfünfundzwanzig','20':'zwanzig','1932':'Neunzehnhundertzweiunddreißig','20.000':'zwanzigtausend','10.000':'zehntausend','50':'fünfzig','km/h':'Stundenkilometer','2.500':'zweitausendfünfhundert','2005':'Zweitausendfünf','14':'Vierzehn','1996':'Neunzehnhundertsechsundneunzig','700.000':'siebenhunderttausend','75':'Fünfundsiebzig','1.450':'tausendvierhundertfünfzig','7':'sieben','21,':'einundzwanzig,','23':'dreiundzwanzig','15':'fünfzehn','750.000':'siebenhundertfünfzigtausend','700':'siebenhundert','12.000':'zwölftausend','1999':'Neunzehnhundertneunundneunzig','10':'zehn','500':'fünfhundert','25':'fünfundzwanzig','2,50':'zweieinhalb','1.000':'tausend','60':'sechzig','2000.“':'zweitausend.“','3.140':'dreitausendeinhundertvierzig','1':'eine','2016':'Zweitausendsechzehn','43':'dreiundvierzig'}
async def one(i,s):
    toks=[Z.get(t,t) for t in s['text'].split(' ')]
    assert not any(re.search(r'\d',t) for t in toks),toks
    c=edge_tts.Communicate(' '.join(toks),VOICE,rate=RATE,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY') or None); W=[]; raw=f'voice/{i:02d}.mp3'
    with open(raw,'wb') as f:
        async for ch in c.stream():
            if ch['type']=='audio': f.write(ch['data'])
            elif ch['type']=='WordBoundary': W.append((ch['text'],ch['offset']/1e7,(ch['offset']+ch['duration'])/1e7))
    lead=max(0,W[0][1]-.04); end=W[-1][2]+.08
    # Buchstaben-Position -> Zeit
    chars=[]; 
    for w,a,b in W:
        k=n(w); chars+= [a+(b-a)*j/len(k) for j in range(len(k))]
    p=0; out=[]
    for t in toks: out.append(round(chars[min(p,len(chars)-1)]-lead,3)); p+=len(n(t))
    ok=p==len(chars)
    subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-ss',str(lead),'-t',str(end-lead),'-ar','44100','-ac','1',f'voice/{i:02d}.wav'],check=True)
    print(i,'ok' if ok else 'ZEITEN PRÜFEN',round(end-lead,2),[w for w,_,_ in W] if not ok else '')
    return {'d':round(end-lead,3),'w':out}
async def main(): json.dump(await asyncio.gather(*[one(i+1,s) for i,s in enumerate(S)]),open('voice/timings.json','w'))
asyncio.run(main())
