# TikTok-Storyvideos (HyperFrames, 1080×1920)

- `pudding-mann/` – eigenständiges erstes Video
- `emu-dialog/` – 10-Sekunden-Dialog mit zwei kostenlosen Stimmen (Dialog erfunden)
- `bueroklammer/`, `pepsi-jet/`, `eiffelturm/`, `emu-krieg/` – nutzen gemeinsam `engine/` (Figuren, Animation, Stimme, Sound)

Bauen (im Videoordner, `hyperframes` im PATH):

    ../engine/make.sh             # Stimme, Timing, Sound, index.html
    ../engine/shots.sh stills     # zwei Standbilder je Szene zur Kontrolle
    hyperframes render . -q delivery -o video.mp4

## Fakten: Die Büroklammer
Start 12.7.2005, Haus in Kipling (Saskatchewan) 12.7.2006, 14 Tauschgeschäfte.
- https://en.wikipedia.org/wiki/One_red_paperclip
- https://www.cbc.ca/news/canada/from-paper-clip-to-house-in-14-trades-1.573973
- https://mymodernmet.com/kyle-macdonald-one-red-paperclip/ (Corbin Bernsen, Schneekugeln)

## Fakten: Der Pepsi-Kampfjet
7.000.000 Punkte, 10 Cent je Punkt, Scheck 700.008,50 $ plus 15 Punkte, Urteil 5.8.1999.
T-Shirt 75 und Lederjacke 1.450 Punkte laut Urteilstext (Salon nennt abweichend 80 und 1.200).
Die 750.000 $ stammen nur aus einer Quelle, daher „soll“. Jetwert je nach Quelle 23 bis 37 Mio. $.
- https://law.justia.com/cases/federal/district-courts/FSupp2/88/116/2579076/
- https://en.wikipedia.org/wiki/Leonard_v._Pepsico,_Inc.
- https://www.salon.com/2022/11/19/pepsi-wheres-my-jet-netflix-pepsi-point-scandal/
- https://www.newsweek.com/what-happened-john-leonard-sued-pepsi-wheres-my-jet-netflix-1760569

## Fakten: Der Mann, der den Eiffelturm verkaufte
Betrug 1925, Käufer André Poisson, gefälschtes Regierungspapier, Schmiergeld, Flucht nach Österreich, zweiter
Versuch flog auf, später Alcatraz. Genehmigung des Turms ursprünglich 20 Jahre. Die offizielle Turm-Seite
nennt die Geschichte wahr; Einzelheiten beruhen aber auf Erzählungen und sind wohl ausgeschmückt.
- https://www.toureiffel.paris/en/news/history-and-culture/who-sold-eiffel-tower
- https://www.smithsonianmag.com/history/the-smoothest-con-man-that-ever-lived-29861908/
- https://en.wikipedia.org/wiki/Victor_Lustig

## Fakten: Der Krieg gegen die Emus
Major Meredith, zwei Lewis-Gewehre, 10.000 Schuss, rund 20.000 Emus; nach einer Woche 2.500 Schuss verbraucht
bei 50 bis 200 toten Emus; Rückzug 10.12.1932. „Überall“ beim Spitznamen des Ministers ist zugespitzt.
Nicht im Video: Meredith meldete am Ende 986 tote Emus (umstritten).
- https://en.wikipedia.org/wiki/Emu_War
- https://www.nationalgeographic.com/history/article/australian-emu-war-history
- https://www.scientificamerican.com/blog/running-ponies/the-great-emu-war-in-which-some-large-flightless-birds-unwittingly-foiled-the-australian-army/

## Stimme (ab Eiffelturm)
Vorgabe: natürliche Betonung und Pausen, nicht robotisch.
- Skript am Stück sprechen lassen, nicht Satz für Satz; höchstens 5 % schneller
- ElevenLabs `eleven_v4`, Stimme Fiete `kHfXYCwbOq00KgBegten`, Regie-Tags (`[pause]`, `[curious]` …), wenige GROSSBUCHSTABEN
- Aufnahme als `voice/take.mp3` ablegen, dann im Videoordner:

      python ../engine/voice.py && mv voice/timings.json voice/ref.json   # nur Referenz für die Wortzeiten (edge-tts)
      python ../engine/align.py voice/take.mp3 [tempo]                    # numpy, numba
      python ../engine/voice11.py voice/full_src.wav voice/words.json
      node ../engine/build.mjs && python ../engine/sound.py               # nicht make.sh

