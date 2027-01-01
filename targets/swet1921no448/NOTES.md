# SWET radiogram no. 448, Fyodorovsky (Berlin) to Rykov by way of Georgy Chicherin (Moscow), 28 May 1921

Status: no write-up (one of the Soviet radiograms of 1921; see targets/swet1921). Read in part: 86 of 95 words stand whole (90.5%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by João Costa (joaocpst-code) with Antigravity (Gemini Neon), PR #4415, CC BY 4.0; https://doi.org/10.5281/zenodo.25677950. These notes and `profile.json` were written from the files by the review.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json) · [contributor's text](plaintext_ru.txt)

## The document

NARA, RG 59, M316, roll 42, frame 1260: an American copy of a Soviet radiogram from Berlin to Moscow, no. 448 of 28 May 1921. Catalogue 12688. The transcription is that of the [WWI Cipher Repository](https://www.ww1ciphers.com/message/nara-rg59-m316-r42-1260-1-unidentified) (George Lasry); the review compared all groups with that page and they agree. The film was not looked at.

## Key

Letter table of `targets/swet1921` (Craig Vander Galien), unchanged, and a columnar transposition of 28 columns. The indicators give the order number and the length, 779 figures.

**The order is not new.** It is the same in all 28 places as order `003r` of `targets/swet1921_latin/orders.tsv`, used also in `targets/kopp1921no603`. The contributor reports that the order was found from the ciphertext alone, and the controls fit that; the package did not mention that it is the order already held here. So this message confirms the order, and the order confirms the reading.

## Tests

`python replay.py <targets/swet1921>` rebuilds the text and the score. `control_results.json`: none of 5,000 random orders, 5,000 shuffled texts and 20 searches on shuffled text reaches the score. The review rebuilt the text with its own script and got the same letters.

## Transcription doubts

- Lost group - read: five open figures at place 101 of the body; checked: decode. `replay.py` puts 00000 there, which gives a few letters by chance (for example the и of *энергичные*); `decryption.txt` has `?`.
- `9793.`, `2326[0]`, `[7]5088` - read: 97930, 23260, 75088; checked: transcription only.

## Remaining gaps

- One lost group between the counters 00100 and 00125, which spoils *энергичные, прекращения, зпт* and *результатах* - blocker: illegible; not in the only copy.
- 5 more words with a wrong letter (*несколько, разграблены, учреждениями, сводится, принять*) - blocker: workable; the figures can be compared with the film.

## Escalation

- [x] siblings: no second copy of this message is known here.
- [x] known keys: letter table and order are both held in this repository.
- [x] prior art: the WWI Cipher Repository lists the message as undeciphered. This project had already read it in part with the held order on 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`, frame 042-1260a): it has the order and the sense of the whole message. This was noticed only after the merge. David Oranchak's page (https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen, 21 December 2026) does not have this message.
- [ ] second look at the wrong figures on the film (NARA M316).

## Credit order (31 December 2026)

Daniel Bourdeau read the message first in part, in the catalogue hunt of 22 December 2026 (commit 65e45eb546, frame 042-1260a). João Costa's fuller reading of 27 December follows. (request R014 in `research/ww1ciphers_lasry_2026-12-31/`)
