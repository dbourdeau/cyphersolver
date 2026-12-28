# cotta1453c: Pietro Cotta's slip no. 353 in ASMi, Potenze sovrane, scat. 1457 (catalogue 4414), a second copy of R5437 (cart. 1597 no. 137, catalogue 2403)

Status: in progress. The text is read, **50 of 51 cipher words** (98.0 %), but it gets no page and no results record of its own: Cotta's key and the text of R5437 stand in `targets/cotta1453b`, whose write-up is still owed, and no. 353 joins it there as a second copy (one key, one entry; review of PR #4555). Method: read with a known key (Cotta's key of 8 March 1453, Cremona, ms. Albertoni 97 f. 48r, `targets/cotta1453`, with the sign distinctions of issue #2552).

**Result first.**
- **The frozen test missed.** The first transcription, decoded once with `key_albertoni97_f48r.tsv` unchanged, scores z 1.8: 27 of 1,000 shuffled keys do as well or better, and the pass mark was 10. The table gives *g* for the plain lambda and *el* for the reversed c with one dot. Both points are corrected in the revised key table of issue #2552 (the lambda also checked in PR #2904).
- **The text is that of R5437.** Jakub Frąckiewicz published its reading on 16 Dec 2026 (issue #2553, `targets/cotta1453b/outside_KubaFracek_2026-12-16/`). So the content was already known. What this folder adds is a second witness, on another image, transcribed and hashed before we knew that the two slips were the same.
- **Copy test (run after the miss, so post hoc).** With his key table, the frozen transcription and his sign list of R5437 decode to strings with a likeness of 0.858. The best of 1,000 shuffled keys gives 0.789. After settlement on the image it is 0.996 against 0.902.
- **The slip was enciphered afresh.** Of 154 aligned signs, 30 are another sign for the same letter. The slip itself says *dupplicata*.

## The document
- Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Francesco I Sforza, scatola 1457, fasc. 01.12, no. 353r; the back (353v) is blank. Five lines of cipher, 163 signs, then clear. Signed *Idem fidelissimus servitor Petrus Cotta manu propria*.
- **Date:** none on the slip (*data ut in litteris*). The key is of 8 March 1453. The slip is filed among papers of 1462-63 and catalogue 4414 gives "c. 1462" from that place. R5437 is grouped by its contributor with Cotta's Genoa letters of 1453; the place in the file is therefore weak evidence for 1462. The 1453 of the folder name is an inference.
- **Images:** Portale Archivi Nazionali, [unit 20555982](https://archivinazionali.cultura.gov.it/it/unita-documentaria/-/ud/view/20555982), views 19 (353r) and 20 (353v) of 89, seen in a browser on 27 Dec 2026. No image or crop is kept here.

## Files
- `transcription_353.txt`: settled signs, named as in `targets/cotta1453/outside_KubaFracek_2026-12-16/key.tsv` (the key used; not copied). `decryption_353.txt`: the key output. `reading_353.md`, `translation_en.md`.
- `verification/frozen/`: first transcription and protocol, hashed on 27 Dec 2026, 21:23:10 UTC, before any sign was decoded. `verification/frozen_run.txt`: the one frozen run. `verification/copy_test.py` and `.txt`: the copy test and the alignment with R5437.

## How it was done (27 Dec 2026)
1. One AI agent (Claude Opus 5.6) transcribed the slip with the sign names of `targets/cotta1453`. It had seen the key table with its values, so this is not a blind transcription. It had not seen the sign list or the full reading of R5437, but the notes of `targets/cotta1453b`, read shortly before, quote one sentence of it (*meglio ... tarde che non mai*); the link was not made until after the run.
2. Transcription and protocol hashed; one run of `targets/cotta1453/verification/freeze/measure2.py`; miss.
3. Words in the decode (*speranza*, *subsidio*, *tarde che non mai*) pointed to R5437. The copy test followed.
4. Doubts were settled on the image, knowing the text of R5437.

## Changes to the frozen transcription (all made after the text was seen)
- The names of ten shapes only: lambda with a dot = `lam.`; lambda under a bar and a ring = `A@` (a null); 2 with a base crossed once = `4` (*b*); reversed c with two bars and an upright = `rc=|` (*ef*); reversed c with a bar and hanging upright = `rcT` (*eg*); `invT+` = `E`; and the word signs *per, che, non, la Signoria Vostra*. The frozen file had *quando* for the last: the small strokes stand below the bar, not above it.
- Signs read otherwise: line 1 the third L, `L@` (*intexo*), and `Yo` = `QUE o` (*questo*); line 3 the first sign, `Yo` = `QUE o` (*questa*), and `Yo-` = `Yoq` (*diate*).
- Kept with `!` in the transcription because the drawing is less than the value asks: the dot of `n'` (*dubito*, *subsidio*) is not visible; `rc:` (*er*) shows only its upper dot at all seven places, as the contributor also notes for his letters; the ring of `L@` looks like a small v; the pale letter before *la Signoria Vostra* is like a clear *a*.

## Differences from R5437
- 353 has *is* in one sign where R5437 spells *i-s* (*verisimili*).
- 353 line 4 has the sign *et* where R5437 has *es*: *anchora etsere*, read *e[s]sere*. The crossed stroke is clear on the image; it looks like the writer's slip. It is our one unread word.
- Clear: 353 has *gli po fare ...o quello pensere*, one short word unread at the start of line 6. The contributor reads *sopra* in R5437.

## Remaining gaps
- one short clear word at the start of line 6 and the abbreviation before *dupplicata* - blocker: workable
- the covering letter (*data ut in litteris*), which would date both copies - blocker: workable
- no blind second transcription - blocker: workable

## Escalation
- [x] known-keys: Cotta's key applied
- [x] siblings: R5437 found to be the same text
- [ ] print: Cerioni 1970 and the printed Sforza correspondence not checked
- [ ] validation: `docs/_validate.py` not run (numpy absent on the machine)

## For the catalogue
Entry 4414 is the same text as R5437 in entry 2403. We propose a cross-reference and leave the entries unchanged.

## Credits
Key matched to Cotta and first transcribed: Andrew Beling (PRs #2285, #2306, #2904). Revised key table and first reading of the text (R5437): Jakub Frąckiewicz, Historical Cipher Decipherment Laboratory, with Claude (issues #2552, #2553). No. 353: Brice Dudout with Claude agents, 27 Dec 2026. Image: Archivio di Stato di Milano, through the Portale Archivi Nazionali.
