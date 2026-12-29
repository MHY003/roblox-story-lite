// Läuft im Browser. DATA = [{t0,d,w:[Startzeit je Wort]}], alle Zeiten absolut.
const tl=gsap.timeline({paused:true});
// Drehpunkt genau einmal je Element setzen, solange es noch unverschoben ist: Setzt man svgOrigin
// an einem bereits verschobenen Element erneut, rechnet GSAP ihn um und das Element springt.
const SEEN=new Map();
const origin=(e,...vs)=>{const o=vs.map(v=>v.svgOrigin).find(Boolean);vs.forEach(v=>delete v.svgOrigin);
 if(o)gsap.utils.toArray(e).forEach(x=>{if(SEEN.has(x))return;SEEN.set(x,o);if(o!=='0 0')gsap.set(x,{svgOrigin:o})})};
['to','from','fromTo'].forEach(m=>{const f=tl[m].bind(tl);tl[m]=(e,...r)=>{if(typeof e==='string'||e instanceof Element||Array.isArray(e))origin(e,...r.filter(v=>v&&typeof v==='object'));return f(e,...r)}});
const q=(i,s)=>gsap.utils.toArray(`#s${i} ${s}`);
const org=(e)=>e.dataset&&e.dataset.o;
const rot=(e,v,t)=>tl.to(e,{svgOrigin:org(e),...v},t);
const face=(id,k,t)=>{for(let j=0;j<4;j++){const e=document.getElementById(`${id}-f${j}`);if(e)tl.set(e,{opacity:j===k?1:0},t)}};
const talk=(id,a,b,t,e)=>{let k=0;for(let x=t;x<e;x+=.13)face(id,(k++%2)?a:b,x);face(id,a,e)};
const arm=(id,s,r,t,d=.25,n=0)=>{const e=document.getElementById(`${id}-${s}`);tl.to(e,{rotation:r,svgOrigin:org(e),duration:d,ease:n?'sine.inOut':'back.out(2)',repeat:n,yoyo:!!n},t)};
const pop=(e,t,o={})=>tl.fromTo(e,{scale:0,svgOrigin:o.o||'0 0'},{scale:1,svgOrigin:o.o||'0 0',duration:o.duration||.32,ease:'back.out(2.2)'},t);
const count=(el,a,b,t,d,f,ez='power2.out')=>{const o={v:a};tl.to(o,{v:b,duration:d,ease:ez,onUpdate:()=>{el.textContent=f(Math.round(o.v))}},t)};
const de=(n)=>String(n).replace(/\B(?=(\d{3})+$)/g,'.');
const folgeKlick=(i,t)=>{const O={svgOrigin:'0 0'},b=q(i,'.fbtn'),f=q(i,'.fing');tl.from(f,{x:420,y:700,duration:.35,ease:'power2.out'},t-.5);
 tl.to(f,{scale:.82,...O,duration:.09,yoyo:true,repeat:1},t-.05);tl.to(b,{scale:.86,...O,duration:.09},t-.02);tl.to(b,{scale:1.08,...O,duration:.25,ease:'back.out(3)'},t+.09);
 tl.set(q(i,'.fa'),{opacity:0},t+.08);tl.set(q(i,'.fb'),{opacity:1},t+.08);tl.to(f,{x:500,y:1000,duration:.4,ease:'power2.in'},t+.35)};
const hop=(id,t,h=40)=>tl.to('#'+id,{y:-h,duration:.14,yoyo:true,repeat:1,ease:'power2.out'},t);
// Standard-Drehpunkt: Nullpunkt der jeweiligen P-Gruppe
gsap.set(gsap.utils.toArray('.cam g[class]:not([data-o]):not(.char):not(.eyes)'),{svgOrigin:'0 0'});
DATA.forEach((D,ix)=>{const i=ix+1,{t0,d}=D,end=t0+d;
 // Kamera: harter Schnitt mit kleinem Punch, dann langsamer Push-in
 tl.fromTo(`#s${i} .cam`,{scale:1.07,svgOrigin:'540 1200'},{scale:1,svgOrigin:'540 1200',duration:.28,ease:'power3.out'},t0);
 tl.to(`#s${i} .cam`,{scale:1.035,svgOrigin:'540 1200',duration:Math.max(.1,d-.28),ease:'none'},t0+.28);
 // Satz: Wort für Wort zur Stimme
 q(i,'.w').forEach((e,k)=>{const key=e.classList.contains('key');const t=D.w[k];
  if(i>1)tl.fromTo(e,{opacity:0,scale:.6,y:30},{opacity:1,scale:1,y:0,duration:.18,ease:'back.out(2)'},Math.max(t0,t-.05));
  if(key)tl.to(e,{scale:1.1,duration:.13,yoyo:true,repeat:1,ease:'power2.out'},t+.14)});
 q(i,'.rays').forEach(e=>rot(e,{rotation:d*7,duration:d,ease:'none'},t0));
 // Figuren: Atmen, Kopfwiegen, Blinzeln
 q(i,'.char').forEach((c,n)=>{const H=[document.getElementById(c.id+'-H'),document.getElementById(c.id+'-hb')];
  const r=Math.max(1,Math.round(d/.62));H.forEach(h=>tl.fromTo(h,{rotation:-3,svgOrigin:org(h)},{rotation:3.5,duration:d/r,repeat:r-1,yoyo:true,ease:'sine.inOut',svgOrigin:org(h)},t0));
  for(let b=t0+.9+n*.35;b<end-.2;b+=1.9)tl.to(c.querySelectorAll('.eyes'),{scaleY:.08,transformOrigin:'50% 50%',duration:.06,yoyo:true,repeat:1},b)});
 const w=(k)=>{if(typeof k==='number')return D.w[k];const j=D.k.findIndex(x=>x.startsWith(k));if(j<0)throw Error(`Szene ${i}: Wort ${k} fehlt`);return D.w[j]}; S[i](i,t0,d,end,w);
});
