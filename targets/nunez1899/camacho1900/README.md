# Mexican Secretaría de Hacienda Codebook Expansion (1899–1900, Camacho → Limantour, `#10759–#10763`)

**License:** All tables, documentation, and verification code in this directory are released under the **MIT License** (see `LICENSE`).  
**Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), Sección 2a, `1900.8` (`17323–17345`). **No CEHM images are included or redistributed**; source scans are identified by shelfmark and SHA-256 digest only.

This directory adds the **185-entry merged table (`clave_hacienda_1899_1900.tsv`)** originally submitted in issue **`#2942`**, kept separate from `targets/nunez1899/key_frozen.tsv`, `key.tsv`, `NOTES.md`, and `copiadores1893/` (which are left completely untouched). It supplies the `1900` entries (`imprimen`, `impulsar`, and `harvest colonial`) referenced in **`targets/nunez1899/copiadores1893/README.md`** (issue **`#2976`**).

## Provenance Breakdown (`185` Unique Entries, `0` Duplicates)

| Basis Tag | Count | Description |
|---|---:|---|
| `nunez1899-frozen` | 90 | All 90 entries from `../key_frozen.tsv` (note: `limadura` and `redigamo` omit the trailing `?` present on `limadura?`/`redigamo?` in `key_frozen.tsv`) |
| `nunez1899-exact` | 2 | `remocion = préstamo`, `emulsiones = depósitos` (accented forms matching `../key.tsv` `prestamo`, `depositos`) |
| `nunez1899-stem` | 10 | Morphological stems of 1899 entries, including **`impulsar = hacer`** (`#10763`) |
| `nunez1899-slip` | 1 | Copy slip `cochado` → `corchado = autorizado` (`#10763`) |
| `camacho1900-cross` | 13 | Tier-1 Spanish & Tier-2 English entries attested across multiple 1900 wires |
| `camacho1900-single` | 51 | Single-witness 1900 entries from contemporary `TRADUCCION` leaves, including **`imprimen = hablan`** (`#10761`) |
| `camacho1900-phrase` | 18 | Tier-2 English phrase/institution/number entries, including **`harvest colonial = 5% anual`** (`#10763`) |
| **Total** | **185** | **`0` contradictions vs `../key_frozen.tsv` and `../key.tsv`** (`ovejuno` follows `key_frozen.tsv` `nuevo`, vs `key.tsv` `nuevos`) |

Two entries have no definite value yet, `harpoon line harto` = "[tres? ... phrase]" and `zedilla` = "[tres?]", so 183 of the 185 have one. The comparison with `../key.tsv` covers the 16 of its 54 words that are in this table; the other 38 are not in it, so the table is not a merge of both 1899 keys. (Added at integration, 22 Dec 2026.)

### Transcriptions of the five telegrams (taken in at integration, 22 Dec 2026)

`camacho1900_verified_transcriptions.json` (five telegrams with their word alignment, six translations, one further telegram and two replies) and `replay_camacho1900.py` are copied unchanged from the contributor's repository, [OrjanLax345/computational-philology-cryptanalysis](https://github.com/OrjanLax345/computational-philology-cryptanalysis) at commit `834a21c1957c6fe181b3a83ba3554122b388e8d1`, MIT License, as agreed in issue #2942. SHA-256: `f17a82e598afb61bb3129342d331a50c4eca433e3e298e6c368123a4c0482ea5` and `57a1e3ab00cf0081973a93efb3edbbcf13010e2d9bdd013b87dfdfae0406c3bf`.

`python replay_camacho1900.py` gives 119 of 119 coded units and 26 of 26 occurrences of 1899 words. The table was made from the same alignments, so this shows that the files agree, not that the values are proved. Two of the 119 have no definite value (zedilla, harpoon line harto), and a further place in 17334 is open and left out by the script:

| Catalogue | Coded units | With a definite value |
|---:|---:|---:|
| `10759` | 14 | 12 |
| `10760` | 16 | 16 |
| `10761` | 17 | 16 |
| `10762` | 15 | 15 |
| `10763` | 58 | 58 |
| **Total** | **120** | **117** |

The open place in 17334 (p. 1, lines 4-5) is "casso-" at the end of one line and "wary" at the start of the next. The review of PR #3041 reads **cassowary**, probably "Desde entonces", and before it perhaps "centralize" as one word (hasta). This was put to the contributor; the transcription is left as submitted.

### Cross-Check With `../copiadores1893/telegrams.tsv` (`#2976`)

| Catalogue | Date | Token in `copiadores1893` | Match in `clave_hacienda_1899_1900.tsv` | Basis |
|---:|---|---|---|---|
| `10820` | 1893-08-11 | `imprima` | stem of `imprimen = hablan` (`#10761`) | `camacho1900-single` |
| `10823` | 1893-08-14 | `imprimale` | stem of `imprimen = hablan` (`#10761`) | `camacho1900-single` |
| `10823` | 1893-08-14 | `impulsar` | **`impulsar = hacer`** (`#10763`) | `nunez1899-stem` |
| `10825` | 1895-11-19 | `harvest` | partial match with `harvest colonial = 5% anual` (`#10763`) | `camacho1900-phrase` |

## Verification

