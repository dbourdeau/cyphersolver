# Campos-Gamundi Cifra Especial Telegrams, Cuba, January 1897 (`campos1897`)

Status: read in part (1 of 7 documents read at 100% [#5414], 6 read in part at 71.4%-90.9% [#5320, #5328, #5332, #5333, #5335, #5431]; 88/104 = 84.6% unbracketed exact cipher words read in readings/*.md, with 8 {+...} 1-digit clerk-slip words and 8 [...] omitted/2-digit-slip words counted as holes = 16 holes; 88/104 = 84.6% exact words and 619/627 = 98.7% exact units in docs/_replay.py, 0 unmarked and 0 dropped; 14 remaining open January 1897 Toreno entries excluded after negative cross-screening).

## Provenance & Image Conditions
- **Archive:** Archivo Historico de la Nobleza (AHNOB, Toledo), Archivo de los Condes de Toreno, `TORENO,C.7,D.1` (PARES `4036120`) and `TORENO,C.7,D.2` (PARES `4036122`).
- **Image conditions:** The scans are linked. Republication rights were not verified. Zero image or PDF binaries are committed in this folder; all 8 full-resolution archival scans are indexed by PARES gallery URL and 64-hex SHA-256 digest in `frames.tsv`.

## Historical Context
- **Manuel López Gamundi:** Secretary General of the General Government of Cuba in Havana under Captain General Valeriano Weyler (recipient of `#5320, #5328, #5332, #5333, #5335` and sender of `#5414`).
- **Ignacio Despujol y Rigalt, Marqués de Palmerola (`Palmerola` in `#5414`):** Civil Governor of Havana and secretary/censor under Weyler, named in Gamundi's 28 January 1897 confirmation of letters and contracts.
- **Camilo Campos:** Spanish confidential agent operating out of Manzanillo, conducting back-channel feelers toward eastern insurgent figures near Bocatana and Najasa (seat of the Cuban insurgent Consejo de Gobierno in Camaguey) and reporting insurgent plans on 26 January 1897 (`#5335`) to salvage artillery from the Spanish gunboat *Relampago*, blown up near Guamo on 17 January 1897 (cross-referenced by `#5329`, form 40 on `img021_33182966.jpg`).

## Cipher System (`key.tsv`, `SIGN-MAP.tsv`)
- All 7 private Manzanillo-Havana telegrams (`#5320, #5328, #5332, #5333, #5335, #5414, #5431`) share a **pure 1-to-1 28-code monoalphabetic Spanish substitution** (zero homophones, Training `IC = 0.0726`) structured in three decade blocks:
  - `1..9` = `{a, b, c, ch, d, e, f, g, h}` (`6=a, 4=b, 8=c, 3=ch, 5=d, 1=e, 7=f, 2=g, 9=h`),
  - `11..19` = `{i, j, (k), l, ll, m, n, ñ, o}` (`14=i, 18=j, 13=l, 15=ll, 19=m, 12=n, 17=ñ, 11=o`),
  - `20..29` + `32` = `{p, q, r, s, t, u, v, y, z}` (`24=p, 29=q, 26=r, 32=s, 23=t, 25=u, 28=v, 22=y, 20=z`), plus clause separators `35='.'`, `37=','`.
- Four rare unallocated tokens (`31` once in `#5333` `regre{+s}o` for `32=s`; `33` once in `#5335` `vuel{+t}a` for `23=t`; `27` twice in `#5335` `{+V}illas` for `28=v` and `#5431` `{+u}rge` for `25=u`) and four in-alphabet single-digit clerk slips (`#5328` `ur{+g}encia`, `tem{+e}n`; `#5335` `{+T}unas`; `#5431` `urg{+e}`) retain `{+...}` markup in `readings/*.md` and are excluded from `key.tsv` rather than overfitted as homophones. Per `README.md` Conventions (One-digit slips in a code, 14 Nov 2026), all 8 `{+...}` words are counted as holes alongside the 8 `[...]` words because the key was rebuilt from ciphertext rather than a surviving period key sheet. Programmatic recounting directly from `⟦...⟧` in `readings/*.md` also corrected an earlier 6-word hand-tally drift (`110` -> `104` actual cipher words), bringing `profile.json` (`88/104 = 84.6%`, `16` holes) into exact 1-to-1 parity with `docs/_replay.py`.
- **One-shot Holdout (`verification/RESULT_v1.json`):** 2 untouched `v1` Holdout documents (`#5335` and `#5414`, 149 tokens), frozen with DigiCert RFC 3161 (`MANIFEST_v1.sha256.tsr`) before measurement (`9,999` shuffled controls):
  - `lex = 0.5423` vs. controls `mean = 0.0263`, `best = 0.2391`, `z = 15.58`, `0/9999` controls at or above, verdict **`VALIDATED`**.

## Cross-Screening of Remaining 14 January 1897 Toreno Entries
- **Track A Core (`#5338, #5339, #5340, #5417`):** 4-digit `Clave comandantes militares` (`10..99` 2-digit homophonic blocked in 4s with `00` padding, `IC = 0.0205`). Tested negative against `toreno1897` `master_base.tsv` and `campos1897`; excluded here. Since read: coforfe (Carlos Ortega), with Claude, recovered the key from the ciphertext of all four (issue #6019, 1 January 2027): see `../trinidad1897`.
- **Track A 4-Digit Codebook (`#5326, #5345, #5415`):** `Clave primero enero numero dos` (shared 4-digit codewords `4741, 4863, 5199`); excluded.
- **Track C Diplomatic / Ministerial (`#5409, #5411, #5412, #5423, #5424, #5425, #5426`):** 3-digit diplomatic and 3-4 digit Ultramar codebooks; excluded.

## Transcription doubts
- `#5333` form 59 line 4 `2 26 1 31 11` (`img032_33182977.jpg`) - read: `2 26 1 31 11` (`regre{+s}o`, with HD=1 slip `31`->`32`); checked: image, decode; 16x inspection confirms initial `2` (`g`) before `26`, updated in `v2`.
- `#5431` signature (`img305_33183250.jpg`, form 305) - read: `= Ramirez =` (catalogue title attributes to Lopez Gamundi); checked: image, decode; deskewed scan clearly shows `= Ramirez =` above the `Trasmitase P.O.` endorsement.
- `#5431` form 304 line 8 `37-27-26-2-1` (`img304_33183249.jpg`) - read: `37 27 26 2 1` (`, {+u}rge`, with HD=1 slip `27`->`25`); checked: image, decode; 16x zoom confirms initial `37` (`,`), updated in `v2`.
- `#5335` form 66 lines 3-4 `29` and `24` (`img035_33182980.jpg`) - read: `29` (`parque`) and `24` (`partidas`); checked: image, decode; 16x zoom confirms single 2-digit tokens with slight pen-lift, updated in `v2`.
- `#5328` line 8 `9` (`img021_33182966.jpg`, form 39) - read: `9` (small caret above digit); checked: image, decode; preserved as written (`h{+o}y`).

## Remaining gaps
- Eight `[...]` omitted-code or 2-digit slips (`#5320` `cru[z]ó`; `#5328` `entrevi[s]ta`, `Ca[r]tas`, `v[i]aje`, `h[o]y`; `#5332` `re[s]ultado`; `#5431` `cel[eb]rar`, `ell[o]s`) and eight `{+...}` single-digit clerk slips counted as holes under a ciphertext-recovered key (`#5328` `ur{+g}encia`, `tem{+e}n`; `#5333` `regre{+s}o`; `#5335` `vuel{+t}a`, `{+V}illas`, `{+T}unas`; `#5431` `urg{+e}`, `{+u}rge`) - blocker: needs-physical-access; the key was rebuilt from ciphertext and only the unique received AHNOB `TORENO,C.7` forms are online (with PARES refusing automated review via HTTP 403/429), so settling the 16 clerk-slip words requires physical access to originating Manzanillo/Havana dispatch drafts or a surviving period `Cifra especial` key sheet.

## Escalation
- [x] siblings: checked all 67 January 1897 Toreno catalogue entries and 5 memoir leads; isolated all 7 Campos-Gamundi `Cifra especial` wires and excluded all 14 other open wires as distinct cipher systems.
- [x] clear-pages: checked adjacent forms in PARES 4036120 and 4036122; no contemporary decipherments exist.
- [x] known-keys: checked AHN Ultramar PARES 6051253 and `toreno1897` `master_base.tsv`; `campos1897` is an independent private 1-2 digit monoalphabetic cipher.
- [x] print: checked Weyler *Mi mando en Cuba* vol. III, Spanish *Libros Rojos* 1898, FRUS 1897, DECODE, HCPortal, and *Cryptologia*; no prior solution exists.
- [x] key-rebuild: recovered pure 28-code 1-to-1 key ciphertext-only from 5 Training documents and validated on 2 untouched Holdout documents (`z = 15.58`, `0/9999` controls).
- [x] retry: audited `27, 31, 33, 17`, `#5333` line 4 (`2 26 1 31 11`), `#5335` (`parque`, `partidas`, `{+T}unas`, `[stmto]`), and `#5431` (`37`, `= Ramirez =`) at 16x, and verified all 8 repository gates cleanly.

## Reading check
`docs/_check_reading.py campos1897` summary:
```
not a reading  0.25  1/4 sentences  holes 0.135  es unspaced  tr=y  decryptions/5431.txt  [read in part]
not a reading  0.4  2/5 sentences  holes 0.208  es reading  tr=y  readings/5431.md  [read in part]
target: clean share 0.5, worst 5414 0.5, shapes {'reading': 1}, translated 1/1
```
