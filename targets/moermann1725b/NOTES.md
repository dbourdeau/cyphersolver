# Vienna, June-November 1725 (BayHStA, Gesandtschaft Wien 154): four Bavarian drafts read in part with the key of `moermann1725`

Status: in progress; read in part. No page yet: the rest of the volume must first be searched for pages with words written above the numbers. The key frozen in `targets/moermann1725` was tested on this volume before anything was read. It passes on German pages without decipherment (-2.711 on 123 pairs, best of 200 shuffled keys -3.023) and on a French draft without decipherment (-2.692 on 74 pairs, best shuffled key -3.184). It agrees with **554 of 580** words and syllables written above the numbers in a German rescript and with **400 of 403** in a French letter. The four drafts give 835 cipher words: 785 sure, 24 probable, 6 supplied, 20 open (29 December 2026). After the tests, two updates from words written above the numbers in Wien 156 raised the sure words from 704 to 763, then to 784; one more, *allianz*, came on 29 December.

**The French is in the same code.** With a French model the frozen key passes; with a German one it fails. The French letter with words above its numbers settles it: the same numbers stand for the same syllables in both languages.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. This folder depends on `moermann1725` (PR #3965), and through it on `moermann1720b` (PR #3960) and `mirandola1723` (PR #3366). The update rests on words written above the numbers in Wien 156, in `torring1726` (PR #3991).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 154 (1725, 222 images). Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann.

| Images | Date | What | State |
|---|---|---|---|
| 023-025 | 16 June 1725 | postscript to the Elector Max Emanuel, whole | read in part |
| 034 right-046 left | 1 August 1725 (a pencil note has 3 August) | postscript to the Elector, whole | read in part |
| 059 right-062 | undated; answers a letter "du 28 du passé", next to a letter of 28 August 1725 | postscript in French to Baron Malknecht, whole | read in part |
| 149 right-155 left | 3 November 1725 | draft to the Elector, whole | read in part |
| 049 right-050 | Munich, 7 August 1725 ("aoust" in a hurried hand; one copyist read "avril") | end of a French letter of Count Törring to Mörmann, words above the numbers | already known in clear; test and key |
| 129-131 | Munich, late October 1725 | rescript to Mörmann, words above the numbers | already known in clear; test and key |

**Is there a clear text of the time?** None was seen for the four drafts. All of Wien 154 was looked at only in part: one image in four, reduced, and the 41 images fetched for this work. The rescript of October answers earlier reports and the one of 6 November (images 155 right-156) answers a report of 31 October; neither repeats these drafts. The dispatches as received in Munich are filed elsewhere and are not online. So: no clear text known here, not "never read".

## What the drafts say

These are reports and rumours passed on by Mörmann, not established facts.

- **16 June.** The English minister Saint-Saphorin (named in cipher) sounds out the Bavarian envoy. If Bavaria and Prussia recognise the succession in the Emperor's hereditary lands, others will. The late Prince of Salm had told him of the renunciation made in Joseph I's family; is it valid, if nothing was known of it? Would the Electoral Prince one day accept Don Carlos as King of the Roman Empire? Mörmann gives an "indifferent answer".
- **1 August.** The same minister on the peace made with Spain. The marriage of the eldest archduchess to Don Carlos had been promised by word of mouth only. When Spain asked for it in writing, the Spanish ambassador threatened to leave the next day; a long conference with Sinzendorff followed. Mörmann suspects an "equivocation" in the paper. The secret articles are said to concern a defensive {alliance} and the guardianship of Don Carlos, and two million thalers from Spain. England was never asked for Gibraltar and Mahon at Cambrai, he says. Craon was made a prince "because of his wife".
- **To Malknecht, in French.** What if the Emperor dies? The King of England is said to hold that Austria is not a fief for women. The {Lutherans} and {Reformed} may want its lands dismembered. Bavaria and the Palatinate have {four} votes for electing a King of the Romans. Mörmann advises putting off an answer to Sinzendorff.
- **3 November.** Has the Elector Palatine already agreed to join the peace? Mörmann questions his envoy, who opens a letter of Baron Kageneck before him, and wonders whether all this is "grimaces". The courier with the Spanish ratification arrived after the envoy had left.

## Update after the tests: the glosses of Wien 156

Letters from Munich to Mörmann in Gesandtschaft Wien 156 (`torring1726`, PR #3991) carry the decipherment of the time above the same numbers. Values guessed here from the context were found written there. **This came after the tests below: frozen key, copies, scores and hashes are unchanged, and no test was run again.** The key as it was is in `verification/key-before-wien156.tsv`. `GEL-3.txt` gives the hashes of the first key, decryptions and readings, not of the updated ones.

- **From the context (D) to written at the time, and used in the drafts:** 180 *pi*, 188 *qu*, 413 *Baron*, 456 *Cölln*, 523 *Engelland*, 672 *Ihro Churf. Drl.*, 673 *Ihro Drl.*, 880 *Pottschafter*, 1152 *Unertl*. That makes 59 cipher words sure instead of probable. 180, 413 and 673 have one place each. Most glosses there are French: they confirm the sense (*Angleterre*, *S.A.E.*, *Ambassad.*), and the German form is ours.
- **Better attested, no word changes class:** 561, 632 (used here), 170, 521 (not used).
- **785, open before, is now {ministerio}, probable:** "dem kaiserlich ‹772› {ministerio} nichts zumelden". The word above it in Wien 156 and its figures are blurred, and the two copies do not agree. `torring1726` grades it C; it is D here, so that it does not count as sure.
- **485 stays probable** for the same reason: "Serenissime" above it, blurred, copies differ.
- **261 is changed from *an* to *am***, five places. It does not occur in the transcribed pages of Wien 154.
- **857 was contested until 29 December 2026** (now *obrist Camerer*, see below): *obristlieutenant* (`moermann1725`, abbreviated gloss, copies differ) or *grand chambellan* ("Gra: Chamb.", one place). It does not occur here either.
- Eight more numbers new in `torring1726` (263, 307, 323, 350, 437, 556, 830, 1030) do not occur here and were not added.

**A count corrected.** {Ihro Drl.} in the draft of 16 June is two cipher words; one had been counted as sure. The first count, 705 sure and 99 probable, should have been 704 and 100. `verification/COMPTES.txt` is the first count, left as it was; `verification/COMPTES-WIEN156.txt` is the new one, written by `verification/tools/relire156.py`. With the old key that program gives back the published decryption line for line.

## Second update: more letters of Wien 156 (27 December 2026)

**784 of 835 cipher words are now sure (0.938), against 763 (0.913).** The frozen key, the first tests and their hashes are unchanged.

1. **Values already published in `torring1726`, not carried over before: +16 words.** Its second pass (images at 2000 pixels, two blind copies) has 267 *at*, 423 *Churfürst* ("S.A.E."), 485 *durchleichtig* ("Serenissime") and 785 *ministerium* above the numbers.
2. **A new search of Wien 156: +5 words.** Seventy images with words above the numbers had not been copied. We looked for the numbers still probable or open here on 95 page halves, then had 46 strips copied twice, by agents without key or context.

| Number | Written above it | Result |
|---|---|---|
| 72 | "ss" at 5 places, both copies | *ss*, not *s*; grade A; "ac-ce-ss-i-on", 3 words. Elsewhere: "ss" once (Wien 160), "s" once (Wien 156 image 091) |
| 386 | "Puehl" (165 right), "Beul" (219 left), both copies | *Buol*, grade B, 2 words; the guess of `moermann1726` is confirmed |
| 381 | "particulierement" / "particulierem?" (203 right) | the copies differ: {particulierement}, probable |
| 356 | "aller", "tout", but once "ut" (052 right) | one place against, so {aller} stays probable |

The numbers 102 (settled since on Wien 160), 157, 250, 405, 415, 462, 553, 562, 563, 587, 608, 610, 653, 678, 680, 760, 772, 787, 827, 828, 1021, 1065 and 1166 were not found with a word above them. Single signs shaped like an A stand between clauses without a word above; the 4 of the French draft may be this sign, which is not shown.

**Control.** On the strips, 2,285 of 2,319 places follow the key of `torring1726` (0.985; best of 200 shuffled keys 0.084).

| Draft | Cipher words | Sure | Probable | Supplied | Open | Share sure |
|---|---|---|---|---|---|---|
| 16 June | 130 | 125 | 2 | 2 | 1 | 0.961 |
| 1 August | 332 | 308 | 9 | 2 | 13 | 0.927 |
| to Malknecht | 207 | 192 | 7 | 2 | 6 | 0.927 |
| 3 November | 166 | 160 | 6 | 0 | 0 | 0.963 |
| together | 835 | 785 | 24 | 6 | 20 | 0.940 |

**What to keep in mind**
- The rule was hashed before any of the 70 images was opened (`verification/wien156-second-search/GEL-0.txt`). It was then changed twice, before any copy: a search for the numbers replaced a full copy of all pages, to save work. The search may have missed places.
- The rule expected *s* for 72 and did not say what to do if the words above gave another value. We took the rule of `moermann1726c` for new values. If 72 is left as probable, the total is 781 (0.935) and the draft of 3 November 157 of 166 (0.945), below 95%.
- The copyists are agents of the same model (Claude). No person has checked them. The author of the rule knew the key.
- The two drafts above 95% keep the state "read in part"; changing it is left to the maintainers.

**28 December 2026.** 558 *frau* (`moermann1726d`, PR #4433) goes from D to A; it does not stand in these drafts. 72, 386, 267, 423, 485 and 785 now have the same value and grade in the other folders; the count of the whole code is in `moermann1726c/verification/whole-code/`.

**Counted again on 29 December 2026: 785 of 835 cipher words sure (0.940), before 784 (0.938).** One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). 102 is *z*, grade B: *allianz* (1 August) leaves the braces. 857 is no longer contested: *obrist Camerer*, in French *grand chambellan*, grade B; it does not occur here. The first counts, the frozen key and the tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

## Test

Protocol, frozen key and programs were hashed before any image was opened (`verification/GEL-0.txt`), the copies before any program read them (`GEL-1.txt`, `GEL-2.txt`). Local hashes, no outside time stamp.

| | Result | Best of the controls | Required |
|---|---|---|---|
| 1. German, no decipherment: images 153-155 left, 149 right, 150; 123 pairs of neighbours | **-2.711** | -3.023 (200 shuffled keys); -3.084 (200, equal length); -2.916 (5,000) | above every one of the 200, 100 pairs |
| 2. French letter with words above, image 049; numbers only, 156 pairs, French model | **-2.079** | -3.442; -3.534; -3.313 | above every one of the 200, 60 pairs |
| 2b. French draft, no decipherment: images 059 right, 060; 74 pairs, French model | **-2.692** | -3.184; -3.234; -2.918 | the same |
| 2b with the German model | -3.083, fails | -2.944; -3.063 | |
| 3. German rescript, images 129-131: values against the words above | **554 of 580** (0.955) | 0.093 (200) | 0.80, 60 places, 0.30 above the controls |
| 3b. French letter, images 049-050 | **400 of 403** (0.992) | 0.042 (200) | the same |

The tested values are those without grade D. In test 1, 193 of the 212 numbers on which the copies agree have a value; in test 2b, 116 of 142.

**Departures from the plan**
- The piece at image 153 ends at image 155 with 58 pairs. An addendum, written after counting pairs and before any score, added the start of the same piece, images 149-150.
- Image 049 turned out to carry words above its numbers, so it cannot show that the French draft uses the code. Test 2b was added for that, by the same addendum.
- One line at the bottom of images 130 left and right was missed by the crops and is in neither copy.
- Two programs were corrected after being hashed: one stopped on pages without a margin, the other now takes a list of images. The new hashes are in `GEL-2.txt`. No score was seen from the first run that stopped.

Agreement of the two blind copies: 1405 numbers of 1413 and 1414 on the drafts, dates and sheet numbers included, and 1086 of 1086 and 1090 on the letters with words above. 22 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`).

## Key (`key.tsv`)

338 numbers: the 300 of `moermann1725` and 38 new ones. The list below is the state at the time of the tests; the two updates above say what has changed since.

- **Confirmed here by a word written at the time, eight guesses of `moermann1725`:** 37 *l*, 100 *y*, 150 *ho*, 225 *ua*, 265 *ar*, 275 *el*, 752 *leben*, **1082 *Sinzendorff***.
- **New, from words above the numbers (22):** 68, 76, 80, 85, 88, 116, 155, 177, 185, 187, 268, 333, 351, 623, 661, 712, 754, 800, 1111 in this volume. Three more, 576 *geheim*, 756 *Lehen* and 781 *mein*, were first guessed from the drafts and then found above the numbers in other letters: Wien 136, image 28, and the letter of 30 December 1725 in Wien 153. 756 and 781 are pale and graded C.
- **New, from the context (13, grade D, no test):** 157, 415, 423, 456, 485, 523, 562, 587, 672, 673, 880, 1021, 1152. Since then 456, 523, 672, 673, 880 and 1152 have been found written above the numbers in Wien 156. `moermann1720` and `moermann1723` had already reached the same sense for 523 *Engelland*, 587 *General* and 673 *Ihro Drl.* on other drafts; that is agreement, not proof.
- **Changed:** 188 is *qu*, not *que*: "[188]-at-re voix"; grade D then, since found written in Wien 156.

423 is written *Churfürst* in the key; in the French draft it is given as {S.A.E.}, *Son Altesse Electorale*.

**Open:** 381, 386, 405, 462 (something "of Trier" that Bavaria seeks), 563, 608, 653, 678, 680, 772, 787, 827 (the person of Lorraine whom Louis XV was to marry), 828, and 1065 (a power with an envoy in Vienna; Savoy, Sweden and others are possible). 4 and 9 stand alone in the French draft and are not explained.

518 is *Erzherzog* in the key; "518 und 520 (*Josephine*)" renounced, so the translation has "the Archduchess".

## Readings

In `reading/`, words in bold are in cipher. Every probable or supplied word is counted as a hole. This table is the count of 25 December (`verification/COMPTES-WIEN156.txt`); the present count is in the second update above:

| Draft | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 16 June | 130 | 122 | 5 | 2 | 1 | 0.938 | 0.976 |
| 1 August | 332 | 304 | 9 | 2 | 17 | 0.915 | 0.942 |
| to Malknecht | 207 | 183 | 16 | 2 | 6 | 0.884 | 0.961 |
| 3 November | 166 | 154 | 12 | 0 | 0 | 0.927 | 1.000 |
| together | 835 | 763 | 42 | 6 | 24 | 0.913 | 0.964 |

"Sure" means that every number of the word has a value published or written above it at the time, in this volume or another of the same code; it does not mean that a person has checked it. German words stand inside the French draft where the code has a word number (*Minister*, *Kaiser*, *Frid*).

## Prior work

- In this repository: `mirandola1723`, `moermann1720b`, `moermann1725`, and the pull requests #3366, #3779, #3790, #3960, #3965, #3991. Nothing on Wien 154 was found in the files, pull requests or issues.
- Web: two searches (Mörmann with Saint-Saphorin, Don Carlos, Sinzendorff; Mörmann with Malknecht, Törring, the Palatinate) gave only archive finding aids and a list of envoys.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, printed works on the Bavarian legation or on the peace of Vienna.

## What remains

Wien 154, images 001-022, 026-033, 155 right-156 (rescript of 6 November, partly without words above) and 157-193 (drafts to 8 December); the key should apply.

## Transcription doubts

The doubtful numbers, each looked at on the enlarged image after two blind copies; the key was known then. All are in `verification/settled-places.tsv`.

- 041 left, line 8 - read: 1221; checked: image, decode; 1121 *von* is taken from the sense and given as supplied.
- 035 right, line 17 - read: 111, *Ca-pi-t-l*; checked: image, decode; overwritten, 211 possible.
- 043 right, line 6 - read: 51; checked: image, decode; 91 possible.
- 043 right, line 9 - read: 252; checked: image, decode; blot on the last figure.
- 045 left, line 1 - read: 608 above a cancelled word; checked: image, decode; 600 possible, open in either case.
- 041 right, margin - read: 880; checked: image, decode; 888 in copy B.
- 043 left, line 19, and 024 right, line 10 - read: 1011; checked: image, decode; overwritten or blotted.
- 059 right, line 27 - read: 9 and 4 apart; checked: image, decode.
- 059 right, line 29 - read: 75; checked: image, decode; 95 possible.
- 060 left, line 20 - read: 118; checked: image, decode; 116 possible.
- 152 left, line 14 - read: 517; checked: image, decode; 513 *Erz-* possible, the sense wants the Elector.
- 024 left, line 21 - read: 201; checked: image, decode; overwritten, 101 possible.

## Remaining gaps

- Values still given from the context (Befelch, französisch, General, gnedigst, freind ...) - blocker: workable; letters with words above the numbers may confirm them.
- 381 and 356, probable - blocker: workable; a person who looks at Wien 156 images 203 right and 052 right may settle them.
- 405, 462, 563, 608, 653, 678, 680, 772, 787, 827, 828, 1065, and 4 and 9 - blocker: open-codes.
- Rest of Wien 154 (images 001-022, 026-033, 155 right-156, 157-193) - blocker: workable; not transcribed.
- Dispatches as received in Munich - blocker: needs-physical-access; not online.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: the other folders of this code in the Vienna legation, 1719 to 1726.
- [ ] clear-pages: not finished, the volume was seen only in part. one image in four of the volume and the 41 images used; no clear text of the four drafts. A rescript and a French letter with words above the numbers were used.
- [x] known-keys: the key of `mirandola1723` and its later extensions fit.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. Rosenlehner, *Kurfürst Karl Philipp von der Pfalz und die jülichsche Frage 1725–1729* (1906, archive.org, poor OCR), uses the originals received in Munich: it cites a report of Mörmann of 31 October 1725 as partly in cipher and tells of the talks with Saint-Saphorin and Richelieu. So part of the contents of 1725-26 has been known to historians since 1906. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: extended from the words above the numbers here and in Wien 156.
- [ ] retry: open numbers and doubtful clear words not tried again.
