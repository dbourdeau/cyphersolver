# Notes — Höpken & Carlson (Constantinople), R0003635_00158 (early 1741, Cat. #2247)

Status: read in part (220/224 four-digit cipher groups mapped = 98.2% under unchanged `targets/hopken1740/key_1742.tsv`; 4 unattested groups left open and bracketed; 0 silent replay diffs).

## Cipher system and reading

Spread `R0003635_00158` continues the early-1741 Constantinople despatch begun on `R0003635_00157` (catalogue `#2247`). Both pages (`158L` lines 1–10 and `158R` lines 1–5) are completely bare (zero clerk glosses anywhere on the spread). Applying the unchanged frozen 373-entry key `targets/hopken1740/key_1742.tsv` maps 220/224 groups (98.2%) into continuous Swedish diplomatic prose reporting on Russian–Persian contacts, Ibrahim Effendi's translation of Count [Ulfeldt]'s memorial, and the Grand Vizier's warning to the Russian/Austrian envoy.

## Transcription doubts

- **158L_01 `1840` (`sk[inn]waror`)**: `key_1742.tsv` maps `1840` to `ia`, giving `skiauwaror`, whereas context (*buying furs*) suggests *skinnwaror*; kept diplomatically as `1840` and marked `sk[inn]waror`.
- **158L_02 `1251 1067 1023` (`de ryskae`)**: The scribe wrote `1067` (`ryska`) followed by `1023` (`e`) twice on this line.
- **158L_08, 158L_09, 158R_01 `1287 1655`**: `key_1742.tsv` lists `1287=storviziren` and `1655=en`, yielding mechanical `storvizirenen` (the scribe appended the definite-article suffix `1655` to the nomenclator `1287`).
- **158R_02 `1525` (`ho[n]om`)**: `key_1742.tsv` maps `1525=u`, yielding `houom` for *honom*; marked `ho[n]om`.

## Remaining gaps

- 4 unattested four-digit groups (not in `key_1742.tsv`, each occurring once on `00158`): `1056` (`com[..]nication`, likely `mu`), `1045` (`Grefwen [..]s memorial`, likely `U`/Ulfeldt), `1513` (`al[..]sammans`, likely `t`), `1887` (`kommen [..]rån`, likely `if`). All 4 are left open in `key_1742.tsv` and bracketed in `reading.md`.

## Escalation

- [x] High-resolution 2400 px Riksarkivet IIIF scan `R0003635_00158` downloaded and transcribed sign-by-sign.
- [x] Verified unchanged `targets/hopken1740/key_1742.tsv` reproduces 220/224 groups with 0 silent replay diffs and passes 5,000-trial non-circular Swedish control (`control.py`).
- [ ] No further escalation required; ready for verification and PR submission.
