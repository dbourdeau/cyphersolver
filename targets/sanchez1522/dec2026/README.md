# December 2026 pass (20 Dec 2026): key values from the June decipherment, R9621, R9637, image check

Work of one session by an AI agent (Claude), for the maintainer. Nothing here changes a contributor's file: the
readings of Brice Dudout in `../dudout/` stay as he left them, and the re-tagged copies are in this folder.

## 1. Code values from R9614 aligned with R9613's decipherment

R9614 is a second cipher copy of the letter of 18 June 1522 whose decipherment of the time survives as R9613
(`../R9613_decifrado_f206.txt`). Aligning Dudout's R9614 reading with that decipherment, word by word (difflib on
normalised words; script logic as `../dudout/scripts/cmp9613.py`), pairs each unresolved code group of R9614 with the
word the clerk wrote. minimumnz had made the same alignment for 16 groups (`../r9610/court.md`, `court.tsv`) and kept
them as a trial, with no word counted sure. This pass adds a second, independent test to each pairing: **the slot of the
group in the nomenclator's alphabetical order** (codes sorted by first consonant backwards, last consonant, vowel give
the plaintext in alphabetical order; NOTES "Structure of the nomenclature"). A value enters `../key_codes.tsv`
(tagged `[dec2026, 20 Dec 2026: ...]`) when the decipherment gives it and the slot agrees, or the slot is loose but the
value also builds the sentence in another letter. Groups whose slot contradicts the clerk's word stay out
(`vun` "dia", slot between *esta* and *español*; `zoc` "imperio", slot before *a(h)un*; `muc`, paired with *nada* once and
*opinion* once). `xip`, `zap` and `na` are not CVC groups of the table and stay out; `la` = *platica* (two-letter code,
four pairings) is entered but does not fit R9593 (*cargo [la] vuestra magestad*), where it stays open.

Entered (27 values; each line of `../key_codes.tsv` gives its R9613 line and slot): `ref` Italia, `hod` Rey de
Inglaterra, `pod` manera, `nid` negocia-, `xec` consulta-, `ni` mucho, `voc` dicha, `xam` defension, `mac` offension,
`tal` fin, `hac` quiere, `reg` junta, `ci` doze, `gif` seiscientas, `yog` cardenal, `yeg` capitulo, `vig` ella, `xol` della,
`peb` liga, `loc` promete-, `la` platica, `mob` offrec-, `mub` offende-, `hol` resisti-, `fif` toma-, `zeb` adelante, and
`mif` **Papa?**, which no decipherment gives (sense and slot only, from Dudout and minimumnz): it is entered with "?" and
the words it gives are counted probable, not read.

`ni` = *mucho* has a third, independent witness: R9621 (below), whose own decipherment writes *con mucho* under the
cipher *xa ni*.

**Not covered by the held-out test.** The key's held-out measure (`../dudout/protocol/`, R9632 f. 200r, PASS z 5.68)
was made on the key before these values. They were not frozen and measured on a new held-out passage: a
`tools/holdout/` test needs the freeze published (pushed) before the measurement, which this session could not do.
Their support is the decipherment of R9613 (adjacent plaintext), the alphabetical slot, and the sentences they build in
the other letters (section 2), which were not used to choose them.

## 2. The values applied to the other letters

`apply_dec2026.py` writes `R9607_reading.txt`, `R9610_reading.txt`, `R9640_reading.txt` and `R9647_reading.txt` from
Dudout's readings, replacing only the code-group holes listed in the script, each checked to build the sentence (e.g.
R9647 257r.23 *yo y el embaxador de Inglaterra juntamente con los de esta republica*; R9640 140v.07 *el dicho Geronimo lo
havia consultado*; R9610 133r.19 *lanças, doze mil gascones*, where R9613 has 12,000 Gascons; R9607 65r.28 *para la
defension de Cremona*). Occurrences that do not build a sentence were left as holes (R9607 65v.14, 66r.01, 66r.03,
66r.14, 66r.16, 66r.25, 66v.04, 66v.18, 66v.25, 67r.28, 67v.02; R9610 132v.16, 133r.14, 133r.25, 133v.11; R9640 139v.27,
140r.08, 140r.23, 140r.24; R9647 257r.05, 257r.20, 258r.22, 258r.29, 258v.12).

Sure words (README rule: sure only; counts by `../dudout/scripts/count_reading.py`; R9607 by the delta on the recorded
figure, because its page tables were counted by hand):

| letter | before | after | change |
|---|---|---|---|
| R9607 | 1,121 / 1,555 = 72.1 % | 1,130 / 1,554 = 72.7 % | 10 groups (one word merged) |
| R9610 | 691 / 1,137 = 60.8 % | 693 / 1,137 = 60.9 % | 2 groups |
| R9640 | 702 / 1,203 = 58.4 % | 712 / 1,200 = 59.3 % | 16 groups (3 Papa probable; 3 words merged) |
| R9647 | 653 / 1,072 = 60.9 % | 666 / 1,072 = 62.1 % | 18 groups (5 Papa probable) |

