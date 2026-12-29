# Vienna, January-April 1725 (BayHStA, Gesandtschaft Wien 153): three Bavarian drafts and parts of two more, read with the key of `moermann1720b`

Status: in progress; read in part. No page yet: the rest of the volume must first be searched for pages with words written above the numbers. The key frozen in `targets/moermann1720b` was tested on this volume before anything was read. It passes on pages without any decipherment (score -2.513 on 124 pairs, best of 200 shuffled keys -3.080). It also agrees with **224 of 245** syllables and words written above the numbers in a letter of 30 December 1725 (0.914; best shuffled key 0.069). Five drafts, two of them only in part, then give 452 cipher words: 375 sure, 52 resting on a value given from the context, 16 supplied, 9 open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. This folder depends on `moermann1720b` (PR #3960) and through it on `mirandola1723` (PR #3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 153 (394 images). Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann.

| Images | Date | What | State |
|---|---|---|---|
| 232-234 | January 1725, between drafts of 20 and 24 January | draft, part only; the date comes from its place in the volume | read in part |
| 248-249 | 27 January 1725 (date on image 250) | draft to the Elector Max Emanuel, part only | read in part |
| 251 right-253 | 2 February 1725 | draft to the Elector, whole | read in part |
| 254 right-261 left | 17 February 1725 | draft to the Elector, whole | read in part |
| 280 right-284 left | 4 April 1725 | postscript to "Baron von Unertl", whole | read in part |
| 105 right-108 | 30 December 1725 | letter from Munich to Mörmann, words written above the numbers | already known in clear; used for the test and the key |

The last letter has "30. Octb." in pencil. The letter itself has "30ten 10bl 1725", that is December, and speaks of a journey starting "den 2ten Jenner". Its signature looks like "Unertl" and is not settled.

**Is there a clear text of the time?** None was seen for the five drafts. Looked at: one image in four of Wien 153 and of Wien 152, reduced, the 32 images of Wien 153 fetched for this work, and the rescripts of Wien 152 used in `moermann1720b`. No rescript that repeats these drafts was found among them. Three images in four of both volumes were not opened, and the dispatches as received in Munich are filed elsewhere and are not online. So: no clear text known here, not "never read".

## What the drafts say

- **The Cifuentes affair (January and February).** Count Cifuentes had offended the Elector through his envoy, Count Törring, and had been arrested at Milan; the clear text says so. Mörmann works for satisfaction through an Empress and her {confessor}, through Countess Batthyány and through {Prince Eugene}.
  - *January:* he wants an {audience} before Cifuentes can leave, without betraying that he knows of the journey from the Empress.
  - *27 January:* he proposes to ask that Cifuentes be {sent} to Neustadt under {arrest} until he {submits}, "like Westerlo".
  - *2 February:* the Countess tells him that {Sinzendorff} can do nothing against the Spaniards, because he wants the {cardinalate} for his son.
  - *17 February:* the Empress calls Cifuentes "a fool" and suggests exile and a letter of the Emperor. The Emperor does not esteem him, but he staked his {life} for the Emperor.
- **The Emperor's daughters (4 April).** The marriage with Spain can never come about. Saxony, Bavaria and the {Lutheran} Electors would oppose it; the Palatinate would be milder. Saxony is expected to get the {elder} daughter. The prince of Lorraine might get the second. {Sinzendorff} is said to have had thirty thousand {gulden} from Lorraine. "Riberta" (Ripperda) had left Vienna, but an {Italian} saw him there last Sunday.

These are reports and rumours passed on by Mörmann, not established facts.

**Two Empresses.** Number 721 is the Empress whose daughter is at Munich: Amalia, widow of Joseph I, whose daughter Maria Amalia had married the Electoral Prince. Number 718 is then the reigning Empress. Both are written *Kayserin* in the key, so the readings do not mark the difference in German; the translation does, in square brackets.

## Test

The protocol, the frozen key and the programs were hashed before the copies were made (`verification/GEL-0.txt`, `GEL-1.txt`), the copies before any program read them (`GEL-2.txt`). Local hashes, no outside time stamp.

| | Result | Best of the controls | Required |
|---|---|---|---|
| 1. Images 232-234, 248-249, no decipherment: score of the published and glossed values on 124 pairs of neighbours | **-2.513** | -3.080 (200 shuffled keys); -3.362 (200, values of equal length); -2.925 (5,000) | above every one of the 200, 100 pairs |
| 2. Letter of 30 December 1725: the same values against what is written above the numbers | **224 of 245** (0.914) | 0.069 (200) | 0.80, 60 places, 0.30 above the controls |

- With the values of grade D added, measure 1 gives -2.500 on 130 pairs. 175 of the 191 numbers on which the copies agree have a value.
- **Departure from the first plan.** Image 233 was named before it was seen, with the next images in number order until 100 pairs. It gave 9 pairs. Images 235-247 had not been fetched, so an addendum written before the copies set the order 232, 233, 234, 248, 249. The program was run at 9, 39, 75 and then 124 pairs. The key was above every control each time, but these looks came before the planned one.
- Measure 2 was planned in the same addendum, after one strip of the letter had been seen.
- Of the 21 misses of measure 2, most are single letters (*fe* for *se*, four places; *vo* for *von*). 722 is read *Sächsisch* by both copyists; the key and the draft of 4 April have *kaiserlich*. On the image the word is unclear. Not settled.

Agreement of the two blind copies: 345 numbers of 347 and 346 (images 232-234, 280-285), 446 of 454 and 453 (images 248-261), 312 of 313 and 313 (30 December). 21 lines were settled by the coordinator, who then knew the key; most are doubt signs dropped or clear words (`verification/settled-places.tsv`).

## Key (`key.tsv`)

300 numbers: the 272 of `moermann1720b` and 28 new ones.

- **Confirmed by a word written at the time:** three values that were only guessed there, 270 *ec*, 888 *Preussen*, 1101 *Tochter*.
- **New, from the letter of 30 December (11):** 101 *z*, 133 *go*, 186 *qui*, 425 *Elector*, 525 *englisch*, 636 *Heurath*, 676 *Jalousie*, 783 *Minister*, 857 *Obristlieutenant* (now *obrist Camerer*, see *Readings*), 885 *Pfaltz*, 1062 *spannisch*.
- **New, from the context (17, grade D, no test):** 102, 188, 215, 356, 362, 431, 521, 553, 558, 610, 635, 687, 752, 1015, 1082, 1122, 1123. Each has its reason in the table. They share the alphabetical order of the code.
- **Changed:** 1166 is *wie* (grade D). `moermann1720b` had *wegen*, from one pale word, and noted that the draft of 1725 wants *wie*.

**The persons.** 1082 is taken as Sinzendorff, the court chancellor, 521 as Prince Eugene and 1015 as the imperial vice-chancellor. One draft says in cipher that 1082 and 1015 met "at 521 in a conference". The clear text of the same draft names Prince Eugene, the court chancellor Sinzendorff and the vice-chancellor together. 1082 has a son for whom he wants "das 431-at"; 431 stands between *Churprinz* and *con*, which suits *Cardinal*. This supports 1082 but does not prove it: *Cardinal* and *Sinzendorff* rest on each other in that sentence. The value would also apply to 1082 in the draft of 6 June 1725 in `moermann1720b`; that folder is not changed here.

**Open:** 380, 607, 673, 827, 830 and the person 1083, an imperial minister.

## Readings

In `reading/`, words in bold are in cipher. Every probable or supplied word is counted as a hole (`verification/COMPTES.txt`):

| Draft | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| January, part | 44 | 32 | 12 | 0 | 0 | 0.727 | 1.000 |
| 27 January, part | 56 | 48 | 5 | 2 | 1 | 0.857 | 0.946 |
| 2 February | 61 | 52 | 8 | 1 | 0 | 0.852 | 0.983 |
| 17 February | 149 | 123 | 15 | 9 | 2 | 0.825 | 0.926 |
| 4 April | 142 | 120 | 12 | 4 | 6 | 0.845 | 0.929 |
| together | 452 | 375 | 52 | 16 | 9 | 0.829 | 0.944 |

Most supplied words are endings: 481 is *dieselbe* in the key where the sentence wants *derselben*. "Sure" means that every number of the word has a value published or written above it at the time; it does not mean that a person has checked it. In the draft of 4 April one *Kaiser* is supplied because 715 stands there with a stroke through it.

**Counted again on 28 December 2026: 373 of 452 cipher words sure (0.825), before 372 (0.823).** 558 is *frau* (grade A, words of the time in Wien 160, `moermann1726d`), so *Frau* in the draft of 17 February is a sure word. 72 and 267 are settled too (`moermann1725b`, `torring1726`); 72 does not occur here, and 267 only in *Cardinalat*, which also needs 431 and stays in braces. The table shows the new count; the first one stays in `verification/COMPTES.txt`. Frozen key and tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

**Counted again on 29 December 2026: 375 of 452 cipher words sure (0.829), before 373 (0.825).** One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). 102 is *z*, 825 *niemahl*, both grade B. *conferenz* (January) leaves the braces, and 825 in the draft of 4 April, open until now, gives *niemahl*, "never", as the sense asked. 857 is *obrist Camerer*, not *obristlieutenant*: *C* after "obrist" at both places of the letter of 30 December, *m* before the abbreviation point. That letter is not counted here. The frozen test (224 of 245) still has the old value. The first counts, the frozen key and the tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

