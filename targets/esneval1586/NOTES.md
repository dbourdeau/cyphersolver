# D'Esneval and Courcelles, Scotland, to Henry III and Catherine de' Medici, 1586 (BnF fr. 4736, ff. 320-404)

Status: read (2 Jan 2027). 2,837 of 3,050 cipher words (93.0%) in four letters, each over 75%. Key state: S. Tomokiyo's key with added signs.

Contributed by Alex4DB, issues [#6140](https://github.com/dbourdeau/cyphersolver/issues/6140), [#6150](https://github.com/dbourdeau/cyphersolver/issues/6150) and [#6155](https://github.com/dbourdeau/cyphersolver/issues/6155). The contributor's line on tools: Claude Opus 5.6, Python scripts.

**Not a first solution.** All four letters were deciphered when they arrived. A later reader, not named, left a note in the volume (f. 322 B): he deciphered the letter to the King again and found that f. 322v goes on at f. 327r and that f. 325 is a postscript. S. Tomokiyo published the key, made from these four letters, and lists them. English summaries of the letters of October and December are in print (*Extract from the Despatches of M. Courcelles*, Bannatyne Club, 1828, pp. 3-9 and 22-25; cited by Alex4DB, not opened by us).

## The letters

BnF, Français 4736 (2) ([Gallica btv1b10866703s](https://gallica.bnf.fr/ark:/12148/btv1b10866703s)).

| Letter | Leaves | Date | Signs |
|---|---|---|---|
| Baron d'Esneval to Catherine de' Medici | 320r (view 250) | Falkland, 3 July 1586 | 682 |
| D'Esneval to Henry III | 322r-v, 327r, 325r-v (views 254-255, 266, 262-263) | Falkland, 3 July 1586 | 5,000 |
| Courcelles to Henry III | 363r-365v (views 338-343) | Edinburgh, 4 October 1586 | 3,616 |
| Courcelles to Henry III | 403r-404r (views 418-420) | Edinburgh, 31 December 1586 | 2,556 |

D'Esneval was the French ambassador to James VI of Scotland. Courcelles stood in for him from the autumn.

## The key

S. Tomokiyo, Cryptiana, henryiii.htm, "D'Esneval, Ambassador in Scotland (1586)". One key for all four letters, `key.tsv`, 83 signs.

Additions by Alex4DB: signs for *ff*, *ll*, *mm*, *nn*, *pp*, *ss*, *cc*; a second *q*; *com*, *que*, *qui*, *pour*, *par*, *est*; `RA` = la royne d'Angleterre (19 uses), `W1` = mais (5), `W2` = car (1).
Where the cipher writes *la* or *ladicte* before `RA`, the "la" is not counted twice.
Some words in clear before or among the cipher are decoys ("Toutesfoys", "Nous", "Simul", "pour faire").
"Ascanius", in clear, is a cover name for James VI: the old decipherments put "le Roy d'Escosse".

## Count

Words of the cipher passages, split at spaces and apostrophes. A word with any part in [ ] is a hole. `python replay.py`; `counts.tsv`.

| Letter | Cipher words | Holes | Read |
|---|---|---|---|
| f. 320, to Catherine | 154 | 4 | 150 (97.4%) |
| f. 322, to the King, July | 1,235 | 135 | 1,100 (89.1%) |
| f. 363, October | 988 | 52 | 936 (94.7%) |
| f. 403, December | 673 | 22 | 651 (96.7%) |
| All | 3,050 | 213 | 2,837 (93.0%) |

The review put brackets round every letter that the key does not give, also where the thread had corrected it without a mark. Most holes are one letter.
`python docs/_replay.py esneval1586 --check` reproduces (about a minute).

## What the letters say

- **July.** James says that he does not believe the reports from England that his mother speaks badly of him. He could not write to her: she was moved so often, and Fontenay, her man, refused his letters. The league with England is sworn, and d'Esneval wants to go home.
- **October.** After the plot against Elizabeth, James says that his mother must "drink the ale that she brewed". He will send Elizabeth all subjects whom she finds guilty. He says that his mother is in no danger for six months. He will not write for her, nor for her secretaries Nau and Curle.
- **December.** The embassy to save her. The lords want threats; James says that his affairs do not allow it. Gray, one of the envoys, has confessed that he advised England to use poison.

## Where the cipher and the old decipherments differ

From Alex4DB, who saw both; we saw only the transcription.

| Place | Cipher | Old decipherment |
|---|---|---|
| f. 320r | "où il y a tousjours plus d'artifice que de verité" | left out |
| f. 327r | "pourray juger que le dict sieur roy aura en bonne part" | "Maintenant que ledict sieur Roy aura eu bonne issue desdicts Anglois" |
| f. 325v | "pu[ri]tains et peu affectionnés" (the cipher has *pultains*; the word is restored) | "peu affectionnez" |
| f. 363v | "beut l'aele qu'elle avoit bracée" | "beut ce qu'elle avoit faict" |
| f. 403v | "de ne c[e] faindre [de] faire proceder contre ladicte roine sa mere", not to hesitate to proceed against her | "de ne faire proceder", not to proceed |

The last one turns the sense round. It rests on the word *faindre* in the transcription. The signs are "de ne c faindre c faire proceder"; *c[e]* and *[de]* are corrections.

**A letter left out by the author of the reading.** On f. 364v the cipher has "que il n'aimoit la roine sa mere autant que l'obligation et debvoir naturel lui commandent": James did *not* love his mother as much as duty commands. Alex4DB took the *n'* for a slip and left it out, and says so. The reading has "i[l] aimoit", with a hole.

## Names

Identifications by Alex4DB, not checked: Roger is Roger Aston; "Harlay" is Darnley; "Bouqeel" is Barnbougle; "Courles" is Gilbert Curle; "Pitre Jong" is Peter Young; "Tobu" is the Tolbooth.

## Earlier prints

Alex4DB did not find the letters in Teulet, *Relations politiques*, III, or in Chéruel, *Marie Stuart et Catherine de Médicis* (1858), as far as a search of the OCR can show, nor a printed French text. Not every edition was searched.

## Transcription doubts

- w (l) against on and pi2 (r), many places - read: as transcribed; checked: decode; the two signs look alike, and the contributor says that some of the slips may be the copy's; each such word is a hole
- n' of *il n'aimoit* (f. 364v) - read: n; checked: decode; see above
- c faindre c (f. 403v) - read: c[e] faindre [de]; checked: image, decode; the contributor calls *faindre* clear and the second c unexplained
- pultains (f. 325v) - read: pu[ri]tains; checked: decode
- l'ene (f. 365v) - read: l'ene, one or the eldest daughter; checked: image, decode; the old decipherment has *l'aisnée*

In the clear text the name *Bouer* (f. 322r) is uncertain; it is not counted. No sign was compared with the image by us.

## Remaining gaps

- letters lost in the binding (f. 322v) and "e[...]" on f. 325v - blocker: needs-physical-access
- `W2` = car and six signs without a value, one use each - blocker: no-key-material

## Escalation

- [x] siblings: the four letters that Tomokiyo lists. Lead 948 (Courcelles to Châteauneuf, 5 October 1586, SP 53/20 no. 4) is related; this key was not tried on it
- [x] clear-pages: the decipherments of the time, used by the contributor
- [x] known-keys: Tomokiyo's key
- [x] print: Teulet, Chéruel and the volume of 1828, by the contributor
- [x] key-rebuild: double letters and word signs added
- [x] retry: one key table applied to every sign by the review

## Not checked

The scan, the decipherments of the time, and all printed books. No person has checked the signs or the reading. No image is in the folder.

## Files

`key.tsv`, `counts.tsv`, `replay.py`, `replay.tsv`, `replay.json`; for each letter (`f320`, `f322`, `f363`, `f403`) `transcription_`, `decryption_`, `reading_` and `translation_<letter>.txt`.
