# Vieregg (Munich) and Ritter (Vienna), 1778 (BayHStA, Gesandtschaft Wien 713): decoded, not read

Status: in progress. **Decoded, not read; key proposed, not validated** (no test was possible). Someone at the time wrote the clear text above 42 of 221 numbers. From those, and from context, we propose values for 110 of the 130 different numbers. Of the 147 coded words with no clear text above them, **79 rest on grade A values only** (0.537).

**Added: images 24 and 113 at full size. The test of the key still cannot be made**: they bear no clear text above the numbers and give 4 usable passages for the 8 required. The key stays proposed, not validated.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies or the reading against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 713**, letters between Ritter, in Vienna, and Vieregg, 1778-1779: https://www.gda.bayern.de/mets/ba4cc36f-7e99-4a17-9360-0f2d97079bc5 . No image is copied here.

| Image | Piece | Numbers | Clear text of the time |
|---|---|---|---|
| 66 left | end of a P.S., bound before a P.S. of 11 December 1778 | 23 | none found |
| 72 right, 73 | undated P.S. | 170 | above 42 |
| 123 right | Ritter's draft no. 29, Vienna, 18 March 1778 | 28 | none found |
| 24 left | a letter to Ritter, before 18 March 1778; end cites the words Ritter answers on image 123 | 35 | none |
| 113 left | P.S. of Ritter, entered before no. 23, Vienna, 1 February 1778 | 19 | none |

That the two P.S. are from Vieregg to Ritter comes from the archive's title and our earlier survey; they are not signed on these images.

## What the undated P.S. seems to say

Munich is working on the plan Ritter asked for, on what it would cede to the Imperial Court. He must say nothing until another plan is known; Munich's own is a last resort. If some part of the states must go to the house of Austria, by barter or by exchange for the districts it occupies in Lower Bavaria, he must insist on the return of twenty-one bailiwicks.

The code spells out a year after the word *partage* (partition): [1322] three [1315] [1324] three. Both solvers took it as **1353**, and one read *Straubing* before it. The Bavarian dukes did divide Lower Bavaria in 1353, which fits, but we say so from general knowledge, and 1322, 1315 and 1324 are guesses.

## Key

`key.tsv`: 57 values of grade A (38 written above the numbers at the time, 19 from context), 26 of grade B, 27 of grade C.

- **A**: written at the time, or found from context by two solvers blind to each other and fitting two places or more.
- **B**: found by both, one place only.
- **C**: the solvers differ, or only one proposes it.

Some fit without help from the clear words: *au-tri-che* (923-867-674), *du-ché* (722-674), *du-pe* (722-1049), *au de-là* (923 992-750). *Mediating courts* (1304, 860-621-146) is disputed: the other solver read "deux Impératrices".

## Checks

