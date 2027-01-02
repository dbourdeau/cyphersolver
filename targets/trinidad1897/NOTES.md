# Four telegrams in the "Clave comandantes militares", Cuba, January 1897 (`trinidad1897`)

Status: read. 39 of 39 cipher words in four telegrams: 5417 4/4, 5338 16/16, 5339 7/7, 5340 12/12. In 16 of the 39 words one sign occurs only once in the four texts; without these words 23 stay.
Key state: complete for the signs that occur (57 signs; *j*, *k*, *w*, *x* and *y* do not occur).

Archivo Histórico de la Nobleza (Toledo), papers of the Counts of Toreno, TORENO,C.7,D.1 (PARES 4036120, forms 90, 91 and 92, images 47 and 48) and TORENO,C.7,D.2 (PARES 4036122, form 166, image 100). Catalogue 5338, 5339, 5340 and 5417.

[Cipher](transcriptions/) · [key](key.tsv) · [key output](decryptions/) · [readings](readings/) · [English](translations/) · [count](counts.tsv) · [script](replay.py)

## What they say

- **5417**, 3 January, Havana to Colonel Lara at Trinidad: does the command of the Regiment Alfonso XIII suit him?
- **5338**, 14 January, Antonio Cano at Trinidad to Havana, for Lara: cane was burned on the farms of a sugar mill, the fire was soon out, and he does not think that insurgents did it. He has allowed Stillman to send an alarming telegram that asks for permission to grind.
- **5339**, 16 January: the irregulars were already coming back with cattle; they spend the night at Guáimaro.
- **5340**, 17 January: Cano goes out on operations and takes position at Condado. Volunteers and a small number of soldiers defend Trinidad. Valcárcel gets the command.

*{Braces}* in the files: in clear on the form. *⟦Brackets⟧*: in cipher.

## Key

Two figures for one letter. Common letters have up to five signs. `00` fills the last group of a run and means nothing. The signs are sent two by two, in groups of four figures. It is neither the table of `toreno1897` nor the *Cifra especial* of `campos1897`.

## How it was read

Carlos Ortega (coforfe), with Claude, issue #6019, 1 January 2027. impossiblebearclaw had tried the keys of `toreno1897` and `campos1897` on these four in December 2026 and had noted that they share another key.

After the clear word *coronel* stand four signs, 47 31 32 92 in 5338 and 18 92 44 53 in 5339. Sign 92 falls on both *a*'s of *Lara*, the man to whom the first telegram is addressed. These letters turn the head of 5340 into "coronel Lara que", and the rest follows word by word.

## What was checked

- Our own script gives every letter of every cipher word from `key.tsv`: 211 letters, 57 signs, 18 of them seen once. No sign has two values.
- The groups are 9, 48, 17 and 37, as the forms state.
- An older partial copy of the same forms (`../toreno1897/reproduce_controls.py`, impossiblebearclaw, made before this reading) has the same figures in 5339, in 5340 and in the one run of 5338 that it has. In 5417 it has seven groups with faults (1741 4713 ... 2751); this copy has the nine groups of the form.
- Telegram 5408 of 17 January (`../toreno1897/readings/5408.md`) speaks of "Mr. Stillman, dueño ingenio Trinidad" and the permission to grind burned cane. That sentence is in clear there; only *cómo desea resuelva* is in cipher. It was found after the reading. It changed one letter: the contributor first had *volver* and now has *moler* (sign 14, seen once).
- Statistical check (`docs/_validate.py`, `validation.tsv`): pass. The reading scores far above random keys and above keys fitted to shuffled signs.
- One web search on 2 January 2027 for the names and the key's name: no earlier reading. FRUS, Weyler's *Mi mando en Cuba* and other literature were not searched for these four.

Not checked: the scans in PARES, which were not opened in the review. No person has checked the figures.

## Transcription doubts

- IHH ob (5340, after *reunido*) - read: as written, not understood; checked: image (contributor), decode (the key does not touch it); it stands in clear and is not a cipher hole.
- 14 (5338, in *moler*) - read: 14; checked: image (contributor), decode; seen once; *volver* would fit the grammar too, 5408 decides for *moler*.
- Stilman (5338) - read: Stilman, as the signs give it; checked: image (contributor), decode; taken for Stillman of 5408.

Inferred, not proved: the *central* of 5338 is the Trinidad mill, and Guáimaro is the estate near Trinidad and not the town in Camagüey (contributor).

## Remaining gaps

None in cipher.

## Escalation

- [x] siblings: the other telegrams of the file are in `../toreno1897` and `../campos1897`, in other keys
- [x] clear-pages: 5408, in clear, tells the story of 5338 three days later
- [x] known-keys: the tables of `toreno1897` and `campos1897` were tried and do not fit
- [x] print: nothing found (see above for what was not searched)
- [x] key-rebuild: complete for the signs that occur
- [x] retry: all four read with one table

## Provenance and licence

Transcription, key, readings and English: Carlos Ortega (coforfe), with Claude, [issue #6019](https://github.com/dbourdeau/cyphersolver/issues/6019) and [repository](https://github.com/coforfe/telegramas-trinidad-1897) (commit 7ea0a1f); texts CC BY 4.0, code MIT. `replay.py` was written by the review. Documents: España, Ministerio de Cultura, Archivo Histórico de la Nobleza; no image is kept here.
