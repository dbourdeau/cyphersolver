# Notes — Höpken & Carlson Bare Code 2 Spreads (`R0003635_00110`, `00111`, `00112`, `00159`, Cat. #2247)

An addition to `targets/hopken1740/`, using the parent folder's `../key_1742.tsv` (373 entries, built by D. Bourdeau and lccompany) unchanged. No parent key or reading file is modified.

- **Source:** Stockholm, Riksarkivet, Diplomatica Turcica, `SE/RA/2119/2119.1/I/9/26` (`R0003635`), images `00110`, `00111`, `00112` (Despatch No. 5, `Pera i Constantinople d. 14/25 febr: 1741`, continuing `00109`) and `00159` (`Pera i Constantinople d. 21 febr / 4 Martz 1741`), catalogue #2247. Image URLs and SHA-256 hashes are in `sources.tsv`.
- **No contemporary gloss:** Adjacent leaves (`00108` cover sheet, `00113–00114` bare *Doublette*, `00160` blank) were checked and contain no contemporary Stockholm chancery gloss.
- **Per-image word counts** (continuous Swedish reading in `reading.md`, joined across line ends; a word counts as read only if `../key_1742.tsv` gives all of it and it is a real Swedish word; every word with an open code, bracketed letter, or non-Swedish form counts as a hole):

| Image | Date | Groups (mapped) | Words read | State |
|---|---|---|---|---|
| `R0003635_00110` | 14/25 Feb 1741 | 172 (168) | 48 of 62 (77.4%) | read in part |
| `R0003635_00111` | 14/25 Feb 1741 | 458 (440) | 139 of 170 (81.8%) | read in part |
| `R0003635_00112` | 14/25 Feb 1741 | 252 (238) | 73 of 99 (73.7%) | read in part |
| `R0003635_00159` | 21 Feb / 4 Mar 1741 | 54 (54) | 17 of 19 (89.5%) | read in part |

- **Replay:** `python3 docs/_replay.py hopken1740/addendum_2026-12-25_R0003635_00110-00159 --check` parses `reading.md` directly against `../key_1742.tsv` and `transcription.txt` with `0.0%` unmarked.
- **Control:** `control.py` runs a deterministic 5,000-trial cross-group-boundary Swedish trigram control over `lang/lexicons/sv.json.gz` (`z = +7.173`, `0/5,000` ties, `p = 0.0002`).
- **Key provenance note:** By `../key_1742.tsv`'s own labels, 68 of the 900 mapped group occurrences rest on `single` or `mixed` rows. Clear-only prose lines (`110L13-19`, `110R01-18`, `111L03-08`, `112L04`, `112L11-16`, `112R11-16`, `159L01-17`, `159R05-12`) are omitted from `transcription.txt` and noted there.

## Transcription and reading notes

- `110L02`, `110L05`: `1436 1324 1282` decodes `pa-et-er` under `key_1742.tsv` (because `key_1742.tsv` changed `1324` from `pp` to `et` for the French Khan's letter; in `key.tsv` `1324 = pp`, giving `papper`). Marked `pa[pp]er` and counted as a hole.
- `111L18`, `111R12`: `1287 1655` decodes `storviziren-en` (doubled definite ending because `1287` in `key_1742.tsv` already carries `-en`). Marked `[storvizirenen]` and counted as a hole.
- `111R09`: `1530` (in `1551 1530 1532`) — ink clearly shows `1530` (possibly a scribal slip for `1532` `la` in *talat*); kept verbatim as `1530` and marked `ta[..]t`.
- `111R19`–`112L01`: `angelägnare` splits across the page turn between image `00111` (`[angeläg-]`) and image `00112` (`[-nare]`); both halves are bracketed and counted as holes on their respective images.
- `112L07`: `1139` (in `1139 1088`) — ink shows `1139` (context suggests *belägenhets*, where `1159 = gen` in `key_1742.tsv`); kept verbatim as `1139` and marked `belä[..]hets`.
- `1476 1508` (6 occurrences, followed by `han`/`hans` on `00111`, `00112`) is unmapped in `key_1742.tsv` (read `[Kiai]han` from context in `addendum_2026-12-21_R0003635_00109`); kept bracketed `[..][..]` and counted as a hole.
- `1045` (`112R02`, after `grefwen`) is unmapped in `key_1742.tsv` (read `[Bonneval]` from context in `00157`/`00193`); kept bracketed `[..]` and counted as a hole.
- Non-Swedish or defective forms produced verbatim by `../key_1742.tsv` (`st[i]len`, `fördr[i]sta`, `[pati]`, `[ergge]`, `[disamte]`, `[discourrs]`, `[ministere]`, `[nagit]`, `[upmarks]`, `[angelagon]`, `[acckt]`, `[ergiardt]`, `widr[i]gt`, and single-for-double/double-for-single consonant forms such as `innehå[ll]et`, `hå[ll]a`, `sku[ll]e`, `he[ll]er`, `my[c]ket`, `kunna[t]`, `föl[j]a`, `[j]ag`) are bracketed in `reading.md` and excluded from the read-word counts.

## Remaining gaps

- 24 unmapped code types (36 occurrences across the 4 spreads, led by `1508` ×7 and `1476` ×6) — blocker: `open-codes`; kept bracketed `[..]` in `reading.md` and `[...]` in `translation.md`.
- Defective/non-Swedish cipher forms listed above — blocker: `open-codes` / scribal or key-variant orthography; bracketed and excluded from read counts.

## Escalation

- [x] print: transcribed directly from 3200 px Riksarkivet IIIF scans (`sources.tsv`).
- [x] clear-pages: adjacent leaves `00108`, `00113–00114`, `00160` checked; no contemporary gloss.
- [x] known-keys: parent `../key_1742.tsv` applied unchanged; `docs/_replay.py --check` passes with `0.0%` unmarked.
- [x] siblings: checked all existing `targets/hopken1740/` spreads (`00109`, `00147`, `00157`, `00193`) and sibling addendum `00192-00200` for zero overlap.