- Figuren-IDs dürfen nicht `s1`, `s2` … heißen, so heißen schon die Szenen

## Ersatzstimme, wenn das ElevenLabs-Guthaben leer ist
**Festgelegt: Qwen3-TTS VoiceDesign** (siehe unten, Muster: `emu-dialog/rollen.json`). Jonas und Chatterbox wurden als zu leblos verworfen.

Verworfen: Jonas `de-AT-JonasNeural` (edge-tts, kostenlos). Betonung und Pausen je Sinnabschnitt in einer `regie.json`:

      python ../engine/voice_edge.py regie.json voice/take.wav [staerke]   # edge-tts, numpy
      python ../engine/voice11.py voice/take.wav voice/take.words.json

Microsoft liefert für andere de-DE-Männernamen (Florian, Conrad, Killian) inzwischen nur noch Christoph.

Mit mehr Ausdruck: Chatterbox mit Vorlagen aus dem Datensatz Thorsten-Voice (CC0, `engine/stimmen/`), 7 % höher, 9 % schneller.
Jeder Satz wird per Spracherkennung geprüft; Zeilen mit „PRÜFEN“ umformulieren (z. B. scheitert „Stundenkilometer“).

      python ../engine/voice_chatter.py regie.json voice/take.wav   # Python 3.11: chatterbox-tts, soundfile, faster-whisper, setuptools<80

### Qwen3-TTS (gewählt)
Qwen3-TTS VoiceDesign (Apache-2.0), Stimme und Gefühl per Beschreibung in `rollen.json`:

      MODEL=<Modellordner> python ../engine/voice_qwen.py rollen.json voice/qw.wav 5   # Python 3.12: qwen-tts, faster-whisper
      python ../engine/voice11.py voice/qw.wav voice/qw.words.json

Modell: huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (4,5 GB). `sound.py` mischt jetzt auf rund -11,5 LUFS, Stimme verdichtet.

**Ganze Story-Videos** mit fester Erzählerstimme (`engine/stimmen/erzaehler.flac`, mit VoiceDesign entworfen), Muster `tanzwut/`:

      MODEL=<Ordner Qwen3-TTS-12Hz-1.7B-Base> python ../engine/voice_story.py 3   # rund 4 Minuten
      python ../engine/voice11.py voice/story.wav voice/story.words.json

Nicht das ganze Skript am Stück sprechen lassen: VoiceDesign verschluckt dann Sätze und macht lange Pausen.

## Fakten: Flugzeug-Esser und Tanzwut (geprüft über Websuche, Quellseiten waren hier nicht direkt abrufbar)
- Michel Lotito: Cessna 150 in rund zwei Jahren (1978–1980), rund 9 Tonnen Metall, Messingplakette gegessen, Bananen machten Sodbrennen (guinnessworldrecords.com, Wikipedia). Dass er das Flugzeug ganz aufaß, wird vereinzelt bezweifelt (allthatsinteresting.com). „Sechs Autos“ = 9 t / 1,5 t.
- Tanzwut 1518: 34 Mittanzende nach einer Woche, bis zu 400 im August, „zu heißes Blut“, Musikverbot, Kapelle, Ende im September. Bühne und Musiker nur aus späteren Chroniken, daher „angeblich“. Todeszahlen und rote Schuhe weggelassen, unbelegt.

## Fakten: Huhn ohne Kopf und toter Papst (nur über Websuche geprüft)
- Mike, Fruita (Colorado), 10.9.1945 bis März 1947, 18 Monate, Pipette, 25 Cent, bis 4.500 $ im Monat, jährliches Fest: belegt. Erstickungstod im Motel: offizielle Version, umstritten. Körner picken und Nachahmer: in der Suche nicht bestätigt.
- Leichensynode 897: ausgegraben, Gewand, Thron, Diakon, Urteil ungültig, Tiber, Stephan in Haft erwürgt, Verbot 898: belegt. Anbrüllen: nur Überlieferung. Erdbeben: laut manchen Quellen schon während des Prozesses.
- `voice/wahl.json` ({"Abschnitt":Fassung}) überstimmt die automatische Auswahl von `voice_story.py`.

