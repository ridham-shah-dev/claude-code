# Examples

Two original 2D series made with this skill. Each `ep01/` folder holds what the skill produces for one episode, minus the private files (the series bible and the vote worksheet hold the answers, so they are never published).

| Folder | Length | Made with |
|---|---|---|
| `the-lantern-floor/ep01` | 36.5 s | the first version of the rules (short episode, one voice file per line, edge-tts narration, sound design in `sfx.py`) |
| `sealed/ep01` | 68.9 s | the second version (ElevenLabs lines from `voice_lines.txt`, covers in `covers/`) |

The current skill asks for 50-60 s and one continuous voice take, so `lint_script.py` will flag the length and the missing `voice_script` on these two. They are here to show the look, the structure and the files.

To redraw a frame, open `episode.html` in a browser and call `drawFrame(12.4)` in the console. To re-render the whole video, copy the folder into a project as `series/ep01/` and run `scripts/render.py series/ep01`. The raw voice and sound files are left out to keep the repo small, so a re-render comes out silent unless you add `voice.mp3` or `mix.wav`.
