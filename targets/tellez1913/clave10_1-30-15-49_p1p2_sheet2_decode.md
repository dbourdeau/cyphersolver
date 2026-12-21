# Clave #10 — `DLXXIII.1.30.15-49` Paragraphs 1–2 & Sheet 2 Decode

**Document:** CEHM-Carso `DLXXIII.1.30.15-49`, sheets 1–2 (`.0001.jpg` & `.0002.jpg`), Joaquín Téllez to Gen. Guillermo Rubio Navarrete, Huizachito, 10 July 1913 (*"Clave #10"*, `-1` shift on codes `>= 51`).  
**Scope:** Decodes all **`62` P1–P2 runs (`447` groups)** and all **`14` Sheet 2 runs (`124` groups)**, complementing `clave10_1-30-15-49.runs` and `clave10_1-30-15-49_p3_decode.md` (Paragraph 3, `33` runs / `231` groups, merged in PR `#2700` / `#2740`).  
**Raw-table notation:**
- plain = `Bravo[-1]` (`candidate15.tsv` + `proposed_24_values_johansson.tsv`) OR `clave10_letter_block_johansson.tsv` (`<51` P3 fitted block);
- `*x*` = newly fitted `<51` letter in this pass (`2=a, 8=ch, 15=h, 18=i, 27=o, 28=o, 40=x`; `<19>` left unresolved);
- `^x^` = newly **Bravo cross-document checked** `>= 51` code (`236=seis` <-> `oct8.consensus:L8` `237`; `166=ve` <-> `sib_1-32-3-41_p2.runs` `p2.L1` `167`, tentative proper noun *Rivero*);
- `{x}` = Clave #10-only provisional `>= 51` value (NOT added to unshifted Bravo table);
- `[N]` = unresolved `>= 51` code; `?` = stain/watermark/tear illegible on scan.

## 1. Raw Mechanical Decode — Paragraphs 1 & 2 (`62` runs, `447` groups)

