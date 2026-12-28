# galeazzo1466: Galeazzo Maria Sforza to his mother Bianca Maria, Beaurepaire, 16 January 1466 (ASMi, Potenze sovrane, scat. 1458, no. 149; part of catalogue 4415)

Status: read. **57 of 60 cipher words** (95.0 %), key recovered from ciphertext-only. Two signs have no value. The third hole is *essa*: its sign for *ss* stands once and has its value from the word (counted as a hole in the review of PR #4554; the contributor had 58).

No. 186 of the same box has another key and stands in `targets/panigarola1466` (split in the review, one key, one entry).

**Result first.**
- **No. 149** (letter to his mother Bianca Maria, Beaurepaire, 16 January 1466). The cipher answers a *cedula in zifra* of hers: the [one sign, not read] that are to be sent to France should come "senza superiore et senza capo", and when a head is given to them, it should be none of the two *soni* she had named. No decipherment is on the leaf.

## The documents
- **No. 149:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Galeazzo Maria Sforza, scatola 1458, no. 149r. Eight lines, mixed clear and cipher; 273 cipher signs, 35 shapes. Signed in clear *filius obsequentissimus Galeazmaria Sfortia Vicecomes*, countersigned *Ambros(ius)*. A paper hole in line 8 loses no sign, by the sense.
- **Images:** Portale Archivi Nazionali, [unit 20556078](https://archivinazionali.cultura.gov.it/it/unita-documentaria/-/ud/view/20556078), view 11 of 105. Seen page by page in a browser on 27 Dec 2026. The site states its own image terms; no image or crop is kept here.
- **Catalogue 4415** lists nos. 116-117, 128 and 149. Its note that no. 149's direction is unknown can be filled in: Galeazzo Maria to his mother. Nos. 116-117 and 128 are in other digital units and were not looked at.

## Files
- `transcription_149.txt`: the signs, one token each. `key_149.tsv`: the key. `decryption_149.txt`: the key output, nothing corrected.
- `reading_149.md`: clear and cipher together, cipher in bold. `translation_en.md`.
- `verification/`: the frozen first transcriptions and protocol, the solver, its scores (README there).
- `validation.tsv`: sign and value for no. 149.

## How it was done (27 Dec 2026)
1. One AI agent (Claude Opus 5.6) transcribed the piece from the images (together with no. 186). Transcriptions and protocol were hashed before any key trial (`verification/frozen/SHA256SUMS`).
2. Homophonic simulated annealing on the ciphertext alone (Italian four-letter model of `targets/serristori1554`, a letter-frequency penalty, no letter three times in a row). A first version without the last two terms collapsed to strings of *i* and was dropped.
   - Real order: all 8 seeds end at the same solution, -561.42 (36 of 64 restarts).
   - Ten controls, same signs in shuffled order, same effort: best -723.58, worst -779.75.
   - The pass marks of the protocol (above all controls; at least 3 of 5 restarts agreeing; running Italian) are met.
3. The solver gives one letter per sign. Four signs that stand once were then checked against the words: `8o` *f*, `8` *b*, `Ko` *q* and `op` *ss* (marked in `key_149.tsv`). In the review the first three came out of the solver as well; *ss* did not (it can give one letter only), so *essa* is a hole. If all four words were holes, the count would be 54 of 60 (90 %).
4. **Known keys.** The Milanese keys already in the repository (montefeltro1458, ottocarretto1458, genova1458, r5457, r5462, gradi1461, cotta1453, alessandrosforza1452) were compared with the recovered values on the shapes they share. None agrees as a whole. This was done by eye after the solution; the shape and shuffled-key stages planned in the protocol were not run.

## Changes to the frozen transcriptions (made after the text was seen)
- No. 149 line 1: `b` to `6` (*cedula*).
- With these, no. 149 scores -562.88 with the same reading.

## Transcription doubts
- numeral of the date of her letter (clear text) - read: *iiij*?; checked: image (the contributor's one reading, not opened again at the merge), decode; stays open.
- clear word before the first long cipher passage - read: *che*, or *ne*; checked: image (the contributor's one reading, not opened again at the merge), decode; stays open.
- *soni* (line 6) - read: soni, as the signs give it; checked: image (the contributor's one reading, not opened again at the merge), decode; we do not know the word here and did not correct it.

One reader; no blind second transcription.

## Content and date
Francesco Sforza was raising more troops for France early in 1466 (P. Ghinzoni, "Spedizione sforzesca in Francia (1465-1466)", *Archivio storico lombardo* 17, 1890, p. 344). The letter fits that: the unread sign `ff` stands where a word such as "men" is expected. This is an inference; the sign is not counted as read.

## Prior art
- Catalogue 4415 (vetted 6 Dec 2026) records no reading.
- V. Ilardi, *Dispatches with Related Documents* III starts on 11 March 1466 and does not cover January. Ghinzoni 1890 was searched in full text: no sentence of the letter.
- **Not consulted:** B. de Mandrot and Ch. Samaran, *Dépêches des ambassadeurs milanais en France* IV (no free full text found); C. Manfredini in *Annuario dell'Archivio di Stato di Milano* 2018 (the site did not answer), which studies letters of this box.
- We therefore make no claim that the text is unpublished.

## Remaining gaps
- `ff` (line 3) and `ut` (line 5) of no. 149, one place each - blocker: open-codes
- Mandrot-Samaran IV and Manfredini 2018 not consulted - blocker: workable
- nos. 116-117 and 128 not looked at; if one uses the key of no. 149 it may give `ff` and `ut` - blocker: workable
- no blind second transcription - blocker: workable

## Escalation
- [x] known-keys: eight Milanese keys of the repository compared, none matches
- [x] siblings: nos. 149 and 186 compared; different keys
- [ ] siblings: nos. 116-117 and 128 of the same box
- [ ] print: Mandrot-Samaran IV; Manfredini 2018
- [x] validation: `docs/_validate.py`, run in the review of PR #4554: pass (reading -1.998 a letter, random keys -4.634, z 6.3; best refit on shuffled signs -2.764)

## Credits
Read and written up by Brice Dudout with Claude agents, 27 Dec 2026. Lead: catalogue 4415. Images: Archivio di Stato di Milano, through the Portale Archivi Nazionali. Language model: `targets/serristori1554`.
