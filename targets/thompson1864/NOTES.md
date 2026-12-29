# Letter to Jefferson Davis, 13 October 1864, and the answer of 19 October

Status: read in part. The letter of 13 October is read (266 of 279 words, 95.3%; 32 of them by the count, see "Key and count together"; 13 holes); the answer of 19 October is decoded, not read, because its sheet has no numbers. The answer of 19 October was already read and in print.

Six sheets of cipher filed as Exhibit 60 of the trial of the Lincoln conspirators in 1865: National Archives (Washington), Record Group 153, Microfilm Publication M599, roll 15. Seen on Fold3, images 328-333 of the roll; the War Department's clear text of the end is image 327. The answer is Exhibit 61, images 337-339.

The trial books print only the last third, from "We again urge the immense necessity". We found no print of the first two thirds. They are read here with a key taken from the printed part. The War Department's clerks had read the whole letter in October 1864.

Reading: `reading.md`. The answer: `oct19/clear_text.md`.

## What the letter says

The writer has had a dispatch and says that his carrier has trouble passing the Union lines. Holcombe is on his way. Washington is now garrisoned well enough to hold until help comes, so he advises against any movement that way unless success is very likely; that is for "our generals" to judge. An advance to the North would only help the enemy to recruit: men who will not volunteer for service in the South had "rushed to arms for the emergency" each time a Southern army advanced, and would do so again. A movement without decided success would do no good in Europe. Then follows the part that was read in court.

| | words | the key alone gives | |
|---|---|---|---|
| sheets 1-4, to "influence in Europe" | 191 | 146 | no clear text known before |
| from "We again urge" to the end | 88 | 60 | clear text on image 327 and in the trial books |

Of the 191 words 45 have one or more letters that the key alone does not give. The count gives 32 of them; 13 are holes. In the last part the clear text supplies the rest.

## How the cipher works

Most signs are a letter with a small number under it, from 1 to 25. No number means 0. Each cipher letter has a fixed shift (`key.tsv`):

clear letter = number + shift, counted a = 0 to z = 25, starting again after z.

The cipher letters, in the order m a l b k c j d i e h f g z n y o x p w q v r u s t, take the shifts 25 down to 0: a mixed alphabet, folded from both ends of a-m and n-z, set against the alphabet backwards.

| | | | | | |
|---|---|---|---|---|---|
| sheet 1, first signs | a | f | c | i | (no numbers) |
| shift | 24 | 14 | 20 | 17 | |
| clear | y | o | u | r | |

**The number is a count.** On sheets 1-4 it says how many times the clear letter has been used before. The first e has 0, the next 1, and so on to 25 and round again. So the same clear letter gets 26 different cipher letters in turn. At "the same disadvantage" on sheet 4 all counts start again at 0. Of 829 signs whose letter the key gives as read, 817 have the next number due (`decode.py --count`). From about "We again urge" the count is no longer kept strictly.

**Idle letters.** A capital without a number stands for nothing. There are 22; many stand at the start of a sentence. One capital that has a number, B before Washington, and a small s before "figures" have nothing against them either.

**The answer of 19 October** has no numbers. The same key fits it: 356 of 366 letters need a number from 0 to 4 to give the clear text (`oct19/key_fit.txt`). So its writer changed among the first five substitutes of each letter, not in strict order. Without the numbers a cipher letter can stand for five clear letters, and the reader has to choose.

**Not the letter square with a key word.** Eckert told the court that he thought the dispatches were in the same cipher as the paper from Booth's trunk (Exhibit 7) and the cylinder from Benjamin's office (Exhibit 59), perhaps with another key [1]. The sheets in the file do not work in that way: for the known part no repeating key of 1 to 45 letters fits better than chance.

**The numbers are probably older than the sheets.** The sheets are the War Department's copies. In 31 places the cipher letter is wrong and the number is still the right one, so the numbers were not worked out from the letters on these sheets. "in in" (sheet 1) is the same two signs twice, g21 j20, and the next i and n go on as if the second did not exist, so it was most likely copied twice. In "T[h]ousands" (sheet 3) the h is missing, and the next h, in "who", has 1 where 0 is due, as if the missing h had been counted. This last sign is weak by itself: the count also skips where no letter is missing (matter, our, army, surely, fighting, we). Together they make it likely that the numbers stood in the text that was copied. Whether that was the captured letter or a working copy, and whether the War Department's clerk or the writer of the letter, in his own fair copy, made these slips, we do not know.

## How the key was found, and the test

The clear text of image 327 was laid against sheets 5 and 6 and the foot of sheet 4, group for group. For each cipher letter, clear letter minus number came out nearly always the same. That gives all 26 shifts; 381 of 414 signs agree.

