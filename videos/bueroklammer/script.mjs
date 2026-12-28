export const title='Die Büroklammer', PAL={K:'#1B1530',W:'#FFF2DA',Y:'#FF5C45',hoodie:'W'};
export const rate='+11%';
export const win=17, tense=[14,16]; // Musik: Triumph ab Szene, Spannung von/bis
export default [
 { text:'Dieser Mann tauscht eine Büroklammer gegen ein Haus.', key:['Haus.'] },
 { text:'Und zwar nur durchs Tauschen.', key:['Tauschen.'] },
 { text:'2005 sitzt Kyle MacDonald am Schreibtisch und träumt vom eigenen Haus.', key:['eigenen','Haus.'], size:86 },
 { text:'Vor ihm liegt eine rote Büroklammer.', key:['rote','Büroklammer.'] },
 { text:'Er stellt sie ins Internet und fragt: „Wer tauscht?“', key:['Internet'] },
 { text:'Dafür bekommt er einen Stift in Fischform.', key:['Fischform.'] },
 { text:'Aus dem Stift wird noch am selben Tag ein Türknauf.', key:['Türknauf.'] },
 { text:'Aus dem Türknauf wird ein Campingkocher.', key:['Campingkocher.'] },
 { text:'Dann ein Generator, dann ein Partyfass mit Leuchtschild.', key:['Partyfass'] },
 { text:'Und dafür gibt ihm ein Radiomoderator ein Schneemobil!', key:['Schneemobil!'] },
 { text:'Es folgen eine Reise, ein Lastwagen und ein Plattenvertrag.', key:['Plattenvertrag.'] },
 { text:'Dafür gibt’s ein Jahr mietfrei wohnen.', key:['mietfrei'] },
 { text:'Die Miete tauscht er gegen einen Nachmittag mit Rockstar Alice Cooper.', key:['Alice','Cooper.'] },
 { text:'Und den gegen eine Schneekugel.', key:['Schneekugel.'], hold:.2 },
 { text:'Klingt nach dem dümmsten Tausch der Welt.', key:['dümmsten'] },
 { text:'Aber ein Schauspieler aus Hollywood sammelt genau diese Kugeln!', key:['sammelt'] },
 { text:'Er gibt Kyle dafür eine Filmrolle.', key:['Filmrolle.'] },
 { text:'Und die Kleinstadt Kipling tauscht die Rolle gegen ein Haus.', key:['Haus.'] },
 { text:'Dort steht heute sogar eine riesige Büroklammer.', key:['riesige'] },
 { text:'14 Tauschgeschäfte in genau einem Jahr.', key:['14'] },
 { text:'Und was liegt in deiner Schublade?', key:['deiner'] },
];
export const fx=[['pop',1,3],['bonk',1,'Haus',.1],['pop',2,0,.1],['pop',2,3],['pop',3,'träumt'],['ding',3,'Haus'],['ding',4,'rote'],['pop',5,'Internet'],['pop',5,'„Wer'],['pop',5,'tauscht'],['whee',6,'einen'],['bonk',6,'Fisch',.1],['pop',7,'wird'],['bonk',7,'Tür'],['rumble',8,'Camping'],['rumble',9,'Generator'],['bonk',9,'Partyfass',.2],['whee',10,'ein'],['pop',11,'Reise'],['pop',11,'Last'],['ding',11,'Platten'],['ticks',12,0],['ding',12,'mietfrei'],['pop',13,'Rockstar'],['ding',13,'Alice'],['bonk',14,'Schnee',.1],['bonk',15,'dümm'],['pop',16,'sammelt'],['ding',16,'Kugeln'],['bonk',17,'Film'],['pop',18,'Kipling'],['bonk',18,'Haus',.1],['rise',18,'Haus',.2],['bonk',19,'riesige',.1],['coins',20,0],['ding',20,'Jahr'],['bonk',21,'deiner'],['rise',21,'Schub',.2]];
