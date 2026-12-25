# salvius1635: Johan Adler Salvius to Axel Oxenstierna, Stockholm, 1/11 February 1635 (Riksarkivet, Oxenstiernska samlingen E 708 B, DECODE R4341)

Status: read - the whole letter transcribed and every cipher group valued from the contemporary interlinear glosses
written on it: 37 code groups (34 distinct), 36 read as their gloss and the key give them, 1 (`1974` on page 1 line 28)
read from its gloss "Finland" against the key's "fiscus" and counted as a hole: 36 of 37 (97.3%). Transcription, key,
decode, reading and translation by Viktor Kvant (PR #1717, issue #1718, 10 Dec 2026), checked in the maintainer review
(round 33) the same day. Split on 3 Dec 2026 from `targets/oxenstierna1633/` (one key per target).

## What it is

One letter, DECODE R4341 ("Oxenstiernska_samlingen_E_708-4", 2 PDF images, public record; images not committed). Clear
Swedish with code numbers (3- and 4-digit nomenclator codes, letter-number codes such as `p. 39`, `L. 11.`, and a superscript
ending on `5178^t`), several of them glossed between the lines at the time. Signed with the `JAS` monogram (Johan Adler
Salvius); dated "4327 [gloss: Stockholm] den 1/11 febr. A.o 1635". Riksarkivet files it in E 708 B, "Salvius, Johan Adler",
1635-1646 (Brice Dudout's catalogue check, 14 Nov 2026, recorded in `targets/oxenstierna1633/NOTES.md`). DECODE dates the
whole E 708 group 1646 and records no sender, receiver or language.

## History in this repository

- 21 Sept 2026: fetched with the catalogue-207 group; filed in `riksarkivet1628`, then from 14 Oct 2026 in
  `oxenstierna1633` with R4338-R4340 (see that target's NOTES and profile for the earlier steps).
- 25 Nov 2026: Prabal Gupta (issue #922, merged in PR #1141) confirmed the JAS monogram and the dateline, transcribed the
  glossed passage into `glosses_r4341.tsv` (33 occurrences, 31 distinct codes) and showed in `targets/oxenstierna1633/check.md`
  section 4 that the code is not the 1633 one: 0 code numbers shared with R4338-R4340, 6 words with different codes in the
  two years (inthet 264 / ee., Men 538 / 119 1/2, han 233 / c., Drottning 2904 / 2103, restituere 3955 / 2983, hoppning
  2653 / 1905), and alphabetical bands that do not match (1635 codes reach 5178; the 1633 code stops near 3841).
- 3 Dec 2026: split into this folder (decision recorded in `targets/oxenstierna1633/NOTES.md`, 3 Dec 2026). The file
  `glosses_r4341.tsv` was moved here unchanged (`git mv`); `check.md` stays in `oxenstierna1633` and names it by its old place.
- 10 Dec 2026: Viktor Kvant (PR #1717, issue #1718) transcribed both pages in full and valued every group from its gloss;
  checked in the maintainer review the same day (sections below).

## 3 Dec 2026: the two images looked at (one AI reader, Claude)

- **Page order.** DECODE's image 2 (I26015) is the letter's first page: salutation "Hoghwalborne Herre, machtige patron",
  the body with all the glossed codes, ending "staller iagh till E. E."; image 1 (I26014) is its second page, continuing
  "nadiga behagh, om E. E. ...", with the closing, the dateline and the subscription ("underwilligste tienare och trogne
  tienare i dodhen", JAS monogram). So the "P2" of `glosses_r4341.tsv` is page 1 of the letter, and the "page 1, not
  inspected" of that file is page 2.
- **Page 2** has one code group: **4327**, glossed "Stockholm" in the dateline. Not in `glosses_r4341.tsv`.
- **Page 1, groups not in `glosses_r4341.tsv`** (seen at 250 dpi; readings of the glosses doubtful): on the line before
  "medh 633. p. 39. 3342." stand **Z. 48.** with a gloss read "krig" and **4025.** with a gloss read "Reo" (?); and over
  "633. p. 39. 3342." there is a gloss (read "allerwart grannar", doubtful), where the table marks the three groups
  unglossed. Not entered in the table (it is the contributor's file); to be settled in a full transcription.
- Not attempted: a full transcription of page 1 and page 2, a decode with the 31 glossed values, any attack.

## 10 Dec 2026: full transcription, key and reading (Viktor Kvant, PR #1717, issue #1718)

- `transcription_r4341.txt`: both pages transcribed line by line, clear Swedish with every code group in `<< >>` (37
  groups; the header's "38" counts the `<<...>>` of its own explanation). `key.tsv`: 34 codes, each with the line and
  the gloss it is taken from. `decode_r4341.txt`: the transcription with each group replaced by its key value.
  `reading_words.tsv`: one row per group. `reading_r4341.md` (Swedish, cipher words in bold) and
  `translation_r4341_en.md` (English, with a historical note). `relabel_checks.md`: the six groups left open or doubtful
  in earlier notes, an alphabetical-order check, the `1974` slip. `verify_replay.py`: replays all of it.
- The six groups settled from the glosses: `Z.48` wij (not "krig"), `4025` Roo (not "Reo"), `633 p.39 3342` alle wåre
  grannar (one gloss over the three groups, which `glosses_r4341.tsv` had marked unglossed), `4327` Stockholm (page 2).
  The earlier reading "at Tyssland, ob 1974." is "åt Lyffland, ok 1974." (glossed Finland).

## Review (maintainer round 33, 10 Dec 2026)

- `verify_replay.py`: MISMATCHES 0 (decode byte for byte, 37 groups in order, every row of `reading_words.tsv` equal to
  the key's value). `key.tsv` agrees with all 28 codes glossed in Prabal Gupta's `glosses_r4341.tsv` (25 Nov; compound
  `2625-3411` split; 1974 = finland at line 28 aside); its other 3 codes (633, p.39, 3342), marked unglossed there,
  stand under the one gloss *alle wåre grannar*.
- **The glosses at the image.** DECODE's public PDFs (I26015, I26014) were downloaded in review and the contested glosses
  looked at at 400 dpi: over `Z.48` a short gloss that reads "wij" (the "krig" of 3 Dec was wrong); over `4025` "Roo";
  over `633. p.39. 3342.` one gloss "alle[...]wåre grannar" with a struck-out letter or two after "alle"; over `1974`
  of line 28 "finland"; over `4327` on page 2 "Stockholm". The other 30 groups carry the glosses already transcribed
  in `glosses_r4341.tsv`. Every group of the letter is glossed: the reading is the contemporary decipherment.
- **Recount.** 37 code groups. 36 read as the key gives them. `1974` stands three times: glossed fiscus on lines 17 and
  24, Finland on line 28 ("åt Lyffland, ok 1974", Bengt Oxenstierna gone to Livonia and Finland). The reading follows
  the gloss there; the contributor calls it a slip of Salvius for the neighbouring code of Finland. Either the writer
  or the decipherer erred, and the group is read against the key, so it counts as a hole: **36 of 37 (97.3%)**. No
  other group is open.
- **The alphabetical-order check** (`relabel_checks.md` section 2) sorts the 28 numerical codes from 633 to 5178 by German headwords the
  contributor chose (e.g. 2697 FeldtHerren under H as "Heerführer", 2206 Krigzmedell under G as "Geldmittel", 2214 roo
  under G as "Gemach"): it is consistent with a German-ordered nomenclator, as the 1633 code was, but the headwords are
  chosen to fit and the check is not independent evidence. The reading rests on the glosses, not on it.
- **Print and contamination.** AOSB II:14 (*Brev från Johan Adler Salvius*, ed. Ottosson and Backhaus, 2012) prints
  146 of 234 Salvius letters in full; whether this one is among them is not known. Riksarkivet's Oxenstierna database
  carries the edition's texts by Reg.nr (R4339 = 4671, R4338 = 4667, R4340 = 4673, all 1633); probes of nearby numbers
  in review (4680, 4682 = Hamburg, Nov-Dec 1633; 4685, 4690, 4700 not found) did not reach 1635, and a web search found
  no text of the letter. The reading does not depend on it (every group is glossed on the letter); collation is left
  open. The contributor names no AI model and cites no edition.
- The translation's identifications ("Feltherren" = Jakob De la Gardie, Legatus Gallicus = d'Avaux, the Count Palatine
  = Johan Casimir, Fleming = Clas Fleming) are the contributor's and were not checked in review.

## 23 Dec 2026: the same code in Oxenstierna's letter

The key of `targets/oxenstierna1635` (letter to Queen Kristina, Worms, 12 February 1635; contributed in PR #3130) shares 23 codes with the glosses of this letter, 5178 counted with its ending t. 22 have the same meaning; the exception is 3140. That key also has a table for single letters (24 to 125) and gives 1975 = Finland, the number after the one guessed here. Compared from the two key files, no scan opened.

## Credits

Viktor Kvant (full transcription, key table, decode, reading and translation, PR #1717); Prabal Gupta (transcription of
the glossed passage and the proof that the code differs from 1633, issue #922); Brice Dudout (Riksarkivet catalogue
records, PR #569); the contemporary glosses.

## Remaining gaps

Closed: `1974` at page 1 line 28, 10 Dec 2026: read from its gloss Finland (glossed fiscus on lines 17 and 24); a slip of the writer or of the decipherer that the letter cannot settle; counted as a hole in the 36 of 37 - closed
Closed: R4341 pages 1 and 2, full transcription, done 10 Dec 2026 (Viktor Kvant, PR #1717) - closed
Closed: the 1635 nomenclator beyond the glossed codes, 10 Dec 2026: every group of the letter is glossed (the glosses over six more groups read), so no unglossed code remains - closed
Closed: catalogue, done 8 Dec 2026, entry 1614 narrowed to R4341 when R4338-R4340 were read (oxenstierna1633) - closed

## Escalation

- [x] siblings: R4338-R4340 (1633) compared code by code (Prabal Gupta, `targets/oxenstierna1633/check.md` section 4): a different code
- [x] clear-pages: the contemporary interlinear glosses on both pages transcribed; every group glossed (10 Dec 2026)
- [n/a] known-keys: not needed; every group carries its gloss (a 1635 Salvius key not found among R4259-R4329)
- [x] print: AOSB II:14 identified; its text of this letter not reached online (Oxenstierna database probes, web search, 10 Dec 2026); left for collation, the reading does not depend on it
- [n/a] key-rebuild: every value comes from a gloss on the letter
- [n/a] retry: no group open except `1974` at line 28, which is a slip, not an unread group

## Transcription doubts

- `Z.48` gloss (page 1 line 14) - read: wij; checked: image (400 dpi, review), decode; the 3 Dec reading "krig" was wrong; the subject of "wele ändeligen haffwa".
- `4025` gloss (page 1 line 14) - read: Roo; checked: image, decode.
- gloss over `633. p.39. 3342.` (page 1 line 15) - read: alle wåre grannar; checked: image, decode; one or two letters struck out after "alle".
- `1974` (page 1 line 28) - read: 1974, glossed finland; checked: image, decode; the same code is glossed fiscus on lines 17 and 24.
- `[?br:tn]` (page 1 line 10, clear text, before "Swar") - read: b with superscript letters and a colon, an abbreviation not expanded; checked: image (400 dpi, review), decode; outside the cipher, no code group involved.

## Files

- `glosses_r4341.tsv`: Prabal Gupta's gloss table (25 Nov 2026; its "P2" is page 1 of the letter).
- Viktor Kvant (PR #1717): `transcription_r4341.txt`, `key.tsv`, `decode_r4341.txt`, `reading_words.tsv`,
  `reading_r4341.md`, `translation_r4341_en.md`, `relabel_checks.md`, `verify_replay.py`, `README.md`.
