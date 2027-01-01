# pucci1438: Puccio Pucci to Cosimo de' Medici at Ferrara, Florence, 21 Feb 1437/8 (catalogue 2566)

Status: in progress (read in part, 18 Dec 2026; the write-up waits for the sibling and known-key steps under Escalation). Key recovered by Joshua Wicoff (issue #2664, with AI assistance) from the cipher words and the clear text around them; checked and filed in the round 16 review. 263 of 264 cipher signs have a value; by the README strict word rule 48 of 56 cipher words are read (0.857); the eight code numbers are unvalued. Every open piece has an outside blocker (no code list; one sign illegible on the 1272 px image; letters the writer omitted), but the sibling sweep of MAP XLIV and the comparison with the printed Florentine keys are still to do. No write-up yet.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source

Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), filza XLIV, doc. 21, c. 21r-v.
- c. 21r, image 43: https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56470
- c. 21v, image 44: https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56471
- IIIF (curl works, 1272 x 1778 px max): `https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100044/A00000NN.ptif/full/full/0/default.jpg`, NN = 43, 44. The files fetched on 18 Dec 2026 have the SHA-256 the contributor lists in his `sources.tsv` (8c311664... and 3bb868a3...). Images are not in the repository.

Lead: Malcolm McBratney's backfill sweep b174 (PR #495, 12 Nov 2026), promoted as catalogue 2566 (PR #527, 13 Nov 2026).

## The document

One sheet. c. 21r: the heading "Copie di piu l(ette)r[e] copiate usando In q(ue)ste copie quelle ch(e) usa Jl gentile col Reputato"; two letters of Neri di Gino Capponi to Puccio d'Antonio di Puccio copied out (I and II), each closing "xp(o) ti guardi In pisa adi ... di Febr 1437"; then Pucci's own letter begins on the same face, "Ma(n)doti come uedi la copia di due auute da neri" (C.01-C.15). c. 21v: the rest of Pucci's letter (D.01-D.19), "In firenze adi xxj di febraio m cccc xxxvij hora iiij noctis ... tuo Puccio", and the address "Cosimo de medici In ferara".

**Dates corrected (18 Dec 2026, checked on image 43).** The two copied letters are dated at Pisa in February 1437 (Florentine style, so 1438): the second plainly "In pisa adi xviiij di Febr 1437" (19 Feb), the first "In pisa adi xvi[i]ij d Febr 1437", probably the same day or the 17th-18th. The catalogue had "letters of Oct 1437" from the Lombard camp; nothing on the sheet says October or Lombardy. Pucci's own text starts on the recto, not on the verso as the catalogue says.

The heading says the copies use the signs "which the Gentile uses with the Reputato", so the cipher is a private one between two aliases; Pulito, Polito, Furioso, Barbiere, Valore also stand for persons in the clear text.

## The cipher

27 cipher runs of 2-23 signs, 264 signs in all, written inside the clear Italian and set off by the triple-dot sign. The signs are a letter cipher with a few homophones (a: `:` `q` `b`; u: `4` `t`; o: `9` `y`; s: `h` `H`). Separately, eight numbers (40, 42 four times, 43?, 14?, 78 twice) stand where names would go: possible code designations, unvalued.

Files:
- `transcription.txt`: the whole sheet, semi-diplomatic, with the runs marked `‹Gnn ...›` (Wicoff, CC BY 4.0, unchanged).
- `cipher_runs.txt`: the 27 runs, one per line. Measured with `docs/_check_profile.py --measure`: 264 tokens, 26 distinct.
- `key.tsv`: the letter key, 26 signs (25 with a value; `k` open).
- `decryption.txt`: the unedited key output, run by run.
- `reading.md`: the runs with their reading and strict count; the whole sheet in modern Italian and English (Wicoff, CC BY 4.0).

## How the key was obtained (the contributor's account, issue #2664 and supplement 1.0)

