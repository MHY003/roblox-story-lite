# Toon: 2D-Dialogvideos (9:16, deutsch) nach dem Dopamin-Loop

`toon/make.sh stories/<name>` macht aus `stories/<name>/toon.json` das fertige `out/<name>.mp4`
(braucht Node, Playwright mit Chromium, ffmpeg, uv). Beispiel: `stories/leo-tresor`.

## Der Loop
1. **Figur + Risiko + Frist**: Hauptfigur in jeder Szene, etwas steht auf dem Spiel, `deadline` zeigt den Countdown.
2. **Große Frage**: Wer war es? Was ist im Umschlag? Wer ist auf der Aufnahme?
3. **Finte**: Alles deutet auf A (Karten, Gesichter), dann B. Die Zeile der Wendung bekommt `"quiet": true` (Musik weg), die davor eine längere `gap`.
4. **Rehook**: Die letzte Zeile einer Szene öffnet schon die nächste Frage. Das Ende startet eine neue Frist.

## Felder je Zeile
`who`, `say`, `shot` (`two`, `three` oder ein Name = Einzelbild), `face`, `pose`, `gap` (Pause danach, s), `zoom`, `ring` (Handgelenk einkreisen),
`quiet`, `phoneVoice`, `tension` 0-4, `card` { kind, title, big, sub, `on`: Wort, bei dem sie erscheint, `hold`, `focus` },
`deadline` { on, label, target, done, off }, `badge` "LABEL|TITEL" (optional). Zu Szenenbeginn: `scene`, `clock`, `cast`, `place`.
- Figuren: leo, brandt, sandra, polizei, mia (`chars.js`) · Szenen: buero, umkleide, markt (`scenes.js`)
- Gesichter: neutral happy sad cry worried shock scared angry smug evil think
- Posen: down point open heart cross watch paper hide envelope finger hands cheer phone call cash cuffs wrist
- Karten: money photo list envelope cctv deleted phonecam bank call

Stimmen (`voices`): für saubere Aussprache nur `de-*` nehmen. Wirklich verschieden sind sechs: Florian (= Conrad, Killian, Christoph), Jonas (AT), Jan (CH), Seraphina (= Katja, Amala, Tanja), Ingrid (AT), Leni (CH). Höchstens ca. +15 % Tempo, Tonhöhe nicht verstellen. Jede Zeile wird automatisch gleich laut gemacht. `speak` ist eine optionale Aussprachehilfe.

## Gefühlvolle Stimmen und ruhige Erzählweise (Beispiel: `stories/leo-mia`)
- `"engine": "qwen"`: Qwen3-TTS (Apache 2.0) lokal auf der CPU, etwa 5 s Rechenzeit je Sekunde Ton. Jede Figur hat `design` (Beschreibung der Stimme, englisch oder deutsch), `ref` (Satz, aus dem die Stimme entsteht) und `seed`. Jeder Satz wird mit Whisper gegengelesen und bei Fehlern neu gesprochen. Anderer Versuch für einen Satz: `"takes": { "Satzgruppe": 42 }`.
- `"style": { "calm": true, "fade": 0.35, "pause": 0.45 }`: ruhige Musik, Blenden zwischen Orten, natürliche Pausen.
- `who: "erzaehler"` spricht aus dem Off. Umgebung ohne Figuren: `shot` `sky`, `swing`, `house` (Park).
- **Mitmachen**: Karte `choice` (`a`, `b`, `onA`, `onB`, `win`) und `timer: 3` auf `choice` oder `drawing`; dazu eine `gap` von rund 3,3 s. Am Ende eine echte Zwickmühle ohne richtige Antwort.
- `deadline` mit `text` zeigt einen festen Text statt des Countdowns.
- **Folgen**: Karte `follow` (`on`: "folge"), höflich formuliert, einmal pro Video. `"look": "cam"`: Figur schaut den Zuschauer an.
- Gericht (`stories/leo-gericht`): Szenen strasse_tag gehweg gehweg2 gericht · Figuren dame richterin anwalt · Posen reach teddy letter, `sit: "<Figur>"` (sitzt gestürzt am Boden) · Karten key note follow · `shot` `stuhl`
- Schlüssel (`stories/leo-schluessel`): Szenen laden laden2 (`motor`, `gerettet`) buero2 spind (`oeffnet`: Sekunde, `offen`) regal (`regal`: schiebt/weg, `tuer`: Sekunde) geheim · Figur opa · Posen key push · Karten opafoto (`circle`, `ring`: "kind") urkunde (`zwei`) key `num` note `text` · `shot` laden bagger tresor spind tuer tisch · `dir`: Blickrichtung je Figur
- Stella (`stories/leo-schwester`, `stories/leo-stella`): Figur polizei = Leos Schwester Stella (goldener Stern an der Kette) · Szenen wache bahnhof (`zug`: keiner/blau/weg, `fahrt`: Sekunde) laden3 · Karten stern zug datum urkunde `voll` · `shot` pult zuege gleis fenster
- Briefe (`stories/leo-briefe`): Figur helga · Szenen hafen postamt (`offen`: Schubladen) steg (`fahrt`: Sekunde, `schiff`: weg, `koffer`: false) · Karten stempel zahl buch (`nass`, `circle`) verdacht (`gitter`) leer (nur für `timer`) · `shot` ort amt schild lade schiff
- Profilbild: `node toon/profil.mjs <ziel.png>`
- YouTube-Banner und -Profilbild: `node toon/youtube.mjs <ordner>`
- Helfer (`stories/leo-helfer`): `style.musik: false` = nur Stimmen, ohne Musik und Effekte · `dunkel` / `hell` (Sekunde, ab der Licht angeht) · Karten nacht (`circle`) anzeige
- Verrat (`stories/leo-verrat`): Figur richter · Karten mann (Kinderbild, `timer`) rueck (`wait`: Sekunden bis zum Umdrehen)
- Haus (`stories/leo-haus`, eigene Geschichte): Figuren mutter nico vater (`band`: Armband) · Szenen fest einfahrt · Posen glas koffer · Karte familie (`circle`, `focus`) · `ring` mit Pose `watch` kreist das Handgelenk ein
- Mutter (`stories/leo-mutter`, Fortsetzung von Haus): Figuren anna fremde · Szene friedhof (`efeu`: Sekunde, `trauer`) · `shot` stein
- Zwilling (`stories/leo-zwilling`, Fortsetzung von Mutter): Figur theo · Karte liste7 · `stopp` (Standbild mit Pause-Zeichen) · `style.cover` { dur, zeilen, unten, links, fl, rechts, fr }: Titelbild, das schon im ersten Bild des Videos steht
- Szenen: strasse wohnung flughafen park park2 · Figur: nadine · Karten: ticket drawing choice

Prüfen: `node toon/render.mjs <story> sheet` (ein Bild je Zeile) oder `... stills 3.5,7.2`.
