# SWET radiogram no. 433, Boris Stomonyakov (Berlin) to Georgy Chicherin (Moscow), 26 May 1921

Status: no write-up (one of the Soviet radiograms of 1921; see targets/swet1921). Read in part: 94 of 103 words stand whole (91.3%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by João Costa (joaocpst-code) with Antigravity (Gemini Neon), PR #4412, CC BY 4.0; https://doi.org/10.5281/zenodo.25677851. These notes and `profile.json` were written from the files by the review.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json) · [contributor's text](plaintext_ru.txt)

## The document

NARA, RG 59, M316, roll 42, frame 0961: an American copy of a Soviet radiogram from Berlin to Moscow, no. 433 of 26 May 1921. Catalogue 12687. The transcription is that of the [WWI Cipher Repository](https://www.ww1ciphers.com/message/nara-rg59-m316-r42-0961-1-unidentified) (George Lasry); the review compared all groups with that page and they agree. The film was not looked at.

## Key

Letter table of `targets/swet1921` (Craig Vander Galien), unchanged, and a columnar transposition of 26 columns. The indicators give the order number and the length, 884 figures.

**The order is not new.** It is the same in all 26 places as order `045` of `targets/swet1921/pool.tsv` (from catalogue 6334). That order is used under the indicator 046 also in `targets/brodowski1921no578` and `targets/stomoniakov1921no559`. The contributor reports that the order was found from the ciphertext alone, and the controls fit that; the package did not mention that it is the order already held here. So this message confirms the order, and the order confirms the reading.

## Tests

`python replay.py <targets/swet1921>` rebuilds the text and the score. `control_results.json`: none of 5,000 random orders, 5,000 shuffled texts and 20 searches on shuffled text reaches the score. The review rebuilt the text with its own script and got the same letters.

## Transcription doubts

- `3539[3]`, `548[3]3` - read: 3 in both; checked: transcription only (the brackets are of the WWI Cipher Repository).

## Remaining gaps

- 9 of 103 words with a wrong or missing letter (*один, можно, русского, около, пять, марок, можно, сроки, значительно*) - blocker: workable; the figures can be compared with the film.

## Escalation

- [x] siblings: no second copy of this message is known here.
- [x] known keys: letter table and order are both held in this repository.
- [x] prior art: the WWI Cipher Repository lists the message as undeciphered. This project had already read it in part with the held order on 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`, frame 042-0961a): it has the order and the opening of the text. This was noticed only after the merge. David Oranchak's page (https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen, 21 December 2026) does not have this message.
- [ ] second look at the wrong figures on the film (NARA M316).
