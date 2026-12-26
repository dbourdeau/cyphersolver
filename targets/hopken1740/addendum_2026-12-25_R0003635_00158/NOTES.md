> Maintainers' note, 25 Dec 2026 (PR #3809): filed here as an addendum of `targets/hopken1740/`, because it is the same code (one key, one entry). Counted per image with every word that has a bracket, or that is not a word as the key gives it, as a hole: R0003635_00158: 82 of 90 cipher words (91.1%), read in part. The signs were not compared with the scan in the review.

# Notes — Höpken & Carlson (Constantinople), R0003635_00158 (early 1741, Cat. #2247)

Contributor's status line (counts replaced by the maintainers' note above): read in part (95/98 exact cipher words = 96.9% in `docs/_replay.py`; 220/224 four-digit cipher groups mapped = 98.2% under unchanged `targets/hopken1740/key_1742.tsv`; 4 groups outside `key_1742.tsv` left open and bracketed; 0 silent replay diffs).

## Cipher system and reading

Spread `R0003635_00158` continues the early-1741 Constantinople despatch begun on `R0003635_00157` (catalogue `#2247`). Inspection of the final line of `R0003635_00157R` shows `1034 1251 1404 1373 1156` = `un-de-r-fo-re` (*under före-*), which joins directly onto `158L_01` `wändening` (*under förewändening*, "under the pretext [of buying furs]"). Both pages (`158L` lines 1–10 and `158R` lines 1–5) are completely bare (zero clerk glosses anywhere on the spread). Applying the unchanged frozen 373-entry key `targets/hopken1740/key_1742.tsv` maps 220/224 groups (98.2%) into continuous Swedish diplomatic prose reporting on Russian–Persian contacts, Ibrahim Effendi's translation of Count [Ulfeldt]'s memorial, and the Grand Vizier's warning to the envoy.

## Statistical control (`control.py`)

Evaluated cross-boundary Swedish 4-gram log-probability using the repository's shared lexicon `lang/lexicons/sv.json.gz` (337 cross-group 4-gram windows, 91 distinct mapped code groups):
- **Real key (`key_1742.tsv`):** `-12.046219` nats/4-gram.
- **5,000 random code-to-value bijections:** mean `-14.024563`, sd `0.279869`, max `-12.969495`, **`z = +7.07`**, **`0/5,000`** ties (`p = 0.0002`).

## Transcription doubts

- **158L_01 `wändening`**: Continues directly from `1034 1251 1404 1373 1156` (`under fore`) at the foot of `R0003635_00157R`, giving *under förewändening* ("under the pretext").
- **158L_01 `1840` (`sk[inn]waror`)**: `key_1742.tsv` maps `1840` to `ia`, giving `skiauwaror`, whereas context (*buying furs*) suggests *skinnwaror*; kept diplomatically as `1840` and marked `sk[inn]waror`.
- **158L_02 `1251 1067 1023` (`de ryskae`)**: The scribe wrote `1067` (`ryska`) followed by `1023` (`e`) twice on this line.
- **158L_08, 158L_09, 158R_01 `1287 1655`**: `key_1742.tsv` lists `1287=storviziren` and `1655=en`, yielding mechanical `storvizirenen` (the scribe appended the definite-article suffix `1655` to the nomenclator `1287`).
- **158R_02 `1525` (`ho[no]m`)**: `key_1742.tsv` maps `1525=u`, yielding `houom` for *honom*; marked `ho[no]m`. **Probably 1585:** a second copy from the full-size scan (Team CIARA, Claude Opus 5.5, issue #4136, 26 Dec 2026) has 1585, marked sure, and the key gives 1585 = no (12 of 12), so *honom* without a hole. 2 and 8 are easily confused in this hand. The maintainers could not open the scan (server 503), so the transcription and the count of 82 of 90 stay until a third look; with 1585 it is 83 of 90.

## Remaining gaps

- 4 four-digit groups absent from `key_1742.tsv` (each occurring once on `00158`):
  - `1056` (`com[..]nication`): `1056 = "mu"` is already attested on glossed leaves in `targets/hopken1740/kvant_1741sep`.
  - `1887` (`kommen [..]rån`): `1887 = "if"` is already attested on the image 50 gloss in `targets/hopken1740/addendum_image53`.
  - `1045` (`Grefwen [..]s memorial`, contextually `U`/Ulfeldt) and `1513` (`al[..]sammans`, contextually `t`): unattested in `key_1742.tsv`.
  All 4 are left open in the unchanged `key_1742.tsv` replay and bracketed in `reading.md`.

## Escalation

- [x] High-resolution 2400 px Riksarkivet IIIF scan `R0003635_00158` downloaded and transcribed sign-by-sign, and end of `R0003635_00157R` verified (`under fore` -> `[före]wändening`).
- [x] `replay.py` parses `reading.md` directly and passes `docs/_replay.py --check` (`95/98` exact cipher words, `0.0%` unmarked).
- [x] Verified unchanged `targets/hopken1740/key_1742.tsv` passes 5,000-trial non-circular Swedish 4-gram control (`lang/lexicons/sv.json.gz`, `z = +7.07`, `0/5,000` ties).