| Run | Line | Ciphertext (`clave10_1-30-15-49_p1p2.runs`) | Raw Mechanical Decode |
|---|---|---|---|
| M01 | `p1 P1.L3` | `174 152 90` | `{yo} si {go}` |
| M02 | `p1 P1.L4` | `106 ? ? ? 6 66 79 134 147 71 35 10 13 106 11 137 63` | `la ? ? ? a cion {es} pe ro de s d e la e po {ce}` |
| M03 | `p1 P1.L5a` | `71 101 148 15 13 8 4 134 70 177 35 79 157 169` | `de {ja} ron *h* e *ch* a pe da {zo} s {es} ta via` |
| M04 | `p1 P1.L5b` | `15 38 18 175 8` | `*h* u *i* za *ch*` |
| M05 | `p1 P1.L6` | `19 16 42 62 111 148 96 72 13 64 27 8 29 139 77 159 35 140 111 73 35 52 91 119` | `<19> g y ca ma ron [96] {di} e {ci} *o* *ch* o pu en te s que ma do s al gu no` |
| M06 | `p1 P1.L7a` | `35 15 55 157 71` | `s *h* {as} ta de` |
| M07 | `p1 P1.L7b` | `136 79 71 106 31 90` | `pi {es} de la r {go}` |
| M08 | `p1 P1.L7c` | `71 35 71 73 35 6 64 24 67 112 34` | `de s de do s a {ci} n co me t` |
| M09 | `p1 P1.L8a` | `147 35 71 52 162` | `ro s de al to` |
| M10 | `p1 P1.L8b` | `53 159 35 71 29 8 28 72 55 79 157 144` | `{an} te s de o *ch* *o* {di} {as} {es} ta re` |
| M11 | `p1 P1.L9` | `77 106 25 177 35` | `en la m {zo} s` |
| M12 | `p1 P2.L1` | `221 198 112 209 28 106 144 131 142 66 71 79 157 169` | `[221] [198] me [209] *o* la re pa ra cion de {es} ta via` |
| M13 | `p1 P2.L2a` | `15 6 35 157` | `*h* a s ta` |
| M14 | `p1 P2.L2b` | `159 118 6 15 13 8 2` | `te ni a *h* e *ch* *a*` |
| M15 | `p1 P2.L2c` | `15 55 157 90` | `*h* {as} ta {go}` |
| M16 | `p1 P2.L3a` | `109 24 10 146 116 35` | `lo n d ri na s` |
| M17 | `p1 P2.L3b` | `153 109 34 142 18 2 236 254 35 248 15 28 25` | `so lo t ra *i* *a* ^seis^ ciento s cincuenta *h* *o* m` |
| M18 | `p1 P2.L4a` | `7 144 35` | `b re s` |
| M19 | `p1 P2.L4b` | `30 144 159 24 72 6` | `p re te n {di} a` |
| M20 | `p1 P2.L4c` | `144 131 142 66 79 71 101 142` | `re pa ra cion {es} de {ja} ra` |
| M21 | `p1 P2.L5a` | `192 6 112 24 162 42 131 34 149 23 55 140 68 151 31 164 143` | `[192] a me n to y pa t ru ll {as} que con se r va ran` |
| M22 | `p1 P2.L5b` | `42 140` | `y que` |
| M23 | `p1 P2.L6a` | `163 166 67 25 56 159 35` | `{tu} ^ve^ co m ba te s` |
| M24 | `p1 P2.L6b` | `151 146 29 35 151` | `se ri o s se` |
| M25 | `p1 P2.L7a` | `68 166 24 64 13 148` | `con ^ve^ n {ci} e ron` |
| M26 | `p1 P2.L7b` | `119 112 78 4` | `no me er a` |
| M27 | `p1 P2.L7c` | `109 140 151 71 151 6 56` | `lo que se de se a ba` |
| M28 | `p1 P2.L8a` | `68 158 137 62 194` | `con {tan} po ca fuerza` |
| M29 | `p1 P2.L8b` | `162 24 63 35 151 72 35 139 153 140` | `to n {ce} s se {di} s pu so que` |
| M30 | `p1 P2.L8c` | `160 78 142 202 54` | `ti er ra marcha ar` |
| M31 | `p1 P2.L9a` | `2 6 106 144 73 140 79 157 56 4 111 88 70` | `*a* a la re do que {es} ta ba a ma ga da` |
| M32 | `p1 P2.L9b` | `91 54` | `gu ar` |
| M33 | `p1 P2.L10` | `118 66 140 71 102` | `ni cion que de {je}` |
| M34 | `p1 P2.L11` | `6 38 24 4 152 163 166 15 2 63` | `a u n a si {tu} ^ve^ *h* *a* {ce}` |
| M35 | `p1 P2.L12a` | `144 16 144 150 31 170 106 24 73 138` | `re g re sa r vo la n do [138]` |
| M36 | `p1 P2.L12b` | `71 67 109 25 58 4 15 2 7 18 53 150 108` | `de co lo m bi a *h* *a* b *i* {an} sa li` |
| M37 | `p1 P2.L13a` | `73` | `do` |
| M38 | `p1 P2.L13b` | `29 7 102 162 71 6 157 62 31 106` | `o b {je} to de a ta ca r la` |
| M39 | `p1 P2.L13c` | `214` | `rebeldes` |
| M40 | `p1 P2.L13d` | `4 30 147 40 18` | `a p ro *x* *i*` |
| M41 | `p1 P2.L14a` | `111 66` | `ma cion` |
| M42 | `p1 P2.L14b` | `148 71 149 25 59` | `ron de ru m [59]` |
| M43 | `p1 P2.L14c` | `151 91 24 9 144 29` | `se gu n c re o` |
| M44 | `p1 P2.L15a` | `27 156 99 112 72 6 66 79` | `*o* {sus} {in} me {di} a cion {es}` |
| M45 | `p1 P2.L15b` | `109 150 7 142 172 112 104 31 140 174` | `lo sa b ra ya me jo r que {yo}` |
| M46 | `p1 P2.L16a` | `171 76 162` | `[171] el to` |
| M47 | `p1 P2.L16b` | `113 35 34 142 56 104 35` | `mi s t ra ba jo s` |
| M48 | `p1 P2.L16c` | `144 131 142 148 34 144 35 139 77` | `re pa ra ron t re s pu en` |
| M49 | `p1 P2.L17a` | `159 35` | `te s` |
| M50 | `p1 P2.L17b` | `97 172 23 12 164 114 35 73 35` | `[97] ya ll e va mo s do s` |
| M51 | `p1 P2.L17c` | `68 151 31 164 31 106 169` | `con se r va r la via` |
| M52 | `p1 P2.L18a` | `114 166 31 131 34 149 23 55` | `mo ^ve^ r pa t ru ll {as}` |
| M53 | `p1 P2.L18b` | `140 144 67 31 143 106 169` | `que re co r ran la via` |
| M54 | `p1 P2.L19a` | `34 145 81 30 109 142 73 31` | `t {ren} {ex} p lo ra do r` |
| M55 | `p1 P2.L19b` | `150 107 71 79 157` | `sa le de {es} ta` |
| M56 | `p1 P2.L19c` | `253` | `[253]` |
| M57 | `p1 P2.L20a` | `28 34 147` | `*o* t ro` |
| M58 | `p1 P2.L20b` | `151 9 149 175` | `se c ru za` |
| M59 | `p1 P2.L20c` | `24 159 71 106 144 73` | `n te de la re do` |
| M60 | `p1 P2.L21a` | `113 14 144 24 159 42 14 106 24 67 35` | `mi f re n te y f la n co s` |
| M61 | `p1 P2.L21b` | `13 168 157 31 112 38 24 4` | `e vi ta r me u n a` |
| M62 | `p1 P2.L22` | `157 140 98 30 144 168 35 162` | `ta que im p re vi s to` |

