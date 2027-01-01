# The Le Tellier-Colbert Cipher 1A (1650): BnF Baluze 331, f. 100r

Status: read in part, open avenues (154 of 182 cipher words, 84.6%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Jacob Houtrouw (TheLightningCount), with Claude (issue #3760, CC BY 4.0). Images: Bibliothèque nationale de France, Gallica btv1b10721731w, view 152 (f. 100r) and view 60 (f. 38r).

## Prior work

Satoshi Tomokiyo (Cryptiana, "Ciphers Early in the Reign of Louis XIV", Le Tellier-Colbert Cipher 1A) rebuilt this key from f. 38 and f. 100, printed the table, and gave the opening of f. 100 and a paraphrase of part of its first paragraph. This folder adds the whole page, the second paragraph, and the difference between V (the Cardinal) and V_ (Le Tellier).

This is not the key of `colbert1650` (Tomokiyo's Cipher 1): there the syllables stand on other numbers.

## The page

One page, 33 lines, French, cipher mixed with clear words, no date, address or signature. The date (end of July or start of August 1650), the sender's side and the addressee are inferred from the content and from Colbert's and Mazarin's printed letters of August 1650.

## Checks

- `python replay.py` applies `key.tsv` and gives the contributor's 33 lines.
- Values compared with Tomokiyo's table: the same wherever both give a syllable. His table was built partly from this page, so it does not prove the values found once.
- Lines 1 to 3 compared with the image by the review: the signs agree.
- No sealed test: the key comes from the gloss on f. 38r.

## Transcription doubts

"Contributor" = the contributor's AI model on the enlarged image; no person has compared the signs with the scans.

- the name sign after "par" (line 5) - read: bW; checked: image (contributor), decode; closed bowl and long wavy bar, not the e-sign; no value, hole
- i (line 13, refusoit) - read: i; checked: image (contributor), decode; the sign stands only here, hole
- the third sign of quelque (line 16), two signs before "elle" (line 25), a capital (line 27) - read: cancelled; checked: image (contributor), decode; the words read without them
- the q-like sign before 300 (line 23) - read: q; checked: image (contributor), decode; it stands only here, hole
- the name signs of lines 24 and 26 - read: yy, bo; checked: image (contributor), decode; no value, holes
- the second figure of 300 (line 30, eslevee) - read: 0, rewritten; checked: image (contributor), decode; the word is whole
- c or s (line 21, celle[c]y) - read: c; checked: image (contributor), decode; one shape has both values in the gloss of f. 38r, hole

## Remaining gaps

- Ten words written with eight name signs (0_ twice, u, bW, y, F' twice, n, yy, bo) - blocker: no-key-material. 0_ is almost certainly the duchesse de Chevreuse (mother of the duc de Luynes); Tomokiyo guessed "Colbert?".
- Sixteen words with a sign value found in that word only: gouvernement, Touraine, Luynes (line 8), d'accompagner, refusoit, faveur, depuis, deux (twice), fois, blanche, que (line 23), qu'elle (line 24), aucune, officier, trompe - blocker: workable (more text in this key).
- celle[c]y and e[n]trast - blocker: open-codes (one shape for s and c; an n left out by the writer).

## Open avenues

- Le Tellier's cipher memoirs of 31 July and 1 August 1650, if the originals survive.
- Mazarin's letter to the superintendent of finance, 12 August 1650, for the sign y.

## Escalation

- [x] siblings: all 394 views of Baluze 331 looked at by the contributor; only f. 38r and f. 100r use this key.
- [x] clear-pages: f. 38r is glossed between the lines.
- [x] known-keys: Tomokiyo's table compared; `colbert1650` is another key.
- [x] print: Clément I and Chéruel III searched by the contributor; Cousin and Batiffol on Madame de Chevreuse not searched.
- [x] key-rebuild: done from f. 38r, 11 values added from f. 100r.
- [x] retry: three passes over the page.
