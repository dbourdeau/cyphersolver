# saalfeld1531: the cipher leaf in the Saalfeld papers (catalogue 10696)

Status: read; key recovered from ciphertext-only (25 Dec 2026). 258 of 271 words (0.952). The other thirteen are two signs for persons and eleven words with a doubtful or wrong letter. Contributed by Jacob Houtrouw with Claude Opus 5.6 (issue #3693, CC BY 4.0).

## The leaf

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv Landgraf Philipps) Nr. 282, f. 36r-36v, online: digitalisate-he.arcinsys.de/hstam/3/282/, scans 0034 (right page) and 0035 (left page). The archive's record asks "(November 1539?) ... (ob hierher gehörig?)".

- F. 36r: a model of a letter that {A} is to write in his own hand to Duke Wilhelm, his brother-in-law, to make peace.
- F. 36v: notes. The Grand Master and Grand Chancellor of France gave Accursius Grineus an answer on 16 November; a day at Munich or Toul on Quasimodogeniti Sunday; Guelders; naming a day to take the field.

## Date and persons (contributor)

- The day at Lübeck opened on 1 January 1532 and Grineus had been sent to France about it (Stumpf 1816, pp. 62-63, 82-85), so the 16 November is that of 1531. A Bavarian letter of about March 1532 names the meeting at Munich on Quasimodo Sunday, 7 April, or at "Dola in Lutering" (Muffat 1857, no. 67). So the leaf belongs to the winter of 1531-32, not to 1539.
- {A} is probably Duke Ulrich of Württemberg and the writer probably the Bavarian chancellor Leonhard von Eck. Neither is proved; the hand was not compared.
- These books were not opened in the review.

## The key

`key.tsv`: 24 letter signs and two for persons. It was made by annealing from f. 36r alone (24 of 24 starts ended on the same key; ss valued by reading) and read f. 36v unchanged. k and q stand only on f. 36v and got their values there. The solver is not in the repository; its figures are as reported. It is not the key of `../eck1532` or `../eck1533`.

## Earlier reading

There is faint pencil on the leaf over the header, the first line and the openings of the blocks of f. 36v, so somebody at the archive had read part of it. The contributor noticed a few of these words before the run and says that none went into the solver.

## Checks

- `python decode.py --check`: the key applied again to all 54 lines gives the text of the issue.
- Not checked in the review: the signs against the scans.

## Transcription doubts

Two readings by the same model agree in 719 of 728 signs (f. 36r) and 603 of 606 (f. 36v). "Contributor" = the contributor's AI model on enlarged images; the project has not opened the scans. The first eleven words are holes in the count.

- f. 36r (H2) - read: *mit*; checked: image (contributor), decode; the first sign is u by shape
- f. 36r (L05) - read: *nit*; checked: image (contributor), decode; the last two signs are hard to tell and seem swapped
- f. 36r (L12, L20, L23) - read: *unser*, *solchs*, *andern*; checked: image (contributor), decode; a badly made s, a badly made o, a blotted last sign after a blot and a dash
- f. 36v (A1, B5) - read: *granmeister*, *edelman*; checked: image (contributor), decode; one e looks like the z sign
- f. 36v (B4, D4, E1) - read: *het*, *aus*, *tag*; checked: image (contributor), decode; corrected by the writer, smudged, under a stain
- f. 36v (D5) - read: *gewert*; checked: image (contributor), decode; the last sign is c by shape, the sense comes from the words before it
- f. 36v (D2-D3) - read: *durch*; checked: image (contributor), decode; begun at the line end and written again in full
- f. 36v (B7), struck out - read: *het*; checked: image (contributor), decode; not part of the text
- f. 36v (B12) - read: *greigs*, for Kriegs; checked: image (contributor), decode; as written

## Remaining gaps

- The person signs {A} and {B} - blocker: open-codes; one occurrence each, no key sheet with this alphabet found.

## Escalation

- [x] siblings: Nr. 282 has no other cipher leaf in its 35 scans; Nr. 1449 looked at for a clear copy (contributor).
- [x] clear-pages: no clear copy found; pencil on the leaf noted.
- [x] known-keys: the key sheets of 17 December 1530 (Nr. 1448) and February 1532 (Nr. 1450) do not fit.
- [x] print: Stumpf, Sattler, Heyd, Lanz, Muffat, Wille, Strassburg II, Winckelmann searched by the contributor; not printed there.
- [x] key-rebuild: done from f. 36r.
- [x] retry: doubtful signs looked at again on enlargements (contributor).