1. An earlier AI-assisted analysis by the contributor transcribed the recto (216 positions) and fitted a homophonic key with fifth-order Italian scores (Machiavelli's Istorie fiorentine; Alberti) and the clear text around the runs.
2. A separate reconstruction withheld those solutions and the verso while fitting the recto. Its recto key was locked; the six verso runs were transcribed, locked, and decoded with the key unchanged: 45 of 46 positions assigned, giving `magra`, `adare`, `dare`, `celadra`, `listieno?ermi`, `darebbeparma` (`experiment/transfer/B-literal.tsv`). The transcriber knew the key while classifying the verso signs, so this is a test inside one project, not a blind one.
3. Adjudication: `f` inferred at positions 46 and 248, 47 (`k`) left open, sign 216 reclassified from `x` to `a` (manzo -> marzo). These are the only changes from the fixed-key output.

The clear text gives cribs: "La pratica della pace" in clear at C.14 against `la platica` in G13 and G18; "fermo" in clear near G26. Method: key recovered based on adjacent plaintext (clear passages around the cipher), no contemporary decipherment.

## Review, 18 Dec 2026 (round 16, issue #2664)

- Supplement downloaded from Zenodo (record 25364206, `Pucci-Supplement.zip`, 487,682 bytes) and the report PDF; nothing run from inside it except with `python -I`.
- Key applied by a separate script to the 27 runs of `edition/passages.tsv`: all 27 outputs equal the contributor's revised literal; 264 positions, 263 with a value (only `k`). Reproduced.
- Scan check (IIIF images 43 and 44, crops at 2-4x): runs G01, G03, G04, G05, G06, G08, G13, G14, G15, G16, G17, G24, G25, G26, G27 compared sign by sign with the transcription. All agree in sign count and shape class. One doubt: in G26 the twelfth sign (read `a` = r, "fermi") has the same crossed form as the seventh (`x` = n), while the `a` of G25 just before is a clear lambda; the x/lambda line is the transcription's weakest point (the key note itself says the lambda "usually lacks the upper right ray"), and the contributor's own frozen transcription had `x` at 216 too. Counted as a hole.
- Dates of the copies checked on image 43 (see above).
- Prior art: catalogue vetting of 13 Nov 2026 (DECODE "Puccio", "Capponi", 1437/1438: no record; Tomokiyo italian.htm; Ross 1910; Lasry) and a web search of 18 Dec 2026: no reading of this sheet found. The contributor published his reading on Zenodo on 17 Dec 2026.
- Strict count: 56 cipher words (the contributor's segmentation, `edition/words.tsv`); holes are the letters supplied in l[i]centia, scr[i]ctura, dond[o]lare, g[i]ornata, d[a]rà, the open f?ede, marzo (reclassified sign) and fermi (inferred f, x/lambda doubt): 8. Read 48 of 56 = 0.857. The contributor's own figure is 263 of 264 positions; he does not claim 95% of words.

## Remaining gaps

- G04 position 47 (`k`, "f?ede"): a dark cluster or overwritten fork; blocker: illegible on the 1272 px image (the ink needs the original or a higher-resolution photograph).
- The eight code numbers 40 (I.03), 78 (I.03, I.06), 42 (I.06?, I.09, C.12), 43? (C.10), 14? (C.10): no code list and too few uses; blocker: open-codes / no-key-material. No other letter in this cipher found so far (see Escalation).
- Letters the writer left out (l[i]centia, scr[i]ctura, dond[o]lare, g[i]ornata, d[a]rà): written so; nothing to recover. Counted as holes by the strict rule.
- marzo (G21) and fermi (G26): rest on the x/lambda distinction; blocker: illegible at this resolution.
- Signs `b` and `c` (two uses and one): tentative; blocker: too-short.
- The clear text is fragmentary in places (I.02-18, I.24-26, II.01-04, C.05, C.08-13, D.01-12, D.19): not cipher, not counted.

## Escalation

- Siblings: the contributor cites MAP XLIV doc. 19 and other letters as parallels for names (`edition/numbers.tsv`, `history/`), but reports no other letter in this cipher; the catalogue lead suggests other Puccio or Averardo letters in MAP XLIV, XII and XIII with the same signs. Not swept here. MAP XLIV's other 106 images were not viewed at native size by the b174 sweep.
- Clear pages: the clear text of the sheet itself is transcribed; it gives the cribs. No clear copy of the cipher passages found.
- Known keys: Florentine keys of 1414-1440 printed by Meister (1902) pp. 42-50 and the Dieci di Balìa keys (Gabbrielli, vol. 1, headings by Brice Dudout, issue #610) are cited by the contributor; he reports no period key located. Not compared sign by sign here.
- Print: Ross (1910), Kent and the Morandini inventory carry no reading of doc. 21 (vetting of 13 Nov 2026).
- Key rebuild and retry: the contributor's two reconstructions (recto fitted, verso test) agree on 260 assigned positions.

## Credits

Joshua Wicoff (ORCID 0009-0004-8884-2305): transcription, key and reading, with OpenAI ChatGPT (GPT-6 family, Codex Work Mode) under his direction; Zenodo doi 10.5281/zenodo.25364206 (v1.0, 17 Dec 2026, CC BY 4.0); issue #2664. Malcolm McBratney: the lead (PR #495). Daniel Bourdeau: catalogue entry (PR #527).
