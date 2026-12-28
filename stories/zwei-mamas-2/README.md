# Zwei Mamas (Part 2/2)

Auflösung von Part 1 plus neuer Twist, 9:16, ca. 62 s.

**Lösung des Rätsels:** Beim Blitz (Sekunde 32) landet der Junge in der Spiegelwelt. Ab da ist das ganze Bild gespiegelt
(Herz, Pony, Poster), nur er selbst nicht. Auch die Spieluhr-Melodie läuft ab dort rückwärts.

- `audio.py`: Sprache schneiden, Musik/Effekte, `timeline.json` (`uv run --no-project --with numpy --with scipy python stories/zwei-mamas-2/audio.py`)
- `scene.js`: Szenen, Texte und Cover (Kopie des Baukastens aus Part 1 mit neuen Einstellungen)
- `render.mjs`: `node stories/zwei-mamas-2/render.mjs sheet | stills 3,7 | cover --w=1080 | video`; `cover` erzeugt die Cover für Part 1 und Part 2

Nicht im Repo: `voice/ich.mp3` (neu), `voice/mama.mp3` (dieselbe Aufnahme wie Part 1), fertiges Video und Cover.
