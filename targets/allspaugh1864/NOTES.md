# Jacob H. Allspaugh's Civil War diary in cipher, 1864-65

Status: read in part

Jacob Harrison Allspaugh of the 31st Ohio Infantry kept a diary through the war. From January 1864 to July 1865 he wrote some passages in signs of his own, one sign for each letter. The key is recovered. The cipher is read in part: he altered many signs afterwards and scribbled over whole lines.

Ten of the 47 passages are given here in full. The other 37 are left out: they concern private persons or intimate matters, or too little of them can be read. **The figures for the whole diary include those 37 passages, which are not printed.**

## Result

| | Whole diary | The ten passages here |
|---|---|---|
| Passages | 47, on 42 pages | 10, on 10 pages |
| Words in cipher | 470 | 68 |
| Every letter given by the signs | 226 (48.1%) | 37 (54.4%) |
| The same, with a G told from an A by a rule of shape | 13 (2.8%) | 2 (2.9%) |
| At least one letter supplied from the sense | 174 (37.0%) | 24 (35.3%) |
| Not read | 57 (12.1%) | 5 (7.4%) |

In plain words: about half of what he wrote in cipher can be read off the page. For another third the sense of the line supplies a letter or more, so those words are likely, not proved. One word in eight is lost. Adding the first three lines together would overstate the reading.

`python decode.py` counts the right-hand column from the files here. The left-hand column was counted in the same way from our working files, which hold the omitted passages and are not included.

## The ten passages

Letters in [ ] are supplied from the sense; [...] is one word not read. His spelling is kept. `words.tsv` gives the signs, the letters they give and the class of every word.

