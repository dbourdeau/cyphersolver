# Solution: Höpken & Carleson (Constantinople) to Chancery President Carl Gyllenborg — Bare Dispatches of 1/12 September 1741 (Catalogue #2248, Class A)

**Archive:** Swedish National Archives (*Riksarkivet*), *Diplomatica Turcica*, `SE/RA/2119/2119.1/I/9/27` (*Brev till kanslipresidenten, Jul–Dec 1741*, `R0003636`, Public Domain Mark).  
**Target solved (explicitly listed open/untranscribed in Class A `#2248`):**
- **Dispatch A (`R0003636_00094R–00095L`, signed `Pera i Constantinopel d. 1/12 Sept. 1741` by `C. F. v. Höpken` & `Ed. Carlson`):** `233` 4-digit codes, **`sv18 z = +7.88`** (`1,000/1,000` beaten; raw zero-seed EM `z = +7.06`), **93 sure, 3 probable, 5 holes / 101 (95.0% READ)**.
- **Dispatch B (`R0003636_00093L–00093R`, `1/12 Sept. 1741`, rushed courier dispatch closing *"Detta skola Wij omständeligare bewisa i wår nästa ödmjuka Relation öfwer Wien"*):** `364` 4-digit codes, **`sv18 z = +9.99`** (`1,000/1,000` beaten; raw zero-seed EM `z = +6.87`), **150 sure, 1 probable, 3 holes / 154 (98.0% READ)**.
- **Combined (4 full bare pages, 50 lines, 597 4-digit codes):** **`sv18 z = +9.07` (`2,000/2,000` beaten)** | **243 sure, 4 probable, 8 holes / 255 (96.9% READ)**.

---

## Method & Zero-Contamination Validation (`sv18`, `seed = 20261209`, 1,000 Permutations Each)
1. **Strict Zero-Contamination:** No external key files from `targets/hopken1740/` were opened. The entire 4-digit syllabary/nomenclator (`1006–1915`, `280` codes) was reconstructed purely from Riksarkivet IIIF scans of `R0003636` itself (`00008L–R`, `00134L–R`, `00135L–R`, `00136L–R`; `2,019` glossed tokens).
2. **Independent Dual Blind Paleography:** Two independent readers (`A` & `B`) transcribed all 50 bare lines (`597` 4-digit tokens) achieving **`SM = 0.99581`** (`139/139 = 100.0%` exact agreement on `00093R`; only `3` single-token diffs across all `597` codes, resolved at 5× autocontrast: `1884` in *Ispahan*, `1054 1160` in *expedition*, `1343` in *ofördröjligen*).
3. **Gate 1 (Strictly Held-Out Glossed Leaf `00136R`):** Pure zero-seed variable-length Forward-Backward EM (`l >= 1`) trained strictly on the other 7 glossed leaves (`1,757` tokens) and evaluated frozen on unseen `00136R` (`262` tokens): **`Cov = 95.0%`, `SM = 0.7708`**.
4. **Gate 2 (1,000-Permutation `sv18` Validation on Bare `1/12 Sept 1741` Dispatches):**

| Dispatch | Frames | 4-digit tokens | Raw Zero-Seed EM (`sv18` bpt / **z**) | Clean Full Key (`sv18` bpt / **z**) | Perms beaten | Cipher words (`sure / prob / hole`) | Status |
|---|---|---|---|---|---|---|---|
| Dispatch A (Persia / Shah Nadir) | `00094R–00095L` | `233` | `3.739` / **`+7.06`** | `3.675` / **`+7.88`** | `1000/1000` | `93 / 3 / 5` (`95.0%`) | **READ** |
| Dispatch B (Russo-Ottoman Convention) | `00093L–00093R` | `364` | `3.8967` / **`+6.87`** | `3.6485` / **`+9.99`** | `1000/1000` | `150 / 1 / 3` (`98.0%`) | **READ** |
| **Combined** | **4 bare pages** | **`597`** | **`3.8352` / `+7.58`** | **`3.6605` / `+9.07`** | **`2000/2000`** | **`243 / 4 / 8` (`96.9%`)** | **READ** |

---

