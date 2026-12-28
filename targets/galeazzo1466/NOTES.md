# galeazzo1466: two cipher pieces of Galeazzo Maria Sforza in France, winter of 1465-66 (ASMi, Potenze sovrane, scat. 1458, nos. 149 and 186; no. 149 is part of catalogue 4415)

Status: read in part, open avenues. No. 149: **58 of 60 cipher words** (96.7 %), key recovered from ciphertext-only; two signs have no value. No. 186: **14 of 15** (two closing signs without a value counted as one unread word), read from a decipherment of the time written on the same leaf.

**Result first.**
- **No. 149** (letter to his mother Bianca Maria, Beaurepaire, 16 January 1466). The cipher answers a *cedula in zifra* of hers: the [one sign, not read] that are to be sent to France should come "senza superiore et senza capo", and when a head is given to them, it should be none of the two *soni* she had named. No decipherment is on the leaf.
- **No. 186** (news of Giovanni Pietro Panigarola, undated on the leaf). The cipher hides one phrase: "porci Venetiani, li quali ha lui molto sul stomacho, nanche da altre natione Italiane". **It is not without a clear text:** a note in lighter ink at the foot of the same leaf deciphers it. Our work there is the transcription, the alignment and the key.
- The two keys are different.

## The documents
- **No. 149:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Galeazzo Maria Sforza, scatola 1458, no. 149r. Eight lines, mixed clear and cipher; 273 cipher signs, 35 shapes. Signed in clear *filius obsequentissimus Galeazmaria Sfortia Vicecomes*, countersigned *Ambros(ius)*. A paper hole in line 8 loses no sign, by the sense.
- **No. 186:** the same scatola, no. 186r. Headed *Novelle scritte per Zohanne Petro Panigarola a ... Conte Galeazo ...*. About two and a half lines of cipher, 72 signs, 32 shapes.
- **Images:** Portale Archivi Nazionali, [unit 20556078](https://archivinazionali.cultura.gov.it/it/unita-documentaria/-/ud/view/20556078), views 11 (149r) and 91 (186r) of 105. Seen page by page in a browser on 27 Dec 2026. The site states its own image terms; no image or crop is kept here.
- **Catalogue 4415** lists nos. 116-117, 128 and 149. Its note that no. 149's direction is unknown can be filled in: Galeazzo Maria to his mother. It leaves out no. 186 because Panigarola's dispatches were edited. Nos. 116-117 and 128 are in other digital units and were not looked at.

## Files
- `transcription_149.txt`, `transcription_186.txt`: the signs, one token each. `key_149.tsv`, `key_186.tsv`: the keys. `decryption_*.txt`: the key output, nothing corrected.
- `reading_149.md`, `reading_186.md`: clear and cipher together, cipher in bold. `translation_en.md`.
- `verification/`: the frozen first transcriptions and protocol, the solver, its scores, the alignment script (README there).
- `validation.tsv`: sign and value for no. 149.

## How it was done (27 Dec 2026)
1. One AI agent (Claude Opus 5.6) transcribed both pieces from the images. Transcriptions and protocol were hashed before any key trial (`verification/frozen/SHA256SUMS`).
2. **No. 186.** The note of the time was aligned to the signs, one sign one letter. With the frozen transcription, 52 of the 55 places of repeated signs keep one value; the best of 1,000 rotated or shuffled alignments reaches 26.
3. **No. 149.** Homophonic simulated annealing on the ciphertext alone (Italian four-letter model of `targets/serristori1554`, a letter-frequency penalty, no letter three times in a row). A first version without the last two terms collapsed to strings of *i* and was dropped.
   - Real order: all 8 seeds end at the same solution, -561.42 (36 of 64 restarts).
   - Ten controls, same signs in shuffled order, same effort: best -723.58, worst -779.75.
   - The pass marks of the protocol (above all controls; at least 3 of 5 restarts agreeing; running Italian) are met.
4. The solver gives one letter per sign. From the words, rare signs were then set by hand: `8o` *f*, `8` *b*, `op` *ss*, `Ko` *q* (one place each, marked in `key_149.tsv`).
5. **Known keys.** The Milanese keys already in the repository (montefeltro1458, ottocarretto1458, genova1458, r5457, r5462, gradi1461, cotta1453, alessandrosforza1452) were compared with the recovered values on the shapes they share. None agrees as a whole. This was done by eye after the solution; the shape and shuffled-key stages planned in the protocol were not run.

## Changes to the frozen transcriptions (made after the text was seen)
- No. 149 line 1: `b` to `6` (*cedula*). No. 186: `h/` to `ho` in *lui*; the second `v` of *nanche* to `v~`.
- With these, no. 149 scores -562.88 with the same reading, and the no. 186 alignment is 53 of 54.

## Transcription doubts
- No. 149: the numeral of the date of her letter (*iiij*?) and the clear word before the first long cipher passage (*che*, or *ne*).
- *soni* (line 6) is what the signs give; we do not know the word here and did not correct it.
- One reader; no blind second transcription.

## Content and date
Francesco Sforza was raising more troops for France early in 1466 (P. Ghinzoni, "Spedizione sforzesca in Francia (1465-1466)", *Archivio storico lombardo* 17, 1890, p. 344). The letter fits that: the unread sign `ff` stands where a word such as "men" is expected. This is an inference; the sign is not counted as read.

## Prior art
- Catalogue 4415 (vetted 6 Dec 2026) records no reading.
- V. Ilardi, *Dispatches with Related Documents* III starts on 11 March 1466 and does not cover January. Ghinzoni 1890 was searched in full text: no sentence of the letter.
- **Not consulted:** B. de Mandrot and Ch. Samaran, *Dépêches des ambassadeurs milanais en France* IV (no free full text found), which may print the news sheet no. 186; C. Manfredini in *Annuario dell'Archivio di Stato di Milano* 2018 (the site did not answer), which studies letters of this box.
- We therefore make no claim that either text is unpublished.

## Remaining gaps
- `ff` (line 3) and `ut` (line 5) of no. 149, one place each - blocker: open-codes
- the two closing signs of no. 186 - blocker: open-codes
- Mandrot-Samaran IV and Manfredini 2018 not consulted - blocker: workable
- nos. 116-117 and 128 not looked at; if one uses the key of no. 149 it may give `ff` and `ut` - blocker: workable
- no blind second transcription - blocker: workable

## Escalation
- [x] known-keys: eight Milanese keys of the repository compared, none matches
- [x] siblings: nos. 149 and 186 compared; different keys
- [ ] siblings: nos. 116-117 and 128 of the same box
- [ ] print: Mandrot-Samaran IV; Manfredini 2018
- [ ] validation: `docs/_validate.py` not run (numpy absent on the machine); the controls above are our own

## Credits
Read and written up by Brice Dudout with Claude agents, 27 Dec 2026. Lead: catalogue 4415. Images: Archivio di Stato di Milano, through the Portale Archivi Nazionali. Language model: `targets/serristori1554`.
