// Zeichen-Bausteine. Nur drei Farben je Video (PAL in script.mjs).
export const {K,W,Y}=globalThis.PAL;
export const P=(x,y,s,i,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${i}</g>`;
export const g=(cls,i,o='')=>`<g class="${cls}" ${o}>${i}</g>`;
export const bg=(c)=>`<rect width="1080" height="1920" fill="${c}"/>`;
export const dots=(c,y0=600)=>{let o='';for(let r=0;r<22;r++)for(let i=0;i<13;i++)o+=`<circle cx="${i*90+(r%2)*45}" cy="${y0+r*62}" r="7" fill="${c}"/>`;return o};
export const floor=(y,c=K)=>`<rect x="-60" y="${y}" width="1200" height="700" fill="${c}"/><path d="M-60,${y} H1140" ${st(12,Y)}/>`;
export const st=(w=9,c=K)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
export const T=(x,y,s,c,t,a='middle',x2='')=>`<text x="${x}" y="${y}" font-size="${s}" fill="${c}" text-anchor="${a}" ${x2}>${t}</text>`;
export const at=(x,y,s,inner,extra='')=>`<g transform="translate(${x} ${y}) scale(${s})">${inner.replace?inner:''}</g>`;
const bars=(x,y,h,ws,c=K)=>{let o='',p=x;ws.forEach((w,i)=>{if(i%2==0)o+=`<rect x="${p}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`;p+=w});return o};
export const barcode=(x,y,w,h)=>{const ws=[4,3,2,4,7,3,2,2,5,4,2,3,8,3,3,2,4,4,2,2,6];const s=w/ws.reduce((a,b)=>a+b);return bars(x,y,h,ws.map(v=>v*s))};
export const cup=()=>`<path d="M-60,-112 L60,-112 L46,0 L-46,0Z" fill="${Y}" ${st()}/><path d="M-55,-84 L55,-84 L49,-26 L-49,-26Z" fill="${W}" ${st(6)}/>${barcode(-34,-74,68,38)}<rect x="-70" y="-130" width="140" height="22" rx="10" fill="${W}" ${st()}/>`;
export const cupAt=(x,y,s=1,cls='',r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><g class="${cls}">${cup()}</g></g>`;
export const label=()=>`<rect x="-48" y="-30" width="96" height="60" rx="6" fill="${W}" ${st(6)}/>${barcode(-34,-19,68,38)}`;
export const labelAt=(x,y,s=1,cls='',r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><g class="${cls}">${label()}</g></g>`;

const EY=(kind,x)=>({
 n:`<ellipse cx="${x}" cy="0" rx="17" ry="27" fill="${K}"/><circle cx="${x+5}" cy="-10" r="6" fill="${W}"/>`,
 w:`<ellipse cx="${x}" cy="-2" rx="28" ry="36" fill="${W}" ${st(7)}/><circle cx="${x}" cy="0" r="8" fill="${K}"/>`,
 h:`<path d="M${x-24},8 Q${x},-28 ${x+24},8" fill="none" ${st(10)}/>`,
 f:`<path d="M${x-22},-6 L${x+22},-6 L${x+18},6 Q${x},24 ${x-18},6Z" fill="${K}"/>`,
 s:`<ellipse cx="${x}" cy="2" rx="34" ry="40" fill="${K}"/>`,
 x:`<path d="M${x-24},0 Q${x},14 ${x+24},0" fill="none" ${st(10)}/>`}[kind]);
const F={ // [Auge L, Auge R, Brauen, Mund]
 neutral:['n','n',[0,0],'line'], talk:['n','n',[-8,0],'open'], happy:['n','n',[-14,-4],'grin'], joy:['h','h',[-18,-4],'grin'],
 smirk:['f','n',[4,-14,6,-6],'smirk'], wink:['x','n',[2,-16,4,-6],'smirk'], shock:['w','w',[-30,-8],'o'], sad:['n','n',[-6,-14],'sad'],
 tot:['s','s',[-22,-8],'teeth'],
 angry:['f','f',[8,14],'sad'], tired:['f','f',[0,-10],'line'], think:['f','f',[-10,4],'line'], yuck:['x','x',[6,12],'wavy'] };
const MO={ teeth:`<path d="M-46,-12 H46 V22 Q0,34 -46,22Z" fill="${W}" ${st(8)}/><path d="M-23,-12 V26 M0,-12 V28 M23,-12 V26" ${st(6)}/>`,
 line:`<path d="M-22,0 Q0,6 22,0" fill="none" ${st(9)}/>`, open:`<ellipse cx="0" cy="4" rx="24" ry="19" fill="${K}"/>`,
 grin:`<path d="M-44,-10 Q0,4 44,-10 Q34,36 0,36 Q-34,36 -44,-10Z" fill="${K}"/><path d="M-32,-3 Q0,7 32,-3 L29,7 Q0,16 -29,7Z" fill="${W}"/>`,
 smirk:`<path d="M-26,6 Q8,16 34,-12" fill="none" ${st(10)}/>`, o:`<ellipse cx="0" cy="8" rx="19" ry="27" fill="${K}"/>`,
 sad:`<path d="M-28,12 Q0,-14 28,12" fill="none" ${st(10)}/>`, wavy:`<path d="M-36,6 Q-20,-14 -4,6 T28,6 T44,2" fill="none" ${st(10)}/>` };
const face=(k)=>{const [a,b,br,m]=F[k];const [l,li,r=l,ri=li]=br;
 return `<g class="eyes">${EY(a,-52)}${EY(b,52)}</g><path d="M-80,${-52+l} L-30,${-52+l+li}" ${st(11)}/><path d="M80,${-52+r} L30,${-52+r+ri}" ${st(11)}/><g transform="translate(0 66)">${MO[m]}</g>`};
const hi=(d)=>`<path d="${d}" fill="none" ${st(7,W)}/>`;
const HB={ // Haare hinten
 long:`<path d="M-165,-40 C-200,-190 -60,-225 10,-215 C130,-215 205,-120 188,10 C190,130 200,220 165,275 C120,300 90,250 70,200 L-80,200 C-110,270 -150,290 -178,250 C-205,170 -160,60 -165,-40Z" fill="${K}" ${st()}/>`,
 pig:`<path d="M-150,-60 C-250,-110 -275,10 -235,90 C-190,70 -165,20 -140,-20Z M150,-60 C250,-110 275,10 235,90 C190,70 165,20 140,-20Z" fill="${Y}" ${st()}/><path d="M-160,-50 L-140,-20 M160,-50 L140,-20" ${st(20)}/>`,
 bun:`<circle cx="0" cy="-190" r="62" fill="${W}" ${st()}/>`, short:'', cap:'', kurz:'', messy:'', bcap:'', hut:'', feld:'', mitra:'', helm:'', bau:'', kahl:'' };
const HF={ kahl:'',
 bau:`<path d="M-160,-46 C-170,-190 -90,-232 0,-232 C90,-232 170,-190 160,-46Z" fill="${Y}" ${st()}/><path d="M-34,-228 V-80 M34,-228 V-80" ${st(9)}/><path d="M-190,-40 Q0,-104 190,-40 Q190,-16 160,-20 Q0,-70 -160,-20 Q-190,-16 -190,-40Z" fill="${Y}" ${st()}/>`,
 helm:`<path d="M-160,-46 C-170,-190 -90,-232 0,-232 C90,-232 170,-190 160,-46Z" fill="${K}" ${st(9,W)}/><path d="M-190,-40 Q0,-104 190,-40 Q190,-16 160,-20 Q0,-70 -160,-20 Q-190,-16 -190,-40Z" fill="${K}" ${st(9,W)}/><path d="M0,-196 l12,24 27,4 -20,19 5,27 -24,-13 -24,13 5,-27 -20,-19 27,-4Z" fill="${Y}"/>`,
 mitra:`<path d="M-140,-70 C-170,-190 -70,-270 0,-330 C70,-270 170,-190 140,-70 Q0,-120 -140,-70Z" fill="${W}" ${st()}/><path d="M-143,-112 Q0,-164 143,-112 L140,-66 Q0,-118 -140,-66Z" fill="${Y}" ${st(7)}/><path d="M0,-290 V-160 M-42,-240 H42" ${st(22)}/><path d="M0,-290 V-160 M-42,-240 H42" ${st(8,Y)}/>`,
 messy:`<path d="M-152,4 C-200,-40 -170,-90 -186,-120 C-150,-120 -160,-170 -150,-196 C-110,-176 -90,-216 -60,-232 C-40,-196 0,-226 30,-236 C40,-200 90,-216 120,-214 C116,-176 170,-170 178,-150 C158,-120 196,-60 152,6 C146,-40 130,-70 108,-92 C90,-70 70,-80 50,-104 C20,-70 -10,-84 -30,-108 C-60,-70 -90,-84 -104,-92 C-130,-70 -146,-40 -152,4Z" fill="${Y}" ${st()}/><path d="M-90,-150 Q-70,-176 -40,-180 M40,-184 Q80,-180 100,-160" fill="none" ${st(6)}/>`,
 bcap:`<path d="M-154,4 C-166,-30 -160,-60 -146,-76 L146,-76 C160,-60 166,-30 154,4 C146,-20 138,-40 124,-56 L-124,-56 C-138,-40 -146,-20 -154,4Z" fill="${K}" ${st()}/><path d="M-150,-70 C-160,-170 -90,-222 0,-222 C90,-222 160,-170 150,-70Z" fill="${Y}" ${st()}/><path d="M-60,-74 C-20,-128 180,-124 250,-66 C190,-48 40,-52 -60,-74Z" fill="${Y}" ${st()}/><circle cy="-222" r="13" fill="${K}"/><path d="M-20,-214 Q-70,-160 -64,-82" fill="none" ${st(6)}/>`,
 short:`<path d="M-154,8 C-190,-70 -170,-150 -110,-172 C-70,-215 60,-222 105,-182 C160,-170 185,-80 154,8 C146,-30 138,-62 112,-86 C60,-70 -20,-78 -62,-108 C-90,-84 -140,-50 -154,8Z" fill="${K}" ${st()}/>${hi('M-100,-140 C-60,-172 0,-182 50,-172')}${hi('M80,-150 Q110,-140 124,-112')}`,
 long:`<path d="M-152,20 C-178,-90 -130,-185 0,-190 C130,-190 182,-90 152,24 C140,-40 110,-80 60,-112 C10,-70 -100,-60 -124,-50 C-140,-30 -146,0 -152,20Z" fill="${K}" ${st()}/>${hi('M-90,-128 C-50,-160 10,-166 50,-152')}<rect x="70" y="-150" width="60" height="16" rx="8" transform="rotate(38 100 -142)" fill="${Y}" ${st(5)}/>`,
 pig:`<path d="M-152,6 C-170,-100 -110,-180 0,-182 C110,-180 170,-100 152,6 C130,-50 100,-78 0,-92 C-100,-78 -130,-50 -152,6Z" fill="${Y}" ${st()}/><path d="M0,-180 L0,-96" ${st(6)}/>`,
 bun:`<path d="M-152,0 C-170,-110 -100,-178 0,-178 C100,-178 170,-110 152,0 C130,-60 70,-100 0,-108 C-70,-100 -130,-60 -152,0Z" fill="${W}" ${st()}/><path d="M-70,-150 Q-100,-120 -112,-84 M70,-150 Q100,-120 112,-84 M0,-170 L0,-118" fill="none" ${st(6)}/>`,
 kurz:`<path d="M-152,-10 C-170,-120 -100,-176 0,-176 C100,-176 170,-120 152,-10 C130,-70 60,-96 0,-92 C-60,-96 -130,-70 -152,-10Z" fill="${Y}" ${st()}/>`,
 hut:`<path d="M-150,-6 C-158,-50 -150,-80 -140,-90 H140 C150,-80 158,-50 150,-6 C140,-40 130,-52 120,-62 H-120 C-130,-52 -140,-40 -150,-6Z" fill="${K}" ${st()}/><path d="M-116,-84 C-126,-200 -110,-236 -50,-226 Q0,-204 50,-226 C110,-236 126,-200 116,-84Z" fill="${K}" ${st(9,W)}/><path d="M-120,-128 Q0,-104 120,-128 L118,-84 Q0,-62 -118,-84Z" fill="${Y}" ${st(6)}/><path d="M-206,-84 Q-190,-60 0,-54 Q190,-60 206,-84 Q120,-96 0,-92 Q-120,-96 -206,-84Z" fill="${K}" ${st(8,W)}/>`,
 feld:`<path d="M-152,-4 C-160,-50 -150,-76 -140,-84 H140 C150,-76 160,-50 152,-4 C142,-36 130,-50 118,-58 H-118 C-130,-50 -142,-36 -152,-4Z" fill="${K}" ${st()}/><path d="M-112,-84 C-120,-190 -90,-226 0,-214 C90,-226 120,-190 112,-84Z" fill="${Y}" ${st()}/><path d="M-114,-116 Q0,-96 114,-116 L114,-84 Q0,-66 -114,-84Z" fill="${K}"/><path d="M-120,-60 L-190,-190 Q-150,-190 -104,-150" fill="${Y}" ${st()}/><path d="M-150,-84 Q0,-108 200,-80 Q214,-64 190,-56 Q0,-44 -140,-58Z" fill="${Y}" ${st()}/>`,
 cap:`<path d="M-150,-50 C-160,-90 -150,-120 -130,-130 C-190,-160 -150,-232 0,-232 C150,-232 190,-160 130,-130 C150,-120 160,-90 150,-50Z" fill="${K}" ${st()}/><path d="M-146,-96 Q0,-126 146,-96 L148,-58 Q0,-90 -148,-58Z" fill="${Y}" ${st(6)}/><path d="M-120,-62 Q0,-90 120,-62 Q90,-24 0,-30 Q-90,-24 -120,-62Z" fill="${K}" ${st(6,W)}/>` };
const TOP={
 fell:(b)=>`${b(Y)}<ellipse cx="0" cy="-70" rx="38" ry="56" fill="${W}" ${st(7)}/>`,
 robe:(b)=>`${b(Y)}<path d="M-20,-170 V0 H20 V-170Z" fill="${W}" ${st(6)}/><path d="M0,-120 V-60 M-12,-100 H12" ${st(8)}/>`,
 hoodie:(b)=>`${b(globalThis.PAL.hoodie==='W'?W:Y)}<path d="M-50,-166 Q0,-112 50,-166" fill="none" ${st(16)}/><path d="M-18,-138 V-86 M18,-138 V-86" ${st(6)}/><path d="M-36,-52 H36 L46,-10 H-46Z" fill="none" ${st(7)}/>`,
 suit:(b)=>`${b(K)}<path d="M-26,-170 L0,-96 L26,-170Z" fill="${W}" ${st(6)}/><path d="M0,-150 L-10,-130 L0,-96 L10,-130Z" fill="${Y}"/>`,
 shirt:(b)=>`${b(Y)}<path d="M-34,-168 L0,-132 L34,-168" fill="${W}" ${st(7)}/><path d="M0,-134 L-15,-112 L-10,-20 L0,-6 L10,-20 L15,-112Z" fill="${K}"/>`,
 dress:(b)=>`${b(W)}<path d="M-64,-60 L64,-60 M-68,-100 L68,-100 M-63,-20 L63,-20" ${st(9)}/>`,
 kid:(b)=>`${b(K)}<path d="M0,-118 l11,22 24,3 -18,17 5,24 -22,-12 -22,12 5,-24 -18,-17 24,-3Z" fill="${Y}"/>`,
 apron:(b)=>`${b(W)}<path d="M-38,-120 L38,-120 L52,0 L-52,0Z" fill="${Y}" ${st(7)}/><path d="M-38,-120 L-30,-165 M38,-120 L30,-165" ${st(7)}/>`,
 uniform:(b)=>`${b(K)}<path d="M0,-160 L0,0" ${st(6,W)}/><circle cx="18" cy="-110" r="7" fill="${Y}"/><circle cx="18" cy="-70" r="7" fill="${Y}"/><circle cx="18" cy="-30" r="7" fill="${Y}"/><path d="M-60,-158 L-24,-150 M60,-158 L24,-150" ${st(12,Y)}/>` };
const arm=(id,side,hx,hy,hold='')=>{const sx=side*56,sy=-140,dx=hx-sx,dy=hy-sy,d=Math.hypot(dx,dy),L=Math.max(95,d/2+10),h=Math.sqrt(L*L-d*d/4);
 let nx=-dy/d,ny=dx/d; const pick=(nx*side*1+ny*.6)>0?1:-1; const ex=sx+dx/2+nx*h*pick,ey=sy+dy/2+ny*h*pick;
 const an=Math.atan2(hy-ey,hx-ex)*180/Math.PI;
 return `<g id="${id}-${side<0?'L':'R'}" data-o="${sx} ${sy}"><path d="M${sx},${sy} L${ex.toFixed(1)},${ey.toFixed(1)} L${hx},${hy}" fill="none" ${st(17)}/>${hold?`<g transform="translate(${hx} ${hy})">${hold}</g>`:''}<g transform="translate(${hx} ${hy}) rotate(${an.toFixed(1)})"><g fill="${W}" ${st(7)}><path d="M4,-20 L12,-38" stroke-width="22"/><path d="M4,-20 L12,-38" stroke="${W}" stroke-width="10"/><path d="M14,-10 L42,-14 M16,2 L46,4 M12,14 L38,22" stroke-width="22"/><path d="M14,-10 L42,-14 M16,2 L46,4 M12,14 L38,22" stroke="${W}" stroke-width="10"/><circle r="25"/></g><circle cx="8" r="19" fill="${W}"/></g></g>`};
export function char({id,x,y,s=1,hair='short',top='shirt',faces=['neutral'],look=0,L=[-150,-30],R=[150,-30],glasses=false,holdL='',holdR='',legs=false,cheeks=globalThis.PAL.cheeks!==false,shades=false,bart=false,fell=false}){
 const b=(c)=>`<path d="M-62,4 C-52,-60 -74,-120 -56,-166 Q0,-180 56,-166 C74,-120 52,-60 62,4Z" fill="${c}" ${st()}/>`;
 const g=glasses?`<g fill="none" ${st(8)}><circle cx="-52" cy="0" r="45"/><circle cx="52" cy="0" r="45"/><path d="M-8,-4 Q0,-12 8,-4 M-97,-6 L-140,-16 M97,-6 L140,-16"/></g>`:'';
 const sh=shades?`<path class="shades" d="M-104,-30 L104,-30 L98,14 Q60,44 14,10 L6,-6 L-6,-6 L-14,10 Q-60,44 -98,14Z" fill="${K}" ${st()}/>`:'';
 return `<g transform="translate(${x} ${y}) scale(${s})"><g id="${id}" class="char">
 ${legs?`<path d="M-30,0 L-34,150 L-64,154 M30,0 L34,150 L64,154" fill="none" ${st(20)}/>`:''}
 <g class="hb" id="${id}-hb" data-o="0 -170"><g transform="translate(0 -310)">${fell?`<circle cx="-122" cy="-112" r="56" fill="${Y}" ${st()}/><circle cx="122" cy="-112" r="56" fill="${Y}" ${st()}/><circle cx="-122" cy="-112" r="26" fill="${W}" ${st(6)}/><circle cx="122" cy="-112" r="26" fill="${W}" ${st(6)}/>`:HB[hair]}</g></g>
 ${TOP[top](b)}
 <g id="${id}-H" data-o="0 -170" class="head"><g transform="translate(0 -310)"><circle r="152" fill="${fell?Y:W}" ${st()}/>
  <g transform="translate(${look} 6)">${fell?`<ellipse cy="62" rx="82" ry="62" fill="${W}" ${st(7)}/><path d="M-26,10 H26 Q24,36 0,40 Q-24,36 -26,10Z" fill="${K}"/>`:cheeks?`<circle cx="-98" cy="42" r="17" fill="${Y}"/><circle cx="98" cy="42" r="17" fill="${Y}"/>`:''}${faces.map((f,i)=>`<g id="${id}-f${i}" ${i?'opacity="0"':''}>${face(f)}</g>`).join('')}${g}${sh}${bart?`<path d="M0,40 C-20,24 -56,34 -72,50 C-50,60 -20,60 0,48 C20,60 50,60 72,50 C56,34 20,24 0,40Z" fill="${K}"/>`:''}</g>
  ${HF[hair]}</g></g>
 ${arm(id,-1,...L,holdL)}${arm(id,1,...R,holdR)}</g></g>`}
export const box=(w=200,h=130)=>`<rect x="${-w/2}" y="${-h}" width="${w}" height="${h}" fill="${Y}" ${st()}/><path d="M${-w/2},${-h*.72} L${w/2},${-h*.72}" ${st(6)}/><rect x="-22" y="${-h}" width="44" height="${h*.42}" fill="${W}" ${st(6)}/>`;
export const table=(y,bottom=W)=>`<rect x="-40" y="${y}" width="1160" height="70" fill="${W}" ${st()}/><rect x="-40" y="${y+70}" width="1160" height="900" fill="${K}"/><path d="M-40,${y+120} L1120,${y+120}" ${st(10,Y)}/>${[90,270,450,630,810,990].map(x=>`<path d="M${x},${y+170} L${x},1960" ${st(6,W)}/>`).join('')}`;
export const lamp=(x,y,c=Y)=>`<path d="M${x},560 L${x},${y}" ${st(8)}/><path d="M${x-40},${y} L${x+40},${y} L${x+110},${y+80} L${x-110},${y+80}Z" fill="${c}" ${st()}/>`;
export const rays=(cx,cy,c,n=16)=>`<g class="rays" data-o="${cx} ${cy}">${Array.from({length:n},(_,i)=>{const a=i*2*Math.PI/n,b=a+Math.PI/n,r=1700;return `<path d="M${cx},${cy} L${(cx+r*Math.cos(a)).toFixed(0)},${(cy+r*Math.sin(a)).toFixed(0)} L${(cx+r*Math.cos(b)).toFixed(0)},${(cy+r*Math.sin(b)).toFixed(0)}Z" fill="${c}"/>`}).join('')}</g>`;
export const plane=()=>`<path d="M-120,10 C-120,-22 60,-26 116,-8 Q140,4 112,14 C60,30 -90,30 -120,10Z" fill="${W}" ${st(8)}/><path d="M-10,8 L-60,82 L-22,82 L46,8Z M-6,-14 L-40,-66 L-12,-66 L36,-16Z M-112,-2 L-140,-56 L-108,-56 L-76,-8Z" fill="${Y}" ${st(8)}/><circle cx="66" cy="-2" r="7" fill="${K}"/><circle cx="36" cy="-2" r="7" fill="${K}"/><circle cx="6" cy="-2" r="7" fill="${K}"/>`;
export const ticket=(t,w=420,h=170,f=74)=>`<path d="M${-w/2},${-h/2} H${w/2} V${-22} A22,22 0 0 0 ${w/2},22 V${h/2} H${-w/2} V22 A22,22 0 0 0 ${-w/2},-22Z" fill="${Y}" ${st()}/><path d="M${w/2-70},${-h/2+16} V${h/2-16}" ${st(6)} stroke-dasharray="4 18"/>${T(-34,f*.36,f,K,t)}`;

// Folgen-Knopf: folgen() zeichnet, folgeKlick(i,t) in anim.js lässt den Finger tippen und auf GEFOLGT springen
export const folgen=(x,y,s=1)=>P(x,y,s,g('fbtn',`<rect x="-340" y="-105" width="680" height="210" rx="105" fill="${Y}" ${st(18,W)}/>`+g('fa',T(0,46,130,K,'+ FOLGEN'))+g('fb',`<rect x="-340" y="-105" width="680" height="210" rx="105" fill="${W}" ${st(18,Y)}/><path d="M-275,4 L-235,46 L-165,-42" fill="none" ${st(28)}/>`+T(78,38,104,K,'GEFOLGT'),'opacity="0"')))+
 P(x+190*s,y+70*s,s*1.25,g('fing',`<path d="M-22,150 C-70,110 -96,80 -76,62 C-60,50 -40,66 -28,80 V-6 C-28,-36 18,-36 18,-6 V54 C60,50 100,62 100,96 C100,130 92,160 80,190 H0 C-8,176 -14,160 -22,150Z" fill="${W}" ${st(13)}/>`));
