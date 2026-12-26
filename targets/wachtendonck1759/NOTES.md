# Wachtendonck to van Eyck, 1759 (BayHStA, Gesandtschaft Paris 111): a small homophonic key from one name already in clear

Status: no write-up. **One passage already known in clear** (written above the figures at the time); **the other decoded, not read**.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents
Bayerisches Hauptstaatsarchiv, Gesandtschaft Paris 111 (political correspondence, 1759). No image is in this repository.

- Image 054: postscript of the letter from Mannheim of 12 February 1759 (the letter starts on image 053). 17 numbers, with "Le Cardinal de Bern[is]" above them.
- Image 117: inner page of a letter of June 1759. Image 116 is dated Schwetzingen, 16 June, and image 118 is signed Wachtendonck; that the three images are one letter is our reading of their sequence. 15 numbers, no clear text on images 116 to 118.
- Image 044 (31 January 1759): the writer says that he encloses a cipher for their correspondence. The cipher table itself was not seen.

## Key
`key.tsv`: 14 numbers, 11 letters, from image 054 alone, one number a letter: `lecardinaldebrnis` (no number for the e of "Bernis", our alignment). Repeated numbers agree (20 = l, 47 = n, 48 = r). No held-out test of the key exists: there is no second passage with clear text among the images looked at.

## Image 117
The frozen key covers 8 of the 15 numbers (53.3%):

    46 48 39 29 32 42 59 05 41 27 48 14 17 23 21
    .  r  .  i  e  .  .  d  .  a  r  i  a  .  .

No value was added. A control with shuffled keys is not possible (fewer than 30 covered numbers). **Decoded, not read.**

**Conjecture, made after the measure and not counted.** The 15 numbers have the length of *projetdemariage*, and 7 of the 8 known letters fit it. The eighth does not: 05 is d in the key and would be e here (or 59 = d and the e left out after 05, as in "Bernis"). It is not part of the reading.

## Protocol
`verification/PREREG.md` (rule and thresholds, in French) and `apply.py` were hashed with the key before image 117 was opened (`verification/GEL.txt`; local hashes only). A first crop of the second line of image 117 cut the figures; both readers used a second crop.

## Prior work
Searched 24 December 2026: this repository (main 295b73cc), open and closed pull requests for "Wachtendonck" and "Eyck", one web search, DECODE public search for "Wachtendonck" (only British Library intercepts of 1732, records 8043 and 8045, among those seen; the search for "Eyck" returned no readable page), our own folders. No key or reading of these passages was found. Editions of the Palatine correspondence were not consulted. `eyck1756` (same recipient) has a different key: there 5 is a.

## Looking further
Images 001 to 116 were looked through on reduced sheets and a few full pages; no other run of numbers was noticed, which is not proof that there is none. Other volumes of the same correspondence were not searched.
