# Two lines in cipher at the end of Miklós Bercsényi's letter to Sándor Károlyi, 14 July 1704 (MNL OL P 396, series 1, no. 378)

Status: read (2 Jan 2027). 9 of 10 cipher words (90%), strict count; all 50 signs have a value. Key recovered from the ciphertext, starting from another cipher passage of the same letter. Key state: recovered.

Contributed by Gábor Gyurák, https://doi.org/10.5281/zenodo.25902346 (CC BY 4.0), [issue #6207](https://github.com/dbourdeau/cyphersolver/issues/6207). Page: [karolyi1705](https://cyphersolver.com/karolyi1705.html), with the other texts of the same archive.

## The text

National Archives of Hungary, MNL OL, P 396 (Károlyi family), series 1, no. 378, last page. The image is on eleveltar.hu (`HU_MNL_OL_W_287_P_396_1_00378_9`), which answers only connections from Hungary. We did not see it. It may not be shown without the archive's permission.

Bercsényi complains that Károlyi has now written him a real secret: he thought about it all night and tried 300 ways. So he copies it back, "ut in exemplo" (as in the example). Two lines of cipher follow. So the words are Károlyi's, as Bercsényi copied them.

> In toto háromezren vagyunk; Dunán innen való semmi sincsen.

> We are three thousand in all; on this side of the Danube there is nothing at all.

## The key

A shift of 14 in an alphabet of 24 letters (i and j one letter, u and v two, no w): a is written p. A passage inside the same letter, with a decipherment of the time between the lines, has a shift of 13: 102 of 102 letters agree (`glossed_passage.tsv`). That shift was the starting point; the shift of 14 was found on these two lines. Perhaps Károlyi counted wrong by one place, so that the agreed key did not open the lines. That is the contributor's idea, and it cannot be proved.

## Count

10 words, 1 hole: *toeo*, which must be *toto*. The third sign is a clear t, the contributor says, so it is a slip in the original or in the copy.

The sheet is torn in two here. In the first version of issue #6207 two holes in the paper were marked, and the count was 7 of 10. The contributor went back to the image: the words on both sides of the tear are whole, *ha | rom* and *valo | semmi*, and no letter is supplied. That gives 9 of 10. The contributor's paper (section 3) also counts the x, the p and the h at the tear among "the 50 visible signs", and two separate passes gave the same letters. So these letters are damaged, not supplied; the first holes marked a gap between the parts, not missing letters.

Two doubts stay. The p and the h at the edges of the tear are damaged: without *harom* and *semmi* the count would be 7 of 10. And a short word may be lost between *valo* and *semmi*; then it would be 9 of 11.

## Earlier work

Kálmán Thaly printed the text without a solution (*Rákóczi Tár* II, Pest 1868, p. 87). Benedek Láng's repertory (2015) is cited by the contributor. The contributor found no earlier solution and does not claim to be the first. Not seen by the contributor or by us: Zoltán Révay's books of 1974 and 1978. We did not see Thaly's print either.

## Transcription doubts

- `p` (L1, in `xpgdb`) - read: a, *harom*; checked: image (by the contributor), decode; damaged at the tear.
- `h` (L2, in `htbby`) - read: s, *semmi*; checked: image (by the contributor), decode; damaged at the tear.
- `t` (L1, in `idtd`) - read: e, *toeo*; checked: image (by the contributor), decode; a clear t where i is expected.

In this hand c and e, n and u, and r, t and v look alike. The contributor settled several of them with the shift already known; the first raw copy gave the same best shift for no. 379.

We did not compare the transcription with the image.

## Verification

- `python docs/_replay.py bercsenyi1704 --check` reproduces.
- `docs/_validate.py` (our test): too short to judge.
- The contributor's `verify.py` was read, not run. Its score tests (no shift of 1,000 shuffled texts scored as well) are the contributor's, not checked.
- No person who knows the Hungarian of the time has checked the reading, as far as we know.

## Remaining gaps

- L1 word 2, *toeo* for *toto* - blocker: too-short; a slip of one sign.
- a possible lost word between *valo* and *semmi* - blocker: illegible; the paper is torn.

## Escalation

- [x] siblings: no. 379 (the slip in this letter) and nos. 699 and 9250 have keys of their own
- [n/a] clear-pages: no clear copy is known
- [x] known-keys: the shift of 13 of the glossed passage does not fit; 14 does
- [x] print: Thaly 1868 prints the lines unsolved (by the contributor)
- [x] key-rebuild: the shift is complete
- [x] retry: the contributor looked at the tear again and gave a better reading
