# panigarola1466: news of Giovanni Pietro Panigarola, one phrase in cipher, winter of 1465-66 (ASMi, Potenze sovrane, scat. 1458, no. 186)

Status: in progress. Deciphered from a decipherment of the time written on the same leaf: **14 of 15 cipher words** (two closing signs without a value count as one unread word). Before a write-up, the printed edition of Panigarola's dispatches (Mandrot and Samaran, vol. IV) must be opened: it may print this sheet.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Split from `targets/galeazzo1466` in the review of PR #4554 (28 Dec 2026), because the two pieces have different keys (one key, one entry). Work by Brice Dudout with Claude agents, 27 Dec 2026.

**Result first.** The cipher hides one phrase: "porci Venetiani, li quali ha lui molto sul stomacho, nanche da altre natione Italiane". **It is not without a clear text:** a note in lighter ink at the foot of the same leaf deciphers it. Our work is the transcription, the alignment and the key.

## The document
- Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Galeazzo Maria Sforza, scatola 1458, no. 186r. Headed *Novelle scritte per Zohanne Petro Panigarola a ... Conte Galeazo ...*. About two and a half lines of cipher, 72 signs, 32 shapes. Undated on the leaf; the file is of 6 January to 11 March 1466.
- **Images:** Portale Archivi Nazionali, [unit 20556078](https://archivinazionali.cultura.gov.it/it/unita-documentaria/-/ud/view/20556078), view 91 of 105, seen in a browser on 27 Dec 2026. The site states its own image terms; no image or crop is kept here.
- Catalogue 4415 leaves this number out, because Panigarola's dispatches were edited.

## How it was done (27 Dec 2026)
1. One AI agent (Claude Opus 5.6) transcribed the piece. Transcription and protocol were hashed before any key trial (`verification/frozen/`).
2. The note of the time was aligned to the signs, one sign one letter. With the frozen transcription, 52 of the 55 places of repeated signs keep one value; the best of 1,000 rotated or shuffled alignments reaches 26.
3. After the text was seen, two signs were changed: `h/` to `ho` in *lui*; the second `v` of *nanche* to `v~`. The alignment is then 53 of 54.

The key is not that of no. 149 (`targets/galeazzo1466`, a different cipher).

## Prior art
- **Not consulted:** B. de Mandrot and Ch. Samaran, *Dépêches des ambassadeurs milanais en France* IV (no free full text found); C. Manfredini in *Annuario dell'Archivio di Stato di Milano* 2018 (the site did not answer). We make no claim that the text is unpublished.

## Transcription doubts
- `h/` in *lui* - read: `ho`; checked: image, decode; changed after the text was seen.
- the second `v` of *nanche* - read: `v~`; checked: image, decode; changed after the text was seen.

## Remaining gaps
- the two closing signs - blocker: open-codes; the note of the time has nothing for them, so they may be nulls
- Mandrot-Samaran IV and Manfredini 2018 not consulted - blocker: workable
- no blind second transcription - blocker: workable

## Escalation
- [x] clear-pages: the decipherment of the time on the leaf
- [x] siblings: no. 149 compared; different key
- [ ] print: Mandrot-Samaran IV; Manfredini 2018

## Credits
Brice Dudout with Claude agents, 27 Dec 2026. Images: Archivio di Stato di Milano, through the Portale Archivi Nazionali.
