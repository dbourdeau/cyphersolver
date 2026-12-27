# Four sheets of a Czechoslovak course in codebreaking, about 1951 (HCPortal 725-728)

Status: read. All 967 letters of the four sheets come out of the keys with nothing corrected.
Key state: recovered in full. Four Vigenère keys of 13 letters, each a run through the alphabet in steps of two.

Archiv bezpečnostních složek (Prague), ZSGS, box BF388a, 27-19/6-099. HCPortal records [725](https://api.hcportal.eu/api/cryptograms/725), [726](https://api.hcportal.eu/api/cryptograms/726), [727](https://api.hcportal.eu/api/cryptograms/727), [728](https://api.hcportal.eu/api/cryptograms/728) ("Cryptogram in 12 72" to "12 75"), listed there as not solved. The photographs are linked, not copied. Not in the catalogue.

[Keys](key.tsv) · [script](decode.py) · transcriptions, key outputs, readings and translations in [texts/](texts/). The grilles of the same box are in [abscourse1951_grilles](../abscourse1951_grilles/NOTES.md).

## What they say

The same news item four times: at the preliminary talks of the deputy foreign ministers in Paris, the United States, Britain and France refuse to discuss the Atlantic Pact and the American bases.

The contributor connects it with the talks at the Palais Rose, Paris, March to June 1951. The sheets are undated; if this is right, they are from spring 1951 or later. HCPortal dates the box to about 1952.

## Keys

| Sheet | Letters | Key | Step | End mark | Pencil note |
|---|---|---|---|---|---|
| 725 | 244 | NLJHFDBZXVTRP | -2 | TECKA | A/N doleva |
| 726 | 241 | PNLJHFDBZXVTR | -2 | XX | A/P doleva |
| 727 | 243 | EGIKMOQSUWYAC | +2 | STOP | A/E doprava |
| 728 | 239 | IKMOQSUWYACEG | +2 | none | Zákl. poloha A/I doprava |

Plain letter = cipher letter minus key letter. The steps of two give 13 letters before the key repeats, and the sheets are written in rows of 13.

## How they were read

Gustav Fagerlind, working with Claude, found the period from the index of coincidence of sheet 725 (0.057 at 13 against 0.040 overall). Letter frequencies of Czech gave the shifts, and then the steps of two showed. The other sheets went the same way.

## What was checked

- The maintainers' review of 23 December 2026 enciphered the four texts with the four keys and compared all 967 letters with the photographs. They agree.
- The pencil notes on the sheets confirm the keys: A stands under the first letter of the key, and *doleva* (left) or *doprava* (right) is the direction. The keys were found without them.

## Prior work

The contributor found no reading of these four. Other sheets of the box were read by Zijian Zeng (github.com/ArtificialZeng/history-unlocked-ai: 615, 696, 849, 851, 852).

## Transcription doubts

- 728, rows 9-10, a Y written over an F - read: Y; checked: image, decode.

## Remaining gaps

None.

## Provenance and licence

Transcription, keys, readings and translations: Gustav Fagerlind with Claude, issue #3240, CC BY 4.0 (stated on 25 December 2026). Rows of 13 and the script were laid out in the review.
