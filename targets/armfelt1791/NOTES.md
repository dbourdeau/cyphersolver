# Armfelt to Gustav III, cipher letters of 1791 (Uppsala UB, Alvin F 508)

Status: read in part. The cipher groups of the mixed letter of 29 July 1791 (view 834 right page and view 835) are read
in part in one pre-registered measurement: 83 words, 34 sure, 38 probable, 0 restored, 11 unresolved; 86.7 % read by
sense (sure + probable), 41 % sure. **Partial reading, below the 95 % rule; not solved.** The fully enciphered letter
of the same day (views 836-840) is in another system, is not read, and was split off on 1 Dec 2026 to its own folder,
`targets/armfelt1791b/` (one key, one entry). A Swedish translation of this letter was printed in 1852 (Schinkel and
Bergman, *Minnen* II, Bilagor no. 26, pp. 328-329); it was found at the write-up on 1 Dec 2026, after the measurement,
and is compared with the reading below (section "The printed translation").

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.

## Source and images
Uppsala universitetsbibliotek, Gustavianska samlingen, **F 508** (letters of Gustaf Mauritz Armfelt to Gustav III),
Alvin record `alvin-record:581329`: https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record:581329 .
Views used: 823 (letter of June 1791, with a contemporary decipherment on its p. 3), 834 (letter of 29 July 1791, left
page in Swedish, right page in French with cipher runs), 835 (continuation), 836-840 (fully enciphered letter, copyist's
hand). **No image or derivative is included in this repository**; the images were used for study only. Cite them as
"Uppsala UB, Alvin F 508, view n".

## The system: the Gustavian code of 1790
The cipher runs of views 823 and 834-835 are in the same code as Uppsala UB, Alvin F 493 no. 106 (Cazal, Breslau,
18 Aug 1790, with contemporary interlinear glosses): groups of three figures, and four figures for groups starting with
9 (the run is cut by that rule, `dudout/frozen/tools/segment.py`).
- 482-523: single letters in alphabetical order (a ... y, with homophones);
- 530-880: syllables in alphabetical order (an, bo, bu, ble, ce ... ve, vi, then ant, eux);
- 9xxx: words in alphabetical order (9013 affaires ... 9027 bien ... 9358 Votre Majesté);
- 1xx-4xx: proper names and words, not ordered (105 Angleterre, 196 Russie, 320 flotte, 385 Monsieur ...).
Partial key `dudout/frozen/gel/KEY-v1.tsv`, 161 values, built only on the training material:
(T1) view 823 p. 2 against its contemporary decipherment on p. 3, in another hand; (T2) the glosses of F 493 no. 106.
View 823 is therefore an **existing** decipherment (of the time); it served as training and is not a new reading.

## Outcome method
Key recovered based on adjacent plaintext (decision by Daniel Bourdeau, 1 Dec 2026): the partial key was rebuilt from view 823 p. 3,
the contemporary decipherment of another letter in the same volume F 508, and the glosses of F 493 no. 106, then extended by
the alphabetical order of the series. It was not a key already identified for this letter, so "read with known key" does not fit.

