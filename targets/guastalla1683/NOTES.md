# Vincenzo Gonzaga (Guastalla) to Vespasiano Gonzaga, two cipher sheets of 1683 (Benasque, Alcort D/0040 and D/0043): key taken from the decipherments of the time

Status: no write-up. **Already solved at the time**: each sheet has its decipherment beside it in the same series (D/0041, D/0045), which is why lead 2862 was closed as read. New here: the transcription of the two sheets, the key set out from the pairs, and a test of it on the second letter. No new reading is claimed.

Contributed by Brice Dudout, with Claude agents (claude-opus-5-6). No person has checked the figures against the images.

## Documents

Fundación Hospital de Benasque, Fundación Alcort, "Correspondencia de la familia Gonzaga de Guastalla", on DARA (Aragón), CC BY-NC-SA 4.0. The images are not in this repository.

| cipher | date | groups | decipherment | language |
|---|---|---|---|---|
| ES/FHB - CD/ALCORT/D/0040, PDF p. 3 | 5 Jan 1683 | 844 | D/0041, 2 pp. | Spanish, with Italianisms |
| ES/FHB - CD/ALCORT/D/0043, PDF pp. 2-3 | 28 July 1683 | 844 | D/0045, 2 pp. | Italian |

(The two counts are equal by chance; both were recounted.) Each sheet is enclosed in a clear covering letter in Spanish.

## System (`key.tsv`)

Numbers separated by commas or points.

- **1-5** a e i o u; **6-26** the alphabet in order (6 a, 7 b ... 25 x, 26 z), so every vowel has two numbers. **27** *et*.
- **30-109** syllables in rows of five, vowel order a e i o u: b, c, f, d, g, h, l, m, n, p, qu, r, s, t, v, z. The only break in the alphabet is f (40-44) before d (45-49).
- **110 up**: words, in alphabetical order as far as seen: 110 *che*, 116 *con*, 145 *Conde*, 152 *Casale*, 155 *Duca*, 170 *Francia*, 184 *Emperatriz Leonora*, 194 *Marques*, 197 *Mantoa*, 201 *Ministro*, 208 *Principe*, 212 *quando*, 216 *Re*, 218 *Republica*, 228 *V.E.*, 229 *V.Exc.*, 230 *Signor*. The one word out of order is 152, seen once.
- A capital **C** stands for the Duke's title (*S.A.S.*).

`key.tsv` says for each number how often it occurs in each sheet, and whether the value comes from the first pair, from the row pattern, or from the second pair after the test.

## Same table as D/0086 (catalogue 2864)

Lance Skarada (`lskarada`) posted a table of the same design on 21 December 2026 for another leaf of these papers, D/0086 ([#2953](https://github.com/dbourdeau/cyphersolver/issues/2953)), recovered from the ciphertext. **He published the letters and syllables first**; his issue does not mention the 1683 letters. Every letter and syllable attested in the two pairs here agrees with his (25 *x* and 26 *z* are not in his table), and so do his 27, 110 and 116. The decipherments of the time therefore confirm his table, and they bear on the code words he marked as guesses:

| number | his proposal for D/0086 | here |
|---|---|---|
| 145 | Conte / Cavaliere | *Conde* |
| 155 | Duca di Mantova | *Duque*, *Duca* |
| 170 | Francia / open | *Francia* |
| 197 | Mantova / Modena | *Mantoa* |
| 212 | quando | *quando* |
| 228 | V.E. / V.S. | *V.E.* |

This suggests that D/0086 belongs to the same correspondence. Nothing of his reading is taken over in this folder. D/0086 is filed as `../mantua1685` (25 December 2026).

## Test

Protocol, frozen key, script and both cipher transcriptions were hashed locally before the decipherment D/0045 was opened (`verification/frozen/`). Key from the first pair only, with the rows of five completed from their pattern; applied once to D/0043; D/0045 transcribed by a separate agent who saw neither key nor decode, used as delivered.

| | letter agreement |
|---|---|
| frozen key | **0.855** (bar 0.85, and 0.30 above the controls): **met, narrowly** |
| table of #2953, without its guesses (reported only) | 0.858 |
| best of 200 shuffled keys | 0.233 |

- The margin over the bar is thin because 28 of the 844 groups are code words absent from the first letter (27, 110, 116, 201, 216, 218). With them added the agreement is 0.922, or 0.949 when 110 is written *perche* as the decipherer does. These two figures are **after the fact**, not tests.
- The frozen script gave 0.859 for the second row because it also held our 25 *x* and 26 *z*, which #2953 does not have; 0.858 is the same count without them, made afterwards.
- **Not independent**: the agent who built the key had already read issue #2953.
- The hashes have no outside time stamp.

## Where key and decipherment differ

The decipherer slipped or guessed in places where the numbers are clear:

- 110 is written *perche* every time; the sense wants *che* (*in forma che stetti*, *disse tanto che*).
- D/0041 leaves out *en Mantoa* (2 17 197) after *entravan*, and the *i* before *esto para dar tiempo*.
- D/0045 has *giorgi[?] re*, *omisi[?] terai[?]*, *tene accorti*, *acerta[?]ta*; the numbers give *al giongere*, *mi liberai*, *bene accorti*, *acertata*.
- The cipher clerk wrote 1 18 (*a o*) where *io* is wanted (D/0043 l. 18) and 81 *que* for *qui* (D/0040 l. 19).

## Transcription doubts

A second agent transcribed both sheets blind (`verification/second_*.txt`): no group differs in D/0043; two differ in D/0040, both cut by the right edge.

- 91 (D/0040 l. 18, last) - read: 9 and a trace; checked: image, decode, second transcription; the decipherment needs *se* (*creo se a quitarme*)
- 22 (D/0040 l. 24, last) - read: 2 and a trace; checked: image, decode, second transcription; *s* of *los*
- 2 (D/0040 l. 5, last) - read: 2; checked: image, decode (*escuvierto*), second transcription
- 2 (D/0040 l. 7, last) - read: 2, the start of a longer number; checked: image, second transcription; the decipherer has *erto* (21), the sense wants *esto* (22); unresolved
- 47 (D/0040 l. 8) - read: 47, second figure overwritten; checked: image, decode (*di*), second transcription
- 152 (D/0040 l. 9) - read: 152, first figure overwritten; checked: image, decode; value seen once
- 99 (D/0043 l. 10) - read: 99, overwritten; checked: image, decode (*costituire*), second transcription
- 12 (D/0043 l. 23) - read: 12, overwritten; checked: image, second transcription
- 76 (D/0043 l. 30) - read: 76, under the watermark; checked: image, decode (*per*), second transcription

## Prior art (22 December 2026)

- Repository: lead 2862 (closed as read, 16 November 2026: "the four cipher/plaintext pairs are enough to rebuild the numeric key"); no target. Issues and pull requests searched for "Alcort", "Guastalla", "Benasque": only #2953 above, and #2952 and #2958 on other leaves in other ciphers.
- Cryptiana's list of unsolved ciphers, the GL list and DECODE: nothing, as recorded in the lead on 16 November 2026; **not searched again**.
- No edition of these letters is known; not searched beyond the lead.

## Remaining gaps

- the pairs of 1683-85 still to be aligned, D/0047 with D/0048 and D/0051 with D/0054, in the same series: DARA's item pages were down for maintenance on 22 December 2026 (workable)
- code words between 111 and 230 not used in these two letters (needs those pairs)
- D/0045 *legema* (*poco buona legema*): clear in both, sense not settled
