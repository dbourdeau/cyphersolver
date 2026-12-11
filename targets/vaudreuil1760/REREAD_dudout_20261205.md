# vaudreuil1760: disputed figures re-read by a person (Brice Dudout, Claude Opus 5.5, 5 Dec 2026)

Where `transcription.txt` (cat. 1391) and `cat1388-1390/transcription.txt` disagree with our own transcriptions
(`cat13xx/dudout/transcription_13xx.txt`, and our unpublished transcription of 1391) on a figure, a person now chose the
digit on the LAC images. This is post hoc: it corrects transcribed figures and restores no measurement.

## How the figures were read
- 121 places where the two transcriptions differ were listed by aligning the two sets of figures. 48 could be asked as
  a question about a single digit, plus 4 hidden controls. The other ~69 are groups cut by the binding or differences
  of alignment, and are not tested here.
- Three plates (VA, VB, VC; 18, 18 and 16 questions). Each question showed one digit boxed in its line. The choices were
  two digit shapes taken from sure groups of the same hand and page, plus "none" and "?". The reader did not see the
  table, the word at stake, or whose reading was whose.
- Reader: Brice Dudout, one pass. He is not independent of the project, but he saw only shapes.
- Hidden controls: 4 questions whose value was already known to us (VA 3 = 509, VB 6 = 586, VC 2 = 227, VC 4 = 397).
  - Three were answered right on the ticked shape.
  - On VC 4 he ticked the shape shown as "3" but wrote "397" beside it. We take the written value; counted strictly on
    the ticked box, that control is wrong (3 of 4).
- Two questions were answered "?" (VC 8 and VC 14). For those two only, a local image analysis was made:
  - the other side of the leaf, mirrored and registered, to separate show-through from recto ink;
  - template correlation against sure digits of the same page, checked by leave-one-out on that page (17/17 for 3 vs 0
    on f.151v, 23/24 for 5 vs 3 on f.148v).
  - Then a Fable (API) reading, independent, not reviewed by a person. It was not strictly blind, as the context was
    in the same message. It gave the same answer for both.
- Row by row: `reread_dudout_20261205.tsv` (plate, question, place in both transcriptions, both values, digit asked,
  the two shapes offered, the answer, which transcription it supports).

## Result: 48 places, 8 for transcription.txt, 40 for ours

### Where transcription.txt was right (8): our transcriptions change
| letter | place (transcription.txt) | ours before → now | effect on our reading |
|---|---|---|---|
| 1388 | f57v l22 g2 | 420 → **423** (f) | "la principale et plus essencielle clef des pays d'en haut" (we had "clé du fleuve") |
| 1388 | f65r l13 g8 | (missing) → **12** (par) | "je pré-par-e toutes choses": we had dropped the group |
| 1388 | f62r l21 g7 | 213 → **243** (it) | "il m'ait entièrement rédu-it ; mon opiniâtreté…" (our "Vu mon" goes) |
| 1389 | f68v l3 g6 | [?] → **531** (plan) | "du précis du plan de mes opérations": the group is legible |
| 1389 | f71v l2 g4 | {441} → **141** (ob) | the figure is 141; "bien {loin}" stays a sense reading in both texts |
| 1390 | f76r l13 g3 | {309} → **389** (m) | the figure is 389; "{seront}" stays a sense reading, as "[se]ront" in reading.md |
| 1390 | f76r l18 g6 | {498} → **488** (Iroquois) | the encipherer wrote "Iroquois"; "d'{elle}-même" stays a sense reading, as in reading.md |
| 1391 | f148v l7-8 | 557 → **537** (toujours) | "elle a ‹…› toujours vis-à-vis d'elle ‹…› cet officier" (we had "[un] vaisseau"). Image: 3 vs 5 = 0.82 vs 0.31; faint verso strokes run just above the group and can fake the flag of a 5 |

On the last one, the "3" that transcription.txt has before 537, at the binding (f148v l7 g11), is not established: the
mark is recto ink cut by the binding and matches no digit well (best 4, 0.28/0.37; 3, 0.19/0.28).

In 141, 389 and 488 the written figure is the one in transcription.txt, but it does not give the expected word. These
look like slips of the encipherer, so the word stays a sense reading on both sides.

