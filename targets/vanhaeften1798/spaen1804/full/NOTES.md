# Van Spaen's dispatches N° 8, 32, 40 and 54 of 1804 beside their clear copies, from the large images

Status: in progress. The four dispatches are **decoded, not read**. Their text was already known: the ministry's clear copy of the time lies beside each one. Made by Claude Opus 5.6 agents for Brice Dudout, 26 December 2026; no person has checked it.

**Update, same day: `../complete/NOTES.md`.** The three missing views were found where expected, the dispatches are whole, and the 199 sure values added here passed a test on the new pages (44 of 51 occurrences in place).

**Result.** The 57 values proposed from one page of N° 8 passed the test on the other pages: 25 of their 33 occurrences fall at their place in the clear copies; the best of 200 permutations has 10.
Only 20 of the 57 codes occur on those pages, so 37 remain untested. Fourteen of the 57 codes are not on the page they came from: they were misread on the small image, and should not be used.

## Pages

https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/245

| dispatch | cipher | clear copy | groups | sure value in v5 | of these, in place | best of 200 permuted tables |
|---|---|---|---:|---:|---:|---:|
| N° 8, 18 Feb 1804 | 0431 right, 0432 left, 0434 right | 0432 right to 0434 left | 497 | 318 (0.640) | 296 (0.931) | 0.252 |
| N° 32, 9 Jun 1804 | 0292 right | 0293 right | 113 | 83 (0.735) | 79 (0.952) | 0.253 |
| N° 40, 4 Aug 1804 | 0236 right, 0237 left, 0239 right | 0237 right to 0238 right | 475 | 301 (0.634) | 276 (0.917) | 0.239 |
| N° 54, 29 Sep 1804 | 0093 left and right, 0094 left, 0096 right | 0094 right to 0095 right | 667 | 432 (0.648) | 398 (0.921) | 0.218 |

All four pairings hold (test 1). View 0096 right, "date not seen" in `../NOTES.md`, is the end of N° 54.
**Not seen:** the end of the cipher of N° 8 and of N° 40, which should follow on views 0435 and 0240, and the first cipher page of N° 54, which should be on view 0092. Their text is in the clear copies.

## The candidates (test 2)

`PROTOCOL.md` was hashed on our machine before any transcription, with the tables (`FREEZE-1.txt`), and the copies before the first run (`FREEZE-2.txt`); no third-party time stamp. The stretch the candidates come from was left out. Bar: 0.60, and above the 99th percentile of 200 permutations.

| candidates | codes met | occurrences in place | 99th percentile | best permutation | outcome |
|---|---:|---:|---:|---:|---|
| C1, the 57 as committed | 20 | 25 of 33 (0.758) | 0.273 | 0.303 | **passed** |
| C2, same rule, groups copied again (50 values) | 22 | 26 of 35 (0.743) | 0.257 | 0.343 | **passed** |

- **Two codes make up a good part of it**: `50` *s* (6 of 6) and `977-` *de* (6 of 7), both already probable in v5. For values of three letters or more it is 6 of 10 (C1) and 8 of 13 (C2).
- **Codes without a value, or with another value, in v5, now in place:** `49` *um*, `150°` *ar*, `152` *sl*, `584+` *frankrik*, `622` *uertrek*, `660` *toestand*, `784-` *i*, `818` *uri*, `851+` *en* (C2 proposes *hofen*, which does not hold), and `278°` *alliantie* with the figures copied again. One occurrence each.
- **Not in place:** `644"` was proposed as *ouerden*; its three new places all give *ouerde* (*over de*), which the larger table takes, five places out of five; the cut was one letter too long. `47`, `325°`, `871-` and `968"` do not hold as proposed either. For `871-` the new place gives *inzi* (*inzigten*), which agrees with *in*, the 1808 value of Team CIARA, against our *rz*.
- **The 14 misread codes:** `137-`, `270°`, `381°`, `438`, `475`, `478-`, `613°`, `631-`, `647"`, `657+`, `733"`, `758"`, `880°`, `892-`. Their values belong to other numbers (`270°` is `278°`, `438` is `458`, `613°` is `615°`).
- `212"`, reported in `../NOTES.md` as a likely slip for `218"`, is `218"` on the large image.