## 2. Raw Mechanical Decode — Sheet 2 (`14` runs, `124` groups)

| Run | Line | Ciphertext (`clave10_1-30-15-49_sheet2.runs`) | Raw Mechanical Decode |
|---|---|---|---|
| S01 | `p2.L1` | `137 67 35 11 107 112 24 ? 35 71 34 142 56 104 ?` | `po co s e le me n ? s de t ra ba jo ?` |
| S02 | `p2.L2a` | `108 29 109 35` | `li o lo s` |
| S03 | `p2.L2b` | `83 103 116 35 120 112 147 150 35 71` | `[83] [103] na s {nu} me ro sa s de` |
| S04 | `p2.L3a` | `67 24 34 142` | `co n t ra` |
| S05 | `p2.L3b` | `35 31 62 24 52 79` | `s r ca n al {es}` |
| S06 | `p2.L4a` | `115 8 55 72 85 69 21 157 71 35` | `mu *ch* {as} {di} {fi} cu l ta de s` |
| S07 | `p2.L4b` | `109 35 13 25 30 107 6 73 35` | `lo s e m p le a do s` |
| S08 | `p2.L5a` | `68 81 63 30 66 71 37 119 35 69 53 162 35` | `con {ex} {ce} p cion de u no s cu {an} to s` |
| S09 | `p2.L5b` | `36 119 35 16 143 71 ?` | `u no s g ran de ?` |
| S10 | `p2.L6a` | `23 6 35` | `ll a s` |
| S11 | `p2.L6b` | `71 144 132 4 66 79 119 163 168 78 2 ?` | `de re par a cion {es} no {tu} vi er *a* ?` |
| S12 | `p2.L7a` | `142 9 160 62` | `ra c ti ca` |
| S13 | `p2.L7b` | `14 142 62 150 73 135 29 15 13 166 118 73 56 157 ?` | `f ra ca sa do {per} o *h* e ^ve^ ni do ba ta ?` |
| S14 | `p2.L8` | `73 42 150 108 77 10 29 6 71 106 24 159` | `do y sa li en d o a de la n te` |

## 3. Out-of-Sample Cross-Document Bravo Hits (`c10 + 1` in unshifted Bravo)

