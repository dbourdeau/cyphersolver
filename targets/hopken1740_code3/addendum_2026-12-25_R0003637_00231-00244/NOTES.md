# Notes: R0003637, images 00231, 00236, 00240, 00244 (10/21 May 1742, Despatch no. 9)

An addition to `hopken1740_code3`, read with `../key.tsv` unchanged (work of `uppla`, PR #1428; no file of theirs is changed).

- **Source:** Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/28 (R0003637, catalogue 2244), images `00231`, `00236`, `00240`, `00244` (Despatch no. 9 `Doublette`, Edvard Carlson to the Chancery President, `10/21 May 1742`; see `sources.tsv` for 3000 px IIIF URLs and SHA-256 hashes).
- **Clear-only lines:** Pure clear-Swedish lines (`231L17–19`, `231R01–16`, `236L14–19`, `236R01–03`, `236R07–12`, `236R17–18`, `240L01–02`, `240L04`, `240L08–09`, `240R01`, `240R11–13`, `244L09–19`, `244R01–18`) are omitted from `transcription_*.txt` and included in `⟨...⟩` in `reading.md` for continuity.
- **Replay:** `docs/_replay.py hopken1740_code3/addendum_2026-12-25_R0003637_00231-00244 --check` reproduces with `0.0%` unmarked (`768/768` mapped units exact, `16` open-code occurrences).
- **Control:** 5,000-trial full-key Swedish bigram+trigram permutation control (`control.py`, repository `lang/lexicons/sv.json.gz`, 20,156 entries, `seed=17420521`): `real_score = -7.731285`, null mean `-8.426883`, SD `0.175105`, max `-7.846837`, **`z = +3.972`**, **`0/5,000` exceedances** (`p = 0.0002`).

## Per-image word counts

Every word containing brackets (`[NNNN: ?]` or `[key_output]`) is counted as not read (a hole):

| Image | Groups mapped | Cipher words read | Holes | State |
|---|---:|---:|---:|---|
| `R0003637_00231` | 181/183 (98.9%) | **83 of 86 (96.5%)** | 3 | `read` |
| `R0003637_00236` | 220/224 (98.2%) | **106 of 113 (93.8%)** | 7 | `read in part` |
| `R0003637_00240` | 283/292 (96.9%) | **129 of 142 (90.8%)** | 13 | `read in part` |
| `R0003637_00244` | 84/85 (98.8%) | **28 of 33 (84.8%)** | 5 | `read in part` |
| **Total** | **768/784 (98.0%)** | **346 of 374 (92.5%)** | **28** | |

## Scan re-check of every key-output discrepancy

Every place where the initial draft replaced the mechanical output of `../key.tsv` with a different word was re-examined on the 3000 px IIIF scans. Seven genuine scan-reading or clear-text segmentation errors were corrected; in all remaining places where the scan truly shows those exact digits, the literal output of `../key.tsv` is kept in brackets `[...]` in `reading.md` and the proposed interpretation is stated below as an explicit guess.

### Corrections verified on the 3000 px scans

1. **`231L10`** (formerly `[deels->dels]`): Scan shows `2020 1251 1753, nembl: 1673 1094 1403`. No cipher digit changed; the clear abbreviation `nembl:` (*nembligen*) sits between `1753` and `1673`. Key gives `var deel` (standard 18th-c. Swedish *deel*) followed by `⟨nembl:⟩ så vida`.
2. **`231R17`** (formerly `1366` -> `beva [ambassade->?]`): Scan clearly shows `1487 1159 1386 2292 1005 2754 1005` — the third digit of the third group is `8`, not `6`. With `1386=ka`, the key gives `bevaka hans kongl majts` ("safeguard His Royal Majesty's").
3. **`240L13`** (formerly `1281 1180 1526 1373 1666` -> `[1281: ?] [bastareder->bästa]`): Scan shows `1219 1027 1231 1180 1526 1373 1668 1443 2389 2900`. The third digit of `1231` is `3` (matching `3` in `1373` and `2389` on the same line, giving `1231=det`), and the fourth digit of `1668` has a closed upper loop matching `8` in `1180` and `2389` (`1668` is unmapped in `../key.tsv`). Key now gives `at på det bästa re[1668: ?] desamma [2900: ?]`.
4. **`240L14`** (formerly `2243` -> `[hon->snart]`): Scan clearly shows `2248 2292 war ankommen till 2239` — the fourth digit of the first group is `8`, not `3`. With `2248=snart`, the key gives `så snart han`.
5. **`240L15`** (formerly `1317` -> `[inkallpt->inkalladt]`): Scan shows `1928 1386 1442 1817 2436` — the second digit of the fourth group is `8`, not `3`. With `1817=ad`, the key gives `inkallad til`.
6. **`240L19`** (formerly `1696 1450 1545` -> `[gtlaper->talaom]`): Scan clearly shows `1698 1450 1575 1389 1527 1522` — the fourth digit of the first group is `8` (`1698=ta`) and the third digit of the third group is a crossed `7` (`1575=om`, identical to `1527` on the same line). Key gives `tala om affairer`.
7. **`240R06–07`** (formerly `1889 1971` -> `[hdt->godt]` and `[anelakt->annat]`): Scan clearly shows `1219 Det war snarare 1776 1589 1971` on `240R06` (the second digit of `1589` is `5`, identical to `1575` on the same line, and clear `Det war snarare` precedes `1776 1589 1971`), followed on `240R07` by `1259 1753 1260 1370 1168 1660 1748` (`än elakt teken`, previously mis-segmented as one word). Key gives `men iag viste honom at ⟨Det war snarare⟩ et godt än elakt teken` ("that it was rather a good than a bad sign").
8. **`236L01–02`** (clear-word placement): Scan shows clear `samt` at the end of `236L01` immediately after `1159 1640` (`vak`), before `1287 1034` (`[1287: ?]a`), yielding `et vak⟨samt⟩ [1287: ?]a` (guess: *et vaksamt öga*, matching `[1287: ?]onen` = *ögonen* on `231L14`).

### Places where the scan matches the transcribed digits (key output kept in brackets; guesses marked)

- **`231L15`** `1597 1403 1354 1504` -> `[fordatig]`: Scan clearly shows `1597 1403 1354 1504`. Guess: *fördächtig* (`../key.tsv` notes `1354` is mixed: `t`, `kt:6`, `ckt:4`).
- **`236L02`** `1661 1372 1402 1992 1522` -> `[roklser]`: Scan unambiguously shows `1372` (final `2` matches `1402` and `1522` on the same line). Guess: *rörelser* (likely scribal slip `1372=k` for `1373=re`).
- **`236R05`** `1443 1018 1696` -> `[detigt]`: Scan shows `1443 1018 1696` (the middle digits of `1443` match the scribe's `4`; `1473` is absent from `../key.tsv`). Guess: *flitigt*.
- **`236R15–16`** `1662 1225 / 1015 1005` -> `[sagtmigsiens]`: Scan clearly shows `1662 1225` (underlined in ink at the end of `236R15`) followed by `1015 1005`. Guess: *säker* / *försäkrad* (`1662=sagtmig` is a single-gloss entry in `../key.tsv`).
- **`240L05–06`** `1094 / 1342 1621 1757 1034 1958 1976` -> `[vicachnyakov]`: Scan clearly shows all seven groups (`1342=c`, `1621=ach`). Guess: *Vischnyakov* / *Veschnyakov* (Russian resident in Constantinople).
- **`240R03`** `1366 1992 1622 1370:` -> `[ambassadesert]`: Scan clearly shows `1366 1992 1622 1370:` with a trailing abbreviation colon `:`. Guess: *Ambassade-Secreteraren* ("embassy secretary", abbreviated `ambassade-secr:t:`).
- **`240R04`** `1487 1159 1243` -> `[bevaga]`: Scan clearly shows `1487 1159 1243`. Guess: *betyga*.
- **`240R14`** `1673 1095` -> `[sadt]`: Scan clearly shows `1673 1095`. Guess: *sändt* (`../key.tsv` notes `1095` is mixed: `dt`, `tel:1`, `ndt:1`).
- **`244L01`** `1867 1334 1899 1508 1143 1621 1362` -> `[mahometzefaachna]`: Scan clearly shows all seven groups. Guess: *Mahomet Zefachna* (proper name, double `a` from `fa` + `ach`).
- **`244L05`** `2250` -> `[baschare]` (before `1259 1992 1522` = `anser`): Scan clearly shows `1164 1834 2250 1259 1992 1522`. Guess: *Ali Bascha anser*. Note for the key owner: `2250` has single-gloss value `baschare` in `../key.tsv`, which appears to carry an extra `re` from a gloss boundary; `../key.tsv` is left unchanged.
- **`244L06`** `1304 1585 1504` -> `[oralig]`: Scan clearly shows `1304 1585 1504`. Guess: *orolig* (`1585=al` is a single-gloss entry in `../key.tsv`).
- **`244L08`** `1159 1522 1834 1432 1946 1412 1034 1597 1225 1432 1545 1947 1748` -> `varlig [efppa] för sig person`: Scan clearly shows all 13 groups. `varlig`, `för`, `sig`, and `person` are literal Swedish words from the key; only `1946 1412 1034` = `[efppa]` is unintelligible and kept in brackets (`1946` and `1412` are both mixed entries in `../key.tsv`).

## Remaining gaps

- 16 unmapped group occurrences across 13 distinct Code 3 groups (`1287` ×3, `2900` ×2, `1397`, `2357`, `1857`, `1048`, `2703`, `1096`, `1668`, `1023`, `1751`, `2874`, `1164`) are absent from `../key.tsv` and left as `[NNNN: ?]` in `reading.md`.
- 12 bracketed literal key outputs (`[fordatig]`, `[roklser]`, `[detigt]`, `[sagtmigsiens]`, `[vicachnyakov]`, `[ambassadesert]`, `[bevaga]`, `[sadt]`, `[mahometzefaachna]`, `[baschare]`, `[oralig]`, `[efppa]`) where the scan digits are confirmed but the key output does not directly form a standard Swedish word.

## Escalation

- [x] siblings: checked `origin/main:targets/hopken1740_code3/` and all open PRs — zero overlap.
- [x] clear-pages: checked entire Despatch no. 9 (`00230–00249`) and adjacent despatches — no contemporary gloss on any spread of Despatch no. 9 (`Doublette`).
- [x] known-keys: applied unchanged `../key.tsv` (`768/784` = `98.0%` mapped).
- [x] retry: re-checked all 20 key-output discrepancies directly on the 3000 px scans; corrected 7 verified scan/segmentation errors and kept all remaining literal key outputs in brackets with explicit guesses.