`python decode.py --test` learns the shifts from that part only and applies them, unchanged, to the part before it:

| | |
|---|---|
| words of the part before that come out exactly as read | 146 of 191 |
| the same with the shifts dealt out at random, 1,000 times | at most 5, 0.21 on average |
| signs that agree when the clear text is slid along the cipher | at most 76 of 414 |

The two parts are apart, but this is no frozen test: both had been seen before the script was written.

## The wrong letters

Fifty letters in the 45 words come out wrong. Three readers see the same signs there, apart from a few places in `work/readers.tsv`, so most are slips on the sheets. The count shows which half of the sign is wrong (`work/slips.tsv`):

- 31 have exactly the number that is due next for the letter we read. There the cipher letter is wrong. Many are pairs that look alike in writing: q and g, c and e, m and n, j and i.
- 18 have the cipher letter that is due next. There the number is wrong, often by a missing first 1.
- one ("increase", sheet 3) has neither.

By chance about one in thirteen would pass this test. So the letters in brackets rest on the cipher as well as on the sense. This test starts from the sense, so it does not by itself make a word read; the next section does without the sense.

**"now garrisoned"** (sheet 1, line 8, numbers 9, 7, 2). The third letter is an e on the image, and the key then gives "nos". Two of three readers have e; so does the enlarged image. The number 2 is the next due for w, which would need a c. We read "no[w]". Bates's diary has "sufficiently garrisoned" for this place [2].

## Key and count together (29 December 2026)

The table above looks at each wrong letter with the sense in hand. `count_decode.py` does without the sense. Every sign gives its clear letter twice: by cipher letter and number, and by the count. Where a use of a letter is missing, the next use of that letter shows it. The script looks for the cheapest history of the 26 counts through sheets 1-4; it has no word list and no language model. One rule makes the output: the letter of the key stands, unless the count decides for another by a margin of 5 or more (`work/count_decode.tsv`).

| | words of the first 191 as read |
|---|---|
| the key alone | 146 |
| key and count | 178 |

