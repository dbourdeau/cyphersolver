# ritthaler1681: cipher drafts of Michael Ritthaler to Duke Rudolf August, Wolfenbüttel, 1681-1682 (catalogue 11857)

Status: read in part, open avenues. 179 of 185 cipher words sure (96.8%) over four drafts; the words struck out by the writer are transcribed and decoded but not counted. Three drafts are read; f. 120v is at 57 of 61 (93.4%). The key comes from Ritthaler's own Latin between the lines of a fifth draft, f. 163v.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The documents

Wolfenbüttel, Herzog August Bibliothek, Cod. Guelf. 252.2 Extrav., drafts of the librarian Michael Ritthaler: ff. 120v, 148r, 154r, 158v (no reading in the manuscript) and f. 163v (February 1682, Latin written under the cipher). Images 00246, 00303, 00315, 00324, 00334 of https://diglib.hab.de/mss/252-2-extrav/start.htm. The library publishes its images as public domain (http://diglib.hab.de/nutzungshinweise.html, 22 Dec 2026); none is in this folder.

## The system

It is not an artificial language, as the catalogue supposed. It is a simple substitution made of swaps: a-e, o-u, i-y, b-p, c-g, d-t, k-q, l-r, m-n, v-w, x-z; h and j stay. Short f stands for s, long ſ for f. Because vowels replace vowels and consonants replace near consonants, the result can be spoken. Capitals are kept and carry the chronograms.

The 36 word pairs of f. 163v (`f163v-pairs.tsv`) give every value but i, q, v and x, which follow from the swaps. The one letter pair that disagrees is the g of "Gederugon" (Catalogum), a slip for c.

## Checks

- The key was fixed on f. 163v. The other four drafts were then transcribed and decoded once. Words of 3 letters or more in the repository's Latin word list: 0.747 of 166; 2,000 shuffled keys: best 0.060, median 0.006. Many of the words not in the list are good Latin (Serenissime, holosericam, quamcunque).
- x > z, not seen on f. 163v, is confirmed by "Xarralſart" (Zellerfeld) on f. 148r.
- Two chronograms on f. 148r, which the key could not know, each give the year: MoDo CaLor eX aXe eXIt = 1681, and Ah Mors (or Mars) DepasCens, faLX atroX, eXeat orIs = 1681. The draft is dated "Cal. Novembris" without a year: it is of 1 November 1681.
- After decoding, four readings were corrected on a second look at the image: "fuldan", "hurufa-" (short f, not long ſ), "TabefGamf" (one word), "waldu". The figures are those of the first transcription; the settled one gives 0.741.

## What they say

f. 120v: he has gone through a "Tacheographia" (shorthand, probable word) and says that Arabic, Turkish and Syriac would almost be quicker. f. 148r: moving into a dwelling in the castle. f. 154r: Christmas wishes and thanks for six shirts from the estate of Hanisius. f. 158v: no money, the first quarter's pay withheld.

## Second reading

A second reader, given only the images and the frozen key, transcribed the four drafts again without seeing the first reading. It is the same model as the first reader (Claude Opus 5.6), so the two are not fully independent. The rule for comparing them was fixed and hashed before it started (kept locally). Same decoded word: 178 of 182 (97.8%). Every difference was settled by the first reader on the shape of the sign, not the sense: for 2 words the second reader was right (f. 148r: "az" is struck and "à" stands for it, so e Zellerfeld; f. 154r: Fimgalon, Syncerum), for 2 the first reading stays (a cancelled g inside TabefGamf, the place of koea). The second reader also saw a cipher word that the first had taken for clear text, "Volſſarm" on f. 158v: Wurffeln, German for dice, beside "talorum jactu". It is added to the count. Two struck passages on f. 148r were added. If the 2 are also taken as holes, 177 of 185 (95.7%).

## Holes (6)

f. 120v: "Dehau(g/c)lebhyen" (Tacheographiam; one c overwritten), "lattadol" (reddetur > redderetur), "naun" (meom > meum), "Z.T.E.G." (not explained). f. 148r: "uggefyumen" (occasionam > occasionem). f. 154r: a small sign above "manba" (co?).

## Prior work

Prior art, 22 Dec 2026: catalogue.json, targets/ and research/ of this repository (main af3a072de33), open pull requests by title and folder, issues by search; Cryptiana (unsolved.htm and the German page, live); Klaus Schmeh's blog, by its search box; one general web search. Not checked: the live DECODE site, and HCPortal (the page did not load for a script). The 1986 article of Magyar Könyvszemle on Ritthaler as a librarian (mek.oszk.hu/03300/03301) came up in the search and was not read through; Heinemann and Milde on the Wolfenbüttel manuscripts were not checked. A specialist may know this cipher.

## F. 154v and further drafts (found at the write-up, 22 Dec 2026)

Images 00208 to 00341 were looked through at small size. The Christmas draft of f. 154r goes on at the top of f. 154v (image 00316): "Taof Falamydedan Wafdlen Fdure jofdydyea ymtoden unmycame ſarygydeda paad", Deus Serenitatem Vestram Stola justitiae indutam omnigena felicitate beet. Nine words, all sure, one AI reader with the key in hand; not in the count. The clear lines below give "d. 29 (?) Decembr." and the chronogram "Mens Des CLangores: paX, paX eXorta beabIt" = 1681, so the draft is of December 1681 and not undated.
Cipher was also seen on ff. 119r-v (images 00243, 00244), 123v (00252), 142v (00292) and 147r-v (00301, 00302). Not transcribed.

## Remaining gaps

- Drafts on ff. 119r-v, 123v, 142v and 147r-v - blocker: workable; the key is held, they need transcribing
- Clear Latin of f. 158v, transcribed only where it joins the cipher - blocker: workable
- "Z.T.E.G." (f. 120v) and the small sign on f. 154r - blocker: workable
- "Dehauclebhyen", "lattadol", "naun" (f. 120v), "uggefyumen" (f. 148r) - blocker: workable; slips or overwritten letters

## Transcription doubts

- "Dehau(g/c)lebhyen" (f. 120v) - read: c over g; checked: image, decode, transcription (second reader); counted as a hole
- "az" struck, "à" (f. 148r) - read: à, e Zellerfeld; checked: image, decode, transcription
- small sign above "manba" (f. 154r) - read: co (?); checked: image, decode, transcription; open
- "TabefGamf" (f. 148r) - read: one word, with a cancelled g; checked: image, decode, transcription

## Escalation

- [x] siblings: images 00208 to 00341 looked through at small size; the further drafts are listed above
- [x] clear-pages: f. 163v, with its Latin between the lines, gives the key
- [x] known-keys: the key of f. 163v
- [x] print: no reading found, see Prior work; Heinemann, Milde and the 1986 article not read through
- [x] key-rebuild: complete
- [x] retry: second reading

## Statistical validation (22 Dec 2026, at the write-up)

`docs/_validate.py` on the four drafts (`validation.tsv`, 1,121 letters, Latin model): **pass**. Reading -2.227; best random key -4.064; best key fitted to shuffled text -3.439.

## Tools

Claude Opus 5.6 agents run by Brice Dudout. First reader: AI agent. Second, blind reader: AI agent of the same model (see Second reading).

Run: `python3 decode.py key.tsv transcription.txt`