## Prior work

- In this repository: `mirandola1723`, `moermann1720b`, and the pull requests #3366, #3779, #3790, #3960. Nothing on Wien 153 was found in the files, pull requests or issues.
- Web: two searches (Mörmann, Cifuentes, Törring, Milan; Mörmann, Unertl, Ripperda, Lorraine) gave only archive finding aids.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, printed works on the Bavarian legation or on Ripperda.

## What remains

Wien 153, images 230-231 and 235-247 (rest of the January drafts), 262-279 (late February to 5 May), 029-037 and 157; the key applies.

## Transcription doubts

The doubtful numbers, each looked at on the enlarged image after two blind copies; the key was known then. All are in `verification/settled-places.tsv`.

- 281 right, margin - read: 760 *Lutheran Electors*; checked: image, decode; blot on the last figure, 766 (Lorraine) possible.
- 256 right, line 7 - read: 722; checked: image, decode; overwritten, 721 possible.
- 257 right, line 20 - read: 207; checked: image, decode; blot on the 0.
- 258 right, line 18 - read: 255, *ac-h-te*; checked: image, decode; first figure overwritten, 155 possible.
- 259 left, line 20 - read: 202; checked: image, decode; blot.
- 248 left, margin - read: 167, 481 and 118; checked: image, decode; a hurried hand, 169 possible.
- 249 left, margin - read: 1120; checked: image, decode; blot, 1121 possible.
- 249 right, line 1 - read: 18, 201, 51 restored, *be-ge-h-re-n*; checked: image, decode; struck and then underlined.
- 281 left, margin - read: 715, struck through; checked: image, decode; *[Kaiser]* is supplied in the reading.
- 283 right, line 20 - read: 151 *hu*, above a cancelled 50 and 687; checked: image, decode; makes no word, *[andere]* is supplied.

