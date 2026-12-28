const S={
1(i,t,d,e,w){q(i,'.rain').forEach((c,k)=>tl.fromTo(c,{y:-250},{y:1950,rotation:(k%2?1:-1)*160,transformOrigin:'50% 50%',duration:.95,ease:'power1.in'},t+(k%13)*.17-.45));
 q(i,'.pile').forEach((c,k)=>tl.fromTo(c,{y:-1500},{y:0,duration:.34,ease:'bounce.out'},t+(k<4?1.75+k*.09:k<10?1.05+(k-4)*.08:.1+(k-10)*.09)));
 face('c1',1,w(3)+.1);hop('c1',w(3)+.1,60);arm('c1','L',14,t,.3,Math.floor(d/.3));arm('c1','R',-14,t,.3,Math.floor(d/.3))},
2(i,t,d,e,w){tl.fromTo(q(i,'.spoon'),{x:420,y:-60},{x:0,y:0,duration:.4,ease:'back.out(1.4)'},t+.1);pop(q(i,'.hl, .hr'),t+.15);
 face('c2',1,w(1));['-H','-hb'].forEach(s=>tl.to('#c2'+s,{x:-34,duration:.12,yoyo:true,repeat:5,ease:'sine.inOut'},w(1)));
 tl.to(q(i,'.spoon'),{x:500,y:200,rotation:60,duration:.35,ease:'power2.in'},w(3)+.1);
 tl.to(q(i,'.hl'),{x:-42,rotation:-20,duration:.25,ease:'back.out(3)'},w(5));tl.to(q(i,'.hr'),{x:42,rotation:20,duration:.25,ease:'back.out(3)'},w(5));tl.to(q(i,'.hl, .hr'),{y:60,duration:.3,ease:'power2.in'},w(5)+.35)},
3(i,t,d,e,w){tl.from('#c3',{x:-560,duration:.55,ease:'power2.out'},t);q(i,'.sc').forEach((c,k)=>tl.fromTo(c,{y:0},{y:-16,duration:.12,yoyo:true,repeat:1},t+.5+(k%6)*.07));
 face('c3',1,w(4));arm('c3','R',-12,w(2),.35,3);tl.fromTo(q(i,'.mag'),{scale:0,x:60,y:120,transformOrigin:'50% 45%'},{scale:1,x:0,y:0,duration:.45,ease:'back.out(1.5)'},w(7));tl.to(q(i,'.mag'),{rotation:4,x:14,duration:.5,yoyo:true,repeat:1,ease:'sine.inOut'},w(7)+.5)},
4(i,t,d,e,w){tl.set(q(i,'.slot'),{opacity:0},w(7)+.1);q(i,'.bc').forEach((c,k)=>pop(c,t+.12+k*.11,{duration:.25}));q(i,'.bc').forEach((c,k)=>tl.to(c,{y:-14,duration:.1,yoyo:true,repeat:1},w(3)+k*.05));
 tl.fromTo(q(i,'.arr'),{opacity:0,y:-60},{opacity:1,y:0,duration:.25,ease:'back.out(2)'},w(5));tl.fromTo(q(i,'.tk'),{x:-1100,rotation:-20},{x:0,rotation:0,duration:.45,ease:'back.out(1.3)'},w(7)-.1);tl.to(q(i,'.tk'),{scale:1.08,transformOrigin:'50% 50%',duration:.16,yoyo:true,repeat:3},w(8)+.1)},
5(i,t,d,e,w){tl.fromTo(q(i,'.cal'),{y:-900,rotation:-14},{y:0,rotation:0,duration:.45,ease:'back.out(1.2)'},t);hop('c5',w(2),30);
 tl.fromTo(q(i,'.x2'),{scale:3,opacity:0,transformOrigin:'50% 50%'},{scale:1,opacity:1,duration:.2,ease:'power3.in'},w(6)-.05);tl.set(q(i,'.n5'),{opacity:0},w(6)+.15);tl.set(q(i,'.n10'),{opacity:1},w(6)+.15);
 tl.to(q(i,'.cal'),{x:14,duration:.05,yoyo:true,repeat:5},w(6)+.15);face('c5',1,w(6)+.15);hop('c5',w(6)+.2,70)},
6(i,t,d,e,w){tl.fromTo(q(i,'.row'),{x:560},{x:1850,duration:Math.max(1.2,w(6)-t+.1),ease:'none'},t);tl.fromTo(q(i,'.big'),{y:-420,scale:.4,opacity:0,transformOrigin:'50% 100%'},{y:0,scale:1,opacity:1,duration:.4,ease:'bounce.out'},w(6)-.1);
 tl.from('#c6',{x:-420,duration:.4,ease:'back.out(1.2)'},t+.1);face('c6',1,w(6));tl.fromTo(q(i,'.tag'),{scale:0,rotation:-40,transformOrigin:'30% 0%'},{scale:1,rotation:0,duration:.6,ease:'elastic.out(1,.5)'},w(8)-.05);hop('c6',w(8),50)},
7(i,t,d,e,w){const wr=(s,x)=>tl.fromTo(q(i,s),{opacity:0,scale:.7,transformOrigin:'50% 50%'},{opacity:1,scale:1,duration:.25,ease:'back.out(2)'},x);
 pop(q(i,'.cp'),t+.15,{});wr('.l1',w(2));wr('.l2',w(6));wr('.l3',w(9));tl.fromTo(q(i,'.ul'),{strokeDashoffset:1},{strokeDashoffset:0,duration:.35},w(9)+.3);
 arm('c7','R',12,w(3),.22,Math.max(1,Math.floor((w(9)-w(3))/.22)));face('c7',1,w(9));hop('c7',w(9)+.1,40)},
8(i,t,d,e,w){const m=w(7)-.12;tl.fromTo(q(i,'.shops'),{x:0},{x:-5040,duration:m-t,ease:'power1.inOut'},t);tl.fromTo(q(i,'.road'),{x:0},{x:-5000,duration:m-t,ease:'power1.inOut'},t);
 q(i,'.roof').forEach((c,k)=>tl.fromTo(c,{y:-600,opacity:0},{y:0,opacity:1,duration:.22,ease:'bounce.out'},t+.25+k*(m-t-.5)/6));q(i,'.wh').forEach(c=>rot(c,{rotation:2200,duration:m-t,ease:'power1.inOut'},t));
 tl.to(q(i,'.car'),{y:-10,duration:.12,yoyo:true,repeat:Math.floor((m-t)/.12)},t);tl.set(q(i,'.leer'),{opacity:1},m);tl.fromTo(q(i,'.leer'),{scale:1.08,transformOrigin:'50% 60%'},{scale:1,duration:.2},m);
 q(i,'.lc').forEach((c,k)=>tl.to(c,{y:500,scale:0,rotation:200,transformOrigin:'50% 50%',duration:.28,ease:'power2.in'},m+.12+k*.05));face('c8',1,w(9));hop('c8',w(9),60)},
9(i,t,d,e,w){q(i,'.kb').forEach((c,k)=>tl.fromTo(c,{y:-1700},{y:0,duration:.3,ease:'power2.in'},t+.05+k*(d-1)/22));count(q(i,'.num')[0],0,60,t+.1,Math.max(.6,w(4)-t+.3),String,'none');pop(q(i,'.cnt'),t);
 tl.to(q(i,'.cnt'),{scale:1.18,svgOrigin:'0 0',duration:.14,yoyo:true,repeat:1},w(4)+.35);face('c9',1,w(3));hop('c9',w(4),60);arm('c9','L',-16,w(4),.12,5);arm('c9','R',16,w(4),.12,5)},
10(i,t,d,e,w){pop(q(i,'.q'),t+.15,{});tl.to(q(i,'.q'),{scale:0,duration:.15},w(4));talk('d10',0,1,w(5)-.05,w(8)+.35);pop(q(i,'.bub'),w(5)-.05,{o:'-120 190'});
 tl.from('#d10',{x:-500,duration:.35,ease:'back.out(1.2)'},t+.4);arm('d10','R',-14,w(5),.2,5);face('d10',2,w(8)+.45);face('c10',1,w(8)+.1);hop('c10',w(8)+.1,40)},
11(i,t,d,e,w){q(i,'.hh').forEach(c=>rot(c,{rotation:300,duration:d,ease:'none'},t));q(i,'.mh').forEach(c=>rot(c,{rotation:360*4,duration:d,ease:'power1.in'},t));
 q(i,'.fl').forEach((c,k)=>pop(c,w(4)+k*.05,{duration:.2}));face('c11',1,w(3));hop('c11',w(3),60);tl.to(q(i,'.clk'),{rotation:7,svgOrigin:'0 0',duration:.06,yoyo:true,repeat:Math.max(3,2*Math.floor((e-w(7))/.12)-1)},w(7));tl.to(q(i,'.clk'),{scale:1.06,svgOrigin:'0 0',duration:.3},w(7))},
12(i,t,d,e,w){['w12','k12','l12'].forEach((c,k)=>{const n=Math.floor((w(6)-t)/.13);arm(c,'L',9,t+k*.05,.13,n);arm(c,'R',-9,t+k*.05,.13,n);face(c,1,w(6)-.2+k*.1)});
 q(i,'.pl').forEach((c,k)=>{const x=t+.15+k*(w(6)-t)/12;tl.fromTo(c,{opacity:0,x:0,y:40},{opacity:1,x:(k%2?1:-1)*(90+k*16),y:-420-(k%4)*60,rotation:(k%2?1:-1)*220,transformOrigin:'50% 50%',duration:.7,ease:'power2.out'},x);tl.to(c,{y:700,duration:.6,ease:'power2.in'},x+.7)});
 q(i,'.m2').forEach((c,k)=>tl.fromTo(c,{y:400},{y:0,duration:.25,ease:'back.out(1.5)'},t+.8+k*.12));q(i,'.more').forEach((c,k)=>tl.fromTo(c,{y:-1300},{y:0,duration:.28,ease:'bounce.out'},w(6)-.25+k*.07))},
13(i,t,d,e,w){tl.from('#h13',{x:520,duration:.45,ease:'back.out(1.1)'},w(4)-.25);talk('c13',0,1,w(5),w(12)+.2);arm('c13','R',-14,w(5),.24,7);tl.fromTo(q(i,'.sw1'),{x:-700},{x:0,duration:.35,ease:'back.out(1.2)'},w(5));tl.fromTo(q(i,'.ar1'),{opacity:0},{opacity:1,duration:.1},w(8));
 tl.fromTo(q(i,'.sw2'),{x:700},{x:0,duration:.35,ease:'back.out(1.2)'},w(9));tl.fromTo(q(i,'.ar2'),{opacity:0},{opacity:1,duration:.1},w(12));face('h13',1,w(12));hop('h13',w(12),50);face('c13',2,w(12)+.3)},
14(i,t,d,e,w){tl.fromTo(q(i,'.form'),{y:1200,rotation:12},{y:0,rotation:0,duration:.45,ease:'back.out(1.1)'},t+.05);q(i,'.coin').forEach((c,k)=>tl.fromTo(c,{y:-1300},{y:0,duration:.4,ease:'bounce.out'},w(5)-.4+k*.09));
 tl.fromTo(q(i,'.stp'),{scale:3.2,opacity:0,transformOrigin:'50% 50%'},{scale:1,opacity:1,duration:.2,ease:'power3.in'},w(9)-.05);tl.to(q(i,'.form'),{x:12,duration:.05,yoyo:true,repeat:5},w(9)+.15);face('c14',1,w(9)+.15);hop('c14',w(9)+.2,60)},
15(i,t,d,e,w){tl.fromTo(q(i,'.rec'),{y:-900},{y:0,duration:1.1,ease:'steps(9)'},t);tl.fromTo(q(i,'.sum'),{scale:0,svgOrigin:'0 0'},{scale:1,svgOrigin:'0 0',duration:.3,ease:'back.out(2)'},w(3)-.1);count(q(i,'.num')[0],0,3140,w(3),Math.max(.5,w(5)-w(3)+.5),n=>de(n)+' $');
 tl.to(q(i,'.sum'),{scale:1.1,svgOrigin:'0 0',duration:.14,yoyo:true,repeat:1},w(6)+.2);face('c15',1,w(6));hop('c15',w(6),40)},
16(i,t,d,e,w){tl.fromTo(q(i,'.rw'),{opacity:0},{opacity:1,duration:.1},w(2)-.05);q(i,'.tix').forEach((c,k)=>{const a=(-160+k*140/21)*Math.PI/180;tl.fromTo(c,{x:0,y:0,opacity:0},{x:Math.cos(a)*1300,y:Math.sin(a)*1300,opacity:1,rotation:k%2?200:-200,transformOrigin:'50% 50%',duration:1.1,ease:'power2.out'},w(2)+(k*7%22)*(e-w(2)-.4)/22)});
 tl.from('#c16',{y:560,duration:.35,ease:'back.out(1.4)'},w(2)-.05);pop(q(i,'.sum'),w(3));count(q(i,'.num')[0],0,1253000,w(3),Math.max(.7,w(5)-w(3)+.6),de);face('c16',1,w(5));arm('c16','L',14,w(3),.18,Math.floor((e-w(3))/.18));arm('c16','R',-14,w(3),.18,Math.floor((e-w(3))/.18))},
17(i,t,d,e,w){tl.fromTo(q(i,'.land'),{x:250},{x:-900,duration:d,ease:'none'},t);const n=60,kf=[];for(let k=0;k<=n;k++){const a=Math.PI+k/n*Math.PI*1.6;kf.push({x:470*Math.cos(a),y:150*Math.sin(a),scale:1+.3*Math.sin(a),duration:d/n,ease:'none'})}
 tl.set(q(i,'.pl17'),{x:-470,y:0},t);tl.to(q(i,'.pl17'),{keyframes:kf,duration:d,ease:'none'},t);pop(q(i,'.cnt'),w(3));count(q(i,'.num')[0],0,43,w(3),Math.max(.5,e-w(3)-.7),String);
 q(i,'.stmp').forEach((c,k)=>tl.fromTo(c,{scale:2.6,opacity:0,transformOrigin:'50% 50%'},{scale:1,opacity:1,duration:.16,ease:'power3.in'},t+.25+k*(d-1)/4))},
18(i,t,d,e,w){tl.from('#c18',{y:700,duration:.45,ease:'back.out(1.2)'},t+.1);const a=q(i,'.arm')[0];tl.fromTo(a,{rotation:-32,svgOrigin:org(a)},{rotation:0,duration:.14,ease:'power3.in',svgOrigin:org(a)},w(2)+.1);tl.to(q(i,'.clap'),{y:16,duration:.08,yoyo:true,repeat:1},w(2)+.24);
 tl.fromTo(q(i,'.clap'),{y:700},{y:0,duration:.35,ease:'back.out(1.1)'},t);tl.fromTo('#c18 .shades',{y:-420,rotation:-30,transformOrigin:'50% 50%'},{y:0,rotation:0,duration:.4,ease:'bounce.out'},w(4));hop('c18',w(6),70);arm('c18','L',16,w(4),.2,5);arm('c18','R',-16,w(4),.2,5)},
19(i,t,d,e,w){tl.fromTo(q(i,'.pt'),{y:700,scale:.5},{y:0,scale:1,transformOrigin:'50% 50%',duration:.3,ease:'back.out(1.6)'},w(1)-.1);face('c19',1,w(1)+.15);tl.to(q(i,'.pt'),{scale:1.15,duration:.12,yoyo:true,repeat:3},w(1)+.3)},
20(i,t,d,e,w){const x=w(5);tl.fromTo(q(i,'.hand'),{x:500},{x:0,duration:.35,ease:'power2.out'},t);tl.fromTo(q(i,'.fc'),{x:500},{x:0,duration:.35,ease:'power2.out'},t);tl.to(q(i,'.hand, .fc'),{y:-30,duration:.25,yoyo:true,repeat:1,ease:'sine.inOut'},w(3));
 tl.to(q(i,'.hand'),{x:560,duration:.35,ease:'power2.in'},x);tl.to(q(i,'.fc'),{y:110,rotation:12,transformOrigin:'50% 50%',duration:.22,ease:'power2.in'},x);
 tl.set(q(i,'.dv'),{opacity:0},t);tl.set(q(i,'.dv'),{opacity:1},x+.1);tl.fromTo(q(i,'.dv'),{y:420},{y:0,duration:.28,ease:'back.out(1.5)'},x+.1);tl.to(q(i,'.fc'),{y:-6,rotation:-6,duration:.25,ease:'back.out(2)'},x+.24);pop(q(i,'.no'),x+.35);face('c20',1,x+.95);tl.to(q(i,'.no'),{rotation:8,duration:.1,yoyo:true,repeat:5},x+.6)},
};