Applied in this PR to our own files only (`cat1388-1390/dudout/`): transcription, decryption, reading and translation.
Also applied there, because the plates' hidden controls confirmed them: 509 (provision, "approvisionement") at f60v l5
and 586 (artillerie) at f63v l9 of cat. 1388. Those two values are in neither transcription as committed (both had 309
and 686). Braces are removed where a person read the digit: {51}, {235}, {255} in 1388 and {354} in 1390.
Our 1391 transcription is not in the repository. Its two changes (227 at f148v l1, 397 at f151v l12) were already in
transcription.txt.

### Where transcription.txt should probably change (40): proposed as a patch (6 Dec 2026: 39 applied, VC 8 / f151v l19 held back)
`reread_dudout_20261205.patch` changes 40 groups in the four `transcription.txt` files (41 tokens: the pair "65 1"
becomes one group). Nothing else in those files is touched. To apply it: `cd targets/vaudreuil1760 && git apply
reread_dudout_20261205.patch`. "A n" = plate VA question n.

cat. 1388 (26)
- f54r l5 g1: 13 (at), not 15 (A 9)
- f54r l7 g2: 133 (oit), not 135 (A 12)
- f55v l1 g2: 508 (question), not 608 (A 15)
- f56v l4 g1: 589 (frontière), not 389 (A 1)
- f57r l5 g2: 394 (entre), not 594 (A 10)
- f57v l3 g4: 506 (main), not 306 (A 13)
- f58r l1 g4: 405 (arrangement), not 403 (représaille) (A 14; the reader added "I read 405 for the whole number")
- f58r l5 g7 and f61r l8 g2: 541 (doi), not 341 (A 16, B 18)
- f58r l21 g2: 51 (t, "mettre des bornes"), not 84 (A 11). The reader noted a reversed "5" just before the figure,
  probably ink from the other side of the leaf seen through the paper, or a hole. This may be where the "84" comes from.
  Not checked by the verso registration used on ff.148v and 151v; a lead only.
- f58v l21 g4: 235 (s, "démarches"), not 285 (A 18)
- f59r l24 g1 and f62r l7 g5: 512 (dans), not 312 (Québec) (A 5, B 15)
- f59v l13 g3: 658 (été), not 638 (A 4)
- f59v l20 g1 and f63v l20 g4: 254 (nu), not 234 (A 7, B 2)
- f60r l1 g4, f62r l2 g5, f62v l17 g4, f64r l3 g5, f64r l4 g4, f65v l1 g3: 255 (mo), not 235 (A 2; B 10, 7, 13, 14, 16)
- f60r l14 g4 and f60r l6 g3: 572 (eux), not 672 and 372 (A 6, A 17)
- f63r l5 g3: 55 (Colonie), not "65 1" (B 1; the question was on the first digit)
- f63v l4 g5: 511 (très), not 311 (B 9)

cat. 1389 (5)
- f68r l7 g4 and f71v l11 g6: 255 (mo), not 235 (C 15, C 11)
- f68v l1 g7: 685 (po), not 683 (C 1)
- f69r l1 g1: 254 (nu), not 234 (C 9)
- f70v l15 g1: 451 (voye), not 431 (C 16)

cat. 1390 (3)
- f75v l7 g2: 354 (vous), not 351 (B 5)
- f75v l8 g3: 405 (arrangement), not 403 (représaille): "de vous prévenir de cet arrangement" (B 8)
- f75v l20 g5: 523 (risque), not 323: "les risques sont trop grands" (reading.md has [?] [?] there) (B 3)

cat. 1391 (6)
- f147r l15 g3, f148r l19 g1, f152r l10 g4: 104 (son), not 404 (C 13, C 3, C 5)
- f151v l6 g1: 19 (denrée), not 49 (C 12)
- f152r l13 g1: 194 (roit), not 494 (C 6). Then "me me t t / roit" would read "me mett-roit" as written. reading.md
  has "me mett[roit]", marked as supplied on 14 Nov 2026.
- f151v l19 g11: 353 (su), not 350 (C 8, answered "?"). Image: the third digit is open on the left at every threshold;
  template score 3 vs 0 = 0.78 vs 0.48; no verso ink on the group. The Fable (API) reading agrees (medium confidence).
  "pour la conserver, je vous su[pplie]". The fragment at the binding after it ("5~") stays undecided, perhaps the start
  of a cut group beginning with 5; the patch leaves it as it is.

`reading.md`, `gaps.json`, `profile.json` and the read measures are not changed. Where a figure changes a word in
reading.md (for example 523, 194, 353), that is left to the maintainer.

## Not done
- The ~69 differences at the binding or of alignment (listed in our working notes, not tested).
- No image is included; the plates and crops stay private (LAC images of ANOM originals).
