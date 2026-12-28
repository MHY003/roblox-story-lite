export const title='Der Mann, der den Eiffelturm verkaufte', PAL={K:'#1B1530',W:'#FFF2DA',Y:'#2FD6A3'};
export const win=17, tense=[14,16];
export default [
 { text:'Dieser Mann verkauft den Eiffelturm.', key:['Eiffelturm.'] },
 { text:'Und zwar zweimal!', key:['zweimal!'], size:150 },
 { text:'Er heißt Victor Lustig und ist Hochstapler.', key:['Hochstapler.'] },
 { text:'1925 liest er in der Zeitung: Der Eiffelturm ist viel zu teuer.', key:['zu','teuer.'] },
 { text:'Da hat er eine Idee.', key:['Idee.'] },
 { text:'Er fälscht Briefpapier der Regierung.', key:['fälscht'] },
 { text:'Dann lädt er Schrotthändler in ein Luxushotel ein.', key:['Schrotthändler'] },
 { text:'Seine Geschichte: Paris reißt den Turm ab, streng geheim!', key:['streng','geheim!'] },
 { text:'Das klingt sogar logisch, denn der Turm sollte nur 20 Jahre stehen.', key:['20','Jahre'] },
 { text:'Ein Händler beißt an: André Poisson.', key:['beißt','an:'] },
 { text:'Poisson heißt auf Deutsch übrigens… Fisch.', key:['Fisch.'] },
 { text:'Lustig verlangt sogar noch Schmiergeld.', key:['Schmiergeld.'] },
 { text:'Und genau das überzeugt den Händler!', key:['überzeugt'] },
 { text:'Lustig nimmt das Geld und flieht nach Österreich.', key:['flieht'] },
 { text:'Dort wartet er auf die Schlagzeile. Aber… es kommt keine.', key:['keine.'] },
 { text:'Poisson schämt sich zu sehr für die Polizei.', key:['schämt'] },
 { text:'Also fährt Lustig zurück und verkauft den Turm noch mal!', key:['noch','mal!'] },
 { text:'Diesmal geht das Opfer zur Polizei.', key:['Polizei.'] },
 { text:'Lustig entkommt, landet Jahre später aber in Alcatraz.', key:['Alcatraz.'] },
 { text:'Und der Eiffelturm? Der steht immer noch.', key:['steht'] },
];
export const fx=[['pop',1,'verkauft'],['bonk',1,'Eiffel'],['bonk',2,'zweimal'],['bonk',2,'zweimal',.32],['pop',3,'Victor'],['ding',3,'Hoch'],['whee',4,0],['pop',4,'Der'],['bonk',4,'teuer'],['ding',5,'Idee'],['pop',6,'Brief'],['bonk',6,'Regierung'],['pop',7,'Schrott'],['pop',7,'Schrott',.2],['pop',7,'Schrott',.4],['ding',7,'Luxus'],['pop',8,'Geschichte'],['bonk',8,'ab,'],['bonk',8,'streng'],['ticks',9,'nur'],['ding',9,'Jahre'],['whee',10,0],['bonk',10,'beißt'],['pop',10,'André'],['whee',11,'übrigens'],['ding',11,'Fisch'],['pop',12,'sogar'],['coins',12,'Schmier'],['rise',13,'überzeugt'],['rumble',14,0],['pop',14,'nach'],['ticks',15,0],['bonk',15,'keine'],['bonk',16,'schämt'],['pop',17,'zurück'],['rise',17,'noch'],['coins',17,'mal'],['pop',18,'Opfer'],['ding',18,'Polizei'],['whee',19,'entkommt'],['bonk',19,'in',.1],['bonk',19,'Alcatraz'],['pop',20,'Eiffel'],['ding',20,'steht'],['rise',20,'immer']];
