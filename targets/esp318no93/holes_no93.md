# BnF Espagnol 318 no. 93 (f. 118r-v): Hole & Emendation Ledger

Every token or word in `reading_no93.md` that is unresolved in `key_no93.tsv` or departs from the unedited mechanical
output (`decryption_no93.txt`) is marked in brackets in both `reading_no93.md` and `translation_no93.md` and counted as
a hole under `research/reading_audit/v10_relabel.py` and `docs/_replay.py`:

1. **Open nomenclator code groups (55 distinct types, 86 tokens in `transcription_no93_recheck.txt`) and open singleton signs (2 types, 2 tokens) — all **extent unknown**:**
   - Total open cipher units: **88 tokens** (`86` code-group tokens + `2` singleton signs `h` on L10 and `Ex` on L48), all marked `?` in `key_no93.tsv` and `validation.tsv` and `None` in `replay.py`.
   - **Word extent (`CONTRIBUTING.md` rule):** Because an unresolved nomenclator group in this cipher may encode a syllable inside an adjacent word, a single word, or a multi-word title/formula, all **87** literal `[...]` holes in `reading_no93.md` and `translation_no93.md` have **extent unknown** (`85` open code occurrences + `2` open singleton signs `h` and `Ex`; the remaining open token `cep` on L17 inside `luq # cep M` is absorbed into the bracketed hole `haz[e]r` / `[bring]`). Consequently, `v10_relabel.measure_detail` measures the filed word division and markup rather than true underlying plaintext word count.
   - Open code groups (`55` types, `86` tokens): `zup` (5), `zen` (4), `gab` (3), `gib` (3), `gre` (3), `hog` (3), `muy` (3), `myl` (3), `nez` (3), `fab` (2), `fam` (2), `gae` (2), `gie` (2), `got` (2), `hie` (2), `lo` (2), `mie` (2), `mnd` (2), `zee` (2), `cep` (1), `fan` (1), `fij` (1), `fin` (1), `fok` (1), `gaf` (1), `gag` (1), `ged` (1), `gue` (1), `gut` (1), `hab` (1), `hac` (1), `hig` (1), `hu` (1), `hue` (1), `mag` (1), `mee` (1), `meg` (1), `mid` (1), `mit` (1), `mnl` (1), `mog` (1), `muq` (1), `nae` (1), `noe` (1), `nop` (1), `pot` (1), `poz` (1), `zap` (1), `zarf` (1), `zel` (1), `zie` (1), `zig` (1), `zih` (1), `znd` (1), `zoo` (1).
   - Open singleton signs (`2` types, `2` tokens): `h` (L10 before `d M A`), `Ex` (L48 between `gt` and `m / gto A F d m p`).
   - Blocker: `no-key-material` under this package's acceptance bar (requiring $\ge 2$ independent internal contexts for code groups; no online scans located for Suárez de Figueroa's other 1503–04 cipher originals / partly ciphered letters in RAH Colección Salazar y Castro A-10 ff. 17, 20 and A-11 ff. 400, 422).

2. **Marked emendations, short unsegmented fragments & unparsed spelled spans (verified by `docs/_replay.py`, `0` unmarked differences):**
   - **L01 `[a]`:** `+` (`a`) before `zen letra` (note: a struck-out group `meb` between `aquí` and `+ zen` on f. 118r l. 1 is omitted in `transcription_v3.txt` and `transcription_no93_recheck.txt`, whereas L13's cancelled `M` was tokenized in `v3` and is kept as `Zc`).
   - **L03 `[pose] [?sdendr]`:** `C O zoc T b A F n M` between `años` and `cada`.
   - **L06 `[?mr]`:** `H M` (`mr`) after `plazer de` before `y [?fab]`.
   - **L09 `[do]`, `[ai]`:** short spelled spans `n O` and `p m` flanked by open code groups `[?fab]` and `[?gae]` before `no replicalles`.
   - **L10 `[cree]`:** `d M A` (`cre`) after open sign `h` (`[...]`).
   - **L11 `[?due]`:** `b Q gt` (`due`) between `por [?hig] se` and `de [?fan]`.
   - **L15 `[e]`:** `gt` (`e`) after `según` before `[?gag]`.
   - **L16 `[ouiese]`:** `# y m gt zoe` (`zyiese`) before `alguno que`.
   - **L17 `[ynterpusiese]`, `haz[e]r`:** `U F gto A M C Q b pet gt zoc` (`ynterpudsiese`, `b` = `d` where `s` is expected) and `luq # cep M` (`haz{cep}r`).
   - **L21 `de[si]stirse`:** `gnd T A / gto 5 M zoe` (`desestirse`).
   - **L31 `t[r]egua`:** `gto A MF Q R` (`tegua`, omitting `M` = `r`; cf. L02, L10 `Xt M A MF Q p`).
   - **L33 `a[y]untarse`, `[os]`:** `p Q F gto p M zoe` (`auntarse` after `+` = `a`) and final `O /` (`os`).
   - **L38 `[ce]`:** `d A` (`ce`) after `aquel Luys [?gae]` before `está sitiado en Uenosa`.
   - **L48 `[e] [...] [istencia]`:** `gt` (`e`) and `m / gto A F d m p` (`istencia`) flanking open sign `Ex` (`[...]`).
   - **L50 `sa[b]ido`:** `T p E m b O` (`salido`, open c/e-shaped `E = l` on the scan where sense supports `sa[b]ido` / `[learned]`).