## Historical Summary (Russo-Swedish War of 1741–1743 — Constantinople, 1/12 September 1741)
Written one month after Sweden declared war on Russia (28 July 1741) and nine days after the Battle of Villmanstrand:
- **Dispatch A (`00094R–00095L`, Swedish Envoy to Shah Nadir in Persia):** The Ottoman Grand Vizier replies to Sweden's proposal to send a **Swedish minister to Persia** (*en Swensk Ministre til Persien*), advising Höpken and Carleson to wait with the mission until the Porte's own ambassador reaches **Shah Nadir** (*Schah Nadir*) to propose permanent resident ambassadors in Constantinople and **Ispahan** — which would greatly aid establishing a Swedish minister at the Persian court so that two allied ministers can assist each other on all occasions. Because contrary winds at the Dardanelles have held up French ships for two months, delaying their expected expedition, they have arranged through French ambassador **Comte de Castellane** (*Castelane*) permission to make use of the designated emissary.
- **Dispatch B (`00093L–00093R`, Secret Russo-Ottoman Convention on Azov & Imperial Title):** Reports the Porte's urgent rush to procure the **demolition of Azov** (*Assacs demolition*) — or at least persuade the public it will occur without delay — after Russia suddenly softened its demands: where Russia previously insisted steadfastly on the **restitution of slaves** (*slafwarnes restitution*) as a *condition sine qua non* for Azov's demolition, Russia now brushes past that article with coolness and asks only for the **Imperial title** (*kejsaretituln*). In Constantinople this is dismissed as **"a mouthful of wind"** (*en munfull wäder*) that can be retracted at will, as an Ottoman minister privately remarked; Höpken and Carleson conclude that **this convention means nothing at all, and "each side intends to deceive the other"** (*at hwardera parten hafwa i sinnet at bedraga den andra*).

---

## Dispatch A — `R0003636_00094R–00095L` (1/12 September 1741)
**Word count (cipher spans only):** **93 sure, 3 probable, 5 holes** / 101 cipher words (**95.0% read**) — **Status: READ**

### Coherent Reading (Original 18th-Century Swedish)
Storviziren har låtit gifwa oss til swar [angående] wår proposition at sända en Swensk Ministre til Persien, at det wore wäl om wij wäntade med denne beskickning til dess Portens ambassadeur kommer fram, som har i [1886] [?et] [?sis] at proponera åt Schah Nadir at hålla här en beständig ambassadeur, [hwaremot] Porten wil ocså hålla en i Ispahan, [hwilket] om detta [1496]er [1809] wil [mycket] contribuera til en Swensk Ministrs etablissement wid bemälte hof, [emedan som] twenne allierades Ministrer kunna bibringa hwarannan wid alle tilfällen. [De wid Dardanellerne snart för 2:ne Månader sedan ankomne franske fartyg, hafwa ännu för motwind ey kunnat komma op; så at wij ey fått] [?wen] [1075]s expedition, men wij hafwa redan preparerat [1713] Castelane som gifwit oss tilstånd at betiena oss af bemälte person.