| Date | Page | Reading |
|---|---|---|
| 13-14 February 1864 | [258589](https://digital.lib.uiowa.edu/node/258589) | Chalk line. |
| July 1864, inside the front cover | [190913](https://digital.lib.uiowa.edu/node/190913) | Putnam, send for [h]andbills. |
| 4 August 1864 | [606879](https://digital.lib.uiowa.edu/node/606879) | All believe Hol. L.C. to be a [sh]am. [...] L.[C.] at least the b[o]ys thin[k] so. |
| 18 October 1864 | [623597](https://digital.lib.uiowa.edu/node/623597) | The nig[h]t of wine. |
| 3 February 1865 | [243463](https://digital.lib.uiowa.edu/node/243463) | My [...] [...] letters be[g]in to [co]me [i]n [n]ow. [...] very [m]u[c]h [f]un. |
| 7 February 1865 | [596579](https://digital.lib.uiowa.edu/node/596579) | Have [qu]it [c]hewing a[nd] a[m] [g]oi[n]g to [qui]t [...] swearin[g]. |
| 10 February 1865 | [414372](https://digital.lib.uiowa.edu/node/414372) | (in clear: The women.) Very ta[c]itur[n]. |
| 20 February 1865 | [783037](https://digital.lib.uiowa.edu/node/783037) | Burned a house for a light to go [c]hur[c]h by. |
| 4 July 1865 | [105807](https://digital.lib.uiowa.edu/node/105807) | Ha[d] a [g]ay ti[m]e. |
| back page 48, 1865 | [768166](https://digital.lib.uiowa.edu/node/768166) | I hadent any. |

- **Putnam**: John H. Putnam was captain of Company H (Official Roster of Ohio, vol. III). What the handbills were for is not said.
- **Hol. L.C.**: initials only. We do not say who is meant.
- **20 February 1865**: see "Why the key is right". The sentence has no subject: the diary does not say who burned the house.

## How the cipher works

One invented sign for each letter, with a comma or full stop between words: `key.tsv`. The values never change from January 1864 to July 1865. The drawing does: T goes from a capital I to a shape like a 7, and G loses its top bar. Three things make it hard.

1. **Many signs differ by one stroke.** One slash is D, two short ones N, two long ones S. A bar with a stroke above is I, below C, both O.
2. **A and G are both angles.** Once G has lost its top bar it is only taller: stem divided by foot has the middle value 1.75 for 31 G's and 1.05 for 52 A's. No A was measured above 1.74, so an angle of 1.75 or more is taken as G. This settles about half of the G's; the rest stay open. The limit was chosen on these same signs. Chosen on one half and tried on the other, it called 0 of 28 and 2 of 24 A's a G.
3. **Added strokes.** In grey or purple he turned A into something like a 4, L into G, H into M. The first layer carries the text. In the whole diary 421 of 1,827 signs have added strokes and are still plain; where the first layer is not plain the letter is not counted. The strokes are probably his own work; that is not proved.

Q, J and X occur only in the words they are used to read, so their values are circular. They are never counted as given by the signs. P is weak: few examples.

## Why the key is right

**1. His own note.** The words of 20 February 1865 in cipher: *Burned a house for a light to go church by.* A purple D stands beside them. At the back of the same volume he later wrote notes in clear, "Refer to letters through book for explanation". Note D (back page 9, on the picture):

> A little occurrence here for which the writer is in no way responsible causes him him to doubt the sincerity of the morality which allows a set of men to burn a house to make a light to go to church by I have no comments H.A.

Our reading was written down and hashed before any of us opened those pages (by our own clock, not an outside time stamp). Nine of the ten words are given by the signs or the A/G rule; in *church* the two C's have added strokes.

**2. Shuffled keys.** The key was first worked out on five pages of February and March 1864, by guessing words from their pattern and place. It was frozen, and applied unchanged to a helper's copy of other pages, made by shape without key or reading. Of 168 complete groups of three signs or more, **76 are English words; 10,000 shuffled keys give 7.2 on average and 32 at best.** On the 146 groups of July 1864 to July 1865 alone, copied after the method was fixed: 69 words; shuffled, 6.8 on average and 31 at best. A second agent's own copy of seven unused pages gave 14 of 53; the best of 2,000 shuffled keys gave 9. The dates are from our own record: the freeze was not published, and the copies hold omitted passages, so these figures cannot be rerun from this folder.

**3. A test that can be rerun.** `docs/_validate.py` on the ten passages: pass. It scores the 210 plain signs under the key against 200 random keys and against keys fitted to shuffled text. These signs were settled by an agent who knew the reading.

A weaker support: back page 48 has *I hadent any*, every letter given by the signs. In a later note in clear (back page 13, volunteers' text) a soldier asked to spare the last apples on a tree opens his lean haversack and says "I haven't any". Nothing on the pages ties the two together.

## What was happening

- The Official Roster lists him among the first sergeants of Company H. In later life he lived at Rock Rapids, Iowa (finding aid).
- February 1865: Sherman's army was marching through the Carolinas. On the 20th the regiment's division camped a mile and a half from Little River, near Monticello, South Carolina (*Official Records*, series I, vol. 47, part 1, p. 550). Union cavalry was at Monticello the same day (same volume, p. 866). We found the burned house in no other source.

## Who read it before

- **Volunteers of the University of Iowa** transcribed the clear text of the diary. Where the cipher stands they mark code or leave it out; none of their pages that we saw gives a reading. The words in clear quoted here from back page 13 are theirs.
- A web search on 21 December 2026 found no decipherment. The library was not asked.

## Second decipherment, and the purple strokes (31 December 2026)

Contributed by zoomequipd, with AI agents; files and full account in [`zoomequipd/`](zoomequipd/README.md).

- **The key was found again by another route.** A statistical solver (a hidden Markov model) learnt it from the ciphertext alone, with no crib, guessed word or word list, before this entry had been opened. All 22 letters that both keys give are the same. When the computer learnt the key from 48 other lines, without being shown any reading, that key gave 71% of the letters in 17 lines it had not seen (`zoomequipd/check.py`).
- **The purple strokes cover the text; they do not correct it.** Under a key learnt only on lines without added strokes, the first strokes fit better on 16 of 19 purple signs (about 9 expected if the added strokes were the message). With the purple read in, the lines hold no second message. The grey strokes point the same way but are less certain.
- **The purple is probably his own.** Back pages 11 to 13 of the 1865 volume are in purple pencil and signed "H. A." on page 12, and the colour on back page 48 matches them. This is not proved.
- **Ten further lines** are given there in part. 48 are held back, for the reasons this entry gives for its own 37.
- **What the diary around it shows.** The cipher comes in short asides, often finishing a plain sentence. Several of the lines shown belong to his veteran's furlough of February and March 1864, or look back on it. He later returned to the diary as an editor, with lettered notes at the back and remarks in purple.
- **The cipher changed.** An entry of 20 February 1863 (page 148014) has three short lines in a different set of signs, not read. From February 1864 into 1865 the key is one and the same: learnt blind on 1864 and applied to 1865, or learnt on the later pages and applied to February to June 1864, it scores above all 200 shuffled copies of the text. The drawing of T and G gets simpler (picture: `zoomequipd/changes.jpg`).
- *I hadent any* (back page 48): the key the computer learnt from the other lines gives D for the third letter too.

## Transcription doubts

- H/I (inside the front cover, July 1864, [h]andbills) - read: [h]andbills; checked: image, decode, transcription; altered or covered, stays marked
- S/D, hidden sign (4 August 1864, [sh]am) - read: [sh]am; checked: image, decode, transcription; altered or covered, stays marked
- hidden sign, hidden sign (4 August 1864, [...]) - read: not read; checked: image, decode, transcription; altered or covered, stays marked
- C? (4 August 1864, L.[C.]) - read: L.[C.]; checked: image, decode, transcription; altered or covered, stays marked
- O/I (4 August 1864, b[o]ys) - read: b[o]ys; checked: image, decode, transcription; altered or covered, stays marked
- K/B (4 August 1864, thin[k]) - read: thin[k]; checked: image, decode, transcription; altered or covered, stays marked
- hidden sign (3 February 1865, [...]) - read: not read; checked: image, decode, transcription; altered or covered, stays marked
- hidden sign (3 February 1865, [...]) - read: not read; checked: image, decode, transcription; altered or covered, stays marked
- H/C, O? (3 February 1865, [co]me) - read: [co]me; checked: image, decode, transcription; altered or covered, stays marked
- I/O (3 February 1865, [i]n) - read: [i]n; checked: image, decode, transcription; altered or covered, stays marked
- N/D (3 February 1865, [n]ow) - read: [n]ow; checked: image, decode, transcription; altered or covered, stays marked
- H/M, A/T, V/E (3 February 1865, [...]) - read: not read; checked: image, decode, transcription; altered or covered, stays marked
- M/H, C/H (3 February 1865, [m]u[c]h) - read: [m]u[c]h; checked: image, decode, transcription; altered or covered, stays marked
- T/F (3 February 1865, [f]un) - read: [f]un; checked: image, decode, transcription; altered or covered, stays marked
- Q?, U/W (7 February 1865, [qu]it) - read: [qu]it; checked: image, decode, transcription; Q rests on this word, stays marked
- C/H (7 February 1865, [c]hewing) - read: [c]hewing; checked: image, decode, transcription; altered or covered, stays marked
- W/N (7 February 1865, a[nd]) - read: a[nd]; checked: image, decode, transcription; altered or covered, stays marked
- M/S (7 February 1865, a[m]) - read: a[m]; checked: image, decode, transcription; altered or covered, stays marked
- G/A, N/W (7 February 1865, [g]oi[n]g) - read: [g]oi[n]g; checked: image, decode, transcription; altered or covered, stays marked
- Q?, U/W, I/D (7 February 1865, [qui]t) - read: [qui]t; checked: image, decode, transcription; Q rests on this word, stays marked
- N/H, H/M (7 February 1865, [...]) - read: not read; checked: image, decode, transcription; altered or covered, stays marked
- S/H, N/H (10 February 1865, ta[c]itur[n]) - read: ta[c]itur[n]; checked: image, decode, transcription; altered or covered, stays marked
- C/H, C/H (20 February 1865, [c]hur[c]h) - read: [c]hur[c]h; checked: image, decode, transcription; altered or covered, stays marked
- N/H (4 July 1865, [g]ay) - read: [g]ay; checked: image, decode, transcription; altered or covered, stays marked
- N/M (4 July 1865, ti[m]e) - read: ti[m]e; checked: image, decode, transcription; altered or covered, stays marked

Four more words have plain signs that do not make the word: nig[h]t has four signs, be[g]in and swearin[g] have an A for the G, and ha[d] is written H-A-E. The two marks before the line of 18 October are the date in clear, 18, and not cipher; the helper's copy took them for signs.

## Remaining gaps

- 18 words of the ten passages with a letter supplied under an altered sign - blocker: illegible; added strokes or scribble cover the first layer even in Iowa's full-size pictures. Infrared or slanting light on the original in Iowa City might separate the layers.
- 5 words of the ten passages not read - blocker: illegible; the same cause and the same remedy.
- 4 words whose plain signs do not make the word (night, begin, swearing, had) - blocker: too-short; his own spelling or his A-like G. No better picture would change them.
- 2 words that rest on Q (quit, twice) - blocker: too-short; Q occurs only in the few words it was used to read.
- The 37 passages left out: 52 words not read and 150 with a letter from the sense - blocker: illegible; as above. They are left out by choice and would stay out if read.
- Pages not looked at: March to July 1865 (about 103), five supplementary pages, and the pages of July 1864 to January 1865 that the volunteers did not tag as code - blocker: needs-physical-access; Iowa's site stopped us with a human check, so a person has to turn these pages, on screen or in the library. In the first volume of 1864, looked through page by page, 4 of 12 cipher pages had no tag, so more cipher is likely.

## Escalation

- [x] siblings: every page tagged as code in the volumes of 1864-65 seen; January to July 1864 page by page; the volumes of 1861 to 1863 by the site's search only
- [x] clear-pages: his notes on back pages 8 to 13 and 49 of 1865; note D confirms one sentence
- [n/a] known-keys: signs of his own invention; no key sheet found in the diary pages seen
- [x] print: histories of the 2nd Minnesota, 75th Indiana and 105th Ohio, *Official Records* vol. 47: nothing on these passages
- [x] key-rebuild: 22 letters have a value; J, Q and X are circular, and no Z was met
- [x] retry: doubtful signs settled again on full-size pictures

## How it was checked

- AI agents (claude-opus-5-6) read the pages on the library's pictures, all in full size except 13-14 February 1864, which was read on a screen-size picture with every sign clear.
- A helper copied the signs by shape, without key or reading. Its copy of the ten passages is `second_reading/helper_copy.tsv`. By itself it spells 34 of the 39 words counted as given by the signs or the A/G rule; 122 of their 126 signs are the same (`second_reading/compare.py`). `ct/` was settled afterwards by an agent who knew the words.
- An independent check found the key right and our first count too high. It had added words from the sense to words from the signs; the count above replaces it.
- An outside reader without key or reading was given 35 words of the whole diary that had just been changed: 19 agreed, 2 disagreed, 14 stayed open. Of 11 control words it had all 11. The doubtful ones went back to "not read".
- All these checks were made by AI agents.

## Source

University of Iowa Libraries, Special Collections, MsC0008, Harrison Allspaugh Diaries Collection: https://aspace.lib.uiowa.edu/repositories/2/resources/16. Pictures and the volunteers' transcription: Iowa Digital Library, linked page by page above.

Terms: Iowa's page for the volume of January to July 1865 says "Material in the public domain. No restrictions on use." The page for the volume of January to July 1864 (https://digital.lib.uiowa.edu/node/92338) says the same, as zoomequipd reports (checked 1 January 2027, PR #5861); we could not open it ourselves. The line was not looked up for the other volumes. The finding aid says the copyright status of the collection's materials "may be unknown". The pictures in `zoomequipd/` are small crops of the diary pages, with drawings made from them; the credit is in `zoomequipd/README.md`.
