# nucheze1662: two memoirs of the commandeur de Nuchèze, 1662 (BnF, Mélanges de Colbert 108 and 109)

Status: read (205 of 209 words of the cipher passages exactly as the key gives them, 98.1%; 4 words carry one marked letter; every sign has a value).
Method: read with known key. S. Tomokiyo published the key and named both texts. The values were read again here from the clerk's decipherments in the same two volumes. No break of the cipher is claimed.

## The texts

- **Text 1**, Mélanges de Colbert 108 (`ark:/12148/btv1b10035507b`), ff. 222r–223r (images f228 right, f229): a description of the island of Alboran and a note on the Zafarin islands. 65 lines, 707 numbers. Endorsed on the outer leaf `pour monsieur Colbert` (f230). It follows the letter of 23 April 1662 (ff. 218r–221r) in the volume.
- **Text 2**, Mélanges de Colbert 109 (`ark:/12148/btv1b10035493w`), ff. 556r–557r (images f245 right, f246): questions put to the Grand Master of Malta and his answers. 89 lines, 460 numbers, most of the text in clear. Undated; bound among letters of June 1662, just after a clear copy of Nuchèze's letter to the Grand Master and the answer to it (f. 555r, image f244 right), and just before the deciphered description of the Zafarin islands dated from Astrée (Majorca), 23 April 1662 (ff. 559r–561r).

Neither text has a decipherment of the time. Images f218–f234 of volume 108 and f243–f254 of volume 109 were looked at for one.

## The writer

François de Nuchèze, vice-admiral, commandeur of the Order of Malta. In 1662 he sailed under the duc de Beaufort. The clear copy of his letter of 23 April (Mélanges de Colbert 108, ff. 216r–217v) complains to Colbert of the duke: Beaufort insisted on visiting a river two leagues from the Zafarin islands with nearly all the boats of the fleet, against Nuchèze's advice, and was in personal danger. The memoir on Alboran is the survey of the same cruise.

## The cipher

One number for one letter, each followed by a dot, without word division: 1–6, 9, 14, 17, 19, 26, 31–38, 40, 43, 44. `4` is i and j, `34` is u and v. 59–63 have no value and stand mostly at word ends. Only parts of the text are enciphered; persons, places and things also have code names written in clear (`codenames.tsv`).

**Where the key comes from.** The description of the Zafarin islands in the same hand (109, ff. 559r–561r) has the clerk's letters written under the numbers on every line. All 22 letters of the key occur there and were read from those lines (`key.tsv` gives the words), among them 31 = z (`Zefarines`, `vaze`) and 32 = y (`hyver`). The nulls 59–63 stand there without a letter. The clerk's letters under the letter of 23 April (108, ff. 218r–221r) agree. S. Tomokiyo had already rebuilt the key from that letter and says that f. 222 reads with it.

## Transcription

- Read by Claude from zoomed crops of the Gallica scans, line by line, before Gemini's transcription was opened. Text 1 was frozen (SHA-256 `022f3cb8f3a7898e14b636ffe702d4a1b49c6f989be39fb94f2a4a7c9581b3a8`, 707 numbers), then compared with Google Gemini's separate transcription: 690 of 709 places agree (97.3%). Every difference was looked at again on the scan. In all of them but 222r.12 the page has the reading given here.
- No sign differs from the frozen reading. 222r.12, first number, was changed to 36 for a time and put back to 26 after the eye check.
- Eye check, 21 Dec 2026, by William L. L. Williams V: four numbers, blind, whole line with an arrow, examples of both candidates from the same hand in mixed order. 222r.14 is 14, 556r.31 is 37, 557r.12 is a 1 written over an 8. For 222r.12 he could not choose; his note says it looks like 26.
- Text 2 was read once from zoomed crops and its doubtful numbers a second time on larger crops.

## Transcription doubts

- `222r.12` first number - read: `26` (aurouest); the sense wants 36 (surouest); checked: image, decode, independent transcription
- `222r.14` fourth number - read: `14` (cas); the sense wants 40 (pas); the page has 14; checked: image, decode, independent transcription
- `222v.16` third number - read: `34` (couillage); checked: image, decode, independent transcription
- `222v.03` second and fourth numbers - read: `26` (marains); checked: image, decode, independent transcription
- `556r.31` third number - read: `37` (dhnmmes); the sense wants 38; checked: image, decode
- `557r.12` second number - read: `1`, written over an 8; checked: image, decode

## Slips of the writer, marked in the reading

`aurouest` for *surouest* (222r.12, a doubtful figure), `cas` for *pas* (222r.14), `couillage` for *coquillage* (222v.16), `dhnmmes` for *d'hommes* (556r.31). Odd spellings the key gives are kept: `marains`, `surouest`, `scinquante`, `esceuils`, `dominations`.

## Open

- What *la ioüe*, *la teste*, *l'ongle* and *l'allemaigne* stand for. They are enemy places in Barbary. *L'ongle* is weak, deserted when its ships are away, ringed by reefs, with a harbour entered by one channel. No page seen gives them. Other letters of Nuchèze and Beaufort of 1661–1663 (Mélanges de Colbert 105–113) may.
- *Celimene* is taken as Colbert from the sentence itself; no page seen says so.
- The date of Text 2.

## Escalation

- [x] siblings: the letter of 23 April and the Zafarin description (R2673, R2676) give the key and most code names
- [x] clear-pages: images f218-f234 of volume 108 and f243-f254 of volume 109 looked at; no decipherment of either memoir
- [x] known-keys: Tomokiyo's key fits; his page, read again on 22 Dec 2026, says nothing on the code names
- [x] print: a web search of 22 Dec 2026 found no edition and nothing on the four place names
- [n/a] key-rebuild: every number has a value
- [x] retry: replay 205 of 209 words, 0 unmarked

## Reproduce

`python3 targets/nucheze1662/replay.py` writes `decryption.txt`; `python3 docs/_replay.py nucheze1662 --check`; `python3 targets/nucheze1662/control.py` (22 letter values shuffled 1,000 times: 95.96% of the letters covered by French words with the key, 23.3% on average and 50.7% at most without; z = 9.33).