### English Translation
The Grand Vizier has had an answer given to us [concerning] our proposal to send a Swedish Minister to Persia, that it would be well if we waited with this mission until the Porte's ambassador arrives, who has [1886] [?et] [?sis] to propose to Shah Nadir to maintain a permanent ambassador here, [in return for which] the Porte will also keep one in Isfahan, [which] if this [1496]er [1809] will [greatly] contribute to the establishment of a Swedish Minister at the said court, [inasmuch as] two allied Ministers can assist each other on all occasions. [The French vessels which arrived at the Dardanelles nearly two months ago have not yet because of contrary winds been able to come up; so that we have not received] [?the] [1075]s expedition, but we have already prepared [1713] Castellane, who has given us permission to make use of the said person.

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00094R L01 | CT: 1287 1869 1404 1408 1372 1532 1260 1332 1602 1257 1372 1125 1643 1404
00094R L01 | PT: storvizirenharlatitgifvaosstilsvar
00094R L02 | CT: [PLAIN: angående] 1602 1404 1453 1542 1415 1160 1825 1316 1749 1166 1655
00094R L02 | PT: [PLAIN: angående]varpropositionatsåndaen
00094R L03 | CT: 1539 1749 1227 1220 1430 1372 1125 1903 1825 1251 1532 1647 1156
00094R L03 | PT: swnskministrtilpersienatdetvore
00094R L04 | CT: 1602 1125 1882 1330 1602 1757 1041 1011 1006 1251 1810 1023 1232 1686
00094R L04 | PT: valomvijvantademeddennebeski
00094R L05 | CT: 1220 1451 1318 1372 1125 1251 1337 1516 1227 1171 1557 1441 1282 1474
00094R L05 | PT: kningtildessportensambassadeurkommerfrå
00094R L06 | CT: 1248 1300 1248 1869 1404 1254 1886 1384 1415 1227 1825 1453 1542
00094R L06 | PT: msomharin[1886]etsisatpropo
00094R L07 | CT: 1366 1364 1825 1772 1640 1362 1054 1404 1825 1869 1222 1500 1869 1404
00094R L07 | PT: neraatschahnadirathallahar
00094R L08 | CT: 1655 1232 1263 1749 1054 1447 1171 [PLAIN: hwaremot] 1516 1101 1125
00094R L08 | PT: enbestandigambassadeur[PLAIN: hwaremot]portenvil
00094R L09 | CT: 1062 1316 1869 1222 1500 1655 1849 1884 1436 1869 1749 [PLAIN: hwilket]
00094R L09 | PT: ocsåhallaeniispåhan[PLAIN: hwilket]
00094R L10 | CT: 1882 1251 1532 1500 1496 1282 1809 1101 1125 [PLAIN: mycket] 1778 1499
00094R L10 | PT: omdeta[1496]er[1809]vil[PLAIN: mycket]contri
00094R L11 | CT: 1608 1023 1364 1372 1125 1655 1539 1633 1220 1430 1404 1227 1023
00094R L11 | PT: bueratilenswenskministrrse
00094R L12 | CT: 1551 1244 1378 1390 1101 1006 1232 1011 1125 1242 1511 [PLAIN: emedan]
00094R L12 | PT: tablissemenvidbemeltehof[PLAIN: emedan]
00094R L13 | CT: [PLAIN: som] 1865 1366 1432 1255 1282 1041 1227 1430 1404 1431 1810 1500
00094R L13 | PT: [PLAIN: som]twenneallieradesministrrkunna
00094R L14 | CT: 1044 1280 1749 1759 1720 1602 1404 1706 1362 1749 1101 1006 1432
00094R L14 | PT: bibringahvarannanvidal
00094R L15 | CT: 1354 1372 1125 1870 1222 1655
00094R L15 | PT: letilfallen
00095L L01 | CT: [PLAIN: ey kunnat komma op; så at wij ey fått] 1678 1749
00095L L01 | PT: [PLAIN: ey kunnat komma op; så at wij ey fått]ven
00095L L02 | CT: 1075 1227 1361 1833 1054 1160 1011 1749 1330 1869 1332 1602 1156 1166
00095L L02 | PT: [1075]sexpeditionmenvijhafvareda
00095L L03 | CT: 1749 1674 1436 1156 1364 1532 1713 1649 1253 1408 1366 1300 1248
00095L L03 | PT: nprepårerat[1713]castelanesom
00095L L04 | CT: 1260 1332 1684 1257 1372 1125 1263 1749 1006 1825 1232 1372 1248
00095L L04 | PT: gifitosstilstandatbetim
00095L L05 | CT: 1362 1257 1211 1232 1011 1125 1242 1833 1404 1300 1749
00095L L05 | PT: naossafbemelteperson
```

---

## Dispatch B — `R0003636_00093L–00093R` (1/12 September 1741)
**Word count (cipher spans only):** **150 sure, 1 probable, 3 holes** / 154 cipher words (**98.0% read**) — **Status: READ**

### Coherent Reading (Original 18th-Century Swedish)
pressante oc wiktige skäl til at [1473]rt procurera Assacs demolition, [åtminstone at] öfwertala gemene man at samma demolition skulle ofördröjligen ske, [efter]som de så hufwudstupa fallit in i Rysslands pro[?po]s oactat alle de föreställningar som blifwit dem giorde af så månge. [Det är ey] utan at hwad som mäst bewekt dem dertil har warit den än[1667]ng som de Ryska giör[1303] i deras pretentioner, i det de förut enständigt satt slafwarnes restitution som en condition sine qua non til Assacs demolition, men passera nu den artikeln förbi med någon kallsinnighet oc begära [allenast] kejsaretituln, [hwilket man] här anser såsom en munfull wäder oc en sak [hwilken man] kan retractera när man wil, som en af Portens Ministrer redan utlåtit sig. Det må wara huru det wil, så synes oss oc flere andre förståndigare än wij, at denne convention har [aldeles ingen]ting at betyda, [och at på samma sätt] som densamma är giord, synes det klart [etc.] at hwardera parten hafwa i sinnet at bedraga den andra. [Detta skola Wij omständeligare bewisa i wår nästa ödmjuka Relation öfwer Wien...]

### English Translation
pressing and weighty reasons to [1473]rt procure the demolition of Azov [Assac], [at least to] persuade the common people that the same demolition would take place without delay, [since] they fell so headlong into Russia's pro[?po]sal despite all the representations made to them by so many. [It is not] without reason that what moved them most thereto was the [?change] [1667] that the Russians [?made] [1303] in their pretensions, in that they previously steadfastly placed the restitution of the slaves as a *condition sine qua non* for Azov's demolition, but now pass over that article with some coolness and ask [only] for the Imperial title, [which one] here regards as a mouthful of wind and a matter [which one] can retract whenever one wishes, as one of the Porte's Ministers has already declared. Be that as it may, it seems to us and several others wiser than we that this convention has [nothing at all] to signify, [and that in the same way] as it has been made, it appears clear [etc.] that each side intends to deceive the other. [This we shall demonstrate in greater detail in our next humble Relation via Vienna...]

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
00093L L01 | CT: 1674 1227 1316 1618 1062 1101 1220 1372 1561 1686 1432 1372 1125 1825 1473
00093L L01 | PT: pressånteocviktigeskialtilat[1473]
00093L L02 | CT: 1137 1453 1327 1156 1364 1219 1031 1227 1251 1124 1255 1160 [PLAIN: åtminstone]
00093L L02 | PT: rtprocureraassacsdemolition[PLAIN: åtminstone]
00093L L03 | CT: [PLAIN: at] 1794 1143 1551 1408 1561 1011 1366 1013 1749 1825 1893 1013 1251 1124
00093L L03 | PT: [PLAIN: at]öfvertalagemenemanatsammademo
00093L L04 | CT: 1255 1160 1392 1222 1023 1305 1373 1404 1863 1795 1343 1655 1575
00093L L04 | PT: litionskulleofördröjligenske
00093L L05 | CT: [PLAIN: efter] 1300 1248 1251 1316 1277 1332 1831 1006 1604 1436 1870 1222 1158
00093L L05 | PT: [PLAIN: efter]somdesåhufvudstupåfallit
00093L L06 | CT: 1254 1849 1256 1227 1453 1795 1013 1532 1305 1031 1480 1825 1432 1354
00093L L06 | PT: inirysslandsproöjmatoacctatalle
00093L L07 | CT: 1251 1373 1156 1263 1222 1451 1318 1800 1300 1248 1244 1332 1684 1251 1248
00093L L07 | PT: deförestallningärsomblifitdem
00093L L08 | CT: 1260 1315 1251 1211 1316 1013 1318 1023 [PLAIN: Det är ey] 1502 1706
00093L L08 | PT: giördeafsåmange[PLAIN: Det är ey]utan
00093L L09 | CT: 1825 1720 1602 1006 1300 1248 1013 1095 1232 1309 1480 1251 1248
00093L L09 | PT: athvadsommastbewectdem
00093L L10 | CT: 1251 1404 1372 1125 1869 1404 1602 1134 1532 1251 1749 1706 1667 1318
00093L L10 | PT: dertilharvaritdenan[1667]ng
00093L L11 | CT: 1300 1248 1251 1067 1260 1315 1303 1849 1251 1364 1227 1674 1195
00093L L11 | PT: somderyskagiör[1303]ideraspreten
00093L L12 | CT: 1160 1282 1849 1251 1532 1251 1373 1404 1502 1655 1263 1749 1054
00093L L12 | PT: tioneridetdeförutenstandi
00093L L13 | CT: 1359 1316 1645 1673 1332 1602 1320 1156 1302 1544 1160 1300 1248
00093L L13 | PT: gtsåttslfvarnesrestitutionsom
00093L L14 | CT: 1655 1778 1054 1160 1415 1366 1773 1585 1749 1372 1125 1219 1031 1227
00093L L14 | PT: enconditionsinequanontilassacs
00093L L15 | CT: 1251 1124 1255 1160 1011 1749 1436 1378 1364 1774 1251 1749 1800 1372
00093L L15 | PT: demolitionmenpåsseranudenärti
00093L L16 | CT: 1128 1125 1749 1373 1404 1044 1011 1006 1362 1561 1749 1155 1222 1415
00093L L16 | PT: celnförbimednagenkallsi
00093L L17 | CT: 1749 1451 1447 1088 1062 1232 1260 1240 1364 [PLAIN: allenast] 1342 1372
00093L L17 | PT: nnighetocbegiiära[PLAIN: allenast]keijsareti
00093R L01 | CT: 1544 1125 1749 [PLAIN: hwilket man] 1869 1404 1706 1405 1404 1316 1300 1248
00093R L01 | PT: tuln[PLAIN: hwilket man]haransersåsom
00093R L02 | CT: 1655 1056 1749 1292 1222 1602 1251 1404 1062 1655 1316 1220 [PLAIN: hwilken]
00093R L02 | PT: enmunfullvaderocensåk[PLAIN: hwilken]
00093R L03 | CT: [PLAIN: man] 1155 1749 1156 1789 1613 1242 1364 1655 1800 1013 1749
00093R L03 | PT: [PLAIN: man]kanretrchteraenärman
00093R L04 | CT: 1101 1125 1300 1248 1655 1211 1516 1227 1430 1404 1156 1166 1749
00093R L04 | PT: vilsomenafportensministrrredan
00093R L05 | CT: 1502 1408 1372 1532 1415 1447
00093R L05 | PT: utlatitsig
00093R L06 | CT: 1251 1532 1013 1602 1364 1277 1314 1251 1532 1101 1125 1316 1136 1366
00093R L06 | PT: detmavarahurudetvilsåsyne
00093R L07 | CT: 1227 1257 1062 1083 1156 1706 1571 1373 1404 1263 1749 1054 1759 1156
00093R L07 | PT: sossocflereandreförstandigare
00093R L08 | CT: 1706 1330 1825 1251 1810 1023 1778 1678 1749 1160 1869 1404
00093R L08 | PT: anvijatdenneconventionhar
00093R L09 | CT: [PLAIN: aldeles ingen] 1372 1318 1825 1232 1629 1166 [PLAIN: och at på]
00093R L09 | PT: [PLAIN: aldeles ingen]tingatbetyda[PLAIN: och at på]
00093R L10 | CT: [PLAIN: samma sätt] 1300 1248 1251 1749 1898 1013 1800 1260 1315 1006
00093R L10 | PT: [PLAIN: samma sätt]somdensammaärgiörd
00093R L11 | CT: 1136 1366 1227 1251 1532 1082 1404 [PLAIN: etc.] 1825 1720 1602 1404 1251 1364
00093R L11 | PT: synesdetklar[PLAIN: etc.]athvardera
00093R L12 | CT: 1436 1404 1195 1869 1127 1849 1415 1810 1384 1825 1232 1851 1759
00093R L12 | PT: pårtenhafwaisinnetatbedraga
00093R L13 | CT: 1251 1749 1706 1851 [PLAIN: Detta skola wij omständeligare]
00093R L13 | PT: denandra[PLAIN: Detta skola wij omständeligare]
```

