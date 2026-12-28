export const title='Der Krieg gegen die Emus', PAL={K:'#1B1530',W:'#FFF2DA',Y:'#FF9A2E'};
export const win=17, tense=[8,11];
export default [
 { text:'Diese Armee zieht in den Krieg gegen… Vögel.', key:['Vögel.'] },
 { text:'Und die Vögel gewinnen!', key:['gewinnen!'] },
 { text:'1932 fallen in Australien rund 20.000 Emus über die Felder her.', key:['20.000','Emus'] },
 { text:'Sie fressen den Weizen und zerstören die Zäune.', key:['zerstören'], size:100 },
 { text:'Die Farmer sind verzweifelt und rufen die Armee.', key:['Armee.'] },
 { text:'Und die schickt einen Major, zwei Maschinengewehre und 10.000 Schuss Munition.', key:['10.000','Schuss'], size:84 },
 { text:'Klingt nach einer leichten Sache, oder?', key:['leichten'] },
 { text:'Doch die Emus teilen sich auf und rennen einfach weg.', key:['weg.'] },
 { text:'Also legen sich die Soldaten an einem Damm auf die Lauer.', key:['Lauer.'] },
 { text:'Und dann kommen 1.000 Emus auf einmal!', key:['1.000','Emus'] },
 { text:'Aber das Maschinengewehr klemmt.', key:['klemmt.'], size:112 },
 { text:'Nächster Versuch: das Gewehr kommt auf einen Lastwagen.', key:['Lastwagen.'] },
 { text:'Der holpert aber so stark, dass keiner zielen kann.', key:['holpert'] },
 { text:'Und so ein Emu rennt fast 50 km/h schnell.', key:['50','km/h'] },
 { text:'Nach einer Woche sind 2.500 Schuss weg… und fast alle Emus noch da.', key:['noch','da.'] },
 { text:'Der Major vergleicht sie sogar mit Panzern.', key:['Panzern.'] },
 { text:'Der Minister heißt jetzt überall „Minister für den Emu-Krieg“.', key:['Emu-Krieg“.'] },
 { text:'Im Dezember gibt die Armee endgültig auf.', key:['endgültig','auf.'] },
 { text:'Und der Emu? Der steht bis heute im Wappen von Australien.', key:['Wappen'] },
];
export const fx=[['pop',1,'Armee'],['bonk',1,'Vögel'],['pop',2,'Vögel'],['rise',2,'gewinnen'],['bonk',3,0,.1],['rumble',3,'fallen'],['ticks',3,'rund'],['ding',3,'Emus'],['pop',4,'fressen'],['pop',4,'Weizen'],['bonk',4,'zerstören',.1],['pop',5,0],['bonk',5,'rufen'],['bonk',6,'Major'],['bonk',6,'zwei'],['coins',6,'10.000'],['ding',7,'leichten'],['pop',8,'Emus'],['whee',8,'teilen'],['whee',8,'rennen'],['pop',9,'Soldaten'],['pop',9,'Lauer'],['rumble',10,'dann'],['rumble',10,'Emus'],['bonk',10,'1.000'],['bonk',11,'klemmt'],['pop',12,'Versuch'],['bonk',12,'Gewehr',.2],['rumble',12,'Last'],['bonk',13,'holpert'],['bonk',13,'stark'],['bonk',13,'zielen'],['whee',14,'rennt'],['ding',14,'50'],['ticks',15,'2.500',0],['bonk',15,'noch'],['ding',15,'da'],['pop',16,'sogar'],['bonk',16,'Panzern'],['pop',17,'jetzt'],['pop',17,'überall'],['bonk',17,'„Minister'],['pop',18,'Dezember'],['whee',18,'Armee'],['bonk',18,'auf'],['pop',19,'Emu'],['bonk',19,'heute',.15],['ding',19,'Wappen'],['rise',19,'Australien']];
