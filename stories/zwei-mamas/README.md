# Zwei Mamas (Part 1/2)

Deutscher Grusel-Short, 9:16, ca. 72 s, mit A/B-Abstimmung in den Kommentaren.

**Auflösung für Part 2:** A ist echt. Auf dem Foto sitzt das Herz (vom Zuschauer aus) rechts und der Pony links.
Bei B ist beides vertauscht: Sie ist das Spiegelbild aus Omas Spiegel.

- `audio.py`: schneidet die Sprachaufnahmen, setzt Pausen, erzeugt Musik/Effekte und `timeline.json`
  (`uv run --no-project --with numpy --with scipy python stories/zwei-mamas/audio.py`)
- `scene.js`: alle 3D-Szenen, Kameras und Texte
- `render.mjs`: `node stories/zwei-mamas/render.mjs sheet | stills 3.5,7 | video`
  (nach `npm install`; mit globalem Playwright: `PLAYWRIGHT=<pfad>`)

Nicht im Repo (per .gitignore): `voice/ich.mp3`, `voice/mama.mp3` (ElevenLabs v4, Flow "Grusel-Short: Zwei Mamas") und das fertige Video.