- **Other Bavarian keys** (`reichlin1798`, `vieregg1798`, `mirandola1723` in PR #3366, `preysing1762` in PR #3377, `torring1718` in PR #3380, `cetto1799` in two states): 3 to 9 numbers in common with the glossed values, 0 or 1 equal, never above shuffled keys. None applies.
- **Test inside the glosses**: not possible, too few numbers come back.
- **Test on images 24, 113 and 118**, kept out: not possible the first time. We had them only 900 pixels wide, they gave fewer than the eight passages required, and part of image 24 repeats image 123.
- **The same test with images 24 and 113 at full size** (`verification/suite-024-113/`): **not measurable**. The protocol, hashed before the images were opened, allowed two ways. With clear text of the time above the numbers: there is none. Without it: a blind judge must pick the true key among shuffled ones on at least 8 passages carrying two grade A values each. Two blind copies agree on all 54 groups. Ten groups of image 24 repeat image 123 and are left out. The 44 new ones hold 13 grade A values and give **4 such passages**, on the division most favourable to us, made after the copies were read. The judge was not called and no score was taken. This says nothing for or against the key.
- What fits, without being a test: "ni faire [1308] *des troupes*" (1173, 936, both grade C, image 24).
- **Second solver**, added after the first two failed and fixed before it ran: same value for 19 of 20 context values fitting two places or more (14 required) and 26 of 35 fitting one. Shuffled values give 4 and 5 at most. It worked on the same text and is the same model, so this does not validate the key.

## Limits

- The coordinator saw the images reduced before writing the protocol.
- All copyists and solvers are Claude agents. Hashes are local only.
- In `verification/`, local folder names were taken out of the two instruction files and of `voisines.py`; the hashes in `GEL.txt` are those of the originals.
- The second solver listed the file names of the working folder, without opening any file but its own.
- The rest of the volume (227 images) was surveyed at 900 pixels only: a clear copy could be there. Gesandtschaft Wien 715 was not looked at.

## Prior art (23 Dec 2026)

- **This repository**, its pull requests and issues: nothing on this correspondence. `vieregg1798` (PR #3366) is another piece in another cipher.
- **DECODE**, public search: nothing for "Vieregg" or "Bayerisches"; "Ritter" gives only an American postcard; "Gesandtschaft" only Saxon records. None of the period keys we checked is ours:
  - **R9035 and R9036** (British Library, Add MS 32257, ff. 24-27, 1778, correspondents not named): tables for the numbers 6001 to 9999. Ours stop at 1335, so **no number is shared**. Leaving out the thousands, in case they had been dropped, gives **0 equal values** in each of the four series (8 to 24 filled entries each).
  - **R9037** (same volume, ff. 28-29, 1779), found while looking at its neighbours: numbers 1 to 1999, so directly comparable. Of the 36 numbers glossed in our letters 28 have an entry there; **2 agree** (*a*, and *qu'un* for *un*), and shuffled entries give up to 2. Of our context values, 0 of 14.
  - The entries were copied by a Claude agent who had not seen our values; about ten are doubtful. For half of the series the first copy had tied words to the wrong column and was done again. The images are not public domain and nothing of the tables is reproduced here.
  - **R2345** (Dresden-Munich, 1764-78, for the Saxon resident Unger): set aside on its size. DECODE gives 51 to 100 entries; our letters alone use 130 different numbers, up to 1335. **We did not see the image.**
  - The other records of Add MS 32257 were not gone through.
- **Cryptiana**: the index and the page on German ciphers have nothing on Vieregg, Ritter or 1778-1779; the rest of the site was not read page by page.
- **Web**: five queries, no edition and no decipherment found. HCPortal was reached only through a web search, not searched itself.
- **To be read first by anyone who goes on**: F. Kramer, "Zur Konzeption mittelstaatlicher Außenpolitik in den 70er Jahren des 18. Jahrhunderts", *Zeitschrift für Bayerische Landesgeschichte* 60 (1997), pp. 705-736. By a search summary it draws on Ritter's papers of 1778. We did not get to the text, so we cannot say whether it quotes these letters.

## Remaining gaps

- A test of the key - blocker: workable; images 24 and 113, now copied at about 4,670 pixels, are not enough (4 passages of 8). Image 118 of the same volume, not opened at full size, or Gesandtschaft Wien 715, not looked at, may give the rest.
- 45 numbers without a value (20 in the first three pieces, 25 more in images 24 and 113), among them seven letter-and-number names - blocker: too-short; each occurs once or twice in these five pieces.

## Escalation

- [ ] siblings - the rest of the volume was surveyed on small images only; Gesandtschaft Wien 715 not looked at.
- [ ] clear-pages - a clear copy may be elsewhere in the volume; not searched at full size.
- [x] known-keys - the Bavarian keys in the repository and DECODE R9035-R9037 compared; none applies.
- [ ] print - no edition found; Kramer 1997 not seen.
- [x] key-rebuild - from the clear words of the time and from context.
- [ ] retry - done with images 24 and 113, too few passages; image 118 remains.

## Files

`transcription/`, `reading/` (with English), `key.tsv`, `verification/` (protocol, amendment, hashes, copies, frozen key, programs, results; in French).