## Aufforderung zum Folgen
`folgen(x,y,s)` in scenes.mjs zeichnet den Knopf, `folgeKlick(i,zeit)` in anim-scenes.js lässt ihn auf GEFOLGT springen. Zweimal je Video: direkt vor dem Höhepunkt und im letzten Satz. `bumm` ist der Explosionston.

## Fakten: explodierender Wal und Soldat Bär (nur über Websuche geprüft)
- Wal, Florence (Oregon), 12.11.1970: acht Tonnen, halbe Tonne Dynamit (20 Kisten), Auto rund 400 m entfernt zerstört, Großteil blieb liegen, Park seit 2020: belegt. 20 Stangen als Rat: „soll“. Auto: je nach Quelle vom Warner selbst oder seinem Vater, deshalb „Familie“.
- Wojtek: Kauf 1942 im Iran, Bier, Ringen, Schiff nach Italien, Wappen, Zoo Edinburgh: belegt. Offizielle Aufnahme, Beförderung: mehrere Quellen, teils Legende. Munition tragen: umstritten („soll“). Besuche im Zoo: „sollen“. Zigaretten absichtlich weggelassen.

## Kinobild-Stil (ab `wal-3d`)

Fotorealistische Bilder statt Zeichnungen, Skelett in gelber Regenjacke als wiederkehrende Hauptfigur, Du-Perspektive, 40 bis 45 s, Untertitel mit 1 bis 2 Wörtern.
Ablauf im Videoordner: `script.mjs` → `engine/voice_story.py` + `voice11.py` (Stimme), `bilder.json` → `engine/bilder.py` (Bilder), `engine/film.py tiefe` (Tiefenkarten), `szenen.json` (welches Bild ab welchem Wort) → `engine/klang.py` → `engine/film.py film name.mp4`.
Realistische KI-Bilder: beim Hochladen auf TikTok den Schalter „KI-generierter Inhalt“ einschalten.

## 3D-Trickfilm-Stil (ab `malloy`)

Echte 3D-Figuren mit Blender (bpy, nur Prozessor), klare Gliederung mit Anzeige „VERSUCH 1–7“, Stempel „ÜBERLEBT!“ und Folgen-Knopf.
Ablauf im Videoordner: `script.mjs` → `engine/voice_story.py` + `voice11.py` (Stimme) → `szenen.py plan` → `szenen.py probe i/n szene anteil…` (Standbilder prüfen) → `szenen.py film i/n` (Bilder nach `roh/f`, zwei Prozesse, rund 75 Minuten, setzt nach Abbruch fort; geänderte Szene: ihre Bilder löschen und neu starten) → `ton.py` → `engine/fertig3d.py malloy.mp4`.
`engine/figur.py` = Figuren, `engine/szene3d.py` = Kulissen, Kamera, Teilchen. `overlay.json`: gelbe Wörter, Versuche, Stempel, `frei` = Szenen ohne Anzeige vor dem Gesicht.

## Fakten: Michael Malloy (nur über Websuche geprüft)
- New York, Winter 1932/33: Lebensversicherung, Gratis-Schnaps, Frostschutzmittel, Rattengift, verdorbene Sardinen mit Teppichnägeln, Schnee und Wasser, Taxi mit 45 mph (rund 70 km/h), Tod durch Gas im Februar 1933, Exhumierung, vier Hinrichtungen in Sing Sing, einer im Gefängnis: belegt. Drei Wochen Krankenhaus: nicht alle Quellen nennen die Dauer.
- Zählung „sieben Versuche“ ist unsere Zusammenfassung; auch Terpentin, Pferdesalbe und Austern in Methanol sind überliefert.
- Quellen: en.wikipedia.org/wiki/Michael_Malloy, smithsonianmag.com/history/the-man-who-wouldnt-die-89417903, allthatsinteresting.com/michael-malloy

