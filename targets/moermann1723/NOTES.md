# Drafts from Prague to the Elector of Bavaria, October-November 1723 (BayHStA, Gesandtschaft Wien 145): the key of `mirandola1723` fits; decoded, not read

Status: **decoded, not read**. The key published in `targets/mirandola1723` (PR #3366), unchanged, was tested on enciphered passages that carry no clear text: **passed**, on images 900 pixels wide (first pass) and again on full-size images (**second pass**, below). In the second pass 365 numbers were copied, with the clear text around them. They make 220 words: **88 (40 %) are given by the published key alone**, 180 (82 %) with the values added here from the context, 40 stay open. The text now builds sentences, given with a translation in `reading/`.

Contributed by Brice Dudout, with Claude agents. The key is Brice Dudout's work with Claude agents, #3366. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 145**, 107 images. German drafts to "Ihro Churfürstliche Durchlaucht", dated Prague, 2 October to November 1723, much corrected. The writer is taken to be the Bavarian envoy von Mörmann, to whom the cover on image 101 is addressed; the drafts are not signed. Subjects in clear: the coadjutorship of Liège, the disputes over religion in the Empire, the Ostend Company, the Emperor's journey back to Vienna.

Two kinds of cipher in the drafts: short runs of numbers inside clear sentences, and single numbers put for persons (413, 670, 1012, 1015, 3005, 3006, 6005 ...). The single numbers standing alone in clear sentences (images 029-037, 050-058, 071-086, 090 and 095, among others) were seen but not all copied; so was the pair 2000. 5000 in the middle of image 095 left.

| Images | Date | Numbers |
|---|---|---|
| 031 left, 032 left | 2 Oct 1723 | margin and main column |
| 045 right, 050 right, 055 left, 056 left, 058 | about 6 Oct | single groups; a longer passage at the foot of 056 |
| 062 left, 068 right, 069 left | 6 Oct | foot of the page |
| 076 left, 080 right, 081 left | 9 Oct | |
| 081 right, 083 left, 086 left | 19 Oct | |
| 090 left | 23 Oct | four lines |
| **093 right, 094, 095 left** | 26 Oct | the longest passages |
| 106 left | under a struck-out date, 7 Nov | four lines |

All 107 images were looked at, those of the German drafts twice. **No clear text of these passages was found, neither above the numbers nor beside them**; the words between the lines near them (images 058, 086, 090) are corrections of the clear text. At this image size a very faint gloss cannot be ruled out.

## Images

Copies made on images **900 pixels wide for a double page**, enlarged five times. In #3366 a first attempt on images of this size had failed. Those are the images of the first pass; the second pass used full-size images, 4,671 pixels wide. This was the first weakness of the work: figures 1/7, 3/5, 0/6 are often in doubt, and the scribe ties zeros into one knot, so that 200 and 2000 differ only by the number of loops. Terms of use as in `targets/mirandola1723/NOTES.md`; no image is copied here.

## Second pass, full-size images (25 Dec 2026)

Announced as a second pass: same pages, same key, same team. It confirms nothing independently, and the first measure below stands as it was reported. Protocol, program and strips hashed before the copies, copies hashed before the coordinator opened them (`verification/pass2/`, local hashes).

49 strips of 29 images, 4,671 pixels wide, copied by two new agents who saw neither the key, nor each other's copy, nor the protocol. They copied the clear text too.

**The lying knot is 8.** The scribe writes two different knots. In the first pass the lying one was read 0 or 00. The clear text of these drafts settles it: the peace of Westphalia is dated "164w" (image 082 right) and October is written "wbris", that is 8bris (images 032, 068, 086, 088, 090). The agent working on Gesandtschaft Wien 137 had found the same from letters of Munich that copy such numbers with an upright 8. The rule was fixed before the copies. So 460 was 468 *der*, 2000 was 280 *er*, 5000 was 588, 370 was 378.

| | Second pass | First pass | Required |
|---|---|---|---|
| Numbers in the two copies | 364 and 366 | 299 and 302 | |
| kept (the copies agree) | 362 | 254 | |
| Pairs of neighbours, both in the key | 139 | 101 | 40 |
| Score of the published key | **-2.519** | -2.699 | above every shuffled key |
| Best of 5,000 shuffled keys | -2.979 | -2.991 | |
| Best of 5,000 shuffled among values of equal length | -3.182 | -3.056 | above 99 % |

With the knot read 0 or 00 the same copies score -2.737 (`ANCIEN-NOEUD-2.txt`, no criterion).

The coordinator had looked at the full-size images and read several passages mentally before writing the protocol, so the result could be foreseen; its use is to measure the gain.

**Why it is still "decoded, not read".** The protocol set a necessary condition: in at least 70 % of the sentences of a dated group, at most one hole for ten words. It holds in all eight groups (57 of 60 sentences; `COUNT-2.tsv`). But it is easy to meet, because most words of these sentences are in clear. The condition on the holes fails in two groups (*von da-me-t* on 26 October, a doubtful clear word on 6 October), and one figure of 23 October is doubtful. By the count of this repository, on enciphered words only and with the published key only, the share is 40 % (from 14 % on 9 October to 62 % on 26 October), under the 80 % asked while gaps can still be worked on: the sentences are cut at the edge of the strips, and the open codes may be found in the other volumes of the legation. The sentence score of `docs/_check_reading.py` is 0.52 for `reading/drafts_de.md` (75 of 145 pieces; numpy, not installed, replaced by an empty module, as the score does not use it), under its 0.70. No `reading_review` is claimed.

## What the drafts say

With the values added here; those are guesses from context unless the published key gives them.

- **2 October.** Count Metsch says in confidence that the President of the Aulic Council has spoken to him of the coadjutorship [of Liège]; being ill, that person wrote to the Emperor that he could let the Pope know he did not grudge it to the Bishop of Münster, and leave the rest to the Pope.
- **About 6 October.** Schönborn, the Imperial Vice-Chancellor, advises Baron Plettenberg not to press the Emperor; he is suspected of designs for his own house, even on Liège. Plettenberg hopes to have his brother sent by the Emperor to the election at Liège.
- **6 October.** Plettenberg in confidence: Schönborn was presented with 6000 florins by the Bishop of Münster. The Emperor is said to seek to decline a journey to Prague, and the Electoral Prince and Princess would be told not to take the trouble.
- **9 October.** An extract of news passed on by Plettenberg is called false by [1082]. The envoy of England says nothing of Liège.
- **19 October.** Talk on the Ostend Company with Baron Imbsen and with [386], who had himself thought of putting in 20,000 florins. The envoy of Holland "talks fire and flame" against it.
- **23 October.** The Cinfuentes affair is to be raised again when the resolution on Liège is obtained.
- **26 October.** The Archbishop of Prague has heard that the Empress feels a pain in the back, and that travelling could have bad effects. They say that the Emperor goes to Vienna. Schönborn is said to have gone into the Empire so that he or one of his house should attain the [462] of [1111]; the envoy of Münster says that his cousin Baron Gymnich bids for it too.
- **7 November (struck-out date).** Three hundred ducats for [608], who asks that his cousins near Münster be recommended to the bishop for benefices.

## Values added in the second pass (`key-additions-2.tsv`, grade D, no score)

36 numbers, 96 places. They rest on the sense and on the alphabetical order of the table, which was looked at after the sense was guessed; none has been tested. Two correct the published key, which is not touched here:

- **281 is *es*, not *besonds***: *hi-es-ig-e*, *sein-es hauss*, and the source of the published key itself has one gloss *es* (letter of February 1723, image 104 right, line 4). It stands between 280 *er* and 282.
- **137 is *he*, not *te*** (as in the first pass).

`key-additions.tsv` is the list of the first pass, kept as published; its 2000 and 5000 are misreadings and are replaced by 280 (published key) and 588.

Guessed, not entered: 1111 may be Trier and 462 a dignity or coadjutorship there; 832 a country in the north or the Low Countries; 380 *besser*; 675 *intention*. Open persons: 385, 386, 608, 1081, 1082, 1087.

## Test (first pass, 900-pixel images)

Protocol, program and copies hashed before the coordinator opened the copies (`verification/PROTOCOLE.md`, `GEL.txt`; local hashes, no outside time stamp). Measured once.

There is no clear text to compare with, so the test asks whether the key gives more German than the same key with its values shuffled: mean log-probability of the letters that pass from one number to the next, under a letter model taken from an unrelated German book (*Simplicissimus*, Project Gutenberg 55171).

| | Result | Required |
|---|---|---|
| Numbers on which the two copies agree | 254 (copies: 299 and 302) | |
| of these, in the key | 185 | |
| Pairs of neighbours, both in the key | **101** | 40 |
| Score of the key | **-2.699** | above every shuffled key |
| Best of 5,000 shuffled keys | -2.991 (mean -3.596) | |
| Best of 5,000 keys shuffled among values of equal length | -3.056 | above 99 % of them; above 100 % |

For scale, the letter of 12 February 1723, whose clear text is known, scores -2.589 with the same program (`verification/CALIBRAGE.txt`).

What the test shows: this is the same code. What it does not show: that any given number was copied right.

**Known before the protocol was written:** an earlier partial trial with this key had given German, and the coordinator had seen the key and the images. The two copyists had seen neither.

## Values added or corrected after the first test (`key-additions.tsv`, grade D, no score)

- **137 is *he*, not *te*.** The published value rests on one place (grade B). Here it gives *ma-c-he-n* and *ge-he*, and it stands between 136 *ha* and 138 *hi*. In the letter of February 1723 the word is *von no-t-[137]-n*, "von nöthen". Proposed correction to `targets/mirandola1723/key.tsv`, not made here.
- 272 *ef*: written above the number in the letter of February 1723, in the same word *effect*.
- 37 *l*, 2000 *er*, 523 *England*, 656 *Holland*, 763 *Lüttich*: from the context and the alphabetical order of the table (2000 lies outside it).
- 5000: a word for a minister ("the 5000 of England"); *envoye* gives the sense only.

Not entered: 1173 may be *Wien* (after 1162 *wer*; "the Emperor is going to 1173"). 413 stands before several names (413 *b-li-em*-2007-*en*, 413 *ro-b-se-n*, 413 ... *be-r-g*) and looks like a title. The first may be the "Baron Blümichen" named in clear on images 022 and 025. Both are guesses.

`reading/phrases_en.md` lists the phrases that come out. They are not a reading of the drafts: the clear words around them were not transcribed.

## Transcription doubts

Second pass; all settled places are in `verification/pass2/settled.tsv`, where 15 entries are listed (8 numbers, 3 struck-out groups, 4 readings of clear words, one of them left open).

- 37 (090 left, *er-ha-[37]-te-n*) - read: 37; checked: image, decode; could also be 87 or 97.
- 281 (086 left, *hi-[281]-ig-e*) - read: 281; checked: image, decode; the middle figure is written over, and the sense was known.
- *müehe* (069 left, in clear) - read: the copies have "nicht" and "mache"; checked: image; left doubtful.
- *da-me-t* (093 right) - read: 117 166 75, sure; checked: image, decode; the word is not understood.
- The clear words agree in 1,434 places of 1,665 and 1,683 (spelling differences set aside); the reading follows the image where the coordinator looked, and copy 2 elsewhere. A wrong clear word is possible.

First pass (900 pixels), superseded: `verification/settled-lines.tsv`.

## Departures and mistakes

- The passage of image 083 left was put down under 082 by mistake, so the copyists did not see it. It was read afterwards by one agent and is not in the measure.
- A first inventory by an agent missed or doubted the passages of images 031, 032, 045, 050 and 051; all pages were looked at again.

- Second pass: copyist 1 did not go through every strip again figure by figure, as the instructions asked.
- Second pass: places where the copies differ were settled by the coordinator, who knows the key.
- First pass: the lying knot 8 was read 0 or 00, which gave the false values 2000 *er* and 5000 *envoye*; pages with single numbers (076, 084, 085, 089, 095 and 106 right) were missed.

## Prior art (25 Dec 2026)

Searched: this repository, its pull requests and issues (Mörmann, 1723, Gesandtschaft Wien). Nothing on this volume. `targets/moermann1698` (#3621) concerns the same family name and another, older cipher; catalogue row 582 (Vienna, 1730-1735) has a much larger code. **Not done:** DECODE for this shelfmark, Cryptiana, printed works on the coadjutorship of Liège (1723) and the Ostend Company.

## Remaining gaps

- 20 numbers without value, 40 places (386, 608, 1082, 462, 1111 ...) - blocker: open codes; no clear text gives them. Other volumes of the legation (Wien 137, 144) may.
- 36 added values - blocker: workable; not tested, a letter with clear text or another draft would test them.
- Sentences cut at the edge of the strips - blocker: workable; the clear text of whole pages was not copied.
- DECODE, Cryptiana, printed works - blocker: not attempted.

## Escalation

- [x] siblings: the key comes from a letter of the same legation, February 1723.
- [x] clear-pages: all 107 images looked at; no clear text for these passages. The fair copies in Munich were not looked for.
- [x] known-keys: `mirandola1723` fits; others not tried.
- [ ] print: not searched.
- [ ] key-rebuild: 36 values added or corrected, not tested.
- [x] retry: at full image size, second pass.

## Files

Second pass: `transcription/minutes-2.txt`, `decryption/minutes-2.txt` (unedited output of the published key), `key-additions-2.tsv`, `reading/drafts_de.md`, `reading/drafts_en.md`, `verification/pass2/` (protocol and copying rules in French, hashes, two blind copies, settled places, sentences, programs, result, count). `python3 verification/pass2/tools/build2.py`, run in this folder, rebuilds the transcription, decryption, reading and count.

First pass, kept as it was: `transcription/minutes.txt`, `decryption/minutes.txt`, `key-additions.tsv`, `reading/phrases_en.md`, and the rest of `verification/`.
