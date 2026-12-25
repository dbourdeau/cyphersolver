# Romulus M. Saunders to James Buchanan, Madrid, 21 November 1848: a coded postscript on Cuba

Status: read (61 of 61 cipher words from the State Department code sheet). Not a first reading: the State Department
deciphered it on receipt, and the House of Representatives printed the text in 1852.

**Result.** The postscript under despatch No. 42 is 90 groups of the State Department code in which 1385 = the (Weber's
WE028). The sheet transcribed in `../morris1813/beling/key/` is used unchanged:

> N. B. I have had no encouragement to renew the subject in regard to Cuba: so far as I have been able to collect the
> opinion of the publick it is against a cession; and I do not think the present ministry could or would venture on such
> a step. Both Pidal and Mon are against it and Narvaez says nothing.

Saunders was the United States minister in Madrid and had been told to sound Spain on selling Cuba. Pedro José Pidal was
foreign minister, Alejandro Mon was finance minister and Narváez headed the government. The despatch itself is in clear
and deals with a New York Herald letter about the negotiation.

What this folder adds is the coded original, which the 1852 print does not mention, its place on the film beside the
clerk's decipherment, and one more check of the code sheet by a period decipherment.

## Source
- NARA, RG 59, Despatches from U.S. Ministers to Spain, microfilm M31 roll 35, catalogue item
  [188614648](https://catalog.archives.gov/id/188614648). Despatch No. 42 is on frames 0478-0480 and the coded postscript
  on frame 0480, right-hand page, followed by the initials R.M.S. The frame number is one higher than the page number of
  the catalogue viewer.
- Date: begun 17 November 1848 and continued under 21 November; received 18 December 1848 (docket).
- No other coded passage was found in the catalogue's machine text of the roll (554 frames). That text is rough, so a
  short group on another frame could be missed.

## Who read it before
- **State Department clerk, 1848 or soon after.** The decipherment is a separate leaf on frame 0486, after the enclosures
  (`period_decipherment.txt`). It is undated and unsigned.
- **Print, 1852.** House Ex. Doc. 121, 32nd Congress, 1st session (*Island of Cuba*), pp. 56-57, prints No. 42 with the
  postscript in clear and does not say that it was in code. It has *public* for *publick*, and asterisks where the clear
  paragraph of 21 November stood.
- Both were found after the reading was made and were not used for it. All three texts have the same words, apart from the
  spelling of *publick* and the N. B., which is struck through on the clerk's leaf and left out in print.

## What was checked
- AI agents transcribed the groups twice from the image, the second time without seeing the first or the key. The two
  transcriptions agree on all 90 groups. No person has checked them yet.
- `python targets/saunders1848/decode.py --check` reproduces `decryption.txt`; `python docs/_replay.py saunders1848`
  compares it with `reading.md`: 61 words of 61 exact.
- 681 is the one group on which the two halves of the sheet differ: *are* on the numerical half, *arc* on the alphabetical
  half. The clerk and the print have *are*, as at the same group in `../poinsettbutler1826` and `../everett1825`. Counted
  as a hole, the share would be 60 of 61.

## Remaining gaps
- none in the text.

## Escalation
- [x] siblings: Saunders's despatches 37, 38 and 43 on the same roll also deal with Cuba and are in clear
- [x] clear-pages: the clerk's decipherment is on frame 0486
- [x] known-keys: the WE028 sheet (morris1813/beling/key) gives every group
- [x] print: House Ex. Doc. 121 (1852), pp. 56-57; Manning, *Diplomatic Correspondence, Inter-American Affairs*, vol. XI (Spain) not seen
- [n/a] key-rebuild: the period sheet is used unchanged
- [n/a] retry: every group has a value

## Transcription doubts
- 1302 (line 4, last group, runs into the margin line) - read: 1302; checked: image, decode, transcription (second reader the same; the clerk has Cuba)
- 1523 (line 12, last figure written over) - read: 1523; checked: image, decode, transcription (1522 is *again*; the clerk has *against*)

## Related
`../teneyck1846`: Ten Eyck in Honolulu, December 1846, in the same code.
