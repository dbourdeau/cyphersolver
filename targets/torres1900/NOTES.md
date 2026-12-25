# torres1900: Limantour and General Luis E. Torres, October to December 1900: the "Clave Pineda"

Status: already solved at the time: all nine telegrams have a decipherment or a clear copy on the sheets or next to them. What the folder adds is the key.

CEHM-Carso, Mexico City, Fondo CDLIV (Colección José Y. Limantour), second series, 1900.4.15984-15995. General Torres was at Torín (Sonora). The sheet 15984 names the key "Clave Pineda".

[Transcription](transcription.txt) · [period decipherments](period_clear.txt) · [key](key_pineda.tsv) · [raw output](texts/decryption_pineda.txt)

This key was made and tested together with two others from the same papers: [zuniga1900](../zuniga1900/NOTES.md) and [garcia1900](../garcia1900/NOTES.md). The protocol, the frozen files and the results are in [zuniga1900/verification](../zuniga1900/verification/README.md).

## The key
Syllables in alphabetical order; a few words from 405. 70 frozen entries, 17 added after the test. The Zúñiga table has the same design and 35 numbers in common with this one. None of the 35 has the same value: they are two tables.

## Tests
- One telegram left out at a time: 88 of 95 groups right (0.926); best of 2,000 shuffled keys 0.105. The key had been corrected by hand before, so the score is not blind.
- Letter-triple score on telegrams held out, to beat all 2,000 shuffled keys: 15989 **pass**, 15993 **fail** (178 above). Not repeated.
- 15989 and 15993 do have a period clear (15990 and 15994). We opened them after the test. All the groups that the frozen key covers agree with them.

## Values added after the test
17 values from 15990 and 15994, marked in `key_pineda.tsv`. The frozen key is `../zuniga1900/verification/frozen/final/cle-P.tsv`.

## Limits
- 1910.23.306, a draft to "Pineda" in New York, uses five-figure groups. This key does not apply. Its groups are at the end of the transcription.
- No person has checked the transcription. All readers are the same model.

## Remaining gaps
- Groups without a value (91, 222, 231, 248, 264, 301, 406, 774, 814) - blocker: workable; the period clears may give some of them, no value was fixed here. The texts are known from the period clears.

## Escalation
- [x] siblings: the numbers from 15984 to 15995 opened. The file was not searched further.
- [x] clear-pages: 15985, 15990 and 15994 are the clear copies of 15984, 15989 and 15993; the others have the clear on the sheet or its second page.
- [x] known-keys: the Zúñiga table is another table (35 numbers in common, no value the same).
- [x] print: see Prior work; Narváez's book of 2019 not seen.
- [x] key-rebuild: 17 values added from 15990 and 15994 after the test.
- [n/a] retry: every text is known from its period clear, so there is no reading to try again.

## Prior work
Checked on 23 December 2026.
- This repository: the telegrams are not in `targets/`, the catalogue, `research/leads.json` or `research/latam_mexico/cehm_hits.json`. Pull requests and issues: nothing on the Clave Pineda or Torres.
- DECODE, public search: no record for Limantour, Luengas, Chilapa, Zacatecas or the shelfmarks. Narváez 2015: nothing.
- Web searches with the rare names (Oxtutla, Copalillo, Courmont, Dupin): inconclusive.
- **Not checked:** Narváez's book of 2019 (no copy at hand), Historia Mexicana 75/2, HCPortal, Cryptiana page by page.

No claim of priority.

## Images
CEHM's public viewer, no login. The scans are linked in `profile.json`, not copied.
