# leon1922: José G. León to "P. H. Rodríguez" (Félix Díaz), eight letters, January to October 1922

Status: read. 140 of 145 cipher words are clean (96.6 %). Each letter reaches the read bar; L2, L4 and L7 by the floor for short texts (2, 1 and 1 holes).

CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz). The letters are typed in clear; names, places and a few words are in two-figure numbers.

[Transcription](transcription.txt) · [key](key.tsv) · [checks](verification/README.md) · readings and English in [texts/](texts/)

| | Shelfmark | Date | Clean words | Period clear |
|---|---|---|---|---|
| L1 | [DCXXI.4.341.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/341/2/DCXXI.4.341.2.0001.jpg) | 25 Jan | 18 of 18 | slip, and pencil letters |
| L2 | [DCXXI.4.353.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/353/1/DCXXI.4.353.1.0001.jpg) | 1 Feb | 7 of 9 | glosses (key source) |
| L3 | [DCXXI.4.358.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/358/2/DCXXI.4.358.2.0001.jpg) | 4 Feb | 4 of 4 | three names at the foot |
| L4 | [DCXXI.4.362.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/362/1/DCXXI.4.362.1.0002.jpg) | 6 Feb | 9 of 10 | slip |
| L5 | [DCXXI.4.373.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/373/1/DCXXI.4.373.1.0001.jpg) | 20 Feb | 26 of 26 | glosses (key source) |
| L6 | [DCXXI.4.419.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/419/1/DCXXI.4.419.1.0001.jpg) | 21 Mar | 30 of 30 | glosses (key source) |
| L7 | [DCXXI.5.475.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/5/475/2/DCXXI.5.475.2.0001.jpg) | 11 May | 16 of 17 | none |
| L8 | [DCXXI.7.649.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/649/1/DCXXI.7.649.1.0001.jpg) | 31 Oct | 30 of 31 | slip |

**Seven of the eight letters were deciphered at the time**, in glosses or on slips filed with them. Only L7 has no period clear; the CEHM record says its "claves" are "no descifradas". This is a key rebuilt from period glosses, not an independent break.

## Key
One letter per number. The units and the band of tens (1-3, 4-6, 7-9) give the letter, so each letter has three numbers: L is 10, 20, 30; O is 48, 58, 68; E is 73, 83, 93. LL has its own numbers (74).

The glosses of L2, L5 and L6 give 254 pairs, 51 numbers and no contradiction. The other numbers of each band follow by the rule. J (13) and Y (41) are not in the glosses; they come from the slip of L8, after the test. The numbers ending in 4 (tens 1-3) and in 0, 2, 7, 8 (tens 7-9) do not occur.

targets/felicista1922 uses a table of the same design with other letters. That key does not fit here.

## Test
The key was frozen, then applied once to L7 and L8, copied blind. It scores -2.920 against -3.859 for the best of 1,000 shuffled keys, and 239 of 244 groups are in it. Pass. L1 and L3 pass as well. See [verification](verification/README.md).

## Counts
A cipher word is clean when every group is legible and in the key and the output is the word itself. Without J and Y, which were added after the test, the count is 135 of 145 (0.931), and 14 of 17 for L7. `python3 scripts/decrypt.py` gives both.

Not clean:
- L2 *Lic*: the typist left out a figure (10 :7 43).
- L2 *Gral*: typed 19 28 35 30, *ural*. The gloss reads "Félix Pérez".
- L4 *Sierra*: 73 was left out; an *e* is added by hand.
- L7 *Zaragoza*: the third number is cut off.
- L8 *Nicolas*: typed *Nicolos*. The slip has Nicolas.

## Transcription doubts
- `?7` (L2.01, *Lic*) - read: ?7; checked: image, decode, transcription; the typist typed 10 :7 43, so a figure is missing on the page itself; the sense wants an i (17, 27 or 37); left open
- `1?` (L7.09, *Zaragoza*, third number) - read: 1?; checked: image, decode, transcription; cut off at the right edge, and the one difference between the two blind copies; the maintainers' review of PR #3276 saw the same on the scan; the sense wants an r (18); left open

The copies do not differ anywhere else: 351 numbers of the held-out letters and 268 of the glossed letters (verification/README.md)

## Remaining gaps
- Lic and Gral (L2), Sierra (L4), Nicolas (L8) - blocker: no-key-material; the typist left out or mistyped a figure in the cipher itself
- Zaragoza (L7), third number - blocker: illegible; cut off on the right

## Limits
- The letters give the place of the addressee as "N.O."; New Orleans is our expansion.
- In L7 the names of the four officers (Enrique Martínez Castro, José Contreras, Fernando Soto, P. Castillo) rest on the key alone. We have not found these men elsewhere.
- L3: the third name at the foot is "de la Hoz"; the cipher gives *Ariza*.
- L6: the gloss reads "la división"; the cipher goes on, *la Div Arenas*.
- L5: the gloss has "Vega Vernal"; the cipher has *Bernal*. *Castaño* is typed with an N.
- Only the sentences with cipher are given. The rest of the letters is in clear.
- No person has checked the transcription or the reading. All readers are the same model.

## Prior work
Checked on 22 and 23 Dec 2026. No reading of these letters found in this repository (targets, catalogue, pull requests, issues), in Narváez 2015 (Documenta & Instrumenta 13; its text does not name León or these shelfmarks) or by web search. The CEHM records summarise the letters and name several of the men, from the period clear. In a list of undeciphered DECODE records made on 17 Dec 2026 there is none from this fonds; DECODE itself was not searched again. **Not checked: Narváez's book of 2019**, HCPortal, Cryptiana. No claim of priority.

## Images
CEHM's public viewer, no login. The footer says "Todos los derechos reservados" and no terms of use were found. The scans are linked, not copied.
