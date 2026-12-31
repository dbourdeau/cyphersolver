# Vienna, May 1726 (BayHStA, Gesandtschaft Wien 161): a glossed rescript confirms the key of `moermann1726c`; four Bavarian drafts, one read, three read in part

Status: in progress; read in part. No page yet: the rest of the volume must first be searched for pages with words written above the numbers. Of 68 numbers with a value written above them at the time, 67 agree with a key frozen before any image of this volume was opened (best of 200 shuffled keys: 0.132). On four drafts without such help the key beats every shuffled key. Five pieces give 496 cipher words: 465 sure (0.937), 21 probable, 7 supplied, 3 open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. The key comes from `moermann1726c` (PR #4010) with values of `moermann1726b` (#4009) and `moermann1726d`, and through them from `moermann1726` (#3996), `torring1726` (#3991) and the older folders of the same code.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 161, letters of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, May 1726, 235 images, https://www.gda.bayern.de/mets/6ffbc3cd-6646-4d70-a552-c4a7046c3cc4.

| Images | Date | What | State |
|---|---|---|---|
| 067 right | 16 May 1726 (pencil date) | rescript of the Elector Karl Albrecht to Mörmann, first page; values written above the numbers | read in part (cut off) |
| 103 right-105 left | 25 May 1726 | draft no. 63 to the Elector, whole | **read** |
| 135 right-136 left | 29 May 1726 | postscript of draft no. 67 to the Elector | read in part |
| 137 right-141 left | between 29 and 31 May 1726 | postscript of draft no. 68 to the Elector | read in part |
| 141 right-144 right | 31 May 1726 | draft no. 69 to Count Törring-Jettenbach, whole, in French | read in part |

**Is there a clear text of the time?** For the rescript, yes: its values stand above the numbers. For the four drafts, none on these images. The dispatches received in Munich were not seen.

**Not copied**, no cipher seen on small images: 099-102 (no. 62), 105 right, 106-108 (no. 65, French, and the next cover), 134-135 left (the letter no. 67). The other images of the volume were not worked on here.

## What they say

This is what an envoy reports of talks, not established facts. Words in {braces} rest on context.

- **The rescript** tells Mörmann how to open the treaties with the Emperor, in case he puts forward his succession in Spain: Bavaria is to look to the crown of the Empire and to its own House's rights. The page breaks off there.
- **No. 63.** Bavaria and Cologne accede only to the first Vienna peace and treaty of commerce, the one in print, and to no separate articles.
- **No. 67.** Saint-Saphorin wishes the talks between him, the French ambassador and Mörmann had been kept more secret from the {Imperial} court.
- **No. 68.** Mörmann has let Plettenberg, envoy of Cologne, read his report but not copy it. He was warned to be careful with him, and mentions the grand chamberlain (*obrist Camerer*) of Cologne. He has spoken to Sinzendorff of the {neutrality} which the two ministers suggested.
- **No. 69.** Richelieu and Saint-Saphorin ask how a negotiation with the Emperor fits with the {friendship} for France and England. The French ambassador speaks of *tripotage*. Mörmann asks Törring for a letter **without** cipher that he can show, and says he will himself hand over a letter "filled with ciphers that mean nothing". That is a dummy cipher letter, announced in cipher.

## Test

Protocol, frozen key and programs were hashed before any image was opened (`verification/GEL-0.txt`), the copies before any program scored them (`GEL-1.txt`). Local hashes, no outside time stamp. The same freeze covers the second batch of `moermann1726d`, so the lists name files of both.

**1. The values written above the numbers.** 69 places were read alike by both copyists; 68 have a value outside grade D in the frozen key, and **67 agree (0.985)**. Best of 200 shuffled keys: 0.132. The exception is 1120: the word above it was read *der*, but can also be *ver*, which is what the key has. The 69th is 668, *Ihro*, new to the key. No value of grade D stands on this page, so this test says nothing about them.

**2. Neighbouring numbers**, letter model, grade D left out:

| Piece | Model | Pairs | Score | Best of 200 shuffled | 200, equal length |
|---|---|---|---|---|---|
| first pages, images 103 right-136 left | German | 110 | **-2.376** | -3.316 | -3.546 |
| no. 63 | German | 66 | **-2.486** | -3.137 | -3.407 |
| no. 67 | German | 44 | **-2.212** | -3.119 | -3.281 |
| no. 68 | German | 187 | **-2.391** | -3.147 | -3.508 |
| no. 69 | French | 370 | **-2.374** | -3.484 | -3.737 |
| rescript, written values not used | German | 69 | **-2.477** | -3.042 | -3.522 |

Required: above every one of the 200 and of the 200 of equal length, with 40 pairs for a piece. No. 69 scores -3.056 with the German model, the German pieces -2.807 to -3.228 with the French one. The two languages are told apart, although no. 69 mixes German words of the code into its French.

The two blind copies agree on 956 numbers. 13 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`).

**Departures from the plan.** The copyists often opened several strips at once, and most did not look a second time at a larger scale. Small images were looked at before the pages were chosen.

## Key (`key.tsv`)

407 numbers: 405 frozen, 2 new.

- 668 *Ihro*: written above the number (one place). It stands beside 667 and 670 in the key.
- 723 *kayserisch* (grade D): "der [723]-e hof" here, "[723]-en hof" in Wien 160.
- **Open:** 1127 ("in disem [1127]-en bericht", between 1126 *vnser* and 1128 *vill*) and 1185 ("eine brief pour [1185] qui sera remplie de chiffres").
- **Support for 667 *ich*, still grade D.** On 137 right the writer struck out the clear word *ich* and put 367 in its place, most likely a slip for 667.
- 553 *freind* fits four times in "[553]-scha-f-t" or alone, 857 *obrist Camerer*, in French *grand chambellan*, four times, 826 *neutral* once ("[826]-i-te-n").

**Values carried over on 28 December 2026.** 72 is *ss*, grade A (`moermann1725b`, PR #4510); 386 *Buol*, grade B (the same); 558 *frau*, grade A (`moermann1726d`, PR #4433). None of them stands in these drafts, so no count changes.

**Counted again on 29 December 2026: 465 of 496 cipher words sure (0.937), before 460 (0.927).** One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). 825 is *niemahl* and 857 *obrist Camerer*, in French *grand chambellan*, both grade B. The one *niemahl* and all four places of 857 leave the braces. **A correction of the older count:** 857 gives two words, and only the first had been counted as probable, so four words more were sure on paper than by the rule. By the rule the older counts were 130 of 150 for no. 68 and 238 of 252 for no. 69. So 857 closes eight words, and the table rises by four for it. *conferenz* in no. 68, written with 102, had been counted as sure while 102 was still in grade D; with 102 *z* in grade B it now is. No. 69 has 240 of 252 (0.952); its state is left to the reviewer. The first counts, the frozen key and the tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

## Readings

In `reading/`, words in bold are in cipher. Every probable or supplied word is counted as a hole (`verification/COMPTES.txt`); shares are cut, not rounded.

| Piece | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 16 May, rescript | 28 | 27 | 0 | 0 | 1 | 0.964 | 0.964 |
| no. 63 | 30 | 29 | 0 | 1 | 0 | 0.966 | 0.966 |
| no. 67 | 36 | 33 | 3 | 0 | 0 | 0.916 | 1.000 |
| no. 68 | 150 | 136 | 9 | 4 | 1 | 0.906 | 0.966 |
| no. 69 | 252 | 240 | 9 | 2 | 1 | 0.952 | 0.988 |
| together | 496 | 465 | 21 | 7 | 3 | 0.937 | 0.979 |

"Read" is used only from 0.95 sure on, for a whole letter. The rescript passes 0.95 but is one page of a longer piece, with one word not understood (‹glailen›). "Sure" means that every number of the word has a value published or written above it at the time, in a volume of the same code. It does not mean that a person has checked it. The clear words are less certain than the numbers.

## Prior work

- In this repository: the folders named above. A search of the files found nothing on Wien 161.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, printed works on the Bavarian legation, and *Der Staatsmann* (ISBN 9783205157632), whose notes cite reports of Mörmann of 1726.

## Transcription doubts

Taken from the lists of settled places under `verification/`; the key was known when they were settled.

- 282 (067 right, line 21) - read: *et*; checked: image, decode; 282 with a doubt sign in one copy.

## Remaining gaps

- numbers 1127 and 1185, and the word glailen - blocker: workable; one place each.
- values given from the context (freind, Befelch, ich, kayserisch ...) - blocker: workable; other letters with words above the numbers may confirm them.
- the rest of Gesandtschaft Wien 161, with the later pages of the rescript of 16 May - blocker: workable; 235 images; only 067, 103-105, 135-144 are copied here.
- dispatches as received in Munich - blocker: needs-physical-access; not online; may carry a decipherment.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: the other folders of this code in the Vienna legation, 1719 to 1726.
- [ ] clear-pages: not finished, the volume was seen only in part. the words above the numbers of the rescript were used; the dispatches received in Munich are not online.
- [x] known-keys: the key of `mirandola1723` and its later extensions fit.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. Rosenlehner, *Kurfürst Karl Philipp von der Pfalz und die jülichsche Frage 1725–1729* (1906, archive.org, poor OCR), uses the originals received in Munich: it cites a report of Mörmann of 31 October 1725 as partly in cipher and tells of the talks with Saint-Saphorin and Richelieu. So part of the contents of 1725-26 has been known to historians since 1906. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: values added from words above the numbers and from the context; the latter count as holes.
- [ ] retry: the rest of the volume not seen.

## What remains

The later pages of the rescript, the other images of the volume, and the dispatches as received in Munich.
