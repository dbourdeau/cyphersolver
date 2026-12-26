# Het Utrechts Archief sweep (2026-12-24): HUA 215 (Port-Royal) inv. 3051

Run by Claude agents (Claude Sonnet 5.6) for Brice Dudout. A lead, not a reading.

## The item
Copies of letters to Sister Élisabeth-Agnès Le Féron, a nun of Port-Royal, given to Le Maistre de Sacy
(attribution not checked). The passages with cipher are of January to March 1665. Numbers stand for persons (the
copyist's note, p. 140). On p. 133 the writer states a small cipher: vowels a e i o u = 1 2 3 4 5, extra figures (read by us as covering 6-9) for e, and for a consonant
the letter before it in the alphabet (A for B, B for C). A few words in it follow on pp. 139-140. No long
enciphered letter was found.

**Correction after the second reading.** The first pass took the key from the machine text and missed a rule. On the
image of p. 133 the letter also drops K from the alphabet and writes a capital G for l, so that it is not confused
with 1 = a. Its two examples are "loi" = G43 and "anne" = 1mm followed by 6, 7, 8 or 9.

**Correction, 25 December 2026: addressee and dates.** The first version named Mère Angélique de Saint-Jean and gave
1664-66.
- *Addressee.* The heading on p. 114 reads, in the machine transcription, "Quarante-neuf lettres de M. de Sacy [...] à la
  Sr. Elisabeth Agnes (le Feron)"; pp. 133-140 belong to that numbered set (I to XLIX, pp. 114-147). On p. 133 the writer
  names "ma soeur Angelique" in the third person (seen on the image). Letters to Mère Angélique de Saint-Jean stand
  elsewhere in the volume (pp. 62-63, by the machine transcription). We have not seen the image of p. 114.
- *Dates.* A letter is headed by its number and its date on one line (images of pp. 133 and 140). So the letter with the
  recipe (XXXII) is of 5 January, that of p. 139 with the cipher words (XXXVII) of 12 March, and that of p. 140 (XXXIX) of
  27 March 1665. The machine transcription has "27. mars 1666". On the capture the last figure has the same shape as the 5
  of "11. Janvier 1665" (p. 133); the letters before and after are of 18 and 29 March 1665 and the numbers run on.

## What the key gives
Two copies of the words exist. The first was made with the key in mind. The second (`second_reading/blind_copy.md`)
was made from the images by another Claude agent (Claude Opus 5.6) and hashed before it opened the key or the first
copy; it knew only that Paris, Marie Claire and Theodore were expected. Key applied mechanically, G = l included:

| page | second copy (blind) | key gives | first copy gave | status |
|---|---|---|---|---|
| 140 | o1q3r | paris | paris | read, both copies |
| 140 | L1q37 | marie | marie | read, both copies |
| 140 | B?13q7 | c?aire | claire | sign after B is overwritten; blind choice q gives "craire". A G would give Claire: probable, not confirmed |
| 139 | S24c4g7 | teodohe | teodore | one sign differs (g for q); Theodore probable, not confirmed |
| 140 | C4g4s27 | dohotee | doro... | Dorothee needs the same change, g to q: sign read as q or 9 by one human reader (sign board, below): confirmed |
| 140 | Bg1L35Gf1qc | chamiulgard | cham...rd | Chamillard is a conjecture |
| 140 | imm7 | jnne | not listed | matches the writer's own example for "anne" if the first sign is 1: probable |
| 140 | f2qsg(6/5)c8 | gerthede | not listed | Gertrude needs 5 (a listed doubt) and g to q: conjecture |
| 139 | Bimc3cq | cjndidr | same | Candide needs i to 1 and q to 9: conjecture |
| 139 | G1g13q7 | lahaire | not a word | unread; "La Haire" is not identified |
| 139 | etl4msq | fumontr | not listed | unread; "et" may be plain text |
| 140 | L31t37 | miauie | not a word | unread |

In this hand the letters q and g and the figure 9 are close, and so are i and 1. Most of the differences come from that.

## The test, and its limit
Same script, text model, 200 random keys and shifts for each copy. A pass is a score above all 200 random keys.
- First copy: -3.580; best random key -3.714; best other shift -4.072. Pass, but the copy was not blind.
- Raw machine transcription: -4.765; 72 of 200 random keys do as well. **Fail.**
- **Second copy, blind, all 12 words: -3.547; best random key -3.955; best other shift -4.212. Pass (0 of 200).**
  With G = l: -3.497 against -3.994, 0 of 200.

So the key of p. 133 is confirmed on a blind copy. The individual names are not all confirmed: only Paris and Marie
come out unchanged from both copies. The second copy was blind but its protocol was not: it was written after the key had been opened
(`second_reading/PREREG2.md`, hashes in `FREEZE2.sha256`, output in `RESULT2.txt`).

## Sign board (25 December 2026)
The contributor judged the doubtful signs by shape, under a rule hashed before the board was built, with 7 unannounced
controls (6 right, the threshold). Details and limits: [`sign_board/RESULT.md`](sign_board/RESULT.md).
- p. 140, C4?4s27: read as q (or 9, one shape in this hand). **Dorothee moves from conjecture to confirmed by a human
  reading of that sign.**
- Theodore (G seen), Gertrude (G and 5 seen), Claire (overwritten sign illegible) and Candide (i seen) keep their
  earlier status. The one control error was a g read as G, so g and G are not safely separated at this size.
- No key value changes. The passage remains a lead.

## Search and prior work
No earlier reading found in this repository (files, issues and pull requests searched on 24 Dec 2026), nor in three
web searches by the first pass. **Not seen:** G. Delassault (ed.), *Choix de lettres inédites de Louis-Isaac Le Maistre de Sacy
(1650-1683)* (Paris, Nizet, 1959), the first place to look. Andrew Beling reports (PR #3676, 25 Dec 2026) from the search extracts of the Internet Archive that it prints the letter with the key and names Passart, Perdreau and Chamillard in the notes; the pages themselves are not seen; Sacy, *Lettres chrétiennes et spirituelles* (1690), the editions of the
letters of Angélique de Saint-Jean and of Arnauld, and the work of the Société des Amis de Port-Royal. Specialists
may well know these letters and names.

## Access
Page text: the public API of openarchieven.nl (HUA 215 inv. 3051, document 5588393). Images: viewed by the first
pass in the Transkribus viewer of Het Utrechts Archief; none is stored or reproduced here. To rerun, save the page
texts in one file with a line `=== p. N ===` before each page and give it to `measure.py` from this folder (the
file we used is not committed; its SHA-256 is in `FREEZE.sha256`).

## Left
Settle g, q and 9 (and i, 1) on full-size images, above all the overwritten sign after B on p. 140; compare with the printed editions; build the table number -> person
(12 and 13 appear to be the Archbishop of Paris and M. Chamillard from pp. 140-141).
