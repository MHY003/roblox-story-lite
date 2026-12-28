export const title='Emu-Krieg: der Dialog', PAL={K:'#1B1530',W:'#FFF2DA',Y:'#FF9A2E'};
export const win=4, tense=[2,3];
export default [
 { text:'Herr Major! Die Emus haben gewonnen!', key:['gewonnen!'] },
 { text:'Was?! Trotz unserer Maschinengewehre?!', key:['Maschinengewehre?!'], size:100 },
 { text:'Ja! Die sind einfach viel zu schnell!', key:['schnell!'] },
 { text:'Na gut… dann geben wir eben auf.', key:['auf.'], hold:.3 },
];
export const fx=[['pop',1,'Major'],['bonk',1,'gewonnen'],['bonk',2,'Maschinen'],['whee',3,'Die'],['bonk',3,'schnell'],['pop',4,'dann'],['ding',4,'auf']];
