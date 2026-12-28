const O='0 0';
const slam=(e,x)=>tl.fromTo(e,{scale:2.6,opacity:0,svgOrigin:O},{scale:1,opacity:1,svgOrigin:O,duration:.2,ease:'power3.in'},x);
const wig=(e,x,a=6,n=5,d=.08)=>tl.to(e,{rotation:a,svgOrigin:O,duration:d,yoyo:true,repeat:n},x);
const beat=(e,x,s=1.12,n=1)=>tl.to(e,{scale:s,svgOrigin:O,duration:.14,yoyo:true,repeat:n},x);
const move=(e,x,v,d=.4,ease='back.out(1.2)')=>tl.fromTo(e,v,{x:0,y:0,duration:d,ease},x);
const bob=(e,x,end,y=-16,d=.3)=>tl.to(e,{y,duration:d,yoyo:true,repeat:Math.max(1,Math.floor((end-x)/d)-1),ease:'sine.inOut'},x);
const hide=(e,x)=>tl.to(e,{opacity:0,duration:.12},x);
const lauf=(e,x,end,v=.12)=>{const n=Math.max(1,Math.floor((end-x)/v)-1);gsap.utils.toArray(e).forEach(c=>{tl.fromTo(c.querySelector('.l1'),{rotation:-24,svgOrigin:'-50 -190'},{rotation:24,svgOrigin:'-50 -190',duration:v,yoyo:true,repeat:n,ease:'sine.inOut'},x);tl.fromTo(c.querySelector('.l2'),{rotation:24,svgOrigin:'20 -190'},{rotation:-24,svgOrigin:'20 -190',duration:v,yoyo:true,repeat:n,ease:'sine.inOut'},x);})};
const nick=(e,x,a=12,n=3,d=.14)=>gsap.utils.toArray(e).forEach(c=>tl.to(c.querySelector('.hals'),{rotation:a,svgOrigin:'84 -290',duration:d,yoyo:true,repeat:n,ease:'sine.inOut'},x));
const S={
1(i,t,d,e,w){tl.from('#bote',{x:-600,duration:.3,ease:'back.out(1.2)'},t);arm('bote','L',14,t+.3,.11,9);arm('bote','R',-14,t+.3,.11,9);tl.from(q(i,'.em'),{x:-600,duration:.35,ease:'back.out(1.2)'},w('Emus')-.1);nick(q(i,'.em'),w('Emus')+.3,10,5,.12);slam(q(i,'.ta'),w('gewonnen'));face('bote',1,w('gewonnen'));hop('bote',w('gewonnen'),70);beat(q(i,'.ta'),w('gewonnen')+.3,1.12,3)},
2(i,t,d,e,w){tl.from('#maj',{y:500,duration:.3,ease:'back.out(1.3)'},t);hop('maj',t+.25,70);slam(q(i,'.m1'),w('unserer'));slam(q(i,'.m2'),w('Maschinen'));[q(i,'.m1'),q(i,'.m2')].forEach((c,k)=>wig(c,w('Maschinen')+.4+k*.1,4,3));face('maj',1,w('Maschinen'));pop(q(i,'.fr'),w('Maschinen')+.35);wig(q(i,'.fr'),w('Maschinen')+.75,12,3,.12)},
3(i,t,d,e,w){tl.fromTo(q(i,'.zug'),{x:-1200},{x:300,duration:d*.98,ease:'none'},t-.0);lauf(q(i,'.em'),t,e,.07);q(i,'.ln').forEach((c,k)=>tl.fromTo(c,{x:800},{x:-1200,duration:.5,repeat:Math.max(0,Math.floor(d/.5)-1),ease:'none'},t+k*.1));slam(q(i,'.zi'),w('schnell'));wig(q(i,'.zi'),w('schnell')+.25,5,3);face('bot3',1,w('schnell'));tl.from('#bot3',{y:200,duration:.2,ease:'back.out(1.3)'},t);hop('bot3',w('einfach'),50)},
4(i,t,d,e,w){tl.from('#maj4',{x:-600,duration:.35,ease:'back.out(1.1)'},t);tl.from(q(i,'.fa'),{y:900,duration:.35,ease:'back.out(1.3)'},w('dann'));wig(q(i,'.fa'),w('geben'),10,7,.15);tl.from(q(i,'.em'),{x:-500,duration:.35,ease:'back.out(1.2)'},w('geben'));nick(q(i,'.em'),w('auf')+.1,14,5,.15);slam(q(i,'.en'),w('auf'));face('maj4',1,w('auf')+.1);hop('maj4',w('auf')+.1,40)},
};
