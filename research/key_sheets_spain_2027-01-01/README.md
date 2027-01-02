# Key sheets from Spanish archives with no known letter (coforfe, 1 January 2027; issues #6016, #6043, #6047)

Nine key sheets of the 16th and 17th centuries. No letter in any of them is known to us, so there is nothing to decipher and no target folder. If a letter turns up, open a target and link the key in `docs/keys.json`.

Found and copied by Carlos Ortega (coforfe) with Claude. Copies: CC BY 4.0. Images: BNE Digital and PARES, seen by the contributor in the viewers; none is included. The maintainers' review did not open the images.

## 1. The Constable of Castile with don Francisco de Velasco, about 1531-1534 (`velasco1531_key.tsv`)

- Biblioteca Nacional de España, RES/17 (formerly Mss/638), ff. 118r-120r, [viewer image 131](https://bnedigital.bne.es/bd/es/viewer?id=34274e4b-35b2-4fea-bab9-dff2f0e20178&page=131). Title on f. 117r by a later hand. Node `k-velasco1531`.
- An alphabet of 21 letters, two invented signs each (not drawn in the copy), three nulls, and 298 numbered lines of code words: 175 read without doubt, 95 doubtful, 28 not read. Line 236 is struck out on the paper, so 297 are entries in use.
- People and things are written as other things: the Pope is *girifalte* (gyrfalcon), the Emperor *neblí* (peregrine), the King of France *sacre* (saker). Dukes are parts of the body, archbishops are months, "I wrote" is *Segovia*.
- The date is inferred from the persons named together. Three code words come twice in the copy (*cuervo*, *hierro*, *sabueso*); these are the first to read again.
- How to know a letter in it: a clear letter with hawks, trees or towns where a person or a verb should stand.
- Searched by the contributor: all 203 images of RES/17 as thumbnails, and PARES for the Frías archive. No letter found.
- Source: https://github.com/coforfe/clave-velasco-1531 (commit d5258e8).

## 2. "Cifra de Gobernadores", "Al Conde de Monte Rey", Brussels, 24 May 1679? (`gobernadores1679_key.tsv`)

- Biblioteca Nacional de España, Mss/2415, f. 218 (Inventario no. 63), [viewer image 223](https://bnedigital.bne.es/bd/es/viewer?id=b3e43518-b2b7-46ed-8731-eb9fb1fcf117&page=223), right-hand page. Node `k-gobernadores1679`.
- 389 lines, 25 of them doubtful: alphabet 2-26, 125 syllables (ca-cu = 27-31, da-du = 47-51, ra-ru = b-f), 213 words and names, a few French words. In the column `raya`, `s` = struck through: 19 is *s*, 19 struck through is *Alemán*. *Vous* = eg stands on two lines, so there are 388 different signs.
- The year is not legible. 24 May is the day of the Duke of Villahermosa's reply to Monterrey in 1679 (f. 216); that the sheet went with it is inferred.
- Compared sign by sign with the five keys of Mss/2408-2415 held here (review, 2 January 2027): `monterrey1674`, `condestable1675`, `borja1675` and `falces1678` agree in no plain number, `monterrey1675` in two (r = 17, p = 15). It is another key.
- It does not read the French letter of the baron Des Mottes of 19 April 1679 (contributor, #6043 and #6048).
- Source: https://github.com/coforfe/cifra-monterrey-1675 (commit 53fcbe4).

## 3. Seven sheets in the papers of the Marquis of Santa Cruz (not transcribed)

Archivo Histórico de la Nobleza, SANTA CRUZ, C.57. Our sweep of November 2026 had met both units and noted D.172 as a key sheet (`research/sweep_2026-11_spain_nobility_aca/README.md`). The list is the contributor's (#6047).

| Document | PARES unit, image | What it is | Date |
|---|---|---|---|
| D.132 | 12881937, image 7 (back: 8) | with the Marquis del Viso and an accountant "Talber(?)" | 1640 |
| D.141 | 12881937, image 28 (back: 29) | with the Marquis del Viso | none |
| D.142 | 12881937, image 30 (back: 31) | with the Marquise of Bayona, the Marquis del Viso and the Duke of Tursi | May 1635 |
| D.172 | 12881969, not opened | key sheet, note "cifra vieja" (catalogue) | none |
| D.179 | 12881969, not opened | as D.142, perhaps a second copy (catalogue) | May 1635 |
| D.184 | 12881969, not opened | with the Marquis of Bayona (catalogue) | none |
| D.185 | 12881969, not opened | key sheet (catalogue) | none |

The key in `targets/santacruz1635` is another sheet (C.53, D.1, item 46). The useful next step is a copy of D.142 checked against D.179.
