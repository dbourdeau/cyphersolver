# mcintosh1864: three coded letter endings of Isaac McIntosh, 1864 (catalogue 1290)

Status: read in part, open avenues (64 of 69 places). Pages 29 (2 holes in 18 words, floor for short texts) and 42 (15 of 15) are read; page 38 (3 holes in 36) is read in part. Catalogue 1290, archive request ar-762.
Three letters from Isaac McIntosh to Harriet (Hattie) McIntosh end with a few lines in a mixture of figures and
letters. We read them here from the scans of the Wilson Library, with the table 1-9 = a e i o u l m n r, every other
letter written plain: 64 of 69 places are read (0.928). The same table is documented in `targets/musty1864`. Five places
are not settled. One person checked seven signs on a plate; no person has checked the whole transcription or the text.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The documents

- **Holder.** Wilson Special Collections Library, UNC-Chapel Hill, Harriet R. McIntosh Papers, 1861-1874 (#04794),
  folder 4. Finding aid: https://finding-aids.lib.unc.edu/catalog/04794
- **Writer.** The finding aid names Isaac McIntosh, soldier of the 28th North Carolina and uncle of Hattie; the
  catalogue has "Isaac L. McIntosh". The identification is theirs.
- **Images.** Scans of folders 3 and 4 supplied by the library for research. They are not republished, and no image is
  in this folder. Page numbers are those of the PDF of folder 4.

| page | letter | coded lines | coded groups |
|---|---|---|---|
| 29 | 23 May 1864, Lynchburg | 3, after the signature | 18 |
| 38 | 28 August 1864, near Petersburg | 4, after the signature | 34, and 2 struck or blotted places |
| 42 | 18 September [1864], Petersburg | 2, after the postscript | 15 |

The year of the third letter is deduced from the neighbouring leaf and from the contents.

## The system

| figure | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| letter | a | e | i | o | u | l | m | n | r |

The five vowels in order, then l m n r. Every other letter is plain and word division is kept.

The same table is documented in `targets/musty1864` (Andrew Beling, PR #1200), for the diary of Peter H. Musty of Ohio,
and in Jakob Dopp's post on the Clements Library blog (14 February 2018), which gives seven of the nine values from
Musty's letters. That post concerns Musty only; it says nothing about McIntosh. We know of no link between the two
writers, who were on opposite sides. A schoolbook table, or one in common use at the time, could explain the
agreement; that is a hypothesis we have not tested. `key.tsv` is a copy of the musty1864 table, with its source.

## Method

1. One AI reader viewed the 102 PDF pages of folders 3 and 4 and transcribed the coded lines (transcription A). This
   reader recognised the probable system while reading.
2. A second AI reader transcribed the three passages (transcription B). This reader had been given the assignment of
   the figures. The rule was to write the form seen, with a doubt mark, even where it gave a worse word.
3. The criterion was written and hashed before the measurement (SHA-256 `c909414a...`), and transcription B was frozen
   by hash (`309f1471...`) in the same minute. The working transcription came before the criterion.
4. Criterion: plausible English over at least 10 consecutive words, and a share of valid words more than 0.30 above
   the best of 200 random assignments of the same nine letters to the nine figures. A valid word is a group listed
   in /usr/share/dict/words ("web2"); of single letters only "a" and "i" count. No spelling was corrected.
5. Places where A and B differed were shown to a third AI reader who judged the form only, without readings or key.

## Dictionary share (the criterion)

This measures whether the table fits. It is not the reading count: "leter" and "answerd" are read, only misspelt.

| measure | value |
|---|---|
| signs in transcription B | 233 (146 figures, 87 letters), and 2 [#]; 14 doubtful |
| groups that are dictionary words | 58 of 67 = 0.8657 |
| best of 200 random assignments | 0.4776 (mean 0.2160) |
| margin | 0.3881 (threshold 0.30) |
| longest run of such groups | 18 |
| agreement of A and B | 232 of 236 positions = 0.9831 |

**Added after the fact, not part of the hashed criterion:** `scripts/all_assignments.py` tries all 9! = 362,880 assignments of the nine letters to the nine figures on the same transcription B. The table of musty1864 gives 58 of 67; the next best, with l and m exchanged, gives 55 of 67 (0.8209); no other assignment reaches 55. l and m are the weakest pair: swapping them changes 23 of the 67 groups; for 9 of them the dictionary verdict changes (6 lost, 3 gained: "leter", his spelling, becomes "meter"), so the count falls by 3. The planned result above (200 random draws, best 0.4776) stands as written.

The criterion is met. The groups not in web2 are tel (2), leter (3), answerd, wating, plese and nt. "tel", "leter" and
"bin" also occur in the plain text of these letters, in the same hand. Computed after the freeze, and without effect
on the verdict: transcription A gives 0.8696 against 0.4928; B with 3 for the open 8 gives 0.8806 against 0.4925; B
without its 12 doubtful groups gives 0.8909 against 0.4727.

## Reading count

`scripts/count_strict.py`, by two rules of the README Conventions: "Only sure words count as read" and "Doubtful signs are
checked, not carried". A doubt settled by the checks is not a hole; an unsettled one is. The verdicts are in
"Transcription doubts" below and in the `doubt` column of the transcription. The count was made after the reading and has
no effect on the criterion.

| letter | places | holes | read |
|---|---|---|---|
| p. 29, 23 May 1864 | 18 | 2 ("miss", "and") | 16 of 18 = 0.889 |
| p. 38, 28 August 1864 | 36 | 3 (two [#], nt/it) | 33 of 36 = 0.917 |
| p. 42, 18 September [1864] | 15 | 0 | 15 of 15 |
| total | 69 | 5 | **64 of 69 = 0.928** |

The places are the 67 coded groups and the 2 struck or blotted ones. Misspelt words count as read.

**Severe count, for comparison:** 53 of 69 (0.768) when every doubt of a single reader is a hole, settled or not (p. 29,
9 of 18; p. 38, 31 of 36; p. 42, 13 of 15). The difference is the 11 doubts
settled below, by an AI agent who knew the key; two of them (you, to) were also confirmed on the plate.

## The text

The writer's spelling is kept. `[#]` = struck or blotted; `[nt/it]` = open.

- p. 29: you may tel miss mag that i answerd her leter and i want her to write to me
- p. 38: tel miss mag that i should like to hear from her one time more i wrote her the last leter [#] and bin wating [#]
  for an answer from her but have not received [nt/it] yet
- p. 42: i will send a leter in yours which you will plese hand to miss mag

"Mag" is also named in plain writing in the letter of 31 March 1864 (p. 22), and a plain postscript of October 1864
(p. 48) has a message for "Miss Mag".

## Transcription doubts

The 16 doubtful places, one line each. SETTLED: both transcriptions give the same principal sign, and the sign enlarged
does not contradict it. HOLE: not settled. The enlarged signs were looked at by an AI agent who knew the key and the
proposed text, against clear signs of the same hand. "Judge" is the earlier form-only reader.

Plate: seven signs in six of these places were then shown on a plate of one-sign questions, cut from the scans, with
six control signs, all answered right. It was answered by one person, not Brice Dudout, who had not seen the reading. The
frozen value was confirmed for five signs (you, and, to, nt/it); "miss" (p. 29) was contradicted and became a hole; after
"62t29" the reader saw a 1 where we have [#]. The count goes from 65 to 64 of 69. A single reader is not a two-reader
control: the places left as SETTLED carry that reservation, and those not on the plate rest on the AI check alone.

- 4 (p. 29 l. 1, group 1, y45) - read: you; checked: image, decode, both transcriptions; SETTLED, one of the three weakest. A small closed shape with two upper prongs and a bar to the left; the foot is not distinct. The prongs fit the open 4 of "t4" (p. 29 l. 3). "y45" stands clearly on p. 42. Plate: 4, confirmed.
- y (p. 29 l. 1, group 2, 71y) - read: may; checked: image, decode, both transcriptions; SETTLED. Same form as the y of "y45" beside it, unlike the g of "71g" on the same line; the judge has y (medium confidence).
- 7 (p. 29 l. 1, group 4, 73ss) - read: miss [?]; checked: image, decode, both transcriptions; HOLE. First settled by the AI agent as one of the three weakest, before the plate: written over and clogged; the entry stroke, the spike at the upper left, the right shoulder and the stem fit the clear 7 of "71g". "73ss 71g" stands clearly on p. 42. Plate: the reader saw 8, not 7: contradicted, so the place is a hole. With the table 8 = n and 7 = m, so 8 would give "niss" and not "miss".
- 1 (p. 29 l. 1, group 6, th1t) - read: that; checked: image, decode, both transcriptions; SETTLED. One thick slanted stroke, with no loop.
- 8 and 2 (p. 29 l. 1, group 8, 18sw29d) - read: answerd; checked: image, decode, both transcriptions; SETTLED. The 8 has the exit stroke to the upper right that the 9 of the same word lacks; the 2 is clogged but keeps its base stroke.
- 2 (p. 29 l. 2, group 1, h29) - read: her; checked: image, decode, both transcriptions; SETTLED. Upper loop and base stroke of a 2, with a blot at the lower left.
- 1 and 8 (p. 29 l. 2, group 3, 18d) - read: and; checked: image, decode, both transcriptions; HOLE. The 1 is a two-lobed blot and the 8 is clogged; the judge has a rather than d for the last sign (low confidence). The word rests mainly on the context. Plate: 1, then 8, both confirmed; the place stays a hole by our default, because the word rests on the context.
- 8 (p. 29 l. 2, group 5, w18t) - read: want; checked: image, decode, both transcriptions; SETTLED. Upper loop, foot and exit stroke to the upper right, as in the 8 of "18sw29d".
- 4 (p. 29 l. 2, group 7, t4) - read: to; checked: image, decode, both transcriptions; SETTLED, one of the three weakest. Clogged at the left; the crossing strokes at the right and the foot below fit the 4 of "t4" on the next line. Plate: 4, confirmed.
- 1 or a smudge (p. 38 l. 3, after 62t29) - read: [#]; checked: image, decode, both transcriptions; HOLE. Reader A has a doubtful 1, reader B a smudge, the judge a 7 (low confidence). A 1 would give "a". Plate: the reader saw a 1, where the frozen transcription has [#]; the place stays a hole.
- [#] (p. 38 l. 3, after w1t38g) - read: [#]; checked: image, decode, both transcriptions; HOLE. A pale stain, then a heavy blot; reader A saw a doubtful o before the blot.
- 5 (p. 38 l. 4, group 2, b5t) - read: but; checked: image, decode, both transcriptions; SETTLED. A flag at the upper right and a short bowl open to the left; the g of this hand has a long slanted tail.
- 2 (p. 38 l. 4, group 5, 92c23v2d) - read: received; checked: image, decode, both transcriptions; SETTLED. Written over, with the upper loop and the base stroke of a 2.
- 8 or 3 (p. 38 l. 4, group 6, first sign) - read: [nt/it]; checked: image, decode, both transcriptions; HOLE. The upper loop is closed as in an 8, the lower one is open to the left as in a 3. Reader A has 3, reader B a doubtful 8, the judge 8 (medium confidence, 3 not excluded). 8 gives "nt", 3 gives "it"; the sense favours "it". Plate: 8, the frozen value, confirmed; the place was a hole before and stays one by our default.
- 1 (p. 42 l. 1, group 4) - read: a; checked: image, decode, both transcriptions; SETTLED. A slanted stroke with a double foot, as in the 1 of "71g" on p. 29; the points beside it are ink dots.
- s (p. 42 l. 2, group 2, p62s2) - read: plese; checked: image, decode, both transcriptions; SETTLED. Entry stroke, long slanted stem and thick lower part, as in the s of "73ss" on the same line; the judge has s (low confidence).

## Limits

- **Not blind to the key.** Both readings knew the system: reader A recognised it while reading, reader B was given the
  assignment. The agreement of 232 of 236 is therefore not the agreement of two readers independent of the system.
- Both transcriptions, the form judgements and this folder are the work of AI agents. One person
  checked seven signs on a plate (see "Transcription doubts"); no person has checked the rest.
- The random assignments use the same nine letters: they test the assignment, not other systems.
- The text is short, 67 groups in all.

## Outside the measurement

An isolated "3,6,7" stands at the foot of p. 22 (31 March 1864). With the same table it gives i, l, m, which would fit
initials with a middle name in L. This is a hint from three signs, seen after the key was open; we draw no conclusion.

## Prior work

The finding aid says that several of his letters end in code; we found no published reading (one web search and the
finding aid, 29 December 2026). The finding aid does not say which code, or whether anyone had read it. Catalogue 1290
and its vetting of 3 November 2026 note no decipherment.

## Remaining gaps

- p. 38 l. 3, after 62t29: 1 or a smudge - blocker: workable; a person could look at the scan or the original.
- p. 38 l. 4, sixth group: "nt" or "it" - blocker: workable; a person could look at the scan or the original.
- p. 38 l. 3, after w1t38g: a stain and a blot - blocker: workable; a person could look at the scan or the original.
- p. 29 l. 1, fourth group: "miss", first sign 7 or 8 - blocker: workable; a second reader could look at the scan or the original.
- p. 29 l. 2, third group: "and", two clogged signs - blocker: workable; a person could look at the scan or the original.

## Escalation

- [x] siblings: folders 3 and 4 viewed by one AI reader (102 PDF pages); coded lines on pages 29, 38 and 42 of folder 4 only, besides the "3,6,7" of p. 22. The hospital letters of October and November 1864 in folder 4 show no code. The other folders were not seen.
- [x] clear-pages: no decipherment, key, alphabet or word list seen in the two folders.
- [x] known-keys: the musty1864 table was applied unchanged.
- [x] print: one web search and the finding aid (above).
- [ ] key-rebuild: not done; the key comes from musty1864 and was not rebuilt from these passages.
- [ ] retry: not done as a new attempt at the text; the doubtful places were re-examined once against the images (see Transcription doubts), which is a check, not a new reading; the five open places stay open.

## Credits

- Reading and transcription of the three passages from the scans: Brice Dudout, with Claude agents. The key was taken
  from musty1864, not rediscovered.
- The same table is documented in musty1864 (Andrew Beling) and, for seven values, by Jakob Dopp (Clements Library).
- The collection was already in the ledger as catalogue 1290 (Daniel Bourdeau's sweep of finding aids, October 2026).
- Images: Wilson Special Collections Library, UNC-Chapel Hill.

## Files

- `key.tsv`: the nine values, copied from `targets/musty1864/key.tsv`; the third column concerns Musty's letters.
- `transcription_mcintosh1864.tsv`: every group, with both transcriptions; `settled` is the frozen transcription B, doubt marks kept. `[x?]` doubtful, `[a|b]` two forms possible, `[#]` struck or blotted. `reading` gives the usual spelling in square brackets. `basis`: agreed, form (settled on form) or open. `checked_on_image` "yes": also shown to the form-only judge.
- `decryption_mcintosh1864.txt`: `key.tsv` applied to `settled`, doubt marks dropped, the open group shown as `[nt/it]`.
- `scripts/all_assignments.py`: added after the fact; tries all 362,880 assignments of the nine letters, run from this folder with `python scripts/all_assignments.py TRANSCRIPTION-B.txt` (about 7 seconds).
- `scripts/count_strict.py`: the strict reading count, run from this folder with `python scripts/count_strict.py`.
- `CRITERE.md`, `CRITERE.hash.txt`, `GEL.hash.txt`, `TRANSCRIPTION-B.txt`, `mesure.py`: the criterion fixed and hashed before the measurement, the hash of the frozen second transcription, that transcription, and the script that gives the dictionary-word share (58 of 67); a reviewer can rerun the measurement from them.
- `profile.json`: the cipher profile.
