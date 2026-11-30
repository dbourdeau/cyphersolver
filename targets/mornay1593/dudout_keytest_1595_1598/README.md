# Key test: the two keys of PR #1044 on Duplessis's ciphers to his wife, 1595-1598

Brice Dudout, with Claude (AI agent), 29 Nov 2026. Sent at Daniel Bourdeau's request on #1044 (30 Nov), so that Shawn Grening can rerun it.

## Question
Do key A (folded alphabet, Loménie → Duplessis, 24 Feb 1595) or key B (alphabet in order, a = 7, Duplessis → Cargroy, 19 Jan 1597), both copied unchanged from the head of #1044 (`6d26e85f`), read the cipher passages in Duplessis's letters to his wife, 1595-1598 (Mémoires et correspondance, 1824-25, vols 6-8, archive.org, public domain)?

## Files
- `gel/PREREG.md`: the pre-registration (in French), written before any key was applied to the test passages. It fixes the material, the rules (those of `check_reading.py` in #1044), the measure and the pass criteria.
- `gel/MANIFEST.sha256`: SHA-256 of every frozen file. `measure.py` refuses to run if a hash differs or a file is missing or extra.
- `gel/TRANSCRIPTION-AVEUGLE.tsv`: blind transcription of the 8 page images (runs T1-T24), checked group by group against `lomenie1595.txt` D1, `duplessis1597.txt` W1-W3 and Beling's `v7v8_figures.tsv` M1-M15. New run not in the repository before: vol. 8 LXXV p. 183 (Angers, 16 Mar 1598), T12-T15.
- `gel/test_runs.tsv`: the test runs derived from it (T2 = C8 to Cargroy, already read "Monbarot", is excluded).
- `gel/key_A_lomenie1595.tsv`, `gel/key_B_duplessis1597.tsv`: the two keys; `gel/ref_*.txt`: each key's own reference passages.
- `gel/PUISSANCE-REF.txt`: the power check on the reference passages only, which fixed the word length (5 letters or more) before the test.
- `gel/measure.py`: the single measure (standard library only).
- `resultats/mesure.json`: our output.

## To rerun
1. Copy the repository lexicon into `gel/`: `cp lang/lexicons/fr.json.gz targets/mornay1593/dudout_keytest_1595_1598/gel/lexique_fr.json.gz` (SHA-256 `f41eefdc…6f`, as listed in the manifest; we did not duplicate it here).
2. Move our `resultats/mesure.json` aside (the script writes a lock and refuses a second run in the same folder).
3. From `targets/mornay1593/dudout_keytest_1595_1598/`: `python3 -I gel/measure.py`. The 200 shuffled controls use a fixed seed, so the output should match ours.

## Result (single run)
| key | L (test) | best of 200 controls | R (own passages) | verdict |
|---|---|---|---|---|
| A Loménie 1595 | 0.045 | 0.189 | 0.790 | fail |
| B Cargroy 1597 | 0.072 | 0.140 | 0.716 | fail |

114 groups, 222 figures; 15 groups contain an isolated 0 (40 ×7, 80 ×3, 60, 70, 130, 160, 201), which has no value in any 1-10 table: another system (Shawn's "third system"). Neither key gives a French word on any of the 23 runs.

Not tested, a hypothesis only: 40 heads the name codes (40 9 64 33, 40 25 87 32, 40 25 99 11 83, 40 80 231) and doubled groups occur (11, 22, 44, 55, 77, 99), which suggests a small nomenclator (40 = "M." ?).

Credits: keys A and B, Shawn Grening (#1044); probable words and vol. 7-12 transcriptions, Andrew Beling (#449); transcription of 25 Oct, Daniel Bourdeau.
