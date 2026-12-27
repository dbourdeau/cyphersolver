# Louise Colet, Poésies, Paris 1842: the publisher's riddle

Status: read. The one word in cipher, eleven letters, is read.
Key state: recovered. The book is the key.

Catalogue 12206. Solved by Tarruck Wheeler with Claude Opus 5.6 (issue #3579, 24 Dec 2026, 17:10 UTC). The second reader of the catalogue entry had suggested on 23 December that the figures are page numbers.

*Œuvre de Mme Louise Colet, née Révoil, 1re partie, Poésies* (Paris, Lacrampe, 1842, 25 copies). Copy of the Bibliothèque nationale de France, [Gallica, view 551](https://gallica.bnf.fr/ark:/12148/bpt6k54037484/f551.item).

## What it says

QUESNEVILLE, the name of the man who paid for the edition and kept himself hidden. On p. 535 he answers the author's question in verse: his name is written in this book, and its meaning is hidden among her verses.

## The key

Each figure is a page of the same book. At the foot of that page the printer set one small capital, mostly after the number of the gathering. The second line of figures gives the order of the letters; the first line has the same eleven pages in rising order. `key.tsv` lists page, letter and Gallica view.

**Three figures miss their page.** The S is on p. 529, the figure is 530, the back of the same leaf. The N is on p. 153, the figure is 160, the last page of the same gathering. The last E is on p. 283, the figure is 285; both pages belong to the same gathering. The contributor saw no letter on pp. 530 and 160. Jacob Houtrouw found the third (issue #3824): Gallica's view 294 is p. 283, because the next view is p. 284. The 3 of this type is easily read as a 5. The review of 25 December 2026 saw the two page heads.

In review the figures and all eleven letters were seen on Gallica's images. We tested the division by program: it is the only way to cut line 1 into rising page numbers up to 535, and line 2 then divides into the same eleven. The reprint of 1919 has three changes that hide this.

## Count

`python decode.py --check` reproduces `decryption.txt`: *quesneville*, 11 of 11 letters.

## Transcription doubts

- None. The figures are clear in print.

## Who read it before

The name was known, the way the figures give it was not. In 1919 *L'Intermédiaire des chercheurs et curieux* (vol. 79, [cols. 224-225](https://archive.org/details/lintermediairedeschercheursetcu79/page/n122/mode/1up)) printed the figures as never deciphered. A later note ([col. 459](https://archive.org/details/lintermediairedeschercheursetcu79/page/n239/mode/1up)) named Dr Quesneville and quoted his letter of 1842: the figures only give the name. No explanation of the figures was found. Not checked: older notes in the same journal (vols. XVI, XVIII, XIX).

## Remaining gaps

- None.

## Escalation

- Not needed.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3579. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.
