# Clave #10 — `DLXXIII.1.30.15-49` Paragraph 3 Raw Decode & Reading

**Document:** CEHM-Carso `DLXXIII.1.30.15-49`, sheet 1 (`.0001.jpg`), Paragraph 3 (Joaquín Téllez to Gen. Guillermo Rubio Navarrete, Lampazos, 10 July 1913; pencil label *"Clave #10"*).  
**Input:** `clave10_1-30-15-49.runs` (`33` runs, `231` groups — merged in PR `#2700`).  
**Tables used:**
- `codes >= 51`: `candidate15.tsv` + `proposed_24_values_johansson.tsv` shifted by **`-1`** (i.e., Clave #10 code `c` reads `Bravo[c + 1]`).
- `codes < 51`: `clave10_letter_block_johansson.tsv` (`24` fitted letters + code `2` left `<2>` / tentative `a?`).
- Curly braces `{...}` mark **14 Clave #10-only provisional syllable/word values** (`>= 51`) NOT in `candidate15.tsv` or `proposed_24_values_johansson.tsv` (listed transparently below; NOT added to the Bravo table).
- Square brackets `[N]` mark **unresolved codes `>= 51`** left raw.

## 1. Raw Mechanical Decode (Unedited, Token-by-Token)

| Run | Line | Ciphertext (`clave10_1-30-15-49.runs`) | Raw Decode (`Bravo[-1]` + `<51` block) |
|---|---|---|---|
| R01 | `p1 P3.L1` | `67 25 30 144 24 71 142` | `co m p re n de ra` |
| R02 | `p1 P3.L1` | `79 7 55 158 159` | `{es} b {as} {tan} te` |
| R03 | `p1 P3.L2` | `113 67 110 25 116 139 79` | `mi co lu m na pu {es}` |
| R04 | `p1 P3.L2-L3` | `134 140 124 35 192 112 24 162 35` | `pe que [124] s [192] me n to s` |
| R05 | `p1 P3.L3` | `67 25 30 147 112 158 114 35` | `co m p ro me {tan} mo s` |
| R06 | `p1 P3.L3` | `72 102` | `[72] [102]` |
| R07 | `p1 P3.L3` | `4 106 221 198` | `a la [221] [198]` |
| R08 | `p1 P3.L4` | `68 159 35 162 140 172 109` | `con te s to que ya lo` |
| R09 | `p1 P3.L4` | `6 38 35 159 10` | `a u s te d` |
| R10 | `p1 P3.L4-L5` | `112 6 42 37 70 142` | `me a y u da ra` |
| R11 | `p1 P3.L5` | `10 76 90 58 78 119` | `d el {go} bi er no` |
| R12 | `p1 P3.L5-L6` | `2 7 31 100 76 34 142 85 67 77 34 144 106 144 73 42 114 24 159 31 144 42` | `<2> b r [100] el t ra [85] co en t re la re do y mo n te r re y` |
| R13 | `p1 P3.L6` | `99 159 31 149 25 131 24` | `{in} te r ru m pa n` |
| R14 | `p1 P3.L6-L7` | `117 63 152 157` | `{ne} {ce} si ta` |
| R15 | `p1 P3.L7` | `71 37 24 12 84 9 162 114 142 21 115 42 16 143 71` | `de u n e fe c to mo ra l mu y g ran de` |
| R16 | `p1 P3.L7-L8` | `76 81 34 143 102 147` | `el [81] t ran [102] ro` |
| R17 | `p1 P3.L8` | `109 35 11 13 36 38` | `lo s e e u u` |
| R18 | `p1 P3.L8-L9` | `227 65 131 142 76 159 153 147` | `[227] [65] pa ra el te so ro` |
| R19 | `p1 P3.L9` | `77 34 142 143` | `en t ra ran` |
| R20 | `p1 P3.L9` | `112 35 25 55 71 251 34 145 79` | `me s m {as} de [251] t [145] {es}` |
| R21 | `p1 P3.L9-L10` | `144 62 37 70 66` | `re ca u da cion` |
| R22 | `p1 P3.L10` | `71 24 254 35 255 134 153 35` | `de n ciento s {mil} pe so s` |
| R23 | `p1 P3.L10-L11` | `71 35 114 142 108 175 66 71 109 35 214` | `de s mo ra li za cion de lo s rebeldes` |
| R24 | `p1 P3.L13` | `68 168 9 64 29 24` | `con vi c {ci} o n` |
| R25 | `p1 P3.L13` | `114 168 113 77 162 35` | `mo vi mi en to s` |
| R26 | `p1 P3.L13` | `119 23 13 165` | `no ll e {van}` |
| R27 | `p1 P3.L13` | `30 106 24` | `p la n` |
| R28 | `p1 P3.L14` | `119` | `no` |
| R29 | `p1 P3.L14-L15` | `172 151 53 14 106 24 140 53 159 35` | `ya se {an} f la n que {an} te s` |
| R30 | `p1 P3.L15` | `77 170 21 167 159 35` | `en vo l {ven} te s` |
| R31 | `p1 P3.L15` | `6 90 158` | `a {go} {tan}` |
| R32 | `p1 P3.L16` | `119 144 155 76 167 106 152 163 4 66` | `no re {su} el {ven} la si {tu} a cion` |
| R33 | `p1 P3.L16-L17` | `23 13 88 31 6 147 10 146 91 12 49` | `ll e ga r a ro d ri gu e z` |

### Clave #10-only provisional `>= 51` values shown in `{...}` above (for transparency; NOT in Bravo TSV)

| `code_clave10` | Provisional value | Context in Paragraph 3 |
|---|---|---|
| `53` | `an` | `p1 P3.L14-L15` |
| `55` | `as` | `p1 P3.L1, p1 P3.L9` |
| `63` | `ce` | `p1 P3.L6-L7` |
| `64` | `ci` | `p1 P3.L13` |
| `79` | `es` | `p1 P3.L1, p1 P3.L2, p1 P3.L9` |
| `90` | `go` | `p1 P3.L5, p1 P3.L15` |
| `99` | `in` | `p1 P3.L6` |
| `117` | `ne` | `p1 P3.L6-L7` |
| `155` | `su` | `p1 P3.L16` |
| `158` | `tan` | `p1 P3.L1, p1 P3.L3, p1 P3.L15` |
| `163` | `tu` | `p1 P3.L16` |
| `165` | `van` | `p1 P3.L13` |
| `167` | `ven` | `p1 P3.L15, p1 P3.L16` |
| `255` | `mil` | `p1 P3.L10` |

### Unresolved codes left raw (`[N]` or `<2>`)

- `<2>` (`R12`: `[2]br[100] el tra[85]co`): likely homophone of `a` (tentative; cf. `P2.L2`, `P2.L3`, `P2.L11`, `P2.L12`, `p2.L6`).
- `[65]` (`R18`: `[227] [65] para el tesoro`), `[72]` (`R06`), `[81]` (`R16`: `el [81] tran [102] ro`), `[85]` (`R12`: `tra[85]co`), `[100]` (`R12`: `abr[100]`), `[102]` (`R06`, `R16`), `[124]` (`R04`: `peque[124]s`), `[145]` (`R20`: `t[145]es`), `[192]` (`R04`: `[192]mentos`), `[198]` (`R07`: `a la [221] [198]`), `[221]` (`R07`), `[227]` (`R18`), `[251]` (`R20`: `de [251] t[145]es`).
- Note on `R05` (`67 25 30 147 112 158 114 35` -> raw `co m p ro me {tan} mo s`): code `158 = {tan}` is a clerk slip for `157 = ta` (expected *comprometamos*; left raw as `{tan}`, not normalized).
- Note on `R22` (`71 24 254 35 255 134 153 35` -> raw `de n ciento s {mil} pe so s`): code `24` is visibly underlined in pencil on the scan (likely clerk slip for `25` = `m` or `dos`; left raw, not normalized).

## 2. Cleaned Spanish Reading (Separate Editorial Layer — NOT Raw Output; Clear Text Checked Verbatim on `.0001.jpg`)

> Usted comprenderá que esto es bastante para mi columna pues de dejár ó desprender peque[124]s [192]mentos los comprometamos*. Esto [72 102] bien especificado a la [221 198] y me contesto que ya lo comunicaba a usted para que me ayudara. La mente del gobierno es [2]br[100] el tra[85]co entre laredo y monterrey y que no lo interrumpan, pues necesita esto que es de un efecto moral muy grande para el [81]tran[102]ro y especialmente para los EE.UU. de [227 65] para el tesoro porque entraran cada mes más de [251] t[145]{es} con una recaudación mayor de [n] cientos mil pesos*. Aparte de esto, la desmoralización de los rebeldes será muy grande. Crro que despues de esto habrá un movimiento combinado que á nuestra vista trataremos, pues tengo la misma convicción: que movimientos que no llevan un plan bien definido y en cuya ejecución no entren los movimientos de apoyo, ya sean flanqueantes ó envolventes solo agotan a las fuerzas y no resuelven la situación. Espero que al llegar a Rodríguez tendré el gusto de verlo y hablaremos.

*(Asterisks mark unedited raw clerk slips: `R05` `158 = {tan}` for `157 = ta` in `comprometamos*`; `R22` `24` underlined in pencil in `pesos*`. Clear-text typos `dejár`, `Crro`, `despues` kept as typed on the scan.)*

## 3. Classification Note (Gate 4)

Paragraph 3 is **decoded in part** (core Spanish sense clear across 33 runs, with `13` unresolved `>= 51` codes `[N]`, tentative `<2>`, and `R05`/`R22` clerk slips kept unedited in the raw table). Not claimed as a complete 100% reading.
