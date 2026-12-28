# TikTok-Storyvideos (HyperFrames, 1080×1920)

- `pudding-mann/` – eigenständiges erstes Video
- `bueroklammer/`, `pepsi-jet/` – nutzen gemeinsam `engine/` (Figuren, Animation, Stimme, Sound)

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

## Stimme ab dem nächsten Video
Vorgabe: natürliche Betonung und Pausen, nicht robotisch.
- Skript am Stück sprechen lassen, nicht Satz für Satz; kein pauschales Beschleunigen
- ElevenLabs `eleven_v4` mit Regie-Tags (`[pause]`, `[curious]` …) und sparsamen GROSSBUCHSTABEN; liefert Wortzeiten
- Hörproben: Fiete `kHfXYCwbOq00KgBegten`, Markus `IeQubAjK1ujbppIdhJw4` (Auswahl offen)
- Skript etwa ein Viertel kürzer planen, damit es mit Pausen bei rund 60 s bleibt