`engine/natur.py`: böse Wolke, Blitz, Röntgen-Skelett, Feuer, Tannen, Truck, Regen (ab `sieben-blitze`). `overlay.json` kennt außerdem `ende` (Satz, ab dem die Anzeige verschwindet) und `knopf` (Höhe des Folgen-Knopfs). Verkohlte Figuren behalten ihre Hautfarbe und bekommen nur Rußflecken.

## Fakten: Roy Sullivan, sieben Blitze (nur über Websuche geprüft)
- 1942 Wachturm (Bein), 1969 Truck (Augenbrauen), 1970 Garten (Schulter), 1972 Wachhaus (Haare), 1973 Wolke folgte ihm laut eigener Aussage (Haare), 1976 Spaziergang, 1977 Angeln (Kopf): belegt, Guinness-Rekord. Zeugen gab es bei keinem Einschlag.
- Wasserkanister, Bär mit Forelle: mehrere Quellen. „22. Bär“ ist nur Roys eigene Angabe, daher „angeblich“. Chef verabschiedet sich bei fernem Donner: überlieferte Anekdote.
- Bewusst weggelassen: sein Tod 1983.
- Quellen: en.wikipedia.org/wiki/Roy_Sullivan, guinnessworldrecords.com (Januar 2023), mentalfloss.com/article/66863

## Offene Fragen als Erzählkette (ab `marathon`)
Jede Antwort öffnet sofort die nächste Frage, die größte Frage bleibt bis kurz vor Schluss offen. `overlay.json` → `fragen`: `[[satz,wort],[satz,wort],"TEXT",art]` = Schild erscheint, wird gelöst; art 0 bleibt offen, 1 gelöst (grün), 2 nein (rot).
`engine/requisiten.py`: Sonne, Oldtimer, Ratte, Puppen (Publikum), Giftflasche, Apfel. `figur.py`: `sport=Nummer` (Trikot, kurze Hose), `hut='haar'`. `szenen.py bilder i/n szene anteil…` berechnet einzelne Filmbilder in voller Güte. `SAAT=…` vor `voice_story.py` gibt andere Sprachfassungen.