The gain is small: most holes in these letters are spelled words whose signs were settled by sense between look-alikes
(probable) or need one sign relabelled (dagger), and those need a person's sign check on the image (owner rule of #917:
a place settled by an AI between look-alike shapes counts as probable), not more key.

## 3. R9621 read from its own decipherment

R9621 (19 July 1522, to the Grand Chancellor, Salazar 9/25 f. 56r) carries its decipherment of the time on the same page,
under the cipher. The triage of 23 Oct 2026 (r2i) listed it among the records with no decipherment; Tomokiyo (2025) had
noted "decryption is written below the short ciphertext". Read: `../R9621_decifrado_f56r.txt`, `../R9621_reading.md`;
checked word for word against the cipher (`../R9621_cipher.txt`). 45 cipher words, 0 holes: the Venetians eager for the
English ambassador's coming and said to wish to come to terms with the Emperor.

## 4. R9637 decoded, not read

R9637 (12 Oct 1522, one page, "es treslado de otra"), listed in November as having no image online, is imaged. Its 13
cipher lines were transcribed sign by sign from 1:1 crops and decoded with the key (`../R9637_signs.txt`,
`../R9637_decode.txt`): *Han me dicho que los de esta republica tenian ... de Francia de xviii del passado, del Rey de
Francia, que dize ... por la parte de ... que el Rey de Inglaterra ... la guerra ... que por parte de vuestra magestad y
del Rey de Inglaterra se les havia ...*. Phrases build; sentences do not yet (look-alike signs not settled, five groups
unknown: `xon` x3, `yet`, `xag`, `gog`, `yac`). Decoded, not read.

## 5. Images on DECODE, 20 Dec 2026

The record pages and the full-size images (`decrypt-custom/filesrv/?file=IMG_...`, about 3,300 x 2,450 px) were served
to a plain script without a login or a browser. Image counts per record (distinct thumbnails on the record page):
R9594 3, R9595 2, R9596 2, R9597 3, R9598 2, R9599 1, R9600 2, R9601 2, R9602 6, R9603 3, R9604 2, R9606 2, R9608 2,
R9609 3, R9611 2, R9612 3, R9615 3, R9616 5, R9617 5, R9618 2, R9619 2, R9620 2, R9621 1, R9622 2, R9623 2, R9624 3,
R9625 3, R9626 5, R9627 3, R9628 2, R9629 2, R9630 2, R9631 8, R9632 9, R9633 5, R9636 4, R9637 1, R9638 4, R9639 5,
R9643 3, R9651 4, R9655 1, R9657 2; **R9654 0** (still not imaged). So R9606, R9637 and R9655, recorded in November as
having no image online, are imaged now. R9606's first image has a clear page on its left (f. 43v), probably the end of R9605's decipherment (ff. 42-43); not
read here.

## 6. R9655 and `tac`, later on 20 Dec 2026

R9655 (13 Nov 1522, f. 303r, "es treslado de otra") was transcribed sign by sign (`../R9655_signs.txt`), decoded with
`decode_signs.py` (`decode_lot3.py`'s table plus four signs of Tomokiyo's table: e9 c, E e, xm m, 3f a) and read in part
(`../R9655_reading.txt`, 102 of 157 cipher words sure as first counted; 91 of 146 with lone punctuation not counted, NOTES maintainer decisions). It is the copy of R9651's cipher postscript of 13 Nov (f. 278r-v),
compared line by line in `../R9655_vs_R9651.md`. R9651's writer put the opening of it in clear, *al duq de Sessa el qual me
escrive*, and went on in cipher (`vog yeh` ... *en carta de cinco*; `R9655_vs_R9651.md` row 01), where R9655 has the
whole in cipher, `veg vad xig Sessa pef tac vog yeh xig cinco`: **`tac` = *escrive*** entered
(slot between *escrevi* and *exercito*; it also builds R9653 299v.08 and R9655 303r.07). Applied by `apply_dec2026.py` to
R9607 65v.23 and 66v.06 (*no me escrive Prospero*, *parte me escrive Prospero*): 1,130 -> 1,132 sure; its three other
places (66r.12, 67r.05, 67r.14) do not build a sentence with it and stay holes. Not covered by the R9632 held-out test.

Access: a few hours after section 5, DECODE's filesrv returned its 17,947-byte forbidden placeholder to every image
request (record pages still served). R9655's image and R9651's came from the main checkout's git-ignored `img/` (fetched
23 Oct 2026), which also holds R9633, R9636, R9638, R9639 and R9643; the other triaged records need a fresh login or a
browser.
