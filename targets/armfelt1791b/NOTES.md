# Armfelt to Gustav III, fully enciphered letter of 29 July 1791 (Uppsala UB, Alvin F 508, views 836-840)

Status: in progress. A personal four-figure cipher, not broken; no key, no decipherment and no printed text found yet.
Split on 1 Dec 2026 from `targets/armfelt1791/` (one key, one entry): that folder holds the mixed letter of the same day
(views 834 right page and 835), in another system, the Gustavian code of 1790, and read there in part.

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
The working files stay in `targets/armfelt1791/dudout/` because they are covered by that folder's freeze manifest.

## Source and images
Uppsala universitetsbibliotek, Gustavianska samlingen, **F 508** (letters of Gustaf Mauritz Armfelt to Gustav III),
Alvin record `alvin-record:581329`: https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record:581329 , views 836-840
(copyist's hand). No image or derivative is in this repository (the contributor's choice); cite them as
"Uppsala UB, Alvin F 508, view n".

## Transcription
Two blind passes, `../armfelt1791/dudout/frozen/transcription/passA/CT-passA.txt` and `.../passB/CT-passB.txt`:
3,967 figures (contributor's count; a recount of the figures on the cipher lines of the two files on 1 Dec 2026 gives
3,972 and 3,982, the difference being how unclear and overwritten signs are written), 99.3 % agreement, 29 divergences
not arbitrated.

## What is known of the system (measured)
- a continuous stream of four-figure blocks in a fixed phase: in each block the 1st figure is never 0, 3 or 6
  (9 is rare) and the 4th is mostly even; the phase breaks only at transcription divergences;
- 991 blocks, 569 distinct values;
- the Gustavian code of 1790 (which reads the mixed letter) does not apply; homophonic substitution on two figures and
  on half-blocks, scored with a French model, fails (a synthetic control of the same size is solved at 99.9 %).
On view 834 left page Armfelt tells the king in Swedish that the cipher that follows must be deciphered by the king
himself: a personal key. Language assumed French, like the rest of the letter (not measured).

## Print and leads (1 Dec 2026)
- The Swedish translation printed by Schinkel and Bergman, *Minnen ur Sveriges nyare historia* II (1852), Bilagor no. 26,
  pp. 328-329, which Tegnér (*Gustaf Mauritz Armfelt* I, 1883, p. 425 note) identifies as the letter of 29 July 1791 "i
  chiffer", is the text of the mixed letter (views 834R-835): it matches those cipher runs one by one. See
  `targets/armfelt1791/NOTES.md`. Whether views 836-840 hold a different text (as Armfelt's note on view 834 suggests)
  or another encipherment of the same letter has not been tested; if the second, the translation would be a crib.
- Tegnér I p. 387-388 note says that during the king's journey of 1791 Armfelt sometimes let "de politiska
  chiffer-brefven" be accompanied by less important court news "au clair"; p. 413 note cites Gustav III's reply to an
  Armfelt cipher despatch (Riksarkivet). The king's replies and the Riksarkivet Armfelt papers are the places to look
  for a decipherment or a paraphrase of this letter.

## Remaining gaps
- views 836-840, the whole letter - blocker: no-key-material; the table of the Armfelt-Gustav III personal cipher is not known; to look for in the Gustavian collection (other volumes of Armfelt's and the king's letters), the Riksarkivet Armfelt papers and the king's printed letters.
- 29 divergences between the two blind passes - blocker: no-key-material; to settle once a key exists.

## Escalation
- [ ] siblings: the other letters in F 508 are not yet opened page by page for more letters in this system (first next step).
- [x] clear-pages: view 834 left page (Swedish, clear) announces the personal cipher; no decipherment with views 836-840.
- [x] known-keys: the Gustavian code of 1790 tried; it does not fit.
- [x] print: Tegnér I (1883) and Schinkel and Bergman II (1852) searched in the Internet Archive OCR; the printed translation found is of the mixed letter; no print of this letter found.
- [ ] key-rebuild: homophonic substitution on two figures and half-blocks fails against a solved synthetic control; no crib yet (test the printed translation of the mixed letter as one).
- [ ] retry: nothing to retry until a key or crib is found.
