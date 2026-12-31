# A second, independent decipherment of the Allspaugh diary, and what the purple strokes are for

By zoomequipd, with Claude (Anthropic) AI agents. Worked out 26-27 December 2026, sent 31 December 2026.

Jacob H. Allspaugh, a Union soldier, kept a pencil diary and wrote some lines of it in signs of his own. Each sign stands for one letter of plain English. Later someone, probably Allspaugh, went over some of those lines in purple pencil to hide them. This folder shows how we took the purple off, how we worked out the signs, and what 17 of the lines say.

Andrew Beling deciphered this diary first (22 December 2026, `../NOTES.md`). We were working on the same pages, got our key on 26 December without having opened that entry, and only read it to prepare this folder. It adds:

1. **A method**: how the later strokes were taken off and the signs cut out, and a solver that recovers such a key with no crib, no guessed word and no dictionary, from uncertain copies.
2. **A check of the key** by that different route. The two keys agree on every letter they share.
3. **Evidence that Allspaugh's cipher was covered up afterwards**: the purple strokes hide the text; they do not correct it. The purple is probably the diarist's own.
4. **How the cipher changed**: a different, unread set of signs in 1863, then one key from February 1864 into 1865 with some signs drawn differently as time went on.
5. **What the diary itself shows** about how and when he used the cipher.
6. **Ten further lines**, and one letter where our blind key supports Beling against our own reading.

## 1. From the page to the signs

### Taking the purple off

![The purple lifted off the line of 10 February 1864](purple-lifted-1.jpg)

![The same for back page 48 of the 1865 diary](purple-lifted-2.jpg)

The top strip of each picture is the library's scan, not altered. The black and purple strips under it are our drawings, worked out from the colours in the scan: the line as it is now, then without the purple, with the letters below.

The purple is told from the pencil by colour. For each point we divide out the paper and ask how much light is taken away in red, green and blue. Grey pencil takes about the same of each; purple takes most from the green.

Where the two cross, a point holds both. There the light taken away is split into so much grey and so much purple, using the two pencil colours measured on the same page, and the grey part is kept. Nothing is filled in from the neighbouring strokes; only loose specks left inside a removed stroke are dropped. `purple_layer.py` does the split for any scan.

It has limits. Where the purple is faint, a little of it stays behind, as on the left of the N in "hadent". Where it is heavy, the pencil under it comes out pale, as in the S and N of the first line. Printed pink rules look like purple to this method.

### Cutting a line into signs

![Two lines cut into signs](cutting.jpg)

Letters here are loose strokes, so the first question is which strokes belong together. The cutter takes away the printed rules and underlines, finds the separate pieces of pencil, and fits the whole line of signs to the whole line of writing at once, using the usual width of each sign. Only signs that really touch are cut apart.

This took most of the work. The first cutter slipped wherever a printed rule joined a whole line into one piece. Signs that failed a check were cut again over several rounds, and some faults were found only by a person looking at the sheets.

### Sorting the shapes

![The same letter cut from different lines](letters.jpg)

Readers described each sign by its strokes, without knowing any letter. Signs in look-alike families were then cut out at one scale and sorted blind by two more readers: 1,044 tiles. To see how far to trust the checkers, wrongly labelled signs were mixed in. They caught nearly all of those, but they also doubted some good ones, so their doubts were kept as weights and not treated as errors.

The sheet shows why. N and S are both pairs of slashes, G is a taller A, and M is drawn in several ways. A method that needs one fixed shape for each letter would fail here. The solver does not need that.

The readers, sorters and checkers were separate runs of AI vision models.

*Pictures from the Iowa Digital Library, pages 19652, 768166, 258589, 623597 and, for single signs, the other pages in `reading.md`.*

## 2. The technique: solving it

The signs are simple but the page is not: many differ by one stroke, some are drawn over, and any copy has mistakes. Methods that give each sign one letter failed for us. Our likely explanation, not tested, is that one wrongly split or merged sign class spoils the whole key.

`solver.py` treats the writing as a **hidden Markov model**: the letters are hidden, the signs are what we see, and the whole table "how often is letter X drawn as sign Y" is learnt from the ciphertext by expectation-maximisation.

- One sign may stand for several letters and one letter for several signs. Look-alikes (N and S, A and G) and misreadings need no special rule.
- The copy keeps its doubts. "Probably this shape, perhaps that one" goes in as weights; an illegible sign goes in as unknown.
- Commas and stops count as hints of a word break, not as certain ones.
- The only knowledge of English is which letters follow which, in threes. There is no word list.
- Several hundred random starts with letter pairs, then the best few go on with letter triples. It takes under a minute on four cores for about 1,000 signs.

