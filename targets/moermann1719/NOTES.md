# Vienna, 1719-1720 (BayHStA, Gesandtschaft Wien 136): two short cipher passages read with the key of `moermann1725`

Status: in progress; **read in part**, and very short (4 of 6 cipher words sure, so under the 80% of the "open avenues" tier): 32 cipher numbers on three images, 16 of them with the words written above at the time. The frozen key of `moermann1725` fits. It gives "{England} and Hanover" in a draft of November 1719 and "the offered alliance" in a draft of June 1720. The second was **already known in clear** from the rescript it answers.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. This folder depends on `moermann1725` (PR #3965), and through it on `moermann1720b` (PR #3960) and `mirandola1723` (PR #3366). `moermann1720` (PR #3790) holds the neighbouring volume, Wien 137.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 136.

| Image | Date | What | Cipher numbers | State |
|---|---|---|---|---|
| 010 | 14 November 1719 | end of a draft of the Bavarian envoy Mörmann | 5 | read in part; no clear text seen |
| 028 | 12 June 1720 | rescript of the Elector Max Emanuel, words above the numbers | 16 | already known in clear |
| 030 | 19 June 1720 | draft answering that rescript | 11 | same words as the rescript, so already known in clear |

Only these three images were fetched. Whether a clear text of the draft of November 1719 exists elsewhere in the volume was not checked.

## What it says

- **14 November 1719.** A Mecklenburg envoy suggests that the Catholics act over Bremen and Verden as the Protestants do over a new arch-office. Mörmann supposes that the Elector will be cautious "because it concerns {England} and Hanover", and answers in general terms.
- **June 1720.** After the Bishop of Münster's journey to Cassel, the envoys are to keep "the offered alliance in secret" and report only if something comes up; the Elector "would not enter into" it. They answer that nothing more has been said to them.

## Test

The protocol, the frozen key and the programs were hashed before the images were fetched (`verification/GEL-0.txt`), the copies before any program read them (`GEL-1.txt`). Local hashes, no outside time stamp.

| | Result | Best of the controls | Required |
|---|---|---|---|
| Score of the values without grade D, 26 pairs of neighbours, the three images together | **-2.242** | -2.776 (200 shuffled keys); -2.902 (200, equal length); -2.521 (5,000) | above every one of the 200, 20 pairs |
| The same values against the words above the numbers, image 028 | **12 of 15** | 2 (200) | no bar set |

**This is a weak test.** 26 pairs are few, half of them stand in the rescript, and image 030 repeats one phrase of it almost number for number. The draft of 1719 alone has 3 pairs and proves nothing by itself; it rests on the same code being in use in the volumes before and after.

The three misses are faint words: 137 and 51, where the copyists disagree and the key gives *ein-ge-he-n*, and 161, written *la* above where the word needs *li* (*al-li-an-z*).

## Key (`key.tsv`)

302 numbers: the 300 of `moermann1725` and two new ones.

- 576 *geheim*, written above the number (image 028).
- 523 *Engelland*, from the context (grade D). `moermann1720` and `moermann1723` had reached the same sense on other drafts.

**Values carried over on 28 December 2026.** 72 is *ss*, grade A (`moermann1725b`, PR #4510); 267 *at*, grade B (`torring1726`); 558 *frau*, grade A (`moermann1726d`, PR #4433). None of them stands in these drafts, so no count changes.

**29 December 2026.** 102 is *z* and 857 *obrist Camerer*, not *obristlieutenant*, both grade B. One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). Neither stands in these drafts, so no count changes.

## Readings

Six cipher words: 4 sure, 1 probable (*Engelland*), 1 corrected (*al[li]anz*); share sure 0.666.

## Prior work

- In this repository: the targets named above, and the pull requests #3366, #3779, #3790, #3960, #3965. Nothing on Wien 136 was found in the files, pull requests or issues.
- Web: only the searches made for the neighbouring volumes of 1725; they gave archive finding aids.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, printed works.

## Transcription doubts

- 030, line 14: the scribe wrote 261 (*an*) where the rescript has 161 (*li*). The first figure is a clear 2; kept as written, *[li]* supplied.
- 030, lines 13-14: two cancelled numbers, one read 131, one not read.
- 28, line 18: the words above 137 and 51 are pale.
- Clear words not settled: 010 right, line 3; the signature of image 028. All settled places are in `verification/settled-places.tsv`; the key was known then.

## Remaining gaps

- 523 *Engelland* - blocker: workable; a letter with words above the numbers may confirm it.
- Rest of Wien 136, and the beginning of the draft of 14 November 1719 - blocker: workable; only images 010, 028 and 030 were fetched.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: the other folders of this code in the Vienna legation, 1719 to 1726.
- [ ] clear-pages: only three images of the volume seen.
- [x] known-keys: the key of `mirandola1723` and its later extensions fit.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. For 1719: Arneth, *Prinz Eugen* III, cites a report of Mörmann of that year on another affair. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: one value added from the word above 576.
- [ ] retry: open numbers and doubtful clear words not tried again.