## A larger table

The same rule, run on the four dispatches together, changes 368 rows of v5: 199 become sure and 169 are probable (`values_1804_full.tsv`). To measure it, the rule was also run four times, each time without one dispatch, and the values it added as sure were counted on the dispatch left out:

| left out | added codes met | occurrences in place | best of 200 permutations |
|---|---:|---:|---:|
| N° 8 | 27 | 28 of 34 (0.824) | 0.176 |
| N° 32 | 12 | 13 of 13 | 0.308 |
| N° 40 | 25 | 24 of 27 (0.889) | 0.222 |
| N° 54 | 25 | 42 of 45 (0.933) | 0.244 |

In all, 107 of 119. This measures the rule, not each row: most rows of the final file rest on these four dispatches and have not been tested anywhere else.
With them, 1,458 of the 1,752 groups carry a sure value (0.832, against 1,134, 0.647, with v5), but that is a fit. `../../key.tsv` is unchanged.

## Why "decoded, not read"

Table v5, which was not built on these letters, gives a sure value to 64 to 74 % of the groups of each dispatch. That is under the 80 % of words asked for a partial reading, and a share of words would be lower than a share of groups. The output is in `decoded.txt`, with nothing supplied.

## What the letters say (from the clear copies of the time)

- **N° 8.** Vienna believes Bonaparte has offered Berlin an alliance. Van Spaen doubts a closer tie between France and Austria, but describes Vienna as very compliant: Cobenzl accepted Champagny's assurances about the troops in Italy, and the king of Sardinia, who asked for a refuge, was told nothing would be done without France. The proposals of St Petersburg were declined. All letters are opened and read, he adds, and much of the news is not suited to the cipher.
- **N° 32.** Vienna is said to be working to make the dignity of German emperor hereditary in the house of Austria, with Bonaparte's help; the new emperor of the French is said to leave the first rank to the German one.
- **N° 40.** A guess, given as such: France has asked Vienna to help bring about peace with England. Then a correction: the courier of 19 July brought Champagny the order to leave if new credentials for Paris were delayed further. Van Spaen expects Vienna to give way.
- **N° 54.** The Austrian government has no centre; each office goes its own way, and the minister Colloredo, though honest, is the main cause. A rumour, which he thinks unlikely, of a secret agreement by which France would give back Mantua.

## Copies

- Cipher: two agents, each alone, without table, clear text or earlier copy (their logs show no other file opened). 1,753 groups with the catchword; they differ in one, `0094L.L09` second group, 858 or 358, settled as 358 on the image. In 19 places one or both marked a doubt, mostly a figure the clerk wrote over (`doubts.txt`). The operator compared nine more lines with the image: no difference. Both copyists are the same model, so a shared error is possible.
- Against the copy made at 900 pixels (`../groups.txt`), 77 of the 485 groups were wrong and 68 had been left open.
- Clear text: one agent, 229 lines, one word doubtful (*werken*, written over).

**Departures from the protocol.** (1) The operator did not make a second full copy of the clear text; the agent's copy was compared with the whole views only. (2) After the pairing test had started, and before the candidate test, the new groups were compared with the old ones, so it was known that 16 places had been misread; tables, files and script were already frozen.

Images: the archive's public scans, not included. Their rights statement was not checked.

## Next step

Views 0092, 0240 and 0435, then other ciphered dispatches of the volume, to test the rows of `values_1804_full.tsv`.

## Files

`groups.txt`, `copy_a.txt`, `copy_b.txt`, `doubts.txt`, `clear.txt`, `decoded.txt`, `alignment.tsv` (each group with its slice of the clear copy), `values_1804_full.tsv`, `result_pairing.txt`, `result_candidates.txt`, `result_extend.txt`.
Marks as in `../PROTOCOL.md`. `python3 test_full.py pairing`, `candidates` or `extend` replays the runs (needs numpy; 7 to 15 minutes each on eight cores; `extend` will not overwrite its three output files).
