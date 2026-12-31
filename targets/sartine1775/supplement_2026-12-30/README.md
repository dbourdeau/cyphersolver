# Sartine to La Vallée, 26 June 1775: supplement of 30 December

**1,761 of 1,828 cipher words (96.3%), 67 holes**, by `scripts/count_words.py`; before, 1,740 of 1,830 (95.1%), 90 holes. The transcription is that of the
[24 December supplement](../supplement_2026-12-24/README.md); the [27 December supplement](../supplement_2026-12-27/README.md) is not changed.

Joshua Farrow transcribed this letter and the two of 1758 again and proposed values that fit in more than one letter (issues #5517, #5518, #5519 and #5523,
30 December 2026). All three letters had been read here since 9 and 10 December, so this is a second reading. The new values close holes.

## The rule

A value is added only if at least two different words fix it, or it stands in at least three places, in two letters of this code, and it gives a French word in June with nothing supplied.
377 rests also on the period decipherment of 1765. The places are in `key.tsv`.

| group | value | June 1775 | other letters |
|---|---|---|---|
| 44 | cri | *sacrifier* | 1767 *récrié*, *prescrivant* |
| 88 | méditerranée | *dans la Méditerranée* | 1767, three places |
| 152 | désire | *l'auroi désire* | 1767 *désirer*, *désister* |
| 177 | ceux | twice *ceux qui* | 1767, six places |
| 317 | vo | *devons* twice | 1767 *désavouer* |
| 345 | pendant | *pendant le tems* | four letters less, *pen*: 1758, 1762 |
| 350 | ja | *j'ajouteray* | 1767 *jamais*, *Jamaïque* |
| 359 | irs | *comptoirs* twice | 1767 *recourir* |
| 377 | navigation | *notre navigation* | 1765 *navig-uer*; 1767, four places |
| 392 | amie | *nation amie* | 1767 *amical* |
| 422 | long | *seroit long*, *selon* | 1767 *l'on* |
| 442 | jo | *cy-jointe*, *Castejon* | 1767 *j'ose* |
| 542 | nos | *nos capitaines* | 1758 *dans nos ports*; 1767, three places |
| 565 | sçavoir | - | 1758 *sçavoir l'impression*; 1767 *sçauroit* |
| 568 | at | *attaqué*, *attaqueront* | 1767 *changeât*, three places |
| 572 | fo | *foy* | 1767 *fournissent* |
| 663 | droit | *voudroit*, *entendroit* | 1758 *-droit* |

Proposed and **not added**: 452 *cependant*; 120 *protege*, 677 *etabl*, 501 *raison* (one word only); 284 *nécessité* (f. 143v.17 does not fit, and the group is not in the cipher of
14 August as the issue says); 410, 2, 134, 309, 657, 441, 288, 668, 74, 534, 92, 623. Five values in issue #5517 go against decipherments of the time held here: 497, 496, 274, 543
and 170.

## The two transcriptions

`compare.py` sets his figures beside ours. June 1775: 3,057 groups the same, of our 3,078. May 1758: 605 the same, of our 701; most of the others are on the faded f. 75r, where ours
has *x*. His was made with the 1775 key at hand, so where he reads figures that we could not, the sense may have helped. These June places should be looked at on
the scan (ours / his): f. 138v.3 287/237, f. 139r.7 168/108, f. 140r.3 264/204, f. 141v.1 **361/341** (*des traités*), f. 144r.3 180/80 (80 with 463 *bu* would give *le principal but*),
f. 145r.3 **831/331** (*exactement*), f. 145v.9 and 12 539/589, f. 146r.5 448/418, f. 146v.4 531/591. In May 1758: f. 78v.2 191/131 (*cacher*, which fits). No image was opened for this supplement: the archive's viewer
asks the reader to accept its terms first. No figure was changed.

## The 1758 letters

565 and 542 each close one word. Massiac's postscript of 12 June 1758 (f. 91r) now reads: *Je serois bien aise de sçavoir l'impression que peut avoir faite à Alger le
bruit de l'armement ordonné par la cour d'Espagne*: "I should be very glad to know what impression the news of the armament ordered by the court of Spain may have made at Algiers." Only *bruit*
rests on a probable value (190 *bru*). The count of the two letters together was not run again.

`python3 -IB check.py` rebuilds and counts. An AI agent made this supplement; no person has checked it.

## Credits

Joshua Farrow, warrofua (CC BY 4.0), with Claude: the second transcriptions and most of the new values. Transcription, key and earlier readings: Andrew Beling, Craig Vander Galien and
Brice Dudout (see the earlier supplements).
