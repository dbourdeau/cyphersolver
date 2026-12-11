# Michel de Seure to Henri II, Lisbon, early 1559 (BnF NAF 6638, nos. 4 and 5): seure1558 key family, not read

Lead 7045 (our TAMIS report, issue #1519). Work of 9 Dec 2026 (Brice Dudout, with AI agents). Status: attempted, open (not read).
One small block is already deciphered in the volume itself; the long cipher letter no. 5 is transcribed but not read.

## The manuscript
- BnF NAF 6638, "Dépêches originales du chevalier de Seure et du S^r de Nicot, ambassadeur de France en Portugal"
  (1559-1561), Gallica ark:/12148/btv1b525105423. The Gallica record says it is a **copy** (19th century) of
  ms. 110 of the autograph collection of the Imperial Library, St Petersburg, which is very probably the former
  Dupuy 475 that Falgairolle (1897) borrowed and edited (same title, same years). Folio references of the original are written in the margin ("F. 10a",
  "F. 12a", "F. 14a").
- Images used: 41 (page 29) and 47-55 (pages 35-43); context 5-60. Source gallica.bnf.fr / BnF.
- **No. 4** (ends on image 46; start not checked), Seure to the King, early 1559 (Peru treasure, the new viceroy, Genoese asiento of
  600,000 escudos at 18 %, Laredo, the Medina fairs: the same news as fr. 3151 nos. 40-44 but later). On image 41 a
  cipher block of 262 signs (after "comme il feroit s'il avoit guerre") is **followed by its clear text**, copied
  from the original: "Par ou Vostre Majesté peult veoir que l'occasion dont il luy a pleu m'escripre est passée à
  cause de la venue de la flotte; et neantmoins puis que elle est en ceste bonne volunté d'entendre à telles et si
  necessaires besongnes, et que asseurement toutes l'esperance de vostre ennemy, si vous n'avez la paix est mise sur
  l'aller et retour de ceste ditte flotte qui va maintenant ...". This block is therefore already solved by the
  contemporary decipherment; we used it as a crib only.
- **No. 5** (images 47-55, "N° 5", "F. 12a" to "F. 14a"), Seure to the King: nine pages of cipher (4,269 signs:
  2,875 on images 47-52, 1,394 on 53-55), then two and a half pages of clear (images 56-59: his recall, payment of
  his estates "par ledit Plannoy", 110 French subjects of two ships of Dieppe and La Rochelle sent to the galleys by
  the Casa de Contratación, taken by the Peru fleet "au canal de la Floridda"; the prize of captain Mesmyn of La
  Rochelle), signed "Le Chevalier de Seure", address "Au Roy". No date in the copy (estimated early 1559: after the
  December 1558 letters of fr. 3151, before Nicot replaced Seure). No decipherment in the copy.
- No. 6 (image 60) is Catherine de Médicis to the King of Portugal, September 1559 (printed by Falgairolle).

## Prior work
- Not in catalogue.json, leads.json (except our lead 7045) or targets/ (checked on main 48b01a5, 9 Dec 2026).
  seure1558 covers fr. 3151 nos. 39-44 (December 1558): different letters; a 10-letter overlap test between our
  working decode of no. 5 and Robinson's five decryptions finds only "que don Alvaro".
- Falgairolle 1897 (archive.org OCR, jeannicotambassa00nico) prints Nicot's correspondence and the royal minutes
  (Pièces nos. 6-57 of the St Petersburg manuscript), **not** Seure's nos. 4 and 5: none of the clear phrases of
  nos. 4-5 (besongnes, Plannoy, Mesmyn, contractation, Floridda) occurs in the OCR.
- Cryptiana unsolved.htm: no Seure or Nicot. DECODE: not searched directly (no public search API); none known.
- Vila-Santa's chapter on Seure and Nicot's maritime espionage (Brill/De Gruyter) was not accessible (HTTP 405).

## The cipher
Same system as seure1558: the copyist redrew the signs (221 codes in the working value table, 173 distinct codes and variants in the transcription, for Robinson's 118:
several original signs are split by his hand, some merged). Nulls 7, 12, 13, 14, 30, 40, 100, M; D vostre, B vous,
R de, P que, N qui, beta si, mw au; letter-like groups "ma", "pa", "tas", "Res", "ser", "pour".

## What was done
- Transcription of images 41 (block) and 47-55 into codes: S001-S118 = Robinson's signs under neutral codes
  (`codes_S_to_robinson_labels.json`), C_* = copy classes (`copy_classes_inventory_fr.md`, French).
  47-52 by one agent; 53-55 by a second, blind agent with the frozen class inventory (held out, never decoded).
- Working value table (`key_table_working.tsv`): Robinson's values for S codes; copy classes fitted on the f041
  crib and, for classes absent from f041, by annealing with a 16th-century French character model on 47-52.
- `decode_f047-f052_working_unvalidated.txt`: letter stream of no. 5, images 47-52. It is noisy; isolated words and
  phrases can be seen ("tout l'argent qui ...", "la venue de la flotte", "la Nouvelle Espaigne", "de la Plata",
  "la riviere des [Amazones?]", "don Alvaro retourna", "ceulx qui en auront", "comme il n'a acoustumé",
  "secretement") but **no sentence is read** and none is claimed.

## Validation
See `validation.txt`: the held-out measurement was planned and the held-out pages frozen and timestamped, but it was
not run, because a power check on the training pages showed the bar cannot be met with the planned metric.

## Next steps
- A better value table (re-check of the copy classes against the f041 crib sign by sign, merging copyist variants).
- A clear copy: St Petersburg, National Library of Russia, ms. 110 (ex-Dupuy 475) may carry the secretary's
  decipherment of no. 5 as it did for no. 4; fr. 15871 (embassy register, Luís de Matos 1952) should be checked.
- Then one held-out measurement on images 53-55.

## Remaining gaps

- **No. 5, images 47-55 (4,269 signs), unread** — blocker: `workable`. The key family is known (seure1558), but the
  copyist's redrawn shapes are not yet mapped to Robinson's signs well enough to give sentences; the working table
  (`key_table_working.tsv`) is fitted, not validated. A clear copy (St Petersburg ms. 110, fr. 15871) would settle it
  (`needs-physical-access` if neither is online).
- **Images 53-55 held out** — kept unseen for one measurement with a better table or a clear copy.

## Escalation

- Siblings: seure1558 (fr. 3151 nos. 39-44, read by Angus Robinson) used as the key; overlap test with his
  decryptions finds only "que don Alvaro". No. 4 of this volume (image 41) used as the crib.
- Clear pages: image 41 (clear copied after the block, used); images 56-59 are the clear ending of no. 5, not a
  decipherment. No decipherment of no. 5 in the copy.
- Known keys: seure1558 (Robinson) applied; no other key of Seure's embassy known.
- Print: Falgairolle 1897 checked (prints Nicot and the royal minutes, not nos. 4-5); Luís de Matos 1952 and
  fr. 15871 not checked; Vila-Santa's chapter not accessible.
- [ ] Key rebuild: copy classes against the f041 crib sign by sign, merging copyist variants (open).
- [ ] Retry: decode 47-52 again with the rebuilt table, then the one held-out measurement on 53-55 (open).
