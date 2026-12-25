# Drafts from Prague to the Elector of Bavaria, October-November 1723 (BayHStA, Gesandtschaft Wien 145): the key of `mirandola1723` fits; decoded, not read

Status: **decoded, not read**. The key published in `targets/mirandola1723` (PR #3366), unchanged, was tested on enciphered passages that carry no clear text: **passed**. 309 numbers were copied; 191 take a value of the published key, 26 a value added here, 92 stay open.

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

Copies made on images **900 pixels wide for a double page**, enlarged five times. In #3366 a first attempt on images of this size had failed. The archive's full-size images were not fetched. This is the first weakness of the work: figures 1/7, 3/5, 0/6 are often in doubt, and the scribe ties zeros into one knot, so that 200 and 2000 differ only by the number of loops. Terms of use as in `targets/mirandola1723/NOTES.md`; no image is copied here.

## Test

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

## Values added or corrected after the test (`key-additions.tsv`, grade D, no score)

- **137 is *he*, not *te*.** The published value rests on one place (grade B). Here it gives *ma-c-he-n* and *ge-he*, and it stands between 136 *ha* and 138 *hi*. In the letter of February 1723 the word is *von no-t-[137]-n*, "von nöthen". Proposed correction to `targets/mirandola1723/key.tsv`, not made here.
- 272 *ef*: written above the number in the letter of February 1723, in the same word *effect*.
- 37 *l*, 2000 *er*, 523 *England*, 656 *Holland*, 763 *Lüttich*: from the context and the alphabetical order of the table (2000 lies outside it).
- 5000: a word for a minister ("the 5000 of England"); *envoye* gives the sense only.

Not entered: 1173 may be *Wien* (after 1162 *wer*; "the Emperor is going to 1173"). 413 stands before several names (413 *b-li-em*-2007-*en*, 413 *ro-b-se-n*, 413 ... *be-r-g*) and looks like a title. The first may be the "Baron Blümichen" named in clear on images 022 and 025. Both are guesses.

`reading/phrases_en.md` lists the phrases that come out. They are not a reading of the drafts: the clear words around them were not transcribed.

## Transcription doubts

- 200 / 2000 (images 056, 090, 094, 095) - read: 2000 where the 2 has three knots; checked: image, decode; the shape and the sense agree in *od-er*, *er-ha-l-te-n*, *Ve-t-t-er*, but the agent who settled it knew the sense.
- 13w (086 left, 095 left) - read: 138 *hi* on 095, left as 130 on 086; checked: image, decode; could also be 1300.
- 37 (090 left, line 5) - read: 37; the copies have 97 and 57; checked: image, decode; doubtful.
- 231 (090 left, line 2) - read: 231; the copies have 201; checked: image, decode; doubtful.
- the other places where the copies differ stay open as `[?]`, with both copies beside them in `transcription/minutes.txt`. The 25 lines settled on the image after the test are in `verification/settled-lines.tsv`.

## Departures and mistakes

- The passage of image 083 left was put down under 082 by mistake, so the copyists did not see it. It was read afterwards by one agent and is not in the measure.
- A first inventory by an agent missed or doubted the passages of images 031, 032, 045, 050 and 051; all pages were looked at again.

## Prior art (25 Dec 2026)

Searched: this repository, its pull requests and issues (Mörmann, 1723, Gesandtschaft Wien). Nothing on this volume. `targets/moermann1698` (#3621) concerns the same family name and another, older cipher; catalogue row 582 (Vienna, 1730-1735) has a much larger code. **Not done:** DECODE for this shelfmark, Cryptiana, printed works on the coadjutorship of Liège (1723) and the Ostend Company.

## Remaining gaps

- Passages of images 045-068 and most single numbers - blocker: illegible at 900 pixels; the full-size images of the archive should settle most of them.
- 60 numbers without value (413, 1012, 1015, 460, 370 ...) - blocker: open codes; other letters of 1721-1725 with clear text would give them.
- The clear text of the drafts - blocker: workable; not transcribed.

## Escalation

- [x] siblings: the key comes from a letter of the same legation, February 1723.
- [x] clear-pages: all 107 images looked at; no clear text for these passages. The fair copies in Munich were not looked for.
- [x] known-keys: `mirandola1723` fits; others not tried.
- [ ] print: not searched.
- [ ] key-rebuild: eight values added or corrected; more need more text.
- [ ] retry: at full image size.

## Files

`transcription/minutes.txt`, `decryption/minutes.txt` (unedited output of the key), `key-additions.tsv`, `reading/phrases_en.md`, `verification/` (protocol and copying rules in French, hashes, two blind copies, line selection, settled lines, programs, result).