---

## Reconstructed Key Table (`280` 4-Digit Codes from `R0003636`)
*(Pure zero-seed gloss EM + 16 bare-context syllabic completions marked `*`; full machine-readable JSON archived in Zenodo deposit.)*

| Code | Value | Code | Value | Code | Value | Code | Value |
|---|---|---|---|---|---|---|---|
| `1006` | `d` | `1007` | `skri` | `1011` | `me` | `1013` | `ma` |
| `1016` | `sa` | `1023` | `e` | `1024` | `ami` | `1031` | `ac` |
| `1037` | `lö` | `1038` | `tab` | `1039` | `medbrag` | `1041` | `ade` |
| `1044` | `bi` | `1049` | `ö` | `1053` | `ortensdrague` | `1054` | `di` |
| `1056` | `mu` | `1057` | `rne` | `1062` | `oc` | `1067` | `ryska` |
| `1070` | `n` | `1071` | `ef` | `1081` | `r` | `1082` | `kla` |
| `1083` | `fle*` | `1088` | `het` | `1095` | `st` | `1096` | `denryskavard` |
| `1101` | `vi` | `1103` | `um` | `1111` | `tbryottomani` | `1114` | `skra` |
| `1115` | `odd` | `1124` | `mo` | `1125` | `l` | `1127` | `fwa*` |
| `1128` | `ce` | `1134` | `ri` | `1136` | `sy*` | `1137` | `rt` |
| `1140` | `bo` | `1141` | `bri` | `1143` | `ver` | `1155` | `ka` |
| `1156` | `re` | `1158` | `it*` | `1159` | `gen` | `1160` | `tion` |
| `1166` | `da` | `1170` | `en` | `1171` | `ambassadeur` | `1173` | `go` |
| `1175` | `qui` | `1177` | `do` | `1185` | `stockholm` | `1195` | `ten` |
| `1197` | `ökaett` | `1198` | `fy` | `1202` | `stit` | `1203` | `l` |
| `1207` | `sto` | `1208` | `tr` | `1211` | `af` | `1215` | `ro` |
| `1219` | `ass` | `1220` | `k` | `1221` | `col` | `1222` | `ll` |
| `1225` | `xec` | `1227` | `s` | `1230` | `ngen` | `1232` | `be` |
| `1234` | `su` | `1240` | `iä` | `1242` | `te` | `1244` | `bli` |
| `1248` | `m` | `1251` | `de` | `1253` | `ste` | `1254` | `in` |
| `1255` | `li` | `1256` | `ryssland` | `1257` | `oss` | `1260` | `gi` |
| `1262` | `nn` | `1263` | `sta` | `1265` | `sveriget` | `1268` | `ju` |
| `1270` | `el` | `1272` | `ke` | `1277` | `hu` | `1280` | `bri*` |
| `1282` | `er` | `1283` | `rafruct` | `1287` | `storviziren` | `1288` | `ig` |
| `1289` | `ker` | `1292` | `fu` | `1296` | `rd` | `1300` | `so` |
| `1302` | `sti` | `1305` | `o` | `1308` | `ut` | `1309` | `we` |
| `1314` | `ru*` | `1315` | `ör` | `1316` | `så` | `1318` | `ng` |
| `1320` | `rnes` | `1322` | `s` | `1327` | `cu` | `1330` | `vij` |
| `1332` | `f` | `1337` | `ss` | `1340` | `g` | `1342` | `keijsare` |
| `1343` | `lig` | `1347` | `juk` | `1354` | `le` | `1357` | `nde` |
| `1359` | `gt` | `1360` | `tractat` | `1361` | `ex` | `1362` | `na` |
| `1364` | `ra` | `1365` | `ly` | `1366` | `ne` | `1372` | `ti` |
| `1373` | `fö` | `1378` | `sse` | `1384` | `et` | `1390` | `men` |
| `1391` | `ttangripasv` | `1392` | `sku` | `1395` | `ej` | `1404` | `r` |
| `1405` | `se` | `1408` | `la` | `1412` | `o` | `1415` | `si` |
| `1416` | `st` | `1418` | `ger` | `1427` | `ry` | `1430` | `ministr` |
| `1431` | `ku` | `1432` | `al` | `1436` | `på` | `1437` | `ku` |
| `1440` | `fred` | `1441` | `mm` | `1447` | `g` | `1448` | `fred` |
| `1450` | `ancetractat` | `1451` | `ni` | `1453` | `pro` | `1461` | `fi` |
| `1467` | `nn` | `1471` | `ifr` | `1474` | `frå` | `1480` | `ct` |
| `1487` | `gne` | `1495` | `hö` | `1499` | `tri` | `1500` | `a` |
| `1502` | `ut` | `1505` | `gy` | `1507` | `ak` | `1511` | `hof` |
| `1512` | `up` | `1516` | `porten` | `1528` | `g` | `1529` | `ache` |
| `1530` | `l` | `1532` | `t` | `1539` | `sw*` | `1542` | `po` |
| `1544` | `tu` | `1545` | `rom` | `1551` | `ta` | `1553` | `em` |
| `1554` | `klokamini` | `1556` | `to` | `1557` | `ko` | `1561` | `ge` |
| `1571` | `dre*` | `1575` | `ske` | `1578` | `fe` | `1585` | `no` |
| `1602` | `va` | `1604` | `stu` | `1608` | `bu*` | `1613` | `ch` |
| `1618` | `nte` | `1619` | `p` | `1626` | `ska` | `1629` | `ty` |
| `1633` | `ens` | `1640` | `h` | `1643` | `sva` | `1645` | `tt` |
| `1647` | `vo` | `1649` | `ca` | `1655` | `en` | `1656` | `pri` |
| `1659` | `git` | `1660` | `skap` | `1673` | `sl` | `1674` | `pre` |
| `1675` | `on` | `1678` | `ve*` | `1684` | `it` | `1686` | `ski` |
| `1688` | `illvilja` | `1690` | `hi` | `1691` | `gra` | `1694` | `rels` |
| `1695` | `es` | `1696` | `ög` | `1703` | `va` | `1706` | `an` |
| `1714` | `krig` | `1716` | `oph` | `1718` | `risk` | `1720` | `h` |
| `1723` | `ble` | `1725` | `pu` | `1732` | `gli` | `1741` | `u` |
| `1745` | `s` | `1746` | `ple` | `1749` | `n` | `1751` | `vi` |
| `1757` | `nt` | `1759` | `ga` | `1764` | `st` | `1765` | `kap` |
| `1769` | `eur` | `1771` | `5` | `1772` | `scha*` | `1773` | `qua*` |
| `1774` | `nu` | `1778` | `con` | `1785` | `fru` | `1789` | `tr` |
| `1793` | `pres` | `1794` | `öf` | `1795` | `öj` | `1800` | `är` |
| `1802` | `up` | `1810` | `nn` | `1812` | `ur` | `1817` | `yl` |
| `1821` | `claration` | `1825` | `at` | `1831` | `vu` | `1833` | `pe` |
| `1834` | `b` | `1837` | `petersbourg` | `1840` | `av` | `1842` | `ot` |
| `1843` | `express` | `1844` | `man` | `1849` | `i` | `1851` | `dra` |
| `1852` | `mt` | `1863` | `dr*` | `1865` | `twen` | `1868` | `d` |
| `1869` | `ha` | `1870` | `fa` | `1876` | `he` | `1882` | `om` |
| `1884` | `is*` | `1893` | `sam*` | `1898` | `sam` | `1903` | `persien*` |
| `1910` | `divan` | `1912` | `mufti` | `1914` | `zaydeffendi` | `1915` | `reiseffendi` |

## Transcription Doubts
- **8 unseen 4-digit codes left honestly marked as holes:** `1886` (`00094R L06`, likely *commission/befallning*), `1496` & `1809` (`00094R L10`, *"om detta [lyck]as"* / *"sk[er]"*), `1075` (`00095L L02`), `1713` (`00095L L03`, title/preposition before *Castelane*), `1473` (`00093L L01`, *fort/först*), `1667` (`00093L L10`, *ändring*), and `1303` (`00093L L11`, *giort*).
- **Scribal correction (`00095L L02`):** `1054` (`di`) is written interlinearly directly above `1160` (`tion`) following `1833` (`pe`), yielding `expedition` (`1361 1833 1054 1160`).
- **Raised diacritic dots/ticks** (`1408°`, `1602"`, `1373"`, `1869'`, etc.) are omitted from the pure 4-digit key table; they appear consistently as vowel/umlaut or emphasis markers (*a/ä/å*, *o/ö*) in Höpken & Carleson's 1740–1741 code.
