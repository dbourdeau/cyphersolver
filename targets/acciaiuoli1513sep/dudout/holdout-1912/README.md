# Held-out measurements, acciaiuoli1513sep (lead 11296, BNCF Ginori Conti 29.79), 19 Dec 2026

These are the files of the two held-out measurements reported in PR #2791. The review of that PR (20 Dec 2026) noted they were not filed in the repository. No image is included. Images: BNCF public viewer, BNCF0003831109 (825 px).

Both measurements gave a **signal, not a validation**: S was above all 200 shuffled keys and below the bar set beforehand. The second transcription and reading of 21 Dec 2026 (`aligned.txt`, `reading.md`, `score_aligned.py`) supersedes them as evidence for the key. They are kept as the record.

## Layout

- `protocol/`: the pre-registration and its three amendments, with their SHA-256 files. These are in French, as they were written and hashed.
  - `PREREG-GC2979.md` (036d6eb0…) was written before the images were fetched.
  - A1 (f35bd184…) cut the scope to 10 lines because of the 825 px images.
  - A2 (e2de6f18…) enlarged the lexicon.
  - A3 (3fd58455…, hash in `measure1-2vL01-05/GEL-AVANT-MESURE.sha256`) set the lexicon to words of 4 or more letters and replaced the criterion.
- `common/`: the scoring script and everything it reads.
  - `m_cov_A3.py` is the scoring script, and `dec.py` is the decoder it imports.
  - `key.tsv` is `targets/acciaiuoli1513/key.tsv` (5fa690db…).
  - `DELTA-L.tsv` holds the hand shapes used in measure 1. `key-hand.tsv` holds the shapes used in measure 2, as pushed in PR #2791.
  - `lexique-A3.txt` is the frozen lexicon (cc02f5c2…, 16,870 forms). It is built from `lexique.txt` (A2) and three Project Gutenberg Italian texts (pg56498, pg61705, pg61706), counting forms seen at least twice.
  - `m_cov.py` is the earlier PREREG/A1 version of the script. It was not used for either result.
- `measure1-2vL01-05/`: measurement 1.
  - `H-2v_L01-05.txt` is c. 2v cipher lines 1-5, transcribed shape by shape and frozen (9bf42c01…) before any decoding.
  - `GEL-*.sha256` are the freeze manifests. `RESULTAT_MESURE_H.json` and `.date` give the result and its time (2026-12-19T04:47:19Z).
  - `H-decode-brut.txt` is the raw decode.
- `measure2-fable-lines/`: measurement 2.
  - `PLAN-MESURE-F1912.md` is the plan, hashed before scoring, with its manifest `GEL-F1912.sha256`.
  - `T-FABLE-NOUVELLES.txt` holds the new lines transcribed by Claude Fable 5.2 through the API (59 rows; 2v L20 has no cipher sign, so 58 cipher lines; PR #2791 said 59), with mechanical normalisation only. `T-FABLE-CONTROLE.txt` holds lines already seen, used as a non-decisive check.
  - `RESULTAT-F1912-*.json` are the results. `DECODE-CLE-GELEE.txt` is the raw decode.
  - `COMPTES-LIGNES-F1912.tsv` holds the per-line hand counts behind the 19 Dec figures (sure / probable / unread). These are estimates made on the raw decode.
- `SHA256SUMS`: hashes of every file here. The frozen `*.sha256` manifests are kept byte for byte as made, so they name the absolute paths of the machine they were made on.

## Results

| | letters | S | best of 200 | median | criterion (A3) | outcome |
|---|---:|---:|---:|---:|---|---|
| 1: 2v L01-05 (key.tsv + DELTA-L) | 305 | 0.413 | 0.357 | 0.200 | S ≥ 0.55 and ≥ best + 0.20 | signal, not validated |
| 2: 58 new lines (key.tsv + key-hand) | 3,391 | 0.429 | 0.390 | 0.243 | same | signal, not validated |
| check: lines already seen | 433 | 0.400 | 0.340 | 0.205 | not decisive | |
| positive control: 192 of #841 (key.tsv) | 3,263 | 0.638 | 0.337 (50 keys) | 0.249 | calibration | |

S is the share of decoded letters covered by Italian words of 4 or more letters (dynamic programming). The controls are 200 keys with values shuffled within each sign class, including the vowel figures, with seed 20261219.

To recompute, run from this folder:

```
python3 -I common/m_cov_A3.py common/key.tsv common/DELTA-L.tsv common/lexique-A3.txt measure1-2vL01-05/H-2v_L01-05.txt --controls 200 --seed 20261219
python3 -I common/m_cov_A3.py common/key.tsv common/key-hand.tsv common/lexique-A3.txt measure2-fable-lines/T-FABLE-NOUVELLES.txt --controls 200 --seed 20261219
```

On 21 Dec 2026 these files reproduced all three recorded results to four decimals. This was a recomputation on the frozen inputs, not a new measurement. The positive control gave 0.638. Its best control came out at 0.337, where A3 records 0.354: the A3 run used 50 keys in a run that was not saved, so the controls drawn may have differed.

## Departures from protocol (stated, not hidden)

1. **The criterion was replaced before measurement 1.** The PREREG asked for character agreement ≥ 0.85 against a clear text, and no clear text exists. Amendment A3 replaced it with lexical coverage (≥ 0.55 and best control + 0.20). A3 was hashed before H was decoded.
2. **The lexicon was enlarged twice before freezing (A2, A3).** The controls use the same lexicon.
3. **The transcriptions were not blind.** The transcriber of H knew the key, though H was not decoded before freezing. Fable was given no key values, but we saw its raw decode before writing plan 2. Neither the key nor the transcription was changed after that.
4. **The scope was cut** from the last third of the letter to 10 lines (A1), because of the 825 px images.
5. **The transcriptions were weak.** Compared with the second transcription of 21 Dec (`aligned.txt`, sequence alignment per line):
   - Frozen H agrees on 0.67 of tokens with superscript and 0.71 of shapes.
   - Fable's lines agree on 0.74 and 0.80.
   
   Part of the disagreement is notation only: bare "6" here is W = i there. The low S values reflect the transcriptions more than the key.
6. **Neither portion can be measured again.** Both are spent, and no new measurement was made.

Work by Brice Dudout with Claude Opus 5.5 agents (Anthropic). Measure 2's transcription was made by Claude Fable 5.2 through the API.