## Fakten: Olympia-Marathon 1904 (nur über Websuche geprüft)
- Lorz: Krämpfe, Autofahrt (10 bis 11 Meilen), Auto kaputt, als Erster im Ziel, „nur ein Witz“, disqualifiziert, gewann 1905 den Boston-Marathon: belegt.
- Hicks: Wasser verweigert, Ei, Brandy, Strychnin, Halluzinationen, gestützt ins Ziel, Gold: belegt. 32 Starter, 14 im Ziel, etwa 32 Grad (90 °F).
- Garcia: innere Blutungen durch Staub, mehrere Quellen. Carvajal: Äpfel, Krämpfe, Vierter; Nickerchen nur überliefert, daher „angeblich“.
- Bewusst weggelassen: wilde Hunde (gilt als Legende), Durst-Versuch des Veranstalters (unklar).
- Quellen: olympics.com „The strange case of the St Louis 1904 marathon“, popsci.com, en.wikipedia.org (Men's marathon 1904, Frederick Lorz), allthatsinteresting.com/1904-olympic-marathon

## TikTok-Sound statt eigener Musik (ab `paket`)
Das Video enthält nur Stimme und Geräusche (`engine/geraeusche.py`). Der Song kommt erst beim Hochladen in der TikTok-App dazu („Sound hinzufügen“, Originalton 100, Sound 10 bis 15): So zählt das Video zum Sound, und es steckt keine geschützte Musik in der Datei.
Stand 31.12.2026 (nur über Suchauszüge): „Voyage Voyage – Electro Edit“ (Freestyle Music Hits) rund 292.000 Videos, 23 % aus Deutschland (tokchart.com). Original rund 124 BPM. Creator Rewards: bei Videos mit fremder Musik kann TikTok die Vergütung streichen; ob In-App-Sounds dort erlaubt sind, ist ungeklärt.
Neu in `requisiten.py`: `Kiste`, `Flieger`, `laderaum`, `dose`, `palme`, `eiffelturm`, `glockenturm`. `figur.py`: `sport='ohne'` = oben ohne mit kurzer Hose.

## Fakten: Reg Spiers, der Mann im Paket (nur über Websuche geprüft)
- London 1964, Speerwerfer, Geldbörse mit Ersparnissen gestohlen, Geburtstag der Tochter, Zahlung durch den Empfänger, Kiste von John McSorley, Aufschrift Farbe, rund 24 Stunden Nebel, Dose auf der Kiste und verärgerte Arbeiter in Paris, Bombay vier Stunden kopfüber, ausgezogen, 63 Stunden bis Perth, Loch in die Wand, Anzug, per Anhalter nach Adelaide, Frau glaubte ihm erst nicht, McSorley alarmierte die Presse, Fracht nie bezahlt: mehrere Quellen.
- Abweichungen: Verspätung 24 oder 28 Stunden; Dose oder Flasche; Fluglinie verzichtete oder er weigerte sich. Dass er vergaß, sich zu melden: Ripley's.
- Bewusst weggelassen: spätere Verurteilungen wegen Drogen.
- Quellen: bbc.com „The man who posted himself to Australia“, en.wikipedia.org/wiki/Reg_Spiers, ripleys.com/stories/reg-spiers, australiantimes.co.uk

Achtung bei `szenen.py`: Nach jedem `bild(t)` alle Objekte mit `update_tag()` markieren (siehe `paket`), sonst rechnet Blender nach einem Szenenwechsel Hände riesengroß. Vor dem langen Rechnen `TROCKEN=1 … szenen.py film 0/1` laufen lassen: findet Skriptfehler in Sekunden.

## Schneller 3D-Ablauf (ab `gartenstuhl`, gilt für alle neuen Filme)
Nicht mehr mit Cycles rechnen. `engine/schnell3d.py` zeichnet dieselben bpy-Szenen mit einem eigenen OpenGL-Shader (nur Prozessor nötig): unter 1 s statt 7–8 s je Bild, ganzer Film in Minuten statt Stunden.
1. `script.mjs` schreiben, Stimme im Hintergrund starten (`voice_story.py 2`, `voice11.py`; Modell wird je Sitzung neu geladen).
2. Gleichzeitig `szenen.py` mit `from helfer import *` bauen; bis die Stimme da ist, mit geschätzter `voice/timings.json` testen.
3. `GROB=.2 ../engine/py3d.sh szenen.py probe 8 alle .03 .35 .65 .95` → `roh/p.jpg`: **jede Szene mehrfach ansehen, bevor der Film gerechnet wird** (ganzer Film in rund 30 s, auf drei Prozesse verteilt).
4. `szenen.py cover` + `engine/cover.py "ZEILE 1" "ZEILE 2" "unten"` → `cover.png`. **Jedes Video bekommt ein Cover**; es steckt auch als erste zwei Bilder im Film. Gesicht freihalten, Text zwischen y 240 und 1680.
5. `../engine/film.sh name.mp4` rechnet fehlende Bilder, mischt den Ton, setzt zusammen.
Zahlen und Schriften im 3D-Bild immer außerhalb von 69–77 % der Bildhöhe halten, dort liegen die Untertitel. Den fertigen Film mit Untertiteln prüfen, nicht nur die Proben.
Gemessen (4 Kerne): Bilder und Zusammensetzen 12 Minuten für 76 s Film; Stimme 24 Minuten für 2 Fassungen, läuft nebenher.
Geräusche: `fertig(abstand=15,spitze=10)` hält sie im Mittel mindestens 15 dB unter der Stimme, Spitzen 10 dB darunter, beim Sprechen noch leiser (Nutzerwunsch: nicht lauter stellen).

## Fakten: Larry Walters, Gartenstuhl (nur über Websuche geprüft)
- 2.7.1982, San Pedro (Kalifornien), 42 Heliumballons (andere Quellen 43 oder 45), rund 16.000 Fuß (4.900 m), Seil riss zu früh, Luftgewehr fiel herunter, Piloten meldeten ihn, Stromleitung in Long Beach, 20 Minuten Stromausfall, „A man can't just sit around“: belegt (Wikipedia, Snopes, Smithsonian).
- Strafe: 4.000 $ gefordert, nach Einspruch 1.500 $; daher „soll zahlen“. Stuhl heute im National Air and Space Museum. Stromausfall war tagsüber, im Film zur Verdeutlichung abends.
- Bewusst weggelassen: sein Tod 1993.
- Sound: „Major Tom (Völlig losgelöst)“, passt inhaltlich; aktueller Trend nicht belegt.

## Fakten: Zitronensaft-Räuber (nur über Websuche geprüft)
- 6.1.1995, zwei Banken im Raum Pittsburgh ohne Maske, Zitronensaft im Gesicht; Polaroid-Test ohne Gesicht auf dem Bild; im April nach TV-Bericht binnen rund einer Stunde verhaftet; „But I wore the juice“; 24½ Jahre Haft; Aufhänger der Dunning-Kruger-Studie (1999). Quelle: https://en.wikipedia.org/wiki/1995_Greater_Pittsburgh_bank_robberies
- Vereinfacht: Er war nicht allein (Komplize, wenige Tage später gefasst, 5 Jahre); die Überfälle waren bewaffnet, im Film bewusst ohne Waffe. Der echte Name fällt im Film absichtlich nicht, die Figur ist frei erfunden gezeichnet. „Danebengeknipst“ ist nur die Vermutung der Ermittler („wohl“).
- Sound: „panzerknacker.wav“ (LENNSKO) passt inhaltlich, TikTok-Trend nicht belegt.

## Kanal „Irrwahr“ (ab `selbstsuche`)
Name aus „irre“ und „wahr“, Handle @irrwahr (am 2.1.2027 auf TikTok kein Profil gefunden; @echtpassiert ist vergeben). Serienschild: `overlay.json` → `serie`: `[[satz,wort],[satz,wort],"IRRWAHR · FOLGE 7"]`, am Ende „NÄCHSTE FOLGE“ mit konkretem Ausblick. Gezählt werden die 3D-Trickfilme (malloy = 1). Cover unten: „Irrwahr · Folge N“. Profilfoto: `kanal/profilfoto.png` (`PROFIL=1 … szenen.py cover`, dann `engine/profil.py`), Markenfarben Violett und Gelb.
**Folge 8 ist versprochen:** Jack, der Pavian im Stellwerk (Südafrika, 1880er, rund neun Jahre, angeblich nie ein Fehler). Figur `AF`, Lok, Signal und Hebel stehen schon in `selbstsuche/szenen.py`. Quelle: https://en.wikipedia.org/wiki/Jack_(baboon)

## Fakten: Die Frau, die sich selbst suchte (nur über Websuche geprüft)
- August 2012, Eldgjá, Island: umgezogen und frisch gemacht, nicht wiedererkannt, vom Busfahrer vermisst gemeldet, Beschreibung rund 160 cm, dunkle Kleidung; sie erkannte sich darin nicht und suchte mit; rund 50 Leute zu Fuß und mit Fahrzeugen; gegen 3 Uhr nachts fiel es auf. Quellen: mentalfloss.com/article/655153, nbcnews.com (flna974158), grough.co.uk 29.8.2012, npr.org 29.8.2012
- Hubschrauber der Küstenwache: je nach Quelle vorbereitet oder durch Nebel verzögert, daher „startklar gemacht“.
- Erfunden oder ausgeschmückt: Steckbrief mit Foto, Schaf, „Moment mal“-Satz, die Scham. Herkunft der Frau bewusst weggelassen.
- Sound-Vorschlag: „Clumsy Situations“ (Eitan Epstein Music), Evergreen, kein belegter aktueller Trend.
- Rechenzeit hängt stark vom Rechner ab: Ohne bf16-Befehle Stimme mit `STAPEL=3` starten (rund 2 Minuten je Dreiergruppe, allein laufen lassen), Film 20 bis 30 statt 10 Minuten.