## Remaining gaps

- 17 values of grade D of this folder and those taken over from `moermann1720b` (Sinzendorff, Eugeni, Cardinal, Beichtvatter ...) - blocker: workable; letters with words above the numbers may confirm them.
- 380, 607, 673, 827, 830 and the person 1083 - blocker: open-codes.
- Rest of Wien 153 (images 230-231, 235-247, 262-279, 029-037, 157) - blocker: workable; not transcribed.
- Dispatches as received in Munich - blocker: needs-physical-access; not online.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: the other folders of this code in the Vienna legation, 1719 to 1726.
- [ ] clear-pages: not finished, the volume was seen only in part. one image in four of the volume looked at; none gives a clear text of the five drafts. The letter of 30 December 1725, with words above the numbers, was used.
- [x] known-keys: the key of `mirandola1723` and its later extensions fit.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. Rosenlehner, *Kurfürst Karl Philipp von der Pfalz und die jülichsche Frage 1725–1729* (1906, archive.org, poor OCR), uses the originals received in Munich: it cites a report of Mörmann of 31 October 1725 as partly in cipher and tells of the talks with Saint-Saphorin and Richelieu. So part of the contents of 1725-26 has been known to historians since 1906. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: extended from the letter of 30 December 1725.
- [ ] retry: open numbers and doubtful clear words not tried again.
