# Das sechste Kind (Part 1/2)

Grusel-Short mit Abstimmung 1 bis 6, 9:16, ca. 56 s. Das Cover ist fest eingebaut (erste 0,4 s des Videos).

**Lösung für Part 2:** Nummer 4 (türkis). Er wirft nirgends einen Schatten, seine Jacke fehlt an der Garderobe,
und er steht direkt neben dem Erzähler (Nummer 3).

- `audio.py`: `uv run --no-project --with numpy --with scipy python stories/sechstes-kind/audio.py`
- `scene.js`: Szenen, Texte, `window.cover()`
- `render.mjs`: `node stories/sechstes-kind/render.mjs sheet | stills 3,7 | cover --w=1080 | video`

Nicht im Repo: `voice/ich.mp3` (ElevenLabs v4), fertiges Video und Cover.
