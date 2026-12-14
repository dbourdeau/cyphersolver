# Issues #1418, #1419, #1420 (Andrew Beling): catalogue 3763, 3811, 2567 (round 20, 7 Dec 2026)

Three issues from one contributor, each a reading or a parallel for an existing catalogue entry. The entries stay
`open`; each gets a `correction_note` and the proposed field changes are in `catalogue_corrections.json`, for the
maintainer to apply or not (the route used for 1897 in round 18). No target folder, no page and no DECODE entry is
owed: none of the three is a DECODE record (3811: DECODE search for the shelfmark returned no rows, 11 Nov vetting).
The issue attachments were not needed: each issue carries its table inline.

`replay.py` re-runs the two sign tables as the contributor gave them.

## #1418, catalogue 3763: Gibney's diagram is his 17-letter alphabet in compartments

Claim: of the 20 marked compartments on UCD Franciscan MS A 40(a), p. 94, seventeen carry the letters of the Irish
alphabet of part (c), p. 10, in order: top edge and clockwise round the outer border A B C D E F G I, a second circuit one cell
in L M N O P R S T, then U. The jump from G to I (no H) is in both. Three further marks round the centre are open.
This is a letter list laid out in compartments, so there is no text to translate.

Checked here: `replay.py` confirms the two tables (route string and the list) are the same 17 letters, length 17. That
is a check of the issue's own text only. Not checked: the UCD images (`iiif.isos.dias.ie` did not answer from this
network), so the compartment order, the M/N minim counts and the three unexplained marks rest on the contributor's
report. Mooney, *Breifne* 1:2 (1959), pp. 113-117 was not seen by the contributor or by us, so we cannot say whether he
recorded the route; the credit is for the reproducible mapping. Effect on the entry: the diagram is a display of the
alphabet, not a cipher with a hidden text, unless the three marks prove otherwise; the entry's verdict stays open for those.

## #1419, catalogue 3811: the dot-vowel line on Wolfenbuettel Cod. Guelf. 17.5 Aug. 4 deg, f. 91v

Claim: consonants plain, one to five dots for a e i o u: *Omnia dat dominus, non habet ergo minus* ("the Lord gives
everything and therefore has no less"), two readers, with the clear *Omnia dat* visible below the cipher.

Checked here: `replay.py` applies the rule to the contributor's normalized signs and returns exactly that sentence;
the sentence is a leonine-rhymed Latin line and every word is a Latin word. The doubtful signs are
named by the contributor (a mark under the first word, an elongated single mark in *dat*, a g that looks like s in *ergo*,
a fifth dot in *minus* found after contrast enlargement). Not checked: the HAB image 00186 (`diglib.hab.de` did not
answer), Heinemann, Butzmann, the Goettweig catalogue and Walther III p. 604 no. 19969. Walther is cited by the
contributor for the proverb, not for this leaf; neither the contributor nor we found an earlier reading of this leaf
(Heinemann 1900 says only that cipher sayings are on it). Method note: the dot-for-vowel rule is a known medieval practice, applied by the contributor with the
proverb recognised, not a ciphertext-only decipherment; at seven words it is a short, strongly constrained line.

## #1420, catalogue 2567: the 26 March 1632 number groups have a glossed parallel on the earlier letter

Claim: the runs of 20 and 23 number groups on image 198 (fol. 196) recur unchanged on image 196, the 14 March letter,
with an interlinear Swedish gloss; the Dunkirkers (43.93.33.2090) and "Naboer" follow from the comparison.

Checked here against the Riksarkivet crops the issue links (`lbiiif.riksarkivet.se`, which did answer): on image 196 the
sentence "... Tyskland, 0.2106.3185:229.82.73.77.26. / 31.98.17.82.72.47.92.26.26.2837.rr.97." and the next row
"ll.20.33.50.44.51.83.91.66.72.22.57.26.31.3185.ll.26.1420.dg.3506.99.89.92." stand with a small hand above them, the
same groups as on image 198 in the same order and run lengths (20 and 23 counted from both crops). The words over the
first row include "protection"; over the second "intet myget" (or similar) and a clause ending "till att förlåta" or similar; the
sentence below reads "... för Dynkierkerne nu uthan förstört" where image 198 has "för 43.93.33.2090. nu uthan förstört".
So the Dunkirkers value for the four groups is visible, not inferred. The cursive gloss words are partly doubtful
(the contributor's two readers also disagreed on several), and the gloss is not aligned group by group, so no individual
number has a value; "Naboer" and the reversed recruiting sequences on images 197-198 were not re-checked.

This corrects the entry: the 13 Nov status says "no interlinear or marginal plaintext on this leaf" (true of 198) and
that the glossed letter is "not this row"; in fact the same two rows are glossed on image 196. The Tartu draft
(Konzepte der Berichte) named in key_check remains unopened. Candidate for a later page, not now: partial reading by
parallel gloss, no group values.

## Round 37 (10 Dec 2026): catalogue 2567, the open checks of round 20 closed

2567 left the catalogue on 8 Dec 2026 as read from the contemporary decipherment of its duplicate
(`targets/delagardie1632/`, PR #1489 by minimumnz, review round 23), which settled most of what round 20 left open.
Checked again here on the Riksarkivet IIIF images (`lbiiif.riksarkivet.se`, reduced full views of 195-198 and two
full-resolution crops of 196R and one of 197L):

- **"Naboer"** (N36): image 197L, first line, `tt.26.2473.26.80.86.` with the small hand above it: *wåre* over
  `tt.26` and *Naboer* (or *Naboor*) over `2473.26.80`; the same groups close run R5 of the 26 March letter on 198R
  ll. 16-17 (where 2473 is broken across the margin as `24.` / `73.`). As the contributor reported.
- **The recruiting sequences** (N36): image 195R (14 March), `3388.3328.D.C.XXVI.3927, 1103.3328.164.rr.3959.3930½`
  with the gloss *tractera 1626 till foot*, *ett tusend ... tiugu till häst* above; image 197R (26 March), lines 11-12,
  `1103.3328.164.rr. 3959.3930½. och 3388.3328. D.C.XXVI.3927.`: the same two sequences in the other order, as the
  contributor reported.
- **Group by group** (N37): the gloss on 196R can be aligned with both rows group by group, and was, in
  `targets/delagardie1632/key.tsv`. `align196.py` writes `alignment_image196.tsv` from that key and the 26 March
  transcription: all 20 groups of the first row and all 23 of the second have a value (two-digit letter codes,
  nulls 84-99, the signs `0` att, `rr` och, `ll` intet, `Ll` hans, `dg` till, and the nomenclator 229 an, 2106
  Konungen i Danmark, 2837 protection, 3185 sigh, 1420 wänskap, 3506 at förlåta), under the gloss words *att Konungen
  i Danmark sigh antager / Stades protection och* and *intet myckit hafwer sigh hans wänskap till at förlåta*, which
  are legible on the crop. So the round-20 sentence "no individual number has a value" no longer holds.
- Not changed: `catalogue_corrections.json` is kept as the record of round 20 (2567 is no longer a catalogue entry).

## Files

- `catalogue_corrections.json`: proposed field changes for 3763, 3811, 2567.
- `replay.py`: the two sign tables.
- `align196.py`, `alignment_image196.tsv`: round 37, the two number rows of 2567 group by group (from `targets/delagardie1632/key.tsv`).
