# Notes — Höpken & Carlson Bare Code 2 Spreads (`R0003635_00192`, `00198`, `00199`, `00200`, Cat. #2247)

An addition to `targets/hopken1740/`, using the parent folder's `../key_1742.tsv` (373 entries, built by D. Bourdeau and lccompany) unchanged. No parent key or reading file is modified.

- **Source:** Stockholm, Riksarkivet, Diplomatica Turcica, `SE/RA/2119/2119.1/I/9/26` (`R0003635`), images `00192` (bare spread preceding `00193`) and `00198`, `00199`, `00200` (Despatch No. 8, `3/14 Mars 1741`, `Öfwer Venedig`, `ankommit d. 29 Maj 1741`), catalogue #2247. Image URLs and SHA-256 hashes are in `sources.tsv`.
- **No contemporary gloss:** Adjacent leaves (`00194` blank, `00201–00203` bare continuation of Despatch No. 8, `00204` blank) were checked and contain no contemporary Stockholm chancery gloss.
- **Per-image word counts** (continuous Swedish reading in `reading.md`, joined across line ends; a word counts as read only if `../key_1742.tsv` gives all of it and it is a real Swedish word; every word with an open code, bracketed letter, or non-Swedish form counts as a hole):

| Image | Date | Groups (mapped) | Words read | State |
|---|---|---|---|---|
| `R0003635_00192` | early Mar 1741 | 457 (433) | 134 of 177 (75.7%) | read in part |
| `R0003635_00198` | 3/14 Mar 1741 | 88 (87) | 29 of 35 (82.9%) | read in part |
| `R0003635_00199` | 3/14 Mar 1741 | 384 (372) | 130 of 152 (85.5%) | read in part |
| `R0003635_00200` | 3/14 Mar 1741 | 571 (556) | 193 of 221 (87.3%) | read in part |

- **Replay:** `python3 docs/_replay.py hopken1740/addendum_2026-12-25_R0003635_00192-00200 --check` parses `reading.md` directly against `../key_1742.tsv` and `transcription.txt` with `0.0%` unmarked.
- **Control:** `control.py` runs a deterministic 5,000-trial cross-group-boundary Swedish trigram control over `lang/lexicons/sv.json.gz` (`z = +7.695`, `0/5,000` ties, `p = 0.0002`).
- **Key provenance note:** By `../key_1742.tsv`'s own labels, 108 of the 1,448 mapped group occurrences rest on `single` or `mixed` rows. Clear-only prose lines (`192L07-09`, `192L13`, `198S01`, `199L10-12`, `199R03-11`) are omitted from `transcription.txt` and noted there.

## Transcription and reading notes

- `192R02`: `1602 1220 1613 1248 1876 1532` decodes `wa-k-c-m-he-t` (`wakcmhet`); marked `wak[sa]mhet` and counted as a hole.
- `192R09`: `1293 1408 1404` decodes `d-la-r` (`dlar`); kept verbatim as `[dlar]` and counted as a hole.
- `192R14`: `1101 1125 1471` decodes `wi-l-ga` (`wilga`); marked `wil[j]a` and counted as a hole (similarly `[j]ag` on `198S04`, `föl[j]ande` on `199L02`).
- `200R05`: `1794 1315 1765 1561` decodes `o-for-dro-ge` (`ofordroge`, final suffix cropped/faint at right edge); marked `[ofordroge]` and counted as a hole.
- `200R07`: `1062 1316` decodes `s-sa` (`ssa`); marked `[ssa]` and counted as a hole.
- `200R15`: `1832 1551 1125 1242` decodes `prince-ta-l-te` (`princetalte`, likely a code slip for `bemälte`/`omtalte`); kept verbatim as `[princetalte]` and counted as a hole.
- `1287 1655` (`storviziren-en`, 8 occurrences) and `1067 1023` (`ryska-e`, 2 occurrences) carry doubled endings from `key_1742.tsv`; marked `[storvizirenen]` and `[ryskae]` and counted as holes.
- All other defective or non-Swedish cipher forms (`[annua]`, `comportera[t]`, `[bem]`, `[win]`, `[pati]`, `[halre]`, `[accktatt]`, `[ricke]`, `[fördelaccktig]`, `[arbekr]`, `[dage]`, `[upnesningar]`, `[hacker]`, `[dets]`, `[naha]`, `[constancturerne]`, `[ministerrne]`, `[sand]`, `[omstande]`, `[ricket]`, `[conncencturerne]`, `[defalliancen]`, and single/double-consonant variants `sku[ll]e`, `innehå[ll]et`, `he[ll]er`, `tilfä[ll]et`, `my[c]ket`, `present[e]ra`/`present[e]rad`) are bracketed in `reading.md` and excluded from the read-word counts.

## Remaining gaps

- 40 unmapped code types (52 occurrences across the 4 spreads, led by `1640` ×5, `1136` ×3, `1637` ×3, `1772` ×2, `1045` ×2, `1619` ×2, `1855` ×2) — blocker: `open-codes`; kept bracketed `[..]` in `reading.md` and `[...]` in `translation.md`.
- Defective/non-Swedish cipher forms listed above — blocker: `open-codes` / scribal or key-variant orthography; bracketed and excluded from read counts.

## Escalation

- [x] print: transcribed directly from high-res Riksarkivet IIIF scans (`sources.tsv`).
- [x] clear-pages: adjacent leaves `00194`, `00201–00204` checked; no contemporary gloss.
- [x] known-keys: parent `../key_1742.tsv` applied unchanged; `docs/_replay.py --check` passes with `0.0%` unmarked.
- [x] siblings: checked all existing `targets/hopken1740/` spreads (`00109`, `00147`, `00157`, `00193`) and sibling addendum `00110-00159` for zero overlap.
