# Replay (packaging check, 2026-12-21)

Not the official measurement. The official run is `../sortie/mesure.json` (single run). For this folder the same code was run again with only the output path changed (`../scripts/replay_mesure.py`, `../scripts/replay_key_post.py`; `subtest2.py` unchanged), with `python3 -I -B`.

- `mesure.json`: equal to `../sortie/mesure.json` in every field except `time_utc` (checked by loading both files). `mesure.stdout.txt` equal apart from the time line.
- `key_post.stdout.txt`: the key file produced was byte-identical to `../KEY-PARTIELLE.tsv` (the replay copy is not kept).
- `subtest2.stdout.txt`: the sub-test grid on L1-L12; the setting used (alpha 0.20, beta 2.0) gives M 0.359, 74/156 covered, best shuffled control 0.145, margin 0.214, the figures quoted in the protocol.

Re-run from the target folder: `cd alignment && python3 -I -B scripts/replay_mesure.py` (about one minute; refuses if `replay/mesure.json` exists).
