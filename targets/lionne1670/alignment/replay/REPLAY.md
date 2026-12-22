# Replay (packaging check, 2026-12-21)

Not the official measurement. The official run is `../sortie/mesure.json` (single run). For this folder the same code was run again with only the output path changed (`../scripts/replay_mesure.py`, `../scripts/replay_key_post.py`; `subtest_cv.py` unchanged), with `python3 -I -B`.

- `mesure.json`: equal to `../sortie/mesure.json` in every field except `time_utc` (checked by loading both files); `mesure.stdout.txt` equal apart from the time line.
- `key_post.stdout.txt`: the key file produced was byte-identical to `../KEY-PARTIELLE.tsv` (the replay copy is not kept).
- `subtest_cv.stdout.txt`: identical to `../sortie/subtest_cv.txt`.

Re-run from the target folder: `cd alignment && python3 -I -B scripts/replay_mesure.py` (about one minute; refuses if `replay/mesure.json` exists).