After that the lines were read by eye with the key, and sense settled some signs. That step is where errors can enter, so the tests below leave it out.

**Two things that made it work.** The signs were copied as drawn, *first strokes only*, with later strokes recorded separately. And height was measured: N is two short slashes and S two tall ones (median height 0.8 against 1.3 of the line height, the right way round in 87% of pairs); G is a taller, narrower A. The letters behind those medians were partly chosen by sense, so height supports the key but is not independent proof.

**How to use it on another cipher.** It suits one sign per letter, about 700 signs or more, shaky sign classes and a known language. Build `lines` as described in `solver.py` and call `solve`.

## 3. Tests of the key

"Learnt blind" below means that the computer worked out the key without being shown any reading. To see whether a key is real, we compare its score with the scores of the same signs in shuffled order, which hold no message. "z" says how far above the shuffled ones it lies: 2 could still be luck, 7 or more could not.

**Can be rerun from this folder**

- `python check.py` (numpy only, seconds). A key was learnt blind on 48 lines that are *not* in `signs.tsv` (725 signs, 14 pages) and applied unchanged to the 17 lines that are. It gives 71% of the letters of our reading, with whole phrases coming out by themselves: `togethisvashing` (to get his washing), `ihadent` (I hadent), `challline` (chalk line). Its score is above all 100 shuffles of the signs inside their lines (z about 10) and above all 100 keys made by dealing the same letters out at random. The learning itself cannot be rerun here, because the 48 lines are held back; the learnt table is `blind_key.tsv`. The split was made for this folder, by which lines may be shown, after both groups had been read.
- `python demo.py TEXTFILE` (needs numba). Enciphers English with a made-up key, spoils it and solves it. With 25% look-alike confusion and 8% misreading: 81% of letters right; with 35% and 10%: 73% (one run each, on J. Q. Adams's writings, `../../jqa/ford_writingsofjohnqu04wort.txt`).

**From our own files, not rerunnable here**

- Key learnt on half the pages and scored on the other half, six splits: above every one of 200 shuffles each time (z 8.8 to 12.7).
- A page found after the key was frozen: two readers copied its 27 signs from the picture knowing neither key nor text (the agent that ran the test had seen the page and had a guess). The frozen key scored above all 400 random keys for both, and gave 24 and 17 of the 27 letters of the later reading. One small page; the line is among those held back.

**Against Beling's key.** `key.tsv` names the matching sign in `../key.tsv`. All 22 letters that both keys give with a value are the same. G told from A by height was found separately in both.

**Where Beling was right and we were not.** On back page 48 we had read "I havent any", by sense. The third letter of the word is a single slash, which is D. Our own blind key, learnt on the other pages, also gives D. "I hadent any", as in `../reading/passages.md`, is what he wrote.

## 4. The covered-up writing

The first two pictures in section 1 show the purple on two cipher lines. Here it crosses out ordinary writing:

![The same purple crosses out a line of ordinary writing](purple-strokes.jpg)

*Iowa Digital Library, page 768166, not altered. "Material in the public domain. No restrictions on use."*

On the 25 cipher pages we worked on, 67 of 967 signs carry strokes added on top: 49 in purple, 18 in grey. The purple is on five pages, two of them shown here; the lines on the other three are held back. (`../NOTES.md` counts 421 altered signs of 1,827. The pages and the way of counting differ, and we have not reconciled the two.)

Are the added strokes corrections, a second message, or covering?

**They are covering, for the purple.** The text is in the first strokes, and the added ones spoil it.

- *Test without any reading.* A key was learnt blind on lines with no added strokes at all. Each altered sign was then scored in its line twice, by its first strokes and by the shape it has with the added ones. The first strokes fit better on **16 of 19** purple signs. About 9 would be expected if the added strokes were the message and about 17 if the first strokes are; by luck a result this good would come up about 3 times in 100,000 (simulated, treating the signs as independent).
- *A smaller version that can be rerun* is part 2 of `check.py`: 12 of 15 on the lines shown here. Read with the purple included, the lines turn to nonsense: they hold no second message.
- *No correction found.* No purple stroke mends a word in any line we could read. Some stand alone between letters, where they only add a false sign.
- *The same purple crosses out a line of ordinary writing* on page 768166 (the picture above).

**The grey ones are less certain.** They act the same way where they can be tested (7 of 9 signs, 4 expected if they were the message; luck alone would do that about 4 times in 100), but they could be the same pencil in the same sitting, and at least one is a true slip, struck out and rewritten.

**Who did it? Probably Allspaugh.** This is not proved: a short stroke shows no handwriting.

- He used purple pencil himself in the same diary. Back pages 11 to 13 of the 1865 volume are written in it ([852071](https://digital.lib.uiowa.edu/node/852071), [293019](https://digital.lib.uiowa.edu/node/293019), [689896](https://digital.lib.uiowa.edu/node/689896)), and one of those notes is signed "H. A.".
- A purple remark on the entry of 22 March 1865 ([164729](https://digital.lib.uiowa.edu/node/164729)) reads "This was as we got reports H.A.". Two entries of June 1865 ([128281](https://digital.lib.uiowa.edu/node/128281)) are headed "Private" in purple.
- The colour matches. Of all the light the purple on cipher page 768166 takes away, 34% is red, 43% green and 24% blue. On his own purple pages in the same volume it is 34%, 44 to 45% and 21 to 22%, and the pencil is equally dark. That is as close as the spread within one page. The purple on the 1864 pages is darker and wider, on other paper, so it says less.
- He was going over the diary for readers. Back page 12 says: "We must tell on the boys, as they can enjoy it now if told against them. H. A."

So the likeliest story is that he returned to the diary later, with others in mind, and disguised some of what he had once written in cipher. When he did so is not known.

**For anyone reading on:** copy the first strokes, record the added ones apart, and do not let them into the key.

## 5. How the cipher changed

![The signs of 1863, and the signs for T and G in 1864 and 1865](changes.jpg)

- **1863: another set of signs.** The entry of 20 February 1863 ([148014](https://digital.lib.uiowa.edu/node/148014)) has three short lines, about 25 signs, a year before the first line we read. Several are letter-like (B, A, M, J, d) and are not in the later cipher. A few look like later signs (a cross, a single stroke, a bar with marks above and below), but we cannot say that they mean the same. The lines are too short for us to read. They may be an earlier attempt or a separate cipher.
- **February 1864 into 1865: one key.** The letters keep the same signs. A key learnt blind on the pages of 1864 alone, then applied unchanged to those of 1865, scored above all 200 shuffles of the signs (z about 7). The other way round, a key learnt on the pages from July 1864 on scored above all 200 on those of February to June 1864 (z about 9.6). Both tests use lines that are held back, so they cannot be rerun here. Beling found the same: the values do not change (`../NOTES.md`).
- **The drawing changes.** In the lines shown here T is mostly a capital I from February to June 1864, and from October 1864 a stem with only the top bar, like a 7. One T of 5 February 1864 already looks like a 7. G has a small bar or hook at the top in February and April 1864, and none from October. Both later forms take fewer strokes. Without its bar G is nearly the same as A, which is one reason the later lines are harder to read.

So a copyist should not expect one fixed shape for each letter over the whole diary.

## 6. What the diary around the cipher tells us

Most of the diary is in plain English: marches, weather, mail, visits, camp jokes. The cipher comes in short asides, often straight after a plain sentence that it finishes or answers.

- **It gathers around the furlough.** The first lines shown here come from February 1864, when he was home in Ohio on veteran's furlough and the days were full of visits and parties: "Supper at Whites", then in cipher "White played"; "A gay time in the evening", then "Chalk line". On 7 March 1865, on the march in the Carolinas, he looks back in plain words, "One year ago today we left home on return from Veteran Furlough", and goes on in cipher: "that what a time we had".
- **It was quick to write.** One simple sign for each letter, no numbers and no table to look up. He drops letters ("nigt") and spells by ear ("hadent"). That fits a man writing from memory, though it is our inference.
- **He told one joke twice.** On back page 48 a soldier takes an old lady's last fruit and says, in cipher, "I hadent any". On back page 13 he tells it in plain English, in purple pencil: a soldier opens "the mouth of his lean haversack" under a woman's last apples and says "I havn't any".
- **He came back to the diary as an editor.** Notes at the back are lettered A, B, C and so on, with the heading "Refer to letters through book for explanation, place & date". Beside a report of a battle he adds in purple that "This was as we got reports". Covering up some of the cipher fits with that: he seems to have been getting the diary ready for other eyes.

The quotations in plain English are from the diary pages at the Iowa Digital Library, read by AI agents and checked against the library's volunteer transcription where there is one.

## 7. Lines shown, and lines held back

[`reading.md`](reading.md) gives the 17 lines in words, with the date, the page and what stands beside them in plain English. Five of them ("Chalk line", "Putnam", "The night of wine", "My ... letters" and "I hadent any") are already in `../reading/passages.md`; the others are new here. Most lines have a few letters we could not see clearly, so we call them read in part.

We worked on 65 lines and read 63 of them, some with gaps. **48 are held back**, following the practice of this entry: they are coarse or intimate, concern private persons, or do not read. Figures that rest on them are listed above as ones that cannot be rerun. Some cipher pages were set aside unread and are not in any count.

## For the site page

`docs/allspaugh1864.html` shows no picture, because Iowa's pages could not be fetched when it was made. `lead.jpg` can fill that place: it is a crop of the diary itself, with our drawing of it under the scan.

![A line of the diary, and our drawing of it without the purple](lead.jpg)

- **Caption**: The cipher line of 10 February 1864. Above, the scan, with purple strokes drawn over the signs later; below, our drawing of the same line without the purple, and the letters.
- **Credit**: University of Iowa Libraries, Special Collections, MsC0008, Iowa Digital Library, page 19652 (public domain); drawing by zoomequipd
- **In one sentence**: Someone, probably the diarist himself, went back over some of the cipher in purple pencil to hide it, and the text under the purple can still be read in part.

The manifest line, once the picture is copied to `docs/`:

```python
'allspaugh1864': ('allspaugh1864_lead.jpg', 'The cipher line of 10 February 1864. Above, the scan, with purple strokes drawn over the signs later; below, our drawing of the same line without the purple, and the letters.', 'University of Iowa Libraries, Special Collections, MsC0008, Iowa Digital Library, page 19652 (public domain); drawing by zoomequipd'),
```

The entry's `rights` line would then need to say that this crop is reproduced.

## Files

**To read**

| File | What it is for |
|---|---|
| [`reading.md`](reading.md) | What the 17 lines say, with dates and links to the diary pages. Start here. |
| `purple-lifted-1.jpg`, `purple-lifted-2.jpg`, `purple-strokes.jpg`, `cutting.jpg`, `letters.jpg`, `changes.jpg` | The pictures used on this page. |
| `lead.jpg` | A picture offered for the diary's page on the cyphersolver site. |

**To check or reuse the work**

| File | What it is for |
|---|---|
| `solver.py` | The program that works out the key from the signs alone. It can be used on other ciphers of this kind. |
| `demo.py` | Tries the solver on a made-up cipher whose answer is known, to show how much it gets right. |
| `letter_triples.npz` | Teaches the solver what English looks like: how often each run of three letters turns up, such as THE often and TQX never. It was counted from four old novels and story books (by Austen, Edgeworth, Melville and Bryant, from Project Gutenberg). It holds only the counts, with no text from the books or the diary. |
| `signs.tsv` | The 17 lines copied sign by sign: the shape as first written, the shape with the later strokes, and the letter we read (`?` where we could not). |
| `key.tsv` | The key: which sign stands for which letter. It also gives the name each sign has in Beling's `../key.tsv`. |
| `blind_key.tsv` | The key as the computer worked it out from 48 other lines, without being shown any reading. It is used to test the key on the 17 lines. |
| `check.py` | Runs the two tests on the 17 lines, and writes `decryption.txt`. |
| `decryption.txt` | The letters exactly as the key gives them, before anyone tidied them into words. |
| `purple_layer.py` | Takes the purple pencil off a scan and keeps the grey pencil, also where they cross. |

The `.tsv` files are made for the scripts and use codes. A line such as `23419_L1` is line 1 on the library's image 23419. A sign such as `S2[xm]` is a shape, then in brackets the extra marks on it: here two slashes, crossed in the middle. `key.tsv` describes every shape in words; "ag" in its second column means that the shape can be A or G.

## Signs we are not sure of

Letters in square brackets in `reading.md` are ones the page does not show clearly. The sense of the words supplied them. These are the places where that matters most:

- **10 February 1864, "Got my letters on Edie".** Purple strokes cover both T's of "letters" and the O of "on". With the purple taken off, the T's are plain and the O is likely. All four letters of "Edie" can be read, but that it is a person's name is our guess.
- **10 to 12 February 1864, in the margin, "Thayer webs".** The B of "webs" has been drawn over, so the word could be another one. It may be a name.
- **27 September 1864, "Sod up our house".** The D of "sod" and the P of "up" are both drawn over. We chose the words because they fit the sense, so the start of this line is a guess. "Our house" is firmer.
- **3 February 1865, "My ... letters begin to come in ...".** The word between "my" and "letters" has six signs that are drawn over, and what can be seen of them does not make a word. The two words after "in" are not read either; only a few of their letters are clear.
- **7 March 1865, "Oh, staid night before that what a time we had".** The first two words are uncertain: the signs clearly give only the O of "oh" and the T and D of "staid", and the rest is chosen by sense. From "night" on the line is much clearer.

We looked at each of these on the enlarged scan and compared it with what the key gives.

All copying, reading and checking was done by AI agents. zoomequipd directed the work and chose what is shown.
