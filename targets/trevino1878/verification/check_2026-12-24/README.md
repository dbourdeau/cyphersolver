# Check of the frozen key on fresh material, 24 December 2026

Not a preregistered held-out test: the protocol and the bar are those of `../heldout/README.md`, but no manifest was published
before the measurement (this session could not push). The order rests on the repository's own commits: the cipher of each
telegram was transcribed from the scan and committed (ff7dcaabe29, 8d13da299ac) before it was decoded and before its period
clear text was read at full size (only the 40 dpi thumbnails of the file had been seen). The key is `../../key.tsv`, unchanged
since it was frozen as key 2 on 23 December (`../heldout/gel4/key_v2.tsv`; no value differs).

| Telegram | Period clear text | Numbers | Without a value | Score | Best of 200 shuffled keys | Mean |
|---|---|---|---|---|---|---|
| Naranjo, 9919 f. 6, 30 April 1878 | Ministry's copy, f. 7 (PDF p. 11) | 108 | 0 | **0.927** | 0.369 | 0.296 |
| Naranjo, 9919 f. 15-16, 4 May 1878 | Naranjo's signed draft, f. 17 (PDF p. 23) | 502 | 1 | **0.944** | 0.362 | 0.296 |

Both are above the bar of 23 December (0.85, and 0.25 above the best control).
The 11652 p. 7 telegram (Naranjo, 21 January 1879) has a note of the time at the foot of the sheet, "32 caballos
inservibles" and "los cien caballos": the key gives *treinta y dos caballos inservibles* and *los cien ca‹39›all‹14›o* (39 and 14 have no value in the key; 5 gives o where the note has s).

Run from `targets/trevino1878/verification/`:
`python3 -I heldout/outils/measure_pair.py ../key.tsv ../transcription_9919-06.txt check_2026-12-24/clear_9919-11.txt 200 1878`
and the same with `transcription_9919-15.txt` and `clear_9919-17.txt`.
