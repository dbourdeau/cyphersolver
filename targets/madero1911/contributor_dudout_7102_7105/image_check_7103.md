# 7103: letters checked on the image (14 Dec 2026)

Asked in PR #1654 (10 Dec): "the faulty pairs of 7103 checked on the image".
Brice Dudout read 13 target letters on his screen capture of https://repositorio.unam.mx/contenidos/3240 (sheet 1), in a blind
form: one letter boxed per question, options were letter shapes from the clear typing of the same telegram, no decoding
shown. Two control questions (known letters) were answered right (2 of 2). The image is not redistributed (CC BY-NC-ND 4.0).

| Place (image line) | Before (arbitrated) | Seen on the image | Pair with v22 |
|---|---|---|---|
| L2 t?hl (passes differ) | ? (A o, B c) | o | to = e (ejecutivo), now valid |
| L4 yo?d (passes differ) | ? (A c, B o) | o | od, still faulty (cd = s would give tres) |
| L4 togn | gn | gm | gm = x (expedirase), now valid |
| L4 hehnte | hn | hm | hm = u (minimun), now valid |
| L5 tlycp | yc | yo | yo = e (legal), now valid |
| L5 qrel | el | ol | ol, still faulty (cl/tl/yl = l) |
| L7 pcab | pc | po | po = d (diciembre), now valid |
| L7 potcg | tc | to | to = e (declaracion), now valid |
| L7 cgrel | el | cl | cl = n (declaracion), now valid |
| L2 bhsdey | de | d confirmed | de, still faulty (ce/ye/te = n) |
| L2 colrh | lr | l confirmed | lr, still faulty (ar/gr/nr = c) |
| L4 tscho | ch | h confirmed | a letter is missing between c and h (not seen; co = e gives expedirase) |
| L6 tdco | tdco or tdcc | o confirmed | as before (secundarias) |

Faulty pairs of 7103 with sheet v22 as it is (fixed pairs per span, the missing letter counted apart):
before 11 faulty pairs + 1 missing letter; after 4 faulty pairs (de, lr, od, ol) + 1 missing letter. Two of the four
remaining are an o where the sheet needs a c (c/o in a pale Western Union copy, or in the cipher clerk's hand).
Reproduce: `python3 decode_7103_image_checked.py key_v22_dominguez.tsv transcription.txt`.