With the 88 words that have clear text beside them that is 266 of 279 (95.3%), with 13 holes. **These words count as read** by the rule of 29 December 2026 (README Conventions, "A letter that the cipher itself gives twice"; owner's decision). Until then the letter stood as read in part, 234 of 279 (83.9%). The bar is just met: one more hole would make 94.98%. In `reading.md` a letter given by the count is marked {+x}.

- The new start of all counts at "the same" is found by the script itself, in that place and no other (with other costs, below, a second one appears in the same word in two runs of 20).
- **What stays open, 13 words.** In nine the count leaves two letters for each doubtful sign, because two letters stood at the same number when both were spoilt, or one use is missing at either of two places: great, difficulty (a or d), delay, already (d or y; e or l), regard (e or r), have (a or r), and (n or r), way (s or y), would (l or p). In two it does not decide: advance, under. In "the same" the counts have just started again, so the wrong letter r fits at 0 and the script does not notice; the doubt shows only at the r of "our" three words on. In "thousands" the h is not on the sheet.
- **Control** (`--control`): the slips are mended by the reading and 50 sound signs are spoilt at random, 20 times. Of 1,000 such slips 826 come back right, 160 are left as they stand and 14 come out wrong. One sound sign in 20 runs is changed wrongly. These slips are random; the clerk's are often look-alikes.
- **Settings** (`--costs`): the costs of the kinds of slip were set by hand after `work/slips.tsv` was known, and lie near the rates found there; the margin was set after the first runs. So 178 is not a held-out figure. With every cost moved at random by up to a factor of 4.5, 20 times, 167 to 180 words come out as read. The key alone gives 146.

## History

**Who wrote it.** The sheets have no name and no place. David Homer Bates, one of the War Department's cipher clerks, wrote in his diary on 16 October 1864 that a cipher dated Clifton, Canada, 13 October, "from Jake Thompson" to Jefferson Davis had come in that day [2]. Jacob Thompson was a Confederate agent in Canada. The attribution rests on Bates. His summary has three points: Washington is sufficiently garrisoned to hold until reinforced, Lincoln's re-election is almost certain, the South needs successes. The first of them is in no trial book; it is on sheet 1.

**How it reached the War Department.** The messenger who carried letters between Canada and Richmond was also in the Union's secret service. He stopped in Washington on each trip and let Major Thomas T. Eckert, head of the telegraph office, see what he carried [2]. At the trial John A. Bingham named him as Richard Montgomery [3]. The clerks copied the letter, and the original went on to Richmond. The answer came back by the same way and was copied too; Bates notes it on 23 October. It says that Longstreet will attack Sheridan; Bates adds that this had already happened "last Wednesday", the 19th.

**At the trial.** On 20 May 1865 Eckert was shown the paper from Booth's trunk and the cylinder. He produced copies of the two dispatches and their translations, and the translations were read. He said that the originals had gone to Richmond, that his clerks had done the translating, and that they had worked it out without the cylinder [1]. What was read as the dispatch of 13 October begins at "We again urge". Exhibit 60 has the same words on one sheet, with nothing to show that something stands before them, while the six cipher sheets behind it have the whole. Pitman's and Poore's volumes and the Philadelphia edition of 1865 print the same part. We do not know who chose it or why.

**"Friends".** The cipher has seven letters where Eckert's text has "friend", and the key gives "friends", every letter exact. On image 327 the last letter of the word is blotted or struck over; it looks like an s taken out. The testimony in Pitman and in Poore has "friend"; Bingham's closing speech in Pitman has "friends" [1, 3].

## In print or not

No print of the first 191 words was found. Searched for their wording, on 24 December 2026:

- whole text: Benn Pitman, *The Assassination of President Lincoln and the Trial of the Conspirators* (1865); Ben: Perley Poore, *The Conspiracy Trial*, vols. 1 and 2 (1865); T. B. Peterson, *The Trial of the Assassins and Conspirators* (1865); Bates, *Lincoln in the Telegraph Office* (1907); William R. Plum, *The Military Telegraph* (1882), both volumes
- the full-text search of the Internet Archive: "whip his hirelings", from the last part, is found in 53 items, among them newspapers of May and June 1865, the Report of the Secretary of War (1866) and William C. Edwards and Edward Steers, *The Lincoln Assassination: The Evidence* (2009). Nine phrases from the first 191 words were searched the same way; eight gave nothing, and "judges of that part" gave only texts on other matters
- web searches for several phrases, again on 29 December 2026
- the volunteers' transcriptions of the War Department telegraph office's ledgers (Huntington Library, Eckert Papers, as harvested for `targets/eckert1862`; 55 items, one of them incomplete), for "hirelings", "Holcombe", "Jake Thompson" and "garrisoned" with "sufficiently": no copy of this letter

The full-text search depends on machine-read text and misses phrases that are broken or misread. Not seen page by page: Edwards and Steers (2009), which prints papers of this file; Poore's third volume; William A. Tidwell, James O. Hall and David W. Gaddy, *Come Retribution* (1988). "No print found" means no more than that.

## Remaining gaps

- 13 words of sheets 1-4 that neither the key nor the count gives - blocker: needs-physical-access; three readings of the sheets agree, so the slips are on them. The letter as Davis received it, or another copy, would settle them
- z with a blotted number (sheet 1, line 2, "carrier") - blocker: illegible; a blot covers it. By the count it should be 5
- the first letter of "those" (sheet 6, line 4) - blocker: illegible; written over another letter. The clear text gives the word
- the answer of 19 October by the key alone - blocker: no-key-material; without the numbers each sign can stand for about five letters. The War Department's clear text of it is held
- the beginning of the clear text, if the War Department kept one - blocker: needs-physical-access; it is not among images 327-339 of the roll. Eckert's papers or the telegraph office's books may have it

## Second copy (issue #4066, 25 Dec 2026)

The first 40 signs of sheet 1 and the first 40 words of image 327 were copied again before this folder was opened. All 40 numbers and 37 of 40 letters agree. The author of the check, after a second look, takes the three other letters as slips of the new copy. These signs are outside the part from which the key was made; as transcribed here they give *your dispatch received yesterday the*. The new copy taken as it stands gives 3 of the 5 words. All 40 clear words agree.

The author also notes marks on lines 1 to 7 of sheet 1 that `transcription.txt` leaves out: dashes before *The carrier* and before *hence*, full stops after *the delay* and after *on his way*. They stand where our reading has a stop or a comma. Looked at on Fold3 on 29 December 2026: the two dashes and the two stops are there, and a third dash on the last line, after *success*.

Copy and check: Team CIARA, with Claude Opus 5.5. No person took part. Sheets 2 to 6, the rest of sheet 1 and the answer of 19 October were not copied again.

## Transcription doubts

All 38 places where the first two transcriptions differ are in `work/readers.tsv`, with what the image shows. They were settled by shape before the settled text was decoded, and not changed afterwards. The ones that matter:

- e (sheet 1, line 8, "now") - read: e; checked: image, decode, transcription; the sense and the count want c, the ink does not
- n (sheet 1, lines 13 and 14, "prospect", "generals") - read: n; checked: image, decode, transcription; flat start and first stroke to the left, unlike the x's; the key gives a and s there where the sense wants o and g, so the key alone fails in both words; the count gives them
- g (sheet 1, line 8, "to") - read: g; checked: image, decode, transcription; the tail closes to the left; the count wants q
- g (sheet 2, line 9, "raising") - read: g; checked: image, decode, transcription; g and q written one over the other; g gives the right letter (s); the v after it is a slip, for which the count gives n
- number under z (sheet 1, line 2) - read: ?; checked: image, decode; blotted; no output for this sign, the sense wants r
- numbers under g (sheet 1, lines 4 and 7) - read: 6, 8; checked: image, decode, transcription; the two later readers agree; the key gives t in "getting" and l in "certainly", as wanted
- number under b (sheet 2, line 8) - read: 3; checked: image, decode, transcription; written beside struck-out figures; the key gives z where "regard" wants e, a hole
- number under s (sheet 3, line 11) - read: 5; checked: image, decode, transcription; 6 is possible and would give the h that "the" wants; 5 gives g; the count gives h
- f, j, g (sheet 5, line 1, "gaining") - read: 2, 6, 15; checked: image, decode; written close, like "26 15", but no number goes above 25; the key gives q, z and c, not letters of "gaining"
- first letter of "those" (sheet 6) - read: ?; checked: image, decode, transcription; one reader has T, one F; no output for this sign, the clear text gives t

## Escalation

- [x] siblings: the answer of 19 October has the same key; it has no numbers and cannot mend the sheets. The cipher letter on images 412-413 is another matter (seen 29 December 2026): a simple substitution, 1 = a, 2 = e, 3 = i, 4 = o, 5 = u and signs for some consonants, dated Washington, 15 April 1865, "I am happy to inform you that Pet has done his work well". The court heard it, and the sentence is in print since 1865 [4]. We read only the first lines, by eye; it has no bearing on this key
- [x] clear-pages: images 327 and 337-338 used in full
- [x] known-keys: Booth's square (image 215) and the known Confederate key words were tried on sheets 1-2 and do not fit
- [x] print: see "In print or not"
- [x] key-rebuild: all 26 shifts fixed from the known part, none doubtful
- [x] retry: the sheets read three times, and every wrong letter tested by the count

## Images checked

Images 327-333, 337-339 and 215 of the roll, about 1,150 by 1,600 pixels, saved from Fold3 with its Download button. Fold3 marks this publication as free to view; the papers are records of the United States government. The images are not copied here.

Three AI agents each transcribed sheets 1-4 from the images; the second and third did not see the others' text. The first two agree on 911 of 931 letters and 912 of 931 numbers. The third differs from the text used here in 4 letters and 7 numbers of sheets 1-4, most of them marked doubtful by that reader. Sheets 5 and 6 have two readers, who differ in 4 letters and 7 numbers. No person has checked the transcription.

## Who read it before

The War Department's cipher clerks, on or about 16 October 1864, and Davis's office in Richmond. Bates printed a summary in 1907. The last part has been in print since 1865 and is quoted in most books on the trial. The reading of the first part here was made by AI agents directed by Andrew Beling; the key comes from the War Department's clear text of the last part.

## Files

| file | what it is |
|---|---|
| `transcription.txt` | the six sheets, sign by sign |
| `key.tsv` | the shift of each cipher letter |
| `decode.py` | makes `decryption.txt`; `--check`, `--test`, `--count`, `--oct19` |
| `count_decode.py` | key and count together, without the sense; `--control`, `--costs` |
| `work/count_decode.tsv` | what it makes of every sign that does not simply fit |
| `decryption.txt` | the unedited output of the key |
| `reading.md` | the letter in sentences; {+x} = given by the count, [x] = by neither key nor count |
| `work/words.tsv` | word by word: output of the key and reading |
| `work/slips.tsv` | the 50 wrong letters and the count |
| `work/readers.tsv` | the places where the transcriptions differ |
| `work/known_clear.txt` | the clear text of image 327, cut like the cipher |
| `oct19/` | the answer: cipher, the War Department's clear text, and the key against it |

## Sources

1. Eckert's testimony, 20 May 1865: Poore, vol. 2 (1865), pp. 57-59, <https://archive.org/details/conspiracytrialf02poor>; Pitman (1865), pp. 41-42.
2. David Homer Bates, *Lincoln in the Telegraph Office* (1907), pp. 78-80, 282-283, 294-295, <https://archive.org/details/lincolnintelegra1907bate>.
3. Bingham's argument in Pitman (1865), pp. 375-376.
4. "Discussion on the motion to reject cipher letter", in Pitman (1865), about p. 69, quotes this sentence and says the paper was found at Morehead City; <https://archive.org/details/assassinationpr00herogoog>.
