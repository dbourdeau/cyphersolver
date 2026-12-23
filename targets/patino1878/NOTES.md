# patino1878: Bruno Patiño, Morelia, to the Secretary of War, 9 and 10 April 1878 (catalogue 11483) [decoded, not read; no held-out test, key proposed, not validated]

**State: decoded, not read; no held-out test, key proposed, not validated.** This is a key only. 105 values of the code come from one telegram and its decipherment of the time. They cover
29 of 71 numbers in the telegram of 10 April and 8 of 24 in that of 9 April: names and small words, no sentences. No held-out
test was possible. No person has checked the images or the texts.

## The documents

AHSEDENA, Fondo Operaciones Militares, exp. XI/481.4/9920, on Memórica México ([PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9920.pdf), SHA-256 `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc`, downloaded
22 Dec 2026). No image or crop is here: we did not find the reuse licence of the item.

| id | PDF pages | date | role |
|---|---|---|---|
| key source | 4 / 2 | 11 Apr 1878 | cipher telegram / its decipherment of the time |
| 9920-5 | 5-6 | 10 Apr 1878 | 71 numbers, 29 with a value |
| 9920-9 | 9 | 9 Apr 1878 | 24 numbers, 8 with a value |

## The code

| numbers | content | examples |
|---|---|---|
| about 1-319 | letters and syllables, alphabetical | 42 an, 67 ci, 69 co, 106 fa, 112 fu, 192 n, 195 ni, 242 re, 244 ri |
| about 400-6700 | words, alphabetical | 857 caballería, 2817 gente, 4202 oficial, 4920 que, 6200 un |
| 7000s | places, grouped, and persons | 7172 Celaya, 7187 Salvatierra, 7293 Zinapécuaro, 7977 General Ceballos |
| 8300s, 8400s | numbers and days | 8337 cien, 8338 doscientos, 8339 trescientos, 8412 domingo |

A small number with *cs* after a verb gives its ending: 3 present, 9 imperfect, 15 preterite, 27 future (all "he"), 49 *viniera*,
*estallaría*, 52 *reuniría*, 81 *-ando*, 85 *-ado*. *qs qs* marks the plural.

`key.tsv` has the values, `pair_alignment.tsv` the word-by-word alignment, with every number we did **not** take and why.
The names of the ranges are our description of the values found; no code book was seen.

## How far to trust it

One telegram, so most values are met once. The support is the order: in numerical order, the 57 word values between 400 and 6400 are in perfect alphabetical order (every pair; best of 5,000 random orders 0.689), and the 38 syllable values between 30 and 319 in 99.9% of the pairs (best 0.705). The order
did not choose any value, but it helped to leave out three numbers that break it or look like slips (3260 for *este*, 5599 for *era*,
7901 for *recibirían*). With these three put back, 60 values are in order in 99.0% of the pairs. The check was not pre-registered,
and there is no held-out test.

## What the pair and the partial decodes show

- The pair confirms where the clerk of 1878 cut the text: the cipher has *cuñado o concuño* (71 199 30 77 200 69 192 71 199 200), his
  decipherment only *cuñado*. He left a blank for 6631, and pencil lines mark the numbers that gave him trouble (83, 5599, 6631, 7901).
- **Hypotheses, not in the key:** 8310, 8312, 8314, 8315 should be 10, 12, 14, 15, if the 8300s run from 8301 = 1 (8330 = 30, 8331 = 40 ...
  8337 = 100 fits); then *8314 75 8398* on 9 April would be "14 de [abril]", Palm Sunday of 1878, the day named in the telegram of
  11 April. 5444 (plural) on 10 April is probably *rurales*: it stands after *un oficial de*, and the ministry's reply (p. 6)
  asks who "el oficial de rurales" is.

## Other codes of the same file

Mier y Terán's telegram of 22 April 1878 (PDF p. 16, clear on p. 17) and Flores's of 17 May (p. 30) use codes of the same kind with
other numbers: *que* is 5100 for Mier y Terán, 4920 here; *no* is 4235 there, 4090 here.

## Prior art

Repository, 22 Dec 2026 (main c2583d09dda, open pull requests, issues, contributor branches): nothing on Patiño 1878. Catalogue vetting of
21 Dec 2026: no decipherment of the two telegrams filed, no record in the DECODE dump or in local copies of Cryptiana's unsolved.htm
and GL.htm. **Not searched:** live DECODE, HCPortal, Cryptiana's thematic pages. No claim of priority.

## Transcription doubts

- 10 April, line 1, `95` at the end - read: 95; the blind second transcription prefers 75
- 10 April, line 1, `5 5` - may be 55
- 10 April, line 6, `3040` - overwritten; may be 30 40
- 11 April, `1009` and `1008` both stand for *casa*; both are clear on the page
- 11 April, *Gefatura* ends in 244, which is ri in *Rincon*: a slip, not taken
- decipherment, "Leon": smudged, may begin with S; 7180 falls between Celaya and Salvatierra, which suits León

## Remaining gaps

- 42 of 71 numbers of 10 April and 16 of 24 of 9 April - blocker: open-codes; Words that do not occur in the telegram of 11 April. Deciphered Patiño telegrams of September 1878 (exp. 11958, named in the catalogue entry) should give more; not used here.
- 7901, 6631, 5599, 83 in the telegram of 11 April - blocker: workable; Underlined in pencil in 1878; slips of the sender or numbers the clerk could not read.

## Credit

The clerk of 1878 (decipherment on p. 2); Daniel Bourdeau's vetting pass (catalogue entry, which points to the pair); dudout (Brice
Dudout, with Claude agents): transcription; the code values are a proposal, not validated.
