# Ethiopic manuscripts: hidden writing, a deeper search (29 Dec 2026)

Follows `sweep_2026-12-27_ethiopic_numerals` and the first-leaf pass over the BnF books (28 Dec 2026). One session, model claude-opus-5-6.
In Ethiopian books hidden text is nearly always in ordinary letters, so the pages have to be read; odd signs are mostly charm signs.

## Methods known

| Method | Source |
|---|---|
| *täwlaṭ*, letters change places in pairs: h-ʾ, l-m, s-ṣ, r-n, q-g, b-f, t-d, k-w, y-z, ṭ-p̣ | C. Conti Rossini, *Rendiconti Lincei* 1927, pp. 524-528 (d'Abbadie 96); G. M. Kebede, *Ethiopian Abənnät Manuscripts* (diss. Hamburg 2017), table 14 |
| *azawər*, the letters of a word in another order or backwards | Kebede 2017 |
| whole words or lines backwards | IV Ef. 40; d'Abbadie 59; Princeton 56 |
| numerals for letters | `sweep_2026-12-27_ethiopic_numerals` |
| two phrases interleaved, one in black and one in red | Cambridge Or. 1885 f. 91v (below) |

## What came out

| Item | Result |
|---|---|
| St Petersburg, IV Ef. 40 | words printed in 1901 as meaningless sounds: spelled backwards; read in full. `targets/ivef40` |
| Paris, d'Abbadie 96 | our page said the rule was unknown in print; Kebede 2017 has it, and Conti Rossini printed this very leaf and its key in 1927. Corrected. `targets/abbadie96` |
| Princeton Ethiopic 56, f. 22r-v | a communion chant written backwards round a table of crosses; read in part, 74 of 103 signs (30 Dec 2026). `targets/princeton56`, [write-up](https://cyphersolver.com/princeton56.html) |
| Cambridge Or. 1885, f. 91v, head margin | letters in turn black and red: black ቃል ሥጋ ኮነ, "the Word became flesh" (John 1:14), red the same words turned about, "flesh became the Word". One letter is damaged. Solved on the page; no target made. |

## Dates

| Item | Date | Rests on |
|---|---|---|
| IV Ef. 40 | probably 17th century; before 1894 | written for the owner named in the main text; the book's hand (Turaev) |
| d'Abbadie 96 | between the 16th century and 1848 | the book; d'Abbadie's purchase |
| d'Abbadie 59 | between the 15th century and 1859 | the book (Chaîne); d'Abbadie's catalogue |
| Princeton 56 | 1800-1830 | the library's estimate |
| Cambridge Or. 1885 | 19th century; before 26 Feb 1907 | Ullendorff and Wright 1961; gift of C. H. Armbruster; the margin line may be later than the book |

## Searched

1. **By program:** the open Beta maṣāḥǝft data (GitHub, about 20,700 records): some 25 common names and formulas looked for backwards and by the letter exchange. One hit, IV Ef. 40. Only a minority of the records carry text, so a clean result says little about the rest.
2. **Page by page, by a model reader** (`reader_brief.md`), at about 800 px a page:

| Book | Seen | Hidden writing |
|---|---|---|
| BnF end leaves, 12 books (88 sheets) | 87 of 88 sheets | none |
| BnF end leaves, 8 more books (Éth. 170, 205, 211, 320, 342, 350, 351, 362) | 52 of 52 sheets, many blank or boards | none; Éth. 362 f. 91 has strange words that the text itself calls Hebrew |
| Princeton Ethiopic 56 | whole but image 70 | f. 22r-v |
| Princeton Ethiopic 60 | whole | none (Arabic suras in Ethiopic letters) |
| Princeton Ethiopic 66 | whole, the last pages at reduced size | none; p. 159 writes out the numeral values of the letters, for divination |
| Princeton Ethiopic 42 | all 128 sheets, p. 3 mostly illegible | none; not understood: four large words on pp. 23-24, the end of a love charm on p. 236, a heading on p. 238 |
| Cambridge Or. 1885 | whole | f. 91v; unread letter-like lines on ff. 42v and 92v |
| Hamburg Or. 413 | whole but pages 25 and 31 | none |
| BnF end leaves, 21 more books (d'Abbadie 6, 9, 13, 16, 18, 20, 21, 22, 24, 28, 29, 30, 31, 35, 39; Éth. 371, 374, 435, 616, 623, 677) | 138 of 138 sheets | none; d'Abbadie 22, view 446, about eight faint letters not read |
| Hamburg Or. 403 | all 205 sheets; the main text read quickly | none; a letter square on the name Hananiah, f. 73r |

A short word inside a full page can be missed at this size. No person who reads Ge'ez has checked any of it.

3. **In print:** Turaev 1899 and 1901, Platonov 1996, Kebede 2017 (the parts on hidden writing).

## Seen and not read

- Kebede 2017, pp. 230-231, a recipe from his manuscript J, f. 83vb: he solved eleven words and says the rest is not easy. Not taken further here.
- Cambridge Or. 1885 f. 42v (three lines after a prayer against lightning) and f. 92v (seven lines in a spell against zar): letter-like signs; no sense either way; may be charm signs.
- Princeton 56 f. 8v: about 25 joined signs among charm signs.
- Princeton 66 pp. 77-80: recipe words cut to first letters ("write in red ink on paper"); shorthand, not concealment.

- Letter squares on the name Hananiah (አናንያ), one of the three youths in the furnace: the last row is the first backwards. Princeton 66 p. 59 (አናኒያ / ናሠቀኒ / ናቀሠና / ያናኒአ), Hamburg Or. 403 f. 73r (አናንያ / ናሠቀን / ቀንሠና / ያንናአ); EMIP 274 has one too, by its catalogue. A charm of the SATOR kind, not a message.
- Hamburg Or. 403, front board: a purple note whose last two lines give no sense; f. 189v, a line of about ten crude letters. Probably pen trials.

## Named in catalogues, not seen

EMIP 5 (prayer "written backward", in `candidates.json`); EMIP 274 (letter charts); EMIP 2107 ("undeciphered" lists of names); GT001 (cryptographic colophon, edited by Bausi 2022; seen 29 Dec in `sweep_2026-12-29_ethiopic_wide`, solved by Bausi); EAP 823-1-1-11 and -13 (scrolls).
Already explained by their cataloguers: ESmm004 f. 94v (a scribe's name, letters reversed), EMML 4345 f. 140b (an owner's name from right to left), NLA 23 p. 130 (owner's name in cipher; not located on the film).

## Access

- betamasaheft.eu forbids robots; the GitHub copy of the data is open.
- `openapi.bnf.fr`: 2 s between requests, Retry-After honoured; one book refused with a 403 and was skipped (`btv1b100931070`). 429 answers are common while another job uses the host.
- Open by script: cudl.lib.cam.ac.uk, iiif.sub.uni-hamburg.de.
- **Not to be used by script again:** figgy.princeton.edu. Its robots.txt bars all robots (read 29 Dec 2026, after the Princeton books had been fetched by script); `research/COVERAGE.md` already said so. vhmml.org bars ClaudeBot.
