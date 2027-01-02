# psrriga1912: three drafts of the Socialist Revolutionary transport network, November 1911 to April 1912

Status: read in part; every gap is blocked (2 Jan 2027). Letter 14/К is read: 17 of 18 enciphered words (0.944). Letters № 6/1 and № 7/2, same hand and same key book, are decoded, not read. Method: key recovered based on adjacent plaintext.

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 262](https://hdl.handle.net/10622/ARCH01038.262) and [inv. 263](https://hdl.handle.net/10622/ARCH01038.263). The scans are linked, not copied: inv. 263, images [50](https://access.iisg.amsterdam/iiif/image/54F81EA3-4BDA-4844-8804-783769536C26/full/full/0/default.jpg) and [51](https://access.iisg.amsterdam/iiif/image/1AA88755-63F4-4744-8B37-985DA3D34377/full/full/0/default.jpg).

| letter | images | key page | fractions | words | sure | probable | state |
|---|---|---|---|---|---|---|---|
| 14/К, 26 April [1912] | 263/50-51 | 26 | 89 | 18 | 17 | 0 | read |
| № 6/1, 15 November [1911] | 262/10-13 | 15 | 409 | 86 | 31 (0.360) | 26 | decoded, not read |
| № 7/2, 20 November [1911] | 262/6-7 | 20 | 272 | 52 | 22 (0.423) | 6 | decoded, not read |

The word totals of № 6/1 and № 7/2 are estimates: the sheets have no word division, and unread stretches are counted at 5.5 fractions per word. № 7/2 is over 40% by count but is held a state lower: only 4 of its 22 sure words stand on printed lines that did not have to be moved (see Checks).

[Transcription](transcription.txt) · [key](key.tsv) · [printed lines](lines.tsv) · [the writer's own letters](period_letters.txt) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [look-up and checks](decode.py) · [replay](replay.py)

Page: https://cyphersolver.com/psrriga1912.html. People are given by initials on the page and in the reading. `decryption_shown.txt`, which the page shows, is `decryption.txt` with the letters of names as ■ (`replay.py --masked`); the key output, the word tables and `period_letters.txt` keep them, because the checks need them.

## What they say

**14/К.** The writer, probably abroad, tells someone in Russia to go to Riga in two weeks, where something will be laid by; the addresses are as before. In the last month three poods (49 kg) were delivered to Kiev and St Petersburg. By other routes some gets through to Baku and Odessa. D. is back. The letter never says what weighed three poods. Party literature is likely from the file it lies in, but that is an inference.

The answer lies in the same file, in clear (images [110](https://access.iisg.amsterdam/iiif/image/598FF1BC-5EFA-4E12-B2D1-8F56B5914787/full/full/0/default.jpg) and 111, 3 May): she has had "both your letters, of 26 and 7", cannot use the offer herself and will pass it to a friend. It does not name Riga. The year 1912 comes from receipt marks on letters beside it in the file.

**№ 6/1** gives an address (Stolbovaya 99, flat 7, ask for M.), says the password is unchanged, and sets one-word telegrams as answers. **№ 7/2** speaks of something from Riga handed in as luggage, a receipt sent by post, Kharkov, and an address in Moscow. Stolbovaya is probably Stabu iela in Riga; the read part of the letter does not name the town.

## Cipher and key

A book cipher: line/letter on one page. The page is the day of the month. Every letter counts, final hard signs too; spaces, points and figures do not. The writer puts и for й, mixes е and ѣ, and mostly leaves out the final hard sign.

1. Letter "13/К" of 26 March (inv. 263, image 117), in the same hand, has the writer's own letters over its numbers. A slip (images 119-120) has numbers only, but the address on it stands in clear in the same letter. Both use page 26, like 14/К. They give 61 of the 89 letters of 14/К (at 1/3 the writer has ѣ where the page has е; the key has the printed letter).
2. The other 28 letters (25 different fractions) were filled in from the sense and written down.
3. Put back in their lines, the letters gave pieces of printed text about the carriage of dogs by rail. The page was then found in the Ministry of Communications' timetable, «Оффиціальный указатель желѣзнодорожныхъ, пароходныхъ и другихъ пассажирскихъ сообщеній», section "Rules for passengers", [issue 15, winter 1901-02](https://archive.org/details/ukazatelzheleznodorozhnyhparohodnyhiin75).
4. The same section gives № 6/1 (page 15, hiring whole carriages) and № 7/2 (page 20, breaking a journey).

The writer had a later edition, about winter 1911-12, which was not found. In the 1901-02 issue the three pages are numbered 11, 16 and 21, and some printed lines begin elsewhere. `lines.tsv` says for each line whether it begins as in 1901 or was moved:

- page 26: 19 of the 28 lines listed begin as in 1901; the others were placed by the writer's own letters (`period_letters.txt`);
- page 15: 12 of 14 begin as in 1901;
- page 20: 8 of 19 begin as in 1901. The other 11 were moved to make the text read.

`key.tsv` gives the source of each value: the writer's letter, the slip, letters inked on the sheets of № 6/1, print, print on a moved line, or context only.

## Checks

- `python decode.py --check`: the decryption is the same; every value marked as print is on its printed line; every value marked as the writer's letter is in `period_letters.txt`; the words are counted again.
- Guessed before, printed after: with the lines placed by the writer's letters alone, 22 of the 25 guessed fractions fall on lines that have one possible place, and all 22 agree with print. The other 3 also fit. On 300 random passages from other pages of the rules the same test gives 11%, and never more than 4 agreeing letters.
- Control for free line breaks: with the start of the page and all line breaks left free, the dog page matches 125 of the 126 known fractions of page 26 (four slips of the writer corrected; 121 as he wrote them). The best place elsewhere in the same 1901 volume (975,000 letters) gives 61, two other railway guides 58 and 57, and the dog page with the key letters shuffled at most 54 in 200 trials.
- № 6/1: letters inked on the sheets in the period («…ли ѣдет немедля», «получил», «не поѣдет») fall eight times on lines that begin as in 1901, and all eight agree. These letters had been seen before the page was placed, so this is not a blind test.
- № 7/2: if every line may shift freely, other orders of the lines score as well as the true one. So only the long words and the unmoved lines support this letter.
- `python control.py` (numpy, about ten seconds) repeats both controls on [the dog page](page26_1901.txt) and on [other pages of the same rules](rules_1901.txt); give it the machine-read text of the whole volume for the first one. Not in the folder: the two other railway guides and the test of № 7/2.
- **Not checked:** no person has compared the figures with the scans or gone over the reading, and no historian or archivist has seen it. All of it was done by Claude and helper agents of the same model, directed by the contributor.

## Prior art

Searched on 1 and 2 January 2027: the IISG inventory (the files are described as "a few in code", no word on this letter), this repository (inv. 262 and 263, the names and places), and the web by shelfmark, address, names and route. No earlier solution was found. Printed collections on the Socialist Revolutionaries were not gone through. The sheets of 14/К carry no decipherment.

Neighbours here with other keys: `../psrodessa1912` (inv. 261), `../psrtransport1911` (inv. 257 and 179), `../psrletter1908` (inv. 160).

## Transcription doubts

- All 89 fractions of 14/К (263/50-51) - read: as in `transcription.txt`; checked: image, decode, transcription; two helper copies of the same model agree in all 89.
- Day of the month on 14/К (263/50) - read: 26, written over another figure; checked: image, decode; the key page is 26 and the answer names a letter "of 26".
- 12/1 in *Д.* (263/51.1) - read: 12/1 (п); checked: image, decode, transcription; р would be 12/2, so the slip is probably the writer's.
- 34/5 in № 6/1 (262/11.10) - read: 34/5, blotted; checked: image, decode; the inked letter over it is ѣ, while 34/5 is п elsewhere. It stays a hole.
- 29/7 in № 6/1 (262/11.12) - read: 29/7; checked: image, decode; the inked letters and the print both give и.
- 35/2 in № 6/1 (262/11.12) - read: 35/2, written over 33/2; checked: image, decode; gives л in *получил*.
- № 6/1 and № 7/2, all other fractions - read: one copy, gone over once against the scans; checked: image, decode where a line is known; no independent copy.

## Remaining gaps

- *Д.* in 14/К - blocker: no-key-material; the writer set 12/1 (п) for 12/2 (р) in the surname, and nothing else names the person.
- № 6/1, 55 words, 23 of them without any reading - blocker: no-key-material; on page 15, lines 1 to 10, 12 to 17 and 31 to 39 could not be matched with the 1901 text.
- № 7/2, 30 words, 19 of them without any reading - blocker: no-key-material; on page 20, lines 20 to 39 could not be matched with the 1901 text.
- № 8/3, 9, 11/ж and 12/ж (inv. 262, 598 fractions, pages 24, 13, 6 and 8), copied once in `unread_letters.txt` - blocker: no-key-material; no page of the 1901-02 rules fits them.

All four need the issue of about winter 1911-12. archive.org has issue 15 only, and a 1916 issue found online no longer has the long rules. The catalogues of the Russian libraries refuse programs and were not searched; a person with a browser could look for «Официальный указатель», winter 1911-12.

## Escalation

- [x] siblings: inv. 262, 264, 179 and 168 searched for another letter of a 26th; one found (inv. 264, images 124-125), another hand, another key.
- [x] clear-pages: letter 13/К, the slip, the inked letters and the answer of 3 May used.
- [x] known-keys: the key books of the neighbours are other books.
- [x] print: the key page found in the 1901-02 issue; the names looked up in the Riga address books of 1911 to 1913 and the Moscow ones of 1911 and 1912, none confirmed.
- [x] key-rebuild: page 26 complete for 14/К; on pages 15 and 20 a program that fills the open lines gives a different text each run, so its output is not used.
- [x] retry: the four unread letters run against every page of the 1901-02 rules; no page stands out.
