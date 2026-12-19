# swet1921 extension: Nos. 621, 619, 676, 322 (catalogue 11197, 11213, 11202, 11214)

Frozen files, as written before the measurement (the protocol files are in French and are kept byte for byte, since their hashes are recorded):
- `PROTOCOLE.md` (621, 619, 676), `PROTOCOLE.sha256`, `FREEZE.sha256`: key, transcriptions, scripts. `PROTOCOLE-B.md`, `PROTOCOLE-B.sha256`, `FREEZE-B.sha256`: 322 (order search) and 193 (negative search). All hashed **locally** only; not published before the measurement (convention of #1014 not met).
- `data/`: frozen transcriptions (`11197`, `11213`, `11202`, `11214`, and `11199` for the negative search) and the two blind second passes (`passe-opus-*.txt`, hashed in `PASSE-OPUS-EXT2.sha256`). Transcriptions are ours, made from the page images; no image is included.
- `scripts/`: `lib.py`, `measure.py`, `config.json` (orders and fills), `digB.py`, `witB.py`, `two.sh`, `sa.c`, `sa2.c` (order search for 322). They read the swet1921 files of the repository and use absolute paths of the author's machine; adapt `ROOT` to replay.
- `results/`: the single measurement of each document (`*.json`, `*.txt` decoded stream, `*.lock` one-shot locks) and the controls of 322 (`witB_11214*`).
- `work/`: the order found for 322 (`obs11214.txt`), digit streams, width scans (322 and 193).
- Not included: three 3.9 MB score tables (`table*.f32`, hashed in `FREEZE-B.sha256`), regenerable with `indicators.score_table()`; compiled binaries.

Reading: `FICHE-LECTURE.md` (every word, class and reason; two rates per document), `SECOND-PASS.md` (blind second transcription pass of 621 and 676).
