# Le Figaro, L. C. 15 — Additional Open Notices (Cat. 5846, 5866, 5868, 5683)

Status: read in part (10 of 32 cipher words exact in replay, 31.25%; 124/131 cipher units mapped under frozen `LC15` table + provisional singleton `n = z`; `5683` decoded, not read; 5,000-trial non-circular French bigram control z = +8.32, 0/5,000 exceedances).

This target stages four previously unincluded *Le Figaro* `L. C. 15` notices from 1879–1881 (`5846`, `5866`, `5868`, `5683`), transcribed directly from Didier Müller's public BnF Gallica crops and replayed mechanically under the frozen `targets/figaro1879lc15/key.tsv` table extended only by the provisional singleton `n = z` (`[é]cri[v]ez` in `5866`). Following the PR #3558 review convention of `targets/figaro1879lc15`, open signs `i` (6 occurrences across `5846` and `5683`) and `l` (1 occurrence in `5866`) are left blank in `key.tsv`, and every abbreviation expansion, `5 = m/v` slip, open-sign span, and `M. B.` initial is bracketed as a hole.

## Notice Summary

| Catalogue | Date | Crop | Exact Words | Reading |
|---|---|---|---|---|
| 5846 | 1879-08-09 | `18790809-LC15.jpg` | 4/7 | Triste sans […] plus aimée, mil[le] bais[ers]. |
| 5866 | 1879-10-15 | `18791015-LC15.jpg` | 4/8 | Oncle mort, suis s[eu]le, [é]cri[v]ez, [v]ais bien. [M. B.] |
| 5868 | 1879-10-21 | `18791021-LC15.jpg` | 2/9 | Merc[i], cher ador[é], qu[el] bon […] re[v]en[ir], mil[le] b[aisers]. |
| 5683 | 1881-04-24 | `18810424-LC15.jpg` | 0/8 | t[ou]j[ours] s[ou]ff[ran]ce […] […] [d] désol[é], t’ad[ore]. [M. B.] |

## Transcription doubts

- `5846` (`5iogiui60`): read `[…]`; checked: image, decode. Contains three occurrences of the open sign `i`; under the `i = o` proposal (`figaro1879lc15/NOTES.md`) and `5 = v`, `5io` would read *vos*, but `giui60` remains unclear.
- `5866` (`0l2m`, `h675mn`, `5370`): read `s[eu]le`, `[é]cri[v]ez`, `[v]ais`; checked: image, decode. Sign `l` is left open (`s?le`), `n = z` is a provisional singleton, and `5` prints `m` for `v` (consistent with `5859`/`5861` `[Vais]`).
- `5868` (`r6m54y`, `6m5mg`): read `[…]`, `re[v]en[ir]`; checked: image, decode. `r6m54y` (`hremfm` under `r = h`, `5 = m`) is left open; `6m5mg` (`remen`) matches `5865` (`remenu` -> `[revenu]`).
- `5683` (`9iu`, `oi44hm`, `8y7imo`, `982dg`): read `t[ou]j[ours]`, `s[ou]ff[ran]ce`, `[…]`, `[…]`; checked: image, decode. Three occurrences of open sign `i` support `i = o` (*toj*, *soffce*), but `i` is kept blank in `key.tsv` and the notice is classed `decoded, not read`.

## Remaining gaps

- **Open signs `i` (6x) and `l` (1x) plus telegraphic abbreviations across all four notices** (`blocker: open-codes`): `i` (`5846` 3x, `5683` 3x) and `l` (`5866` 1x) lack independent clear-text confirmation outside contextual proposals (`i = o`, `l = eu/e`), and heavily abbreviated telegraphic French words exceed the short-text 2-hole rule.
- **Unresolved segments `5iogiui60` (`5846`), `r6m54y` (`5868`), and `8y7imo 982dg` (`5683`)** (`blocker: too-short`): Short telegraphic notices with no surviving clear correspondence.

## Escalation

- [x] siblings: Cross-checked all 12 notices in `targets/figaro1879lc15/` (`5859`, `5861`, `5568`–`5578`, `5865`) and confirmed zero overlap with `5846`, `5866`, `5868`, `5683`.
- [x] known-keys: Applied the frozen `targets/figaro1879lc15/key.tsv` table without altering any existing sign value, adding only the provisional singleton `n = z`.
- [x] print: Checked Didier Müller's *Le Figaro* index, Reinhard (`aureleindicia/figaro-cryptogrammes`), and Navarro Leiva (`Dani-Navarr0/Ciphers`); all four notices remain open/partial in prior work.
- [n/a] clear-pages: Newspaper classified notices have no accompanying clear manuscript pages.
- [x] key-rebuild: Verified bidirectional mechanical replay (`replay.py` and `docs/_replay.py --check`, 0 unmarked differences) and non-circular 5,000-trial French bigram permutation control (`control.py`).
- [ ] physical: Resolving the remaining telegraphic abbreviations and open signs `i`/`l` would require locating the correspondents' private key or additional full-length *L. C. 15* notices in *Le Figaro*.
