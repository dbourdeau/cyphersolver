> 29 December 2026: this table shows the state of 26 December. The current value, grade and evidence of every group are in `r2034_groups_2026-12-29.tsv` (issue #4900): groups 69-103 are text, not padding, and group 69 (`763~`) is not an end sign.

# DECODE R2034 — Group-by-group alignment and St Petersburg witnesses

All `110` groups of `ciphertext.txt` matched against `key_item34313_stpetersburg.tsv` (reconstructed from the
eight St Petersburg Legation dispatches in Nationaal Archief `2.01.08` inv. `317` and `318`, 1801–1803).
Active text: groups `2–68` (`67` groups, `65` distinct): **`35` groups (`52.2%`) resolved as sure words** (`27` `HIGH` of 29 Nov 2026, `7` `SURE` of 23 Dec 2026 and `1` of 24 Dec 2026),
`9` groups (`13.4%`) proposed as `[?...]`,
and `23` groups (`34.3%`) open `[...]`. "The 8 St Petersburg dispatches" below means those aligned on 29 Nov 2026.

| Pos | `ciphertext.txt` | Canonical | Decoded | Tier | St Petersburg archival witnesses (`NA 2.01.08`) |
| ---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `430~` | `430~` | `<start>` | CONTROL | R2034@1 (opening control before 67-group body; excluded from 7-dispatch zero-leakage lexical key) |
| 2 | `336~` | `336~` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 3 | `501` | `501` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 4 | `1+` | `1+` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 5 | `410` | `410` | `Rusland` | HIGH | 318_Buys_Mar1802@123 (318_0176_R:r12c2: Rusland) |
| 6 | `394` | `394` | `Berlyn` | SURE (23 Dec 2026) | pairs of 23 Dec 2026: n27@335 (key_additions_2026-12-24.tsv) |
| 7 | `120^` | `120^` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 8 | `526^` | `526^` | `eene` | SURE (23 Dec 2026) | pairs of 23 Dec 2026: n21@64 (key_additions_2026-12-24.tsv) |
| 9 | `307^` | `307^` | `Nieuw` | HIGH | 318_N43_Dec1803@33 (318_0478_R:L03: Nieuw) |
| 10 | `51~` | `51~` | `Cyffer` | HIGH | 318_R1942@226 (318_0369_L:L08: Cyffer) |
| 11 | `897"` | `897"` | `[?naar]` | PROPOSED | order of the code book and sense (issue #4090) |
| 12 | `406` | `406` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 13 | `670` | `670` | `op` | SURE (23 Dec 2026) | pairs of 23 Dec 2026: n21@28, n21@664, n27@196, n39@103 (key_additions_2026-12-24.tsv) |
| 14 | `739` | `739` | `[?eene]` | PROPOSED_CORRIDOR | 318_Buys_Mar1802@818 (318_0180_L:r19c9, LOW 8-group/5-word span 'om bij eene gepaste geleegenheid' right after 817:679"=by and before 822:756~=gelegenheid); also <pad> at 317_N30_Aug1801@631 |
| 15 | `880^` | `880^` | `secuure` | HIGH | 318_R1942@261 (318_0369_L:L11: secuure) |
| 16 | `37` | `37` | `[?wijze]` | PROPOSED_CORRIDOR | 317_N30_Aug1801@428 (317_0413_R_r07_c06, LOW unlocked span '... en opulente wijze van leeven ...' two positions before 430:615"=leeven) |
| 17 | `194^` | `194^` | `over` | SURE (23 Dec 2026) | pairs of 23 Dec 2026: n21@276, n27@297, n35@39 (key_additions_2026-12-24.tsv) |
| 18 | `230"` | `230"` | `te` | HIGH | 318_Buys_Jan1802@85 (318_0251_R_r06_g05: te); 318_Buys_Jan1802@771 (318_0255_L_r02_g01: te) |
| 19 | `934"` | `934"` | `maaken` | HIGH | 318_R1942@62 (318_0368_R:L06: maaken); 318_Buys_Mar1802@119 (318_0176_R:r11c9: maaken); 318_Buys_Mar1802@815 (318_0180_L:r19c6: maaken) |
| 20 | `274` | `274` | `[...]` | OPEN | open in body (attested only in sibling padding: 317_N30_Aug1801@647 (<pad>)) |
| 21 | `459` | `459` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 22 | `11` | `11` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 23 | `858"` | `858"` | `maar` | HIGH | 318_Buys_Jan1802@649 (318_0254_R_r13_g01: maar) |
| 24 | `279` | `279` | `zeer` | HIGH | 318_R1942@65 (318_0368_R:L06: zeer); 318_R1942@103 (318_0368_R:L09: zeer); 318_N43_Dec1803@109 (318_0478_R:L08: zeer); 317_N30_Aug1801@359 (317_0411_L_r24_c07: zeer); 317_N30_Aug1801@490 (317_0413_R_r13_c08: zeer); 318_Buys_Jan1802@34 (318_0251_R_r03_g02: zeer) |
| 25 | `51` | `51` | `[?zelden]` | PROPOSED | order of the code book and sense (issue #4090) |
| 26 | `756~` | `756~` | `gelegenheid` | HIGH | 318_R1942@262 (318_0369_L:L11: gelegenheid) |
| 27 | `859~` | `859~` | `[?gevonden]` | PROPOSED | order of the code book and sense (issue #4090) |
| 28 | `263` | `263` | `wordt` | HIGH | 318_N33_Oct1803@11 (318_0447_R:L01: wordt) |
| 29 | `58` | `58` | `zo` | SURE (23 Dec 2026) | pairs of 23 Dec 2026: n21@16, n21@37, n21@507 (key_additions_2026-12-24.tsv) |
| 30 | `153` | `153` | `zal` | HIGH | 318_R1942@202 (318_0369_L:L06: zal); 318_N43_Dec1803@202 (318_0478_R:L15: zal); 318_Buys_Mar1802@556 (318_0179_R:r19c11: zal) |
| 31 | `89` | `89` | `wanneer` | HIGH | 318_N43_Dec1803@29 (318_0478_R:L02: wanneer) |
| 32 | `528-` | `528=` | `er` | HIGH | 318_R1942@264 (318_0369_L:L11: er) |
| 33 | `585^` | `585^` | `[?reden]` | PROPOSED | order of the code book and sense (issue #4090) |
| 34 | `73^` | `73^` | `is` | HIGH | 318_R1942@234 (318_0369_L:L09: is) |
| 35 | `145^` | `145^` | `om` | HIGH | 318_Buys_Jan1802@496 (318_0252_L_r21_g08: om) |
| 36 | `451-` | `451=` | `in` | HIGH | 318_Buys_Jan1802@522 (318_0254_R_r01_g06: in) |
| 37 | `445-` | `445=` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 38 | `326-` | `326=` | `[?tegenwoordige]` | PROBABLE (23 Dec 2026) | pairs of 23 Dec 2026: n21@223, "zulks in de tegenwoordige omstandigheden": place of the word not fixed by an equal span |
| 39 | `51~` | `51~` | `Cyffer` | HIGH | 318_R1942@226 (318_0369_L:L08: Cyffer) |
| 40 | `751~` | `751~` | `geen` | SURE (23 Dec 2026) | pairs of 23 Dec 2026: n21@241, n21@615, n27@123, n35@143, sep04@83, sep04@162 (key_additions_2026-12-24.tsv) |
| 41 | `851~` | `851~` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 42 | `44` | `44` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 43 | `877-` | `877=` | `[?vertrouwen]` | PROPOSED | order of the code book and sense (issue #4090) |
| 44 | `324-` | `324=` | `te` | SURE (23 Dec 2026) | pairs of 23 Dec 2026: n21@601, n21@630 (key_additions_2026-12-24.tsv) |
| 45 | `461-` | `461=` | `[?stellen]` | PROBABLE (23 Dec 2026) | pairs of 23 Dec 2026: n21@180 and n21@660, right after 823= at the word "voorstellen" both times, so perhaps its second part |
| 46 | `220-` | `220=` | `het` | HIGH | 318_Buys_Jan1802@523 (318_0254_R_r01_g07: het); 318_Buys_Jan1802@663 (318_0254_R_r14_g04: het); 318_Buys_Mar1802@258 (318_0177_L:r11c4: het); 318_Buys_Mar1802@590 (318_0180_L:r1c1: het) |
| 47 | `518+` | `518+` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 48 | `616+` | `616+` | `[...]` | OPEN | open in body (occurs in 318_Buys_Jan1802@415 SYLL span 'Airs'; left open) |
| 49 | `686+` | `686+` | `om` | HIGH | 318_R1942@79 (318_0368_R:L07: Om); 318_R1942@206 (318_0369_L:L07: om); 317_N30_Aug1801@84 (317_0410_R_r08_c07: om) |
| 50 | `824-` | `824=` | `[?voor]` | PROPOSED_CORRIDOR | 317_N30_Aug1801@447 (317_0413_R_r09_c05, LOW span immediately after 446:309==sterk in 'werkt sterk voor de belangen'); 318_Buys_Jan1802@670 (LOW span 'gevaarlijk voor de voortduuring'); 318_Buys_Mar1802@758 (LOW span after 757:65=dat before 759..761=teekening, where 'vóór de' corresponds to 824=) |
| 51 | `907^` | `907^` | `staat` | HIGH | 318_R1942@61 (318_0368_R:L06: staat) |
| 52 | `222-` | `222=` | `[?-s]` | PROPOSED_SYLL | 317_N30_Aug1801@601 (317_0414_L_r03_c03, SYLL/LOW span immediately after 600:907^=staat in 'Staats Minister', matching consecutive pair 907^ 222- in R2034@51-52); 317_N24_Jul1801@63 (8-group French SYLL span 'l\'inscription'); 317_N30_Aug1801@321 (LOW span containing 'tevens') |
| 53 | `43~` | `43~` | `correspondentie` | SURE (24 Dec 2026) | avr04@90 (key_additions_2026-12-24.tsv); the group at n27@16 ("Courier") is `45~` on the 5,000-pixel scan, not `43~` |
| 54 | `411^` | `411^` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 55 | `992"` | `992"` | `te` | HIGH | 318_Buys_Jan1802@103 (318_0251_R_r07_g07: te); 318_Buys_Jan1802@497 (318_0252_L_r21_g09: te) |
| 56 | `519~` | `519~` | `[?ge-]` | PROPOSED_SYLL | 318_Buys_Jan1802@44 (318_0251_R_r03_g12, first group of consecutive triple 519~ 924+ 304~ in LOW span 'voorzichtigheid en bedaardheid gebruik gemaakt van'); 318_Buys_Jan1802@21 (LOW span 'groote Gebeurenis, in'); 318_R1942@158 (LOW span 'geheim gehouden'); 318_Buys_Mar1802@77 (LOW span 'gezegt'); 318_Buys_Sep1802@41 |
| 57 | `924+` | `924+` | `[?-bru-]` | PROPOSED_SYLL | 318_Buys_Jan1802@45 (318_0251_R_r03_g13, middle group of consecutive triple 519~ 924+ 304~ inside LOW 6-word span 'voorzichtigheid en bedaardheid gebruik gemaakt van', matching 519~ 924+ 304~ in R2034@56-58) |
| 58 | `304~` | `304~` | `ik` | HIGH | 318_R1942@174 (318_0369_L:L04: Ik); 318_R1942@220 (318_0369_L:L08: Ik); 318_N43_Dec1803@52 (318_0478_R:L04: ik); 318_Buys_Mar1802@182 (318_0177_L:r3c8: ik); 318_Buys_Mar1802@808 (318_0180_L:r18c12: ik) |
| 59 | `380~` | `380~` | `en` | HIGH | 318_R1942@101 (318_0368_R:L09: en); 318_N33_Oct1803@27 (318_0447_R:L02: en); 318_N43_Dec1803@115 (318_0478_R:L09: en); 317_N24_Jul1801@151 (317_0368_L_r05_c05: en); 317_N30_Aug1801@145 (317_0411_L_r03_c04: en); 318_Buys_Mar1802@898 (318_0180_L:r25c11: en) |
| 60 | `144~` | `144~` | `het` | HIGH | 318_N33_Oct1803@95 (318_0447_R:L07: het); 318_N43_Dec1803@9 (318_0478_R:L01: Het); 317_N30_Aug1801@44 (317_0410_R_r04_c11: Het); 317_N30_Aug1801@151 (317_0411_L_r03_c10: het); 317_N30_Aug1801@273 (317_0411_L_r16_c02: het); 318_Buys_Jan1802@147 (318_0251_R_r10_g03: het) |
| 61 | `351"` | `351"` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 62 | `51~` | `51~` | `Cyffer` | HIGH | 318_R1942@226 (318_0369_L:L08: Cyffer) |
| 63 | `202-` | `202=` | `tusschen` | HIGH | 318_R1942@198 (318_0369_L:L06: tusschen) |
| 64 | `126~` | `126~` | `eenige` | HIGH | 318_N43_Dec1803@105 (318_0478_R:L08: eenige); 318_N43_Dec1803@205 (318_0478_R:L15: eenige) |
| 65 | `727"_` | `727"-` | `[?Ministers]` | PROPOSED_CORRIDOR | 317_N30_Aug1801@602 (317_0414_L_r03_c04, SYLL/LOW span 'dus bij meergem: Staats Minister wel gezien' between 600:907^=staat 601:222= and 603:97=wel); 318_Buys_Mar1802@68 (318_0176_R:r7c2, LOW span 'bij welke gelegenheid de Heer Waziliof, Minister der Finantien, in Substantie') |
| 66 | `99~` | `99~` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 67 | `693~` | `693~` | `[...]` | OPEN | open in body (occurs in 318_Buys_Mar1802@135 SYLL 'steunende [2/2]'; left open as stem 99~ is open) |
| 68 | `123"` | `123"` | `[...]` | OPEN | not attested in the 8 St Petersburg dispatches |
| 69 | `763~` | `763~` | `<end>` | CONTROL | R1035 retained control (Einde des briefs); R2034@69 before 41 random padding groups |
| 70 | `215-` | `215=` | `<pad>` | PAD | padding (attested in St Petersburg span: 318_Buys_Sep1802@115) |
| 71 | `646-` | `646=` | `<pad>` | PAD | padding (attested as 'vertrek' [HIGH]: 318_Buys_Jan1802@476 (318_0252_L_r20_g02: vertrek)) |
| 72 | `227` | `227` | `<pad>` | PAD | padding (attested as 'is' [HIGH]: 318_R1942@190 (318_0369_L:L06: is); 318_R1942@256 (318_0369_L:L10: is)) |
| 73 | `945"` | `945"` | `<pad>` | PAD | padding (attested as 'mede' [HIGH]: 318_R1942@72 (318_0368_R:L07: mede)) |
| 74 | `80"` | `80"` | `<pad>` | PAD | padding (attested in St Petersburg span: 318_Buys_Mar1802@125=overgenomene (LOW); 318_Buys_Mar1802@487=te (LOW)) |
| 75 | `63"` | `63"` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 76 | `909~` | `909~` | `<pad>` | PAD | padding (attested in St Petersburg span: 318_Buys_Jan1802@133=<span:W081-W088> (LOW); 318_Buys_Sep1802@283) |
| 77 | `239"` | `239"` | `<pad>` | PAD | padding (attested as 'bereiken' [HIGH]: 318_Buys_Jan1802@126 (318_0251_R_r08_g14: bereiken[-])) |
| 78 | `805-` | `805=` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 79 | `752-` | `752=` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 80 | `89` | `89` | `<pad>` | PAD | padding (attested as 'wanneer' [HIGH]: 318_N43_Dec1803@29 (318_0478_R:L02: wanneer)) |
| 81 | `205-` | `205=` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 82 | `739` | `739` | `<pad>` | PAD | padding (attested as 'eene' [PROPOSED_CORRIDOR]: 318_Buys_Mar1802@818 (318_0180_L:r19c9, LOW 8-group/5-word span 'om bij eene gepaste geleegenheid' right after 817:679"=by and before 822:756~=gelegenheid); also <pad> at 317_N30_Aug1801@631) |
| 83 | `95"` | `95"` | `<pad>` | PAD | padding (attested as 'goed' [HIGH]: 318_N33_Oct1803@63 (318_0447_R:L05: goed)) |
| 84 | `625-` | `625=` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 85 | `756~` | `756~` | `<pad>` | PAD | padding (attested as 'gelegenheid' [HIGH]: 318_R1942@262 (318_0369_L:L11: gelegenheid)) |
| 86 | `188-` | `188=` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 87 | `271^` | `271^` | `<pad>` | PAD | padding (attested as 'over' [HIGH]: 318_N33_Oct1803@64 (318_0447_R:L05: over); 318_Buys_Mar1802@317 (318_0177_L:r17c8: over); 318_Buys_Mar1802@438 (318_0179_R:r9c3: over)) |
| 88 | `976-` | `976=` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 89 | `543-` | `543=` | `<pad>` | PAD | padding (attested as 'van' [HIGH]: 318_Buys_Mar1802@441 (318_0179_R:r9c6: van); 318_Buys_Mar1802@851 (318_0180_L:r22c3: van)) |
| 90 | `307^` | `307^` | `<pad>` | PAD | padding (attested as 'Nieuw' [HIGH]: 318_N43_Dec1803@33 (318_0478_R:L03: Nieuw)) |
| 91 | `700+` | `700+` | `<pad>` | PAD | padding (attested in St Petersburg span: 317_N30_Aug1801@39=[SYLL: communiceeren] (SYLL)) |
| 92 | `962-` | `962=` | `<pad>` | PAD | padding (attested in St Petersburg span: 317_N30_Aug1801@412=[SYLL: Serra Auriola] (SYLL)) |
| 93 | `576~` | `576~` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 94 | `513+` | `513+` | `<pad>` | PAD | padding (attested in St Petersburg span: 318_Buys_Jan1802@370=<span:W216-W218> (LOW); 318_Buys_Mar1802@664=bekend [1/2] (SYLL)) |
| 95 | `458+` | `458+` | `<pad>` | PAD | padding (attested as 'zeer' [HIGH]: 318_Buys_Mar1802@628 (318_0180_L:r4c3: zeer)) |
| 96 | `811"` | `811"` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 97 | `230` | `230` | `<pad>` | PAD | padding (attested as 'zijn' [HIGH]: 318_N33_Oct1803@91 (318_0447_R:L07: zijn); 317_N30_Aug1801@54 (317_0410_R_r05_c10: zijn); 317_N30_Aug1801@257 (317_0411_L_r14_c06: zijn); 318_Buys_Jan1802@308 (318_0252_L_r08_g02: Zijn); 318_Buys_Jan1802@436 (318_0252_L_r17_g04: Zijn)) |
| 98 | `31+` | `31+` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 99 | `110` | `110` | `<pad>` | PAD | padding (attested as 'worden' [HIGH]: 318_R1942@11 (318_0368_R:L01: worden); 318_R1942@160 (318_0369_L:L04: worden); 317_N24_Jul1801@254 (317_0368_L_r16_c09: geworden[-])) |
| 100 | `977+` | `977+` | `<pad>` | PAD | padding (attested in St Petersburg span: 318_Buys_Mar1802@904=mij (LOW)) |
| 101 | `461~` | `461~` | `<pad>` | PAD | padding (attested in St Petersburg span: 318_Buys_Mar1802@281=aan (LOW); 318_Buys_Mar1802@690=te (LOW)) |
| 102 | `29` | `29` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 103 | `327"` | `327"` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 104 | `896"` | `896"` | `<pad>` | PAD | padding (also occurs in sibling padding: 318_Buys_Jan1802@817 (<pad>)) |
| 105 | `740"` | `740"` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 106 | `652^` | `652^` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 107 | `280` | `280` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 108 | `230` | `230` | `<pad>` | PAD | padding (attested as 'zijn' [HIGH]: 318_N33_Oct1803@91 (318_0447_R:L07: zijn); 317_N30_Aug1801@54 (317_0410_R_r05_c10: zijn); 317_N30_Aug1801@257 (317_0411_L_r14_c06: zijn); 318_Buys_Jan1802@308 (318_0252_L_r08_g02: Zijn); 318_Buys_Jan1802@436 (318_0252_L_r17_g04: Zijn)) |
| 109 | `16+` | `16+` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
| 110 | `770` | `770` | `<pad>` | PAD | padding (unattested in the 8 St Petersburg dispatches) |