Tested programmatically against all 5 live unshifted Bravo files (`oct8.consensus`, `oct14.runs`, `oct15.runs`, `sib_1-29-12-30.runs`, `sib_1-32-3-41_p2.runs`):
- **`236 = seis` -> Bravo `237 = seis` (STRONG):** `p1 P2.L3b` reads `236 254 35 248` (*seiscientos cincuenta*), matching `oct8.consensus:L8` `237 255 34 227` (*seiscientos*).
- **`166 = ve` -> Bravo `167 = ve` (TENTATIVE PROPER NOUN):** Attested `5×` in Clave #10 (`tuve` ×2, `convencieron`, `mover`, `he venido`); in `sib_1-32-3-41_p2.runs` `p2 L1`, `147 167 148` reads `Rivero` (ends sentence after `PRIMER BATALLON E IGUAL NUM.`). Alphabetically exact: `165 va < 167 ve < 168 ven < 169 vi < 170 via < 171 vo`.
- **`136 = pi` -> Bravo `137 = pi` (ALREADY IN `proposed_24_values_johansson.tsv`):** `p1 P1.L7b` *pies de largo* <-> `oct15.runs:L6` *propio*.
- **`164 = va` -> Bravo `165 = va` (ALREADY IN `candidate15.tsv`):** `P2.L5a` *conservarán*, `P2.L17c` *conservar*, `P2.L21b` *evitarme* <-> `oct8.consensus` L2/L7, `oct15.runs` L4.
- All other `13` newly fitted `>= 51` Clave #10 codes (`72, 81, 85, 100, 101, 102, 120, 124, 135, 145, 156, 174, 177`) have **`0` hits** at `c + 1` in those 5 unshifted Bravo files and are kept strictly marked `{clave10_only_provisional}`.

## 4. Cleaned Spanish Reading (Separate Editorial Layer — Clear Text Verified Verbatim on `.0001.jpg` & `.0002.jpg`)

> **Header:** *Huizachito, Julio 10 de 1913. [Sr.] General [Don] Guillermo Rubio Navarrete, Lampazos. Muy distonguido [sic] amigo y Compañero:*
>
> **Paragraph 1:** Acabo de recibir a las ocho de la mañana su favorecida [y desde luego] lo felicito por sus triunfos y le deseo nuevos combates para que escarm[iente Ud.] a esos bandoleros. Yo sigo con toda la actividad posible la [repar?]ación pero desde la época del Señor General Trucy dejaron hecha pedazos esta vía y solo entre Huizach`<19>`g y Camarón `[96]` dieciocho puentes quemados, algunos hasta de noventa pies de largo y desde dos a cinco metros de alto. Sin embargo creo que antes de ocho días estaré en Lampazos.
>
> **Paragraph 2:** La `[221 198]` me `[209]o` la reparación de esta vía hasta Monterey y ya tenía hecha la correspondiente hasta Golondrinas pero entonces solo traía seiscientos cincuenta hombres y se pretendía que custodiara reparaciones dejara `[192]amento` y patrullas que conservaran lo hecho y que batiera al enemigo; y solo cuando tuve combates serios se convencieron de que no me era posible hacer lo que se deseaba con tan poca fuerza. Entonces se dispuso que por tierra marchara a Laredo que estaba amagada y constituyera una competente guarnición que dejé de ochocientos hombres con dos cañones cuatro ametralladoras y abundante dotación de cartuchos y aún así tuve hace ocho días que regresar volando `[138]` que de Colombia habían salido con objeto de atacarla cerca de mil rebeldes. Con mi aproximación cambia `[148..]` marchando `[151..]` por la Barranca a Candela o sus inmediaciones. Esto Ud. lo sabrá ya mejor que yo. Vuelto a mis trabajos ayer se repararon tres puentes y ya llevamos dos. Tengo, para conservar la vía que mover patrullas diarias que recorran la vía y además un tren explorador que sale de esta con 253 hombres y ametralladoras y otro que se cruza procedente de Laredo explorar con mi caballería mi frente y flancos para evitarme un ataque imprevisto.
>
> **Sheet 2:** Yo traigo pocos elementos de trabajo `[?]` `[83 103]nas` numerosas de infantería `[contra]` lo que me había asegurado el Sr. Canales he en`[...]` muchas dificultades en los empleados de `[...]` con excepción de unos cuantos son unos grandes `[?]`llas. Si en este asunto de reparaciones no tuviera `[p]`ráctica, habría fracasado, pero he venido bata`[llan]`do y saliendo adelante.
> Ayer se me atravesó una partida de sesenta bandoleros que venían [de] Guerrero y mi caballería los destrozó matándoles cuatro, tomando dos prisioneros, caballos && y desbandando al resto que huyó en todas direcciones.
> Esperando tener el gusto de verlo pronto, quedo [su afectísimo] compañero y afmo S. S. *[signed]* J. Téllez. *[pencil]* Clave #10.

