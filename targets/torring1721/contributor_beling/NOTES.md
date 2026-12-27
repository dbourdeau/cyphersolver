# The leaf without decipherment (Wien 140, image 058), read with the code table in The Hague

Status: **read in part** (40 of 43 enciphered words, 0.930; two of the three open ones are persons). Added to [torring1721](../NOTES.md), found, copied, tested and decoded by Brice Dudout; nothing in his files is changed. By Andrew Beling (ajbeling), with AI agents, 25 December 2026. No person has checked it against the image.

[French](reading_fr.md) · [English](reading_en.md) · [word by word](decryption.txt) (`python decode.py`)

## What it says

Someone near the Elector writes to Count Törring. Törring has begun to use one of two bills of exchange; a third person denies having had the letter of advice; the hundred thousand florins must be made whole again for the person they are meant for, and thirty thousand are already spent; the Elector "has a secret purpose with it". The end, known in clear before, says that the Golden Fleece adds no lustre to the house of Bavaria and is not worth asking the Emperor for in person.

## How the cipher works

The code is that of [torring1718](../../torring1718/NOTES.md) with every number 27 higher, and it is the code of the table that d'Alonne made in The Hague in 1707 ([dalonne1712keys](../../dalonne1712keys/NOTES.md), scan 94, same numbers). 178.616.592 is *con* + *somme* + *s*, "consommés"; 616 *somme*, 739 *trente*, 746 *cent*, 747 *mille*, 651 *touchant* and 159 *change* come from the table.

**The clerk falls back on the older numbers.** 692.233 *une* is glossed on the leaf itself, but 692 is *un* only in the numbering of 1718; the newer number is 719. So also 693 *deux* and 23 *à*. We count 692 as glossed and mark the other two; without them it is 38 of 43 (0.884). The earlier count was 24 of 41; we divide two groups differently.

## What was happening

See `../../torring1718/contributor_beling/NOTES.md`. The leaf has no date; the letters around it are of 1721.

## Transcription doubts

- 750 in the glossed part is a person; the key of 1721 has *le*, the table of 1707 *Pape*. The Emperor is inferred: 723 in 1718, plus 27.
- 287.630: key *faut*, gloss *?au* and *t*; *vaut* is meant.

- 205 (058 left, line 1): *declaration*, but "lettre de change" is wanted, 204 *de*. Brice Dudout's two copies and we all see 205. Checked: image. A slip; not read.
- All other numbers of the leaf: looked at again on the full-size image, no difference from his copy.

## Remaining gaps

- 797 and 764, persons - blocker: no-key-material; the name list of the Munich code, or a glossed letter that uses them, would settle it. By the shift of 27 they are 770 and 737 of 1718; 737 was proposed as Duke Ferdinand.
- 205 - blocker: no-key-material; only another copy of the letter would show the right number.
- Date and writer - blocker: no-key-material; the leaf is a fragment.

## Credits

The clerk who wrote the decipherment over the letters of 1721-1722; d'Alonne (table of 1707); Karl de Leeuw, who found and described the table; Brice Dudout (leaf, copies, key); Andrew Beling, with AI agents (the words that the table opens, translation).
