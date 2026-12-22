# canales1878: Servando Canales to the Ministry of War, Camargo and Matamoros, April-July 1878 (catalogue 11485)

**State: decoded, not read (no reading_review yet).** Six cipher telegrams of General Servando Canales are decoded with
every slip marked: 163 of 213 cipher words sure (76.5%), 44 probable, 6 holes. The pre-registered held-out test **failed
its absolute bar** (0.811 < 0.85) while clearing the margin over shuffled keys (+0.39). Nothing here has been read by a
person.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9921
(Secretaría de Guerra y Marina, 1878), on Memórica México:
[PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9921.pdf)
(49 pages, SHA-256 a265c7e3f3f2cb454c1a5ce492bdd28f21830b61c551d825ed6116e44e3dffb3, downloaded 22 Dec 2026).
Telegram forms of the Líneas Telegráficas del Gobierno Federal, signed by Servando Canales:

| id | PDF pages | date | from | role |
|---|---|---|---|---|
| key source | 5-6 / 7 | 30 Apr 1878 | Matamoros | cipher telegram and its decipherment of the time |
| 9921-A | 13 | 27 Apr 1878 | Camargo | training |
| 9921-S14 | 14 | 27 Apr 1878 | Camargo | decoded after the test |
| 9921-S29 | 29 | 14 Jun 1878 | Matamoros (to Gen. Manuel González) | decoded after the test (not in entry 11485) |
| 9921-S42 | 42-43 | 19 Jun 1878 | Matamoros | decoded after the test |
| 9921-S46 | 46 | 21 Jun 1878 | Matamoros | decoded after the test (not in entry 11485) |
| 9921-H | 40-41 | 13 Jul 1878 | Matamoros | held out |

Images: Memórica serves the PDF without an account; no reuse licence was found, so no image or crop is in this folder.

## Prior art

- Repository (main 69c4edb7, 22 Dec 2026): no target, lead, PR or issue on Canales or exp. 9921 (`gh search prs/issues`
  "Canales", "9921"; `git grep` on targets/, research/leads.json, unsolved.htm). Our sister target `mierteran1879`
  (exp. 9925, 1879) uses a different system.
- Catalogue vetting of 21 Dec 2026 (entry 11485): no decipherment filed, no DECODE record.
- In the file itself: the decipherment of the time of the telegram of 30 April (p. 7), the key source. On p. 41 the
  ministry noted of the telegram of 13 July "que rectifique su parte en cifras porque no se entiende" and asked Canales to
  resend it. None of the six targets has a decipherment.

## The system and the key

The numbers 1-59 stand for letters in alphabetical order, vowels first:

| numbers | letters |
|---|---|
| 1-15 | o o o u a a a e e e i i i u u |
| 16-37 | b c d f g h j l ll m n ñ p q r rr s t v x y z |
| 38-59 | b c d f g h j l ll m n ñ p q r rr s t v x y z |

`key_K0_pair.tsv` (46 values) comes from `pair_alignment.tsv`, a word-by-word alignment of the telegram of 30 April
(372 numbers) with its decipherment of the time; every one of its values fits the table above, which gives `key.tsv` (K1,
59 values). The table is our reading of the values found, not a key sheet of the time; j, ñ, rr and x are by structure.
The clerks slip often: a neighbouring homophone (4 for a, 16 for d), a dropped or doubled letter, a run written twice.
The clerk of 1878 also paraphrased: where the cipher of 30 April spells *inutil* and *indios*, his decipherment has
*inservible* and *enganchados*.

## Held-out test (verification/)

Written in French, hashed and timestamped by DigiCert (RFC 3161) before each step:

1. `PREREG-11485.md` (protocol; 08:08:08 GMT, 22 Dec 2026): telegram of 13 July held out; criterion lexical coverage
   >= 0.85 and >= best of 200 shuffled keys + 0.30. It declares what the agent had seen before (the pair and a 15-group
   check of its head).
2. `GEL-TRANSCRIPTION-11485` (08:12:21 GMT): `transcription.txt` frozen (SHA-256 dd6250cf...).
3. `GEL-CLE-K1-canales` (08:12:38 GMT): `key.tsv` (1f70bae3...).
4. `MESURE-11485.txt` (08:13:02 UTC): 294 numbers in 14 runs; coverage 0.811, runs fully covered 0.000; 200 shuffled keys
   (seed 1878): best 0.421, mean 0.252. **Criterion not met** (0.811 < 0.85). Not re-run.

`scripts/c_measure.py` (SHA-256 37daaa8a...) was written after the key freeze and before the measurement; it was not
timestamped separately. The word list (29,691 Spanish words, SHA-256 a404de88...) is a local list, not committed. The
freeze was not posted on issue #1023 before the measurement, so the order rests on the RFC 3161 tokens only.
Why it missed: the held-out telegram is the one the ministry could not understand in 1878; its clerk's slips
(*americanrr*, *baaotante*, *nipipgunpunso*) break the segmentation of every run. Decoded after the measurement, it reads
as plain Spanish (`texts/reading_H.md`).

## Readings

Readings in `texts/reading_*.md` (normalised Spanish; `{x}` probable, `[x]` supplied, `[...]` unread, clear words in
italics), notes on every slip and unread run in `reading_notes.md`, raw output in `texts/decryption_*.txt`. Counts are of cipher words only:

| doc | sure | probable | holes | words |
|---|---|---|---|---|
| A (27 Apr) | 28 | 9 | 1 | 38 |
| S14 (27 Apr) | 28 | 4 | 2 | 34 |
| S29 (14 Jun) | 23 | 10 | 3 | 36 |
| S42 (19 Jun) | 20 | 4 | 0 | 24 |
| S46 (21 Jun) | 20 | 6 | 0 | 26 |
| H (13 Jul, held out) | 44 | 11 | 0 | 55 |
| all | 163 (76.5%) | 44 | 6 | 213 |

Sure + probable 97.2%. Two words of S42 (*remitan*, *me*) became sure after a person compared five doubtful figures with
samples of the same hand, no values shown (`review_sheet.tsv`, 22 Dec 2026). The other three figures (98, 68, 64) are confirmed as
written, so they are slips of the cipher clerk. The hashed transcriptions and `texts/decryption_*.txt` keep the first readings. All texts stay *decoded, not read* until another reader records a reading_review.

## Content

The telegrams cover the Lerdist raids across the Rio Grande in 1878 (Escobedo's men hired in Texas, the attack expected on
Reynosa), Canales's lack of money to pay his troops (fiscal year, inspector Cortez, General Soto's 3,000 pesos), and on
13 July a report through Naranjo that American forces were about to cross at Piedras Negras: Canales cannot resist a
formal attack, but no post will be lost without bloodshed; he has told the consul at Brownsville to inform Zamacona in
Washington.

## Still open

- Garbled runs in A, S14 and S29: a second, blind transcription of these runs.
- Other Canales telegrams in exp. 9925 (PDF p. 2-4, 15-16, 25, 33-34, 40, 47), not yet tried with this key.
