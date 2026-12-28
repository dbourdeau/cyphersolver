# Notes — durazo1920 (Catalogue #13002)

Status: **in progress** (read in part: 489/498 tokens decoded = 98.2%, 471/489 exact = 96.3%; 8 open codes / 9 occurrences remain unfixed).

## Source & Context
- **Archive**: Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/156, tomo II, PDF pp. 16, 17, 18, 19, 22 (four telegrams dated 16–21 April 1920).
- **Correspondents**: Col. Francisco R. Durazo (Orizaba, Veracruz) to the Undersecretary of War and Navy (Mexico City).
- **Prior art**: Listed as unsolved in Bernardo Montalvo's Zenodo index (version 4).

## Cipher Structure
- **Type**: Two-figure homophonic letter substitution (`20`–`67`) with a clean `+10` homophone block (`30–38` paired with `40–48`: `30/40=m`, `31/41=o`, `32/42=r`, `34/44=n`, `35/45=l`, `36/46=t`, `37/47=p`, `38/48=s`) plus three-figure prefix homophones (`220=c`, `221=e`, `222=h`, `223=a`, `224=d`, `228=i`, `344=n`, `463=u`) and a small set of open nomenclator/numeral codes (`01`, `16`, `57`, `65`, `461`, `602`, `605`, plus letter-pair quantity codes).
- **Extent**: 498 numeric cipher tokens across 23 interspersed runs in 4 telegrams (490 letter tokens using 41 recovered letter codes + 8 open nomenclator tokens).
- **Historical context**: Sent during the April 1920 Agua Prieta crisis in the Orizaba–Nogales–Santa Rosa–Esperanza corridor (Veracruz).

## Remaining gaps
- Eight rare/nomenclator codes (9 token occurrences out of 498 total tokens) remain open (`None` in `replay.py` and `[..]` in `reading.md`) because they appear too rarely to be uniquely forced without the original key sheet.

## Escalation
- Search neighboring 1920 Orizaba / Veracruz files in AHSEDENA (`exp. XI/481.5/156` and `exp. XI/481.5/321`) for additional telegrams of Col. Francisco R. Durazo in this same key to resolve the 8 open codes.