Run from `targets/nunez1899/camacho1900/`:

```bash
python replay.py
```

Validates schema, 185 unique entries, exact basis breakdown, `imprimen`/`impulsar`/`harvest colonial`, and (when run inside the repository tree) performs read-only cross-checks against `../key_frozen.tsv`, `../key.tsv`, and `../copiadores1893/telegrams.tsv`.

## Source Image SHA-256 Manifest (17 CEHM-Carso Scans, Not Redistributed)

| Local Archive Ref | CEHM Shelfmark | Bytes | SHA-256 |
|---|---|---:|---|
| `cehm_10759_p1.jpg` | `CDLIV.2a.1900.8.17324` p. 1 (`#10759`) | 1,175,539 | `15a025e0f8322cbde80e780b738f6eea16644740a5339ce16531f70dc98d439e` |
| `cehm_10759_p2.jpg` | `CDLIV.2a.1900.8.17324` p. 2 (`#10759`) | 1,133,369 | `2d6a63c644ff64df3cc351730eca42e76a18cf7328a45e5d280632d64d48bec6` |
| `cehm_10760_p1.jpg` | `CDLIV.2a.1900.8.17326` p. 1 (`#10760`) | 1,228,407 | `fedd0690d7f6f53a3eee050bb91e22631d94244687ebafd8293adf5d3f93f46b` |
| `cehm_10761_p1.jpg` | `CDLIV.2a.1900.8.17334` p. 1 (`#10761`) | 1,199,279 | `c422c178bbda50a57b7f498850a806068d49357b9bfeefb8d606aada0b18e917` |
| `cehm_10761_p2.jpg` | `CDLIV.2a.1900.8.17334` p. 2 (`#10761`) | 985,576 | `359e7857b0547152f7166d209deecdb54dd893398d52c88d9c8c203fae97b31d` |
| `cehm_10762_p1.jpg` | `CDLIV.2a.1900.8.17337` p. 1 (`#10762`) | 1,220,672 | `e7d02f93d08ceb351c1899d7376416e96e9d2ae58ba123fa75bec97b4cdf5de3` |
| `cehm_10763_p1.jpg` | `CDLIV.2a.1900.8.17343` p. 1 (`#10763`) | 1,635,108 | `269c3cae0bf0cdc9f7baf7ca728abb5ab977b07fa9f1ad8f87e67d4f6942744d` |
| `cehm_10763_p2.jpg` | `CDLIV.2a.1900.8.17343` p. 2 (`#10763`) | 1,734,665 | `d0c134f82c3b7a450218fa1d7d6ca94a1034d9218be27b93a02661e2b524c2b3` |
| `n_17323_p1.jpg` | `CDLIV.2a.1900.8.17323` (`TRADUCCION`, `#10759`) | 694,407 | `e5c7c4452c4cdd55d89818331a2a57ddd12fa174fe8b6a64adefa032f3b8fee7` |
| `n_17325_p1.jpg` | `CDLIV.2a.1900.8.17325` (`COPIA`, `#10759`) | 1,417,879 | `fd3af049306b97dbdad312442e392ad7a101d83d7a03767481c452d3caaaee9a` |
| `n_17327_p1.jpg` | `CDLIV.2a.1900.8.17327` (`TRADUCCION`, `#10760`) | 810,978 | `1e2ec79d13d661cb9574985e89e4c248cff25643568e115856fe1b3692817aee` |
| `n_17333_p1.jpg` | `CDLIV.2a.1900.8.17333` (`TRADUCCION`, `#10761`) | 833,766 | `ddd4681eafd06ddf4d99f7806e77f43952090094ca9728f1cb5f29fafac37abb` |
| `n_17335_p1.jpg` | `CDLIV.2a.1900.8.17335` (corroborator: `blotted`) | 1,161,284 | `72df9be2b80b3381af571bc327948b779687efca2d6b7e3e92c4767bc13a5603` |
| `n_17338_p1.jpg` | `CDLIV.2a.1900.8.17338` (`TRADUCCION`, `#10762`) | 845,514 | `63764746f806ed1e0af1728705eddfe5c2aa5faf7834f2b5cbd87d22fed7604d` |
| `n_17342_p1.jpg` | `CDLIV.2a.1900.8.17342` (`TRADUCCIÓN`, `#10763`) | 1,401,713 | `24e5a565d354496f8375487dfa5a24697e9223349ba3cd55176a4e6a3c14efc3` |
| `n_17344_p1.jpg` | `CDLIV.2a.1900.8.17344` (reply, 15 Dec 1900) | 1,165,751 | `bfb03c50c243802479ae2aa0a122e0386e8ca9d5dfaa256251a33e37f10fe101` |
| `n_17345_p1.jpg` | `CDLIV.2a.1900.8.17345` (reply, 15 Nov 1900) | 1,372,787 | `f8d4a2ffa240d219efb2954f4c47be19c2953d67eaa0be49135a2fa399cab4c5` |

*`clave_hacienda_1899_1900.tsv` SHA-256:* `d923ffcec97fab145650147f9e5efd525b1c3145d44622a60913868fae29863c` (8,061 bytes, the file in git with LF line endings; corrected at integration, 22 Dec 2026).
