// im Videoordner:  node ../engine/build.mjs  -> index.html (+ assets/plan.json für den Ton)
import fs from 'fs'; const here=process.cwd(); const m=await import(here+'/script.mjs'); const script=m.default; globalThis.PAL=m.PAL;
const {K,W,Y}=m.PAL; const scenes=(await import(here+'/scenes.mjs')).default; const E=new URL('.',import.meta.url).pathname; fs.cpSync(E+'assets','assets',{recursive:true});
if(scenes.length!==script.length) throw Error(`${scenes.length} Szenen, ${script.length} Sätze`);
const V=fs.existsSync('voice/timings.json')?JSON.parse(fs.readFileSync('voice/timings.json')):null;
const PAD=fs.existsSync('voice/full.wav')?0:.16; let t=0; const DATA=[];
script.forEach((s,i)=>{const toks=s.text.split(' ');let len,w;
 if(V){len=V[i].d;w=V[i].w;} else {const syl=x=>x.length+(/\d/.test(x)?8:1);const tot=toks.reduce((a,x)=>a+syl(x),0);len=.25+tot*.062;let p=0;w=toks.map(x=>{const r=.05+p/tot*(len-.1);p+=syl(x);return r});}
 const last=i===script.length-1; const d=+(len+PAD+(script[i].hold??(last?1.5:0))).toFixed(3); DATA.push({k:toks,t0:+t.toFixed(3),d,w:w.map(x=>+(x+t).toFixed(3))}); t=+(t+d).toFixed(3);});
fs.writeFileSync('assets/plan.json',JSON.stringify({duration:t,scenes:DATA,fx:m.fx,win:m.win,tense:m.tense}));
const size=(n)=>n<20?190:n<36?134:n<50?112:n<66?104:95;
const slides=scenes.map((s,i)=>{const D=DATA[i],k=script[i];
 const words=k.text.split(' ').map(x=>`<span class="w${k.key.includes(x)?' key':''}">${x}</span>`).join(' ').replace(/(<span class="w key">[^<]*<\/span>) (<span class="w key">[^<]*<\/span>)/,'<span class="nb">$1 $2</span>');
 const edge=i%2?'0,0 1080,0 1080,625 0,670':'0,0 1080,0 1080,670 0,625';
 return `<section id="s${i+1}" class="clip scene" data-start="${D.t0}" data-duration="${D.d}" data-track-index="0"><svg viewBox="0 0 1080 1920" width="1080" height="1920"><g class="cam">${s.svg}</g>${s.dark?'':`<polygon points="${edge}" fill="${K}"/>`}</svg><h1 style="font-size:${(k.size||size(k.text.length))}px">${words}</h1></section>`}).join('\n');
const audio=`<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="${t}" data-track-index="1" data-volume="1"></audio>`; // immer einbinden, sonst wird ein neues Video stumm
{const all=slides.match(/ id="([^"]+)"/g),dop=all.filter((x,i)=>all.indexOf(x)!==i);if(dop.length) throw Error('Doppelte Namen: '+dop);}
fs.writeFileSync('index.html',`<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920"><title>${m.title}</title>
<script src="assets/gsap.min.js"></script><style>
@font-face{font-family:"Lilita One";src:url("assets/LilitaOne-Regular.ttf") format("truetype");font-weight:400}
*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:${K}}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:${K};font-family:"Lilita One"}
.scene{position:absolute;inset:0;width:1080px;height:1920px;overflow:hidden}.scene svg{position:absolute;inset:0;font-family:"Lilita One"}
h1{position:absolute;left:60px;right:60px;top:175px;height:440px;display:flex;flex-wrap:wrap;gap:0 .24em;align-content:center;justify-content:center;font-weight:400;line-height:1.04;color:${W};text-align:center}
.nb{display:inline-flex;gap:.24em}.w{display:inline-block}.key{color:${Y}}</style></head><body>
<div id="root" data-composition-id="root" data-start="0" data-duration="${t}" data-width="1080" data-height="1920" data-fps="30">
${slides}
${audio}
</div><script>
const PAL_Y="${Y}",PAL_K="${K}",PAL_W="${W}";const DATA=${JSON.stringify(DATA)};
${fs.readFileSync(E+'anim.js','utf8')
.replace(/^gsap\.set\(gsap/m,()=>fs.readFileSync('anim-scenes.js','utf8')+'gsap.set(gsap')}
window.__timelines=window.__timelines||{};window.__timelines["root"]=tl;
</script></body></html>`);
console.log('Dauer',t,'s'); console.log(DATA.map((D,i)=>`${i+1}:${D.d}`).join(' '));
