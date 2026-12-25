# bonus1453: an independent check of Jakub Frąckiewicz's reading of R5516, R5519 and R5522

By Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5 on 18 Dec 2026, Claude Opus 5.6 on 22 Dec 2026). No person
has checked the images. The reading is Jakub Frąckiewicz's (`../outside_KubaFracek_2026-12-16/`) and is unchanged.

## Result
**His reading holds. We propose no correction.**

| Letter | Our blind reading gives the same value | His cipher words read the same |
|---|---|---|
| R5516 (cart. 1598 no. 42, upper leaf) | 439 of 467 signs (94.0%) | 103 of 111 |
| R5519 (no. 45) | 867 of 894 (97.0%) | 208 of 229 |
| R5522 (no. 48) | 541 of 581 (93.1%) | 144 of 177 |

- **114 places differ** (`differences.tsv`, with a reason for each). In 113 his sign stands: in 49 the image shows it, in 64
  the difference lies in our labels or our cutting of signs. One is open: in R5519 row 11 the first sign of *gli* looks
  like the ring with a dot (x), not the ring with a bar (g). The word is not in doubt.
- **A second blind reader** copied 218 signs; 214 are his (98.2%). In the other four he is right too.
- **His a and f** can be told apart on the images: the second reader called 55 of 55 as he does, on shuffled cut-outs.
- **The key page** (Cremona, ms. Albertoni 97, c. 47r), read blind, gives his values except for two e-signs. It is dated
  6 February 1453, as he read it.

## Passages and images worked from
- **Letters:** every cipher line of the three, from the DECODE images. Clear text was not collated. R5445 (no image
  held) and the lower slip of R5516 (another cipher) were not checked.
- **Key page:** a scan the Biblioteca Statale di Cremona sent free of charge on 16 Dec 2026, asked for and used
  for private study and research. The scan is not here; our transcription of the page is in
  `tests/test3_R5519/` (`key_K_blind_reading.tsv`).

## His open points
- **o as an upright with one bar:** it is on the page. He had it by sense.
- **R5516 rows 13 and 15:** Bressa, not Roma. **Row 10:** Sigismondo Pandolfo; three loops, where the note sign has four.
- **R5516 row 2, *[concetto?]*:** supported. The word begins with the 9-shaped *con* also used in R5519 (*con messer T.*).

## The weak words
The Italian reads as connected sentences in all three letters. These words carry less weight:

| Place | His text | Remark |
|---|---|---|
| R5519 row 11 | *gli [fa]to i[n]tendere* | two supplied syllables; the cipher has *glitoitendere* |
| R5519 row 10 | *dis[f]ati* | smudged sign |
| R5519 row 22 | *la grimaca* | signs clear, idiom unknown |
| R5522 row 10 | *co lui poss[a] mandare* | suggestion, no sign changed: *colui*, "that man"; his translation already fits |
| R5522 row 20 | *de[b<c]ia* | signs clear: *decia*. He writes c for z elsewhere (*forca*), so *dezia* is possible; row 6 has *debia*. A question only |

## How the cipher works
Each letter has one to three signs; common names and words have a sign of their own; other signs mean nothing. Words run
together. R5516 row 7, in his sign names:

`TIB` messer Tiberto · `(.) 2 2/` g-l-i · `cs x H -o q 4 V^` m-a-n-d-a-r-a · `-o x` d-a · `cs V^ h R H q` m-a-t-i-n-a

"messer Tiberto gli mandara da matina": messer Tiberto will send to him in the morning. All three signs for a occur.

## What was happening
Johannes Bonus writes to the Duke of Milan from the company of "messer Tiberto", very probably Tiberto Brandolini, who left
Venice's service in November 1452 and went over to Francesco Sforza (Frąckiewicz's account, after the *Dizionario
Biografico*: `sforza_bonus.md`). The letters carry no date; about April 1453 for R5519 is his inference, and the key's date fits.

## Limits
- We matched shapes to values partly with his edition at hand. Without the last such corrections the sign agreement is
  84.8%, 96.2% and 90.9% (`value_before` in `sign_values.tsv`).
- The second reader had read a summary of the first check, though no transcription or key, before copying. Before the x-sign
  calls that reader had seen his sign lists; only the order of the cut-outs was hidden.
- His reader and ours are models of one family (Claude), on the same images. A shared error could go unseen.
- Two decoding tests of the key page, frozen before decoding, missed their bars: R5519 0.130 against 0.20, R5522 0.084
  against 0.25 (share of letters in Italian words). They came before the figures above. Protocols, inputs,
  scripts and results are in `tests/`.

## Remaining gaps
- Plain p and the ring with a bar on its right (both e): not on the key page. Needs another copy of the key, a period
  decipherment, or Cerioni, *La diplomazia sforzesca* (1970), not seen here (needs-physical-access).
- R5519 row 11, dot or bar in the ring: needs a better image of cart. 1598 no. 45.
- R5445: no second reading (workable, with its DECODE image).

## Files
`letter_R*.txt` our transcriptions; `sign_values.tsv` shape labels and values; `differences.tsv`; `blind_copy.txt` and
`x_signs.tsv` the second reader. `python3 compare.py > results.txt; python3 second_reader.py >> results.txt` gives every
other figure above. `tests/` holds the two frozen decoding tests that missed.

## Credits
Jakub Frąckiewicz: the reading, sign lists, key table and translations. prabal-rje: first keys and decodes from the
ciphertext alone. Biblioteca Statale di Cremona: scan of c. 47r. Archivio di Stato di Milano and DECODE: images of the
letters. Andrew Beling: identification of c. 47r (12 Dec 2026) and this check, with AI agents.