*(Notes on raw clerk slips/clear-text typos preserved verbatim: header `distonguido`, `Monterey` [one `r`], `P1.L9` `106 25 177 35` = `Lam[pa]zos` [missing `pa`], `P1.L5b` `Huizach` + `P1.L6` `<19> 16 42` = garbled/local name, `M30+M31` `202 54 / 2 6 106 144 73` = `march[a]-ar-a a Laredo` where `2` is final `-a` of `marchara` and `6` is preposition `a` [redundancy is in `202+54`], `P2.L19c` `253` = clear-text count `con.253 hombres`, NOT cipher.)*

## 5. Historical English Summary & Translation

Writing from Huizachito on 10 July 1913, Gen. Joaquín Téllez congratulates Gen. Guillermo Rubio Navarrete on recent victories and reports on repairing the sabotaged railway toward Lampazos and Monterrey: left wrecked with 18 burned bridges since Gen. Trucy's time, he expects to reach Lampazos within eight days. He recounts earlier overstretch with only 650 men — ordered to guard repairs, leave detachments/patrols, and engage rebels at the same time — until serious fighting forced HQ to send him to Laredo (leaving a garrison of 800 men, 2 cannon, 4 machine guns, and ample ammunition), from which he rushed back eight days ago against ~1,000 rebels advancing from Colombia toward Candela. Returning to repairs, he uses daily patrols, a scout train (253 men and machine guns), and cavalry flank screens. On Sheet 2, he notes scarce equipment and employee difficulties (despite assurances from Sr. Canales) before reporting a clear-text skirmish in which his cavalry routed 60 bandits near Guerrero (4 killed, 2 captured, horses taken).

## 6. Status & Cross-Check Attribution

`DLXXIII.1.30.15-49` (P1–P2 + Sheet 2) is **decoded in part** (single-pass contributor transcription; `3` blue-stain `?` in `P1.L4`, `5` watermark/tear `?` on Sheet 2, `<19>` and several `>= 51` proper-noun/rare-word codes left raw `[N]`, `13` Clave #10-only provisional `{...}`). Not claimed as a complete 100% reading.

### Independent cross-check (`PR #2740` thread, post-draft corroboration)
- **Brice Dudout (`@bdudout`, 19 Dec 2026, `PR #2740`):** Independently converged **7/7** on `[72]=di`, `[81]=ex`, `[85]=fi`, `[101]=ja`, `[102]=je`, `[124]=ño`, and `[145]=ren` against his 1–255 syllabary, and proposed **`221 198 = Secretaría de Guerra`** (`P3.L3` and `P2.L1`; Bravo `198 = gral < 199 guerra`) and **`192 = destac(a)`** (`P2.L5a` writes `192 6 ...` with explicit `6=a`, while `P3.L2-L3` writes `192 112 ...` without `6=a`).
- **`es` local 1-slot difference:** Clave #10 puts `es` at **`79`** (`14×`) while unshifted Bravo puts `es` at **`81`**, with **`80`** unattested in both witnesses (`en=77/78`, `er=78/79`, `ex=81/82` all stay at `+1`).

**License:** All original files contributed in this follow-up PR (`clave10_1-30-15-49_p1p2_sheet2_decode.md`, `clave10_new_discoveries.tsv`, `verify_clave10_p1p2_sheet2.py`) may be published under the repository's **MIT License**. No copyrighted scan images are included.
