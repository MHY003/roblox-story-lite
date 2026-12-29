export const title='Der tote Papst vor Gericht', PAL={K:'#1B1530',W:'#FFF2DA',Y:'#35C9C0'};
export const win=16, tense=[10, 11];
export default [
 { text:"Dieser Angeklagte sagt kein Wort.", key:["kein"] },
 { text:"Kein Wunder, er ist seit Monaten tot!", key:["tot!"] },
 { text:"Rom, im Jahr 897: Papst Stephan will sich an seinem Vorgänger rächen.", key:["rächen."] },
 { text:"Das Problem: Der liegt schon im Grab.", key:["Grab."] },
 { text:"Egal! Stephan lässt ihn wieder ausgraben.", key:["ausgraben."] },
 { text:"Die Leiche bekommt ein Papstgewand und wird auf einen Thron gesetzt.", key:["Thron"] },
 { text:"Dann beginnt ein echter Prozess!", key:["echter"] },
 { text:"Stephan soll die Leiche sogar angebrüllt haben.", key:["angebrüllt"] },
 { text:"Und wer antwortet? Ein Diakon spricht für den Toten!", key:["Diakon"] },
 { text:"Rate mal, wer verliert.", key:["verliert."] },
 { text:"Richtig, die Leiche. Schuldig!", key:["Schuldig!"] },
 { text:"Alles, was er je entschieden hat, gilt plötzlich nicht mehr.", key:["nicht"] },
 { text:"Und dann werfen sie ihn in den Fluss!", key:["Fluss!"] },
 { text:"Kurz darauf soll ein Erdbeben die Kirche beschädigt haben.", key:["Erdbeben"] },
 { text:"Viele sehen darin ein Zeichen von oben.", key:["Zeichen"] },
 { text:"Stephan landet selbst im Gefängnis und kommt nie wieder raus.", key:["Gefängnis"] },
 { text:"Und der tote Papst? Bekommt sein Grab zurück.", key:["zurück."] },
 { text:"Danach wird es verboten, Tote anzuklagen.", key:["verboten,"] },
 { text:"Und du denkst, deine Familie ist nachtragend?", key:["nachtragend?"] },
];
export const fx=[['bonk',1,'Angeklagte'],['pop',1,'kein'],['pop',2,0],['bonk',2,'tot'],['bonk',3,'897'],['pop',3,'Papst'],['ding',3,'rächen'],['bonk',4,'liegt',.2],['ticks',5,0],['whee',5,'ausgraben'],['bonk',5,'ausgraben',.12],['ding',6,'Papstgewand'],['bonk',6,'wird'],['bonk',7,0,.2],['bonk',7,'echter',.1],['ding',7,'Prozess'],['bonk',8,'sogar'],['ticks',8,'angebrüllt'],['pop',9,'Diakon'],['pop',9,'spricht'],['pop',10,'Rate'],['pop',10,'wer'],['bonk',10,'verliert'],['bonk',11,'Schuldig'],['ding',11,'Schuldig',.2],['ticks',12,0],['bonk',12,'gilt'],['bonk',12,'mehr'],['whee',13,'in'],['bonk',13,'Fluss'],['bonk',14,'Erdbeben'],['ticks',14,'Erdbeben'],['bonk',15,'Zeichen'],['ding',15,'oben'],['bonk',16,'Gefängnis'],['pop',16,'nie'],['bonk',17,'Bekommt'],['pop',17,'Grab'],['ding',17,'zurück'],['bonk',18,'verboten'],['pop',19,'Und'],['bonk',19,'Familie'],['ding',19,'nachtragend']];
