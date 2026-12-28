# "Can you read a tree?", second film (Dec 2026)

Makes `docs/ljs51casebook.mp4`, `.vtt` and `-poster.jpg` (4 min 53 s, 1080p). It replaces the film made by `tools/ljs51_film/`.

1. `script.py`: the narration, with its sources.
2. `python voice.py MODEL_DIR`: Kokoro, voice `bm_george`; writes `vo/` and `build/timing.json` (word times drive the pictures).
3. `python prep.py`: sign boxes, letters, atlas of all signs, background verses.
4. `python render.py cues`, then `python plates.py`: films the real 3D book in The Library (Sultan Hasan complex); no titles over the room.
   `python render.py sheet OUT.jpg 12 30.5`: look at single moments.
5. `python audio.py`: narration, synthesised score and effects, `build/mix.wav`.
6. `python render.py frames 3`: all frames (Playwright with Chrome, ffmpeg with nvenc).
7. `python finish.py`: joins, encodes, captions, poster.

`engine.js` holds the 3D parts (three.js from `docs/library/vendor`), `film.js` the scenes, each a function of film time.