## Pre-registered measurement (one only)
Files in `dudout/` (see `dudout/README.md`). The prereg, protocol, key, training text, held-out ciphertext, scripts and
two blind transcription passes were frozen in `dudout/frozen/MANIFEST_v1.sha256` (sha256 `049fa937df11c709...e8f242cb4`,
2026-11-30T08:15:55Z), posted to the freeze registry, issue #1023:
https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7272703580 .
Held-out portion: the 49 cipher runs of view 834 right page and view 835 (215 groups), never used for the key.
Rule (Daniel Bourdeau's): at least 95 % of the words read by sense on at least 300 characters of new text; probable and
restored words counted apart and justified.

Result (`dudout/measure/FICHE-v1.md`, `LECTURE-v1.txt`, raw decode `mesure-decode-v1.txt`):

| | words | share |
|---|---|---|
| sure (all groups in the frozen key, sense complete) | 34 | 41.0 % |
| probable (value outside the key from the alphabetical order of the series, or a variant chosen by sense) | 38 | 45.8 % |
| restored (by context alone) | 0 | 0 % |
| unresolved | 11 | 13.3 % |
| **read by sense (sure + probable)** | **72 / 83** | **86.7 %** |

Portion: 49 runs, 215 groups (143 in the key), 83 words, 533 characters of clear. Below the 95 % threshold: the key is
partial and this reading is partial. The portion is now spent; any new key version needs a fresh held-out portion.
One run, `615 522` (v834R.22), was left out of the frozen reading; counted as one more unread word the figure is 72/84
= 85.7 %.

Declared deviation: the decode was run once just after the manifest was sent and before its posting on #1023 was
confirmed (comment at 08:16:40Z).

## The reading
`dudout/reading_29jul1791.md`: run by run, with the clear words before each run, and an English translation.
Armfelt writes to the king about the plan to call a Diet to deal with the state debts and their interest, the rumour of
it spreading in Stockholm, the police, a talk with Håkansson, the use of the Bank; on v835 he urges that "this last
blow" destroy for ever the "infernal faction", give the finances a true form and the king's power the certainty of
never being limited by the Estates, and that the restoration of [138] and [...] Russia come before everything.
Probably the run-up to the Diet that met at Gävle in January 1792 (context, not checked against the sources).

## The fully enciphered letter of 29 July 1791 (views 836-840): split off
Another system (four-figure blocks in a fixed phase, a personal key), not broken. Since 1 Dec 2026 it has its own
folder, `targets/armfelt1791b/` (one key, one entry; the contributor's transcription passes stay in
`dudout/frozen/transcription/` here because they are covered by the freeze manifest). Statistics and status are there.

## A second glossed letter, 21 June 1791 (Nithin Nagarajan with Claude Opus 5.6, 26 Dec 2026)
Files and details: `nagarajan/README.md`. Tools: ChatGPT, GPT-6.2 Sol (survey of sources), Claude Opus 5.6 (the rest). The status and the measured figures of this folder do not change.
- Witness: Finnish National Archives, Astia 1430327911, copies from the Uppsala originals. Image 162 holds a letter of 21 June 1791 in this code with glosses. Images 173-174 date the training letter (view 823) to 19 July 1791, not June.
- Held-out test of our key v2 on the letter of 21 June: **failed**, 32 of 48 glossed groups, 66.7 %, line 80 % (#1023, comments 8087929642 and 8088043004).
- The glosses give six values not in the key of PR #3967 (531, 566, 581, 807, 9125, 9289) and support others: `nagarajan/values_21jun1791.tsv`.
- Readings of the copy that differ from the training text: 371 > 871 and 483 > 488 (commandent), 482 > 488 (d'octobre), 345 > 845 (traverse), 432 > 482 (va), 9242 > 9248 (pour). The scan of view 823 was not seen again for these.
- The copy of the letter of 29 July (image 177) has 828 at v834R.22 and the 6 before 937069 at v835.10, as PR #3967 reads them.

## Prior work checked (30 Nov 2026; print searched 1 Dec 2026)
This repository: `catalogue.json`, the lead files under `research/`, pull requests and issues searched for "Armfelt",
"581329" and "F 508": nothing. Our own folders: only the sweep of 30 Nov 2026 that found the volume. Not in DECODE as
far as these searches show (DECODE itself not searched).

Print (1 Dec 2026, at the write-up, after the measurement): E. Tegnér, *Gustaf Mauritz Armfelt* I (Stockholm, 1883),
p. 425 note *, cites "hans bref till konungen d. 29 Juli 1791 (i chiffer bland Armfelts bref i Gust. MSS, löst och i
öfversättning tryckt i Schinkels Minnen, II: 328)": the letter in cipher among Armfelt's letters in the Gustavian
manuscripts, deciphered and printed in translation in Schinkel's *Minnen* II p. 328. That is B. von Schinkel, *Minnen ur
Sveriges nyare historia*, written and edited by C. W. Bergman, Andra delen (Stockholm, 1852), Bilagor no. 26, pp.
328-329, "Bref från baron G. A. Armfelt till Gustaf III", undated, in Swedish; the volume's text cites it at p. 483
note 4 with Håkansson's letter of 2 July 1791 on calling the Estates. Both read from the Internet Archive OCR
(items gustafmauritzar01tegngoog and minnenursverige00berggoog); the text of no. 26 is copied in
`print/schinkel1852_bil26_ocr.txt`. Its content is the letter of views 834R-835 run for run (next section), so this is a
printed decipherment, in translation, of the letter measured here: a prior solution in print, found after the reading
and not used by it. Who deciphered it, and whether a French decipherment survives in the Gustavian collection, is not
known here. Not checked: the French original of any decipherment, editions of Gustav III's letters to Armfelt, the
Riksarkivet Armfelt papers.

## The printed translation compared with the reading (1 Dec 2026, after the measurement)
A check, not a measurement: the frozen figures above stand. Every probable and unresolved word of `LECTURE-v1.txt`
against the Swedish of Schinkel and Bergman no. 26. The French words below are inferred from a translation, so they
give the sense of a group, not its code value.

Probable words (38): 34 have their word in the translation (données gifna, supporter bära, dettes skulder, aussi så,
banque banken, une en (twice), chose sak, diabolique fanders, yeux ögonen, esprit förståndet, préventions
förutsättningar, Votre Majesté E. M:t, coup stöt, faction faktionen, infernale infernaliska, assurera försäkra, bonheur
lycka, tranquillité lugn, pays-ci detta landets, finances finanser, pouvoir makt, limité inskränkas, chicané
chikaneras, assujetti kufvas, états ständernas, armes vapen, ennemi fiendes, terrasser krossa, rétablissement
återställande, encore ännu, braver trotsa, soutenir stödja, autorité makt); 2 are rendered together as one word
(assemblée des états: riksdag); 2 have no counterpart (porté; tout in "avant tout", where the Swedish has only "gå
förut"). None is contradicted.

Unresolved words (11): 9 get their sense from the translation and 2 do not.
- name after "par les" (v834R.10): "af partimännen. Frietsky, som är en man af förstånd": the run holds a word for
  "party men" and a name printed "Frietsky"; at least two words, not one.
- 9319 (v834R.11): "med beräkning, har sett, att": a verb "seen" (perhaps "voir"); tentative.
- dé-228-isant (v834R.22): "förstöra": détruisant.
- 138 (v835.09): "Frankrikes återställande": France.
- l-435-u and 9370 690 249 171 (v835.09-10): "föreningen med Ryssland": "l'union avec la" Russie.
- 322 and dé-651-é (v835.12): "med godo eller ondo": "by fair means or foul" (French wording not fixed).
- 597-677-s (v835.13): "rättigheter": droits.
- no counterpart: 392 (v834R.04, "Le Successeur de": the print has nothing there) and 677 (v834R.19, "att det skulle
  blifva en sådan"). The run [615 522] left out of the measure (v834R.22) has no counterpart either.



## Transcription doubts
- 488/482 (v834R.18, first group) - read: 488 (variant 482 à kept as alternative); checked: image, decode, transcription (passes A and B); both variants decode in `mesure-decode-v1.txt`, the word is read `d'[?une]` either way.
- 528/588 (v834R.21, second group) - read: 588 di (diabolique); checked: image, decode, transcription (passes A and B); 588 is in the key and gives the word, 528 gives nothing.
- 9172/9178 (v834R.21) - read: 9172 les; checked: image, decode, transcription (passes A and B); "ouvert les yeux".
- 9352/9358 (v835.01) - read: 9358 Votre Majesté; checked: image, decode, transcription (passes A and B); 9358 is in the key.
- 277/877 (v835.07, first group) - read: 277 arme; checked: image, decode, transcription (passes A and B); 277 is glossed in T1.
- 881/281 (v835.09) - read: 881 ment (rétablissement); checked: image, decode, transcription (passes A and B); by the alphabetical order of the syllables.
- 485/435 (v835.13, last group, overwritten figure) - read: 435 (é) open; checked: image, decode, transcription (pass A read 5, pass B 8/3); no effect on "autorité", still open.
- v835.01 and v835.02 extra 7 in pass A - read: pass B (no extra 7); checked: image, decode, transcription (B checked three times).
- v835.10 initial 0 in pass B - read: no 0 (a stroke of the f of the line above); checked: image, decode, transcription.
- 486 (21 June 1791, after "1789") - read: 486; checked: image (Claude, Nithin Nagarajan), decode; gives no sense there, still open.
- 482/484 (21 June 1791, first group after "nous porter", overwritten) - read: 482?; checked: image (Nithin Nagarajan unsure, perhaps changed to 484, Claude sees a 2), decode; the margin gloss has "à aider"; still open.

## Remaining gaps
- v834-835 cipher runs: 11 unresolved words (392, the name after "par les", 9319, 677, dé-228-isant, 138, l-435-u, 9370 690 249 171, 322, dé-651-é, 597-677-s) and 38 probable values outside the frozen key - blocker: open-codes; not blocked from outside: the printed translation (1 Dec 2026) gives the sense of 9 of the 11 and agrees with 36 of the 38 probables, so the next step is a new key version set from it and from more glossed letters in the same code (other letters of F 508, F 493), tested on a fresh held-out portion. Only 392 and 677 (and the uncounted [615 522]) have no counterpart in the print.
- 486 and 392 in the letter of 21 June 1791 - blocker: open-codes; the original at Uppsala was not seen.

## Escalation
- [x] siblings: views 823 and 834-840 of F 508 opened, and F 493 no. 106 (same code) used for the key; the other letters of F 508 are not yet opened page by page (first next step).
- [x] clear-pages: view 823 p. 3 identified as the contemporary decipherment of p. 2; view 834 left page (Swedish, clear) announces the personal cipher; no decipherment found with views 834-840.
- [x] known-keys: the Gustavian code of 1790 (F 493 no. 106) tried; it fits views 823 and 834-835, not 836-840 (now `armfelt1791b`).
- [x] print: Tegnér, *Gustaf Mauritz Armfelt* I (1883) p. 425 note, points to a Swedish translation of this letter in Schinkel and Bergman, *Minnen* II (1852), Bilagor no. 26, pp. 328-329 (found 1 Dec 2026, after the measurement; `print/schinkel1852_bil26_ocr.txt`); it matches the reading run for run. No French decipherment found in print.
- [x] key-rebuild: alphabetical bracketing of the 9xxx words and of the 530-880 syllables, fixed in the prereg before the measurement.
- [x] retry: every probable and unresolved word regraded against the printed translation on 1 Dec 2026 (section above): 36 of 38 probables agree, 9 of 11 unresolved get their sense, none contradicted; the frozen figures are not changed. A re-decode with values set from the print would be a new key version, and this held-out portion is spent: it waits for a fresh portion (another letter of F 508 in the same code).
