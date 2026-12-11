# No 160, Berlin 4 Jan 1791: training pair notes
Written 3 Dec 2026 by one AI reader. No person has checked any group. Offered as working material, not as a finished reading.

## Sources and headers (confirmed at full size)
- Cipher: AGAD ZbPop 14, scan 173 right page (pencil folio 158): "No. 160." at left, "Berlin ce 4. Janvier 1791." at right. 18 lines + catchword. Continues scan 174 left page (20 lines + catchword) and right page (20 lines, ends with signature groups and three closing groups).
- The brief gave "s171 onward". Scans 171 and 172 were opened at thumbnail size only and carry no part of this cipher text; the despatch's cipher starts on s173 right page. Scan 174 ends the despatch. No barred scan was fetched (177-179 not touched).
- Clear copy: AGAD ZbPop 373, scan 146 (pencil folio 114): "Berlin ce 4. Janvier 1791. / reçue 10." and "No 160."; continues scan 147 left page and five lines of the right page (folio 115), signed "Zabłocki." Scan 148 was downloaded but not needed (not read). No barred scan was fetched (153-158 not touched).
- Number and date agree on both sides: No 160, 4 Jan 1791.

## Files
- align_No160.txt (the alignment), cipher_No160.txt (groups only), clear_No160.txt (French as written), raw_pass1.txt (first-pass reading before 4x checks), stats_No160.txt, scripts/, img/ (scans), c2/ (2x part-line crops), z/ (3.6x strips of every line; k1-k3 and m_un_son = 4x and 6x check montages). crops/ holds a first mis-registered crop set: ignore (a removal was refused by the safety check and was not worked around).

## Counts (scripts/stats.py, full enumeration of align_No160.txt)
- 60 rows (58 text lines + 2 catchword rows), 747 group tokens: S 465, P 171, T 93, X 12, N 6 (465+171+93+12+6 = 747).
- Underlined (straight, ~): 19 groups in three runs on s174 L10-L12. The clear copy underlines the same words. No wavy underline seen.
- Groups with a small letter under them: 32 tokens.
- Script: cipher is digits only (plus the small letters a, b, c under groups); clear copy is French in Latin script, one Latin phrase ("hinc et inde").
- No preamble and no opening 3371. 3371 occurs twice, before each new paragraph (s174 R12, R18). Closing: stop, Z-ab-lo-ck-i, stop, then 2141 1820 1686 (no counterpart; 1820 also stands in the No 200 preamble).

## 3/5: the main weakness of this transcription
In this hand the flag of the 5 is often faint or absent, so 3 and 5 can look alike even at 4x to 6x. The montage z/m_un_son.jpg shows "son" (1337) and "un" (1557) written almost alike. Every 3 and 5 was looked at on 3.6x strips; these groups were then settled as follows.
- Read with a visible flag at 4x (changed from the first pass): 1538 troupes (three times), 1153 requisi- (twice), 2325 cent, 1265 secours (against 1263 séances), 1503 tous (against 1303 ses), 2735 -di- (against 2733 -da-), 3053 elle, 55 ici (s174 R18).
- Settled by the key and the clear copy, glyph not decisive (conf P): 1557 un (4 times), 1337 son (3 times), 1057 re (3 times; looks like 1037), 1053/1033 -r (1053 twice, 1033 twice as seen; probably one code), 2323 celui on s174 R05.
- Left X because the glyph and the expected alphabetical place disagree: 1324 (tranquillité, expected 15xx), 1378 (vi-, expected 15xx), 1380 (-vo-, expected 15xx), 253 (lequel; glyph nearer 233), 53 on s174 L04 (ici; 53 or 55).
- 265a (s173 R02, R17) and 267a (s174 L04) both stand for "Lie-" of Liège/Liégeois. They may be one code; kept as seen.

## Cipher and clear copy disagree (X)
- s173 R02: 3328 where the clear copy has "est" (3128 elsewhere). The glyph is 3328 at 4x.
- s173 R06: cipher "chambre de We-tz-la-r", clear "chambre Wetzlar" (2734 marked X).
- s173 R15: 2233 (bon in key v6.1) where the clear copy has "le bien".
- s173 R16: 1232 after 1384 for "suffisant" (1232 is s' elsewhere).
- s174 L11: 3020 (et) where the clear copy struck "et" and wrote "que" above.
- s174 R01: 2873 where the clear copy has a word I could not read with confidence ("Danremarc"?).
- s174 R14: 133 where the clear copy has "les" (133 is -ire in Vica-ire on L19).
- Not in the cipher: "lieu" (marginal insertion in the clear copy, s174 L01); the plural -s of "explications".

## Value conflicts with key_v6_1 (18, all listed in stats_No160.txt)
Mostly T against T. Worth a second look: 1362 soutien- (key usage/T: probably a 1562 misread in the key's source), 1350 -tz- in We-tz-la-r (key Her-/T), 481 -n- (key -en-/T; here Braba-n-çons, hi-n-c, Ferdina-n-de, Reiche-n-bach: four contexts), 304 Léopol- (key que/T; twice), 543 nouvelle (key -velle/T; twice), 2223 bas (key beau/T), 1305 seul, 1262 sçu, 1200 révol-, 2766 défér-, 588 -opér-, 1620 -ves, 2007 -at, 880 Prussienne, 374 -lo-. 2166 is Autrichien- here three times (key Autriche/S): spelling of the value only. 53 is ici here (key j'ai/P) but is X.

## New codes against key_v6_1
100 codes not in the key (full list in stats_No160.txt), 97 once the catchword-only and X-only rows are set aside (253, 1324, 1380, 2873 are X only). Two or more agreeing contexts inside this despatch: 144 -tion (3), 265a Lie- (2), 620 occup- (2), 688 pré-/-pre (2), 708 pacte (2), 711 païs (2), 1153 requisi- (2), 1388 suiv- (3), 2214 bra- (3), 2236a Bou- (3), 2272a -ch (2), 2330 Cercle (2), 2344 chambre (2), 2445 conform- (2), 2447 Congrès (2), 2866 Duc_de (2), 3003 -ée (2), 3006 -ef (2), 3061 Empire (3), 3277a Franc- (2), 3306 -ge (4).

## Doubts
- Splits of proper names are guesses (We-tz-la-r, Colo-g-ne, Met-ter-ni-ch, Sa-r-da-i-g-ne, Sa-vo-y-e / Sav-oy-e, F-r-di-na-n-de, Is-ma-il, Z-ab-lo-ck-i).
- 144 is aligned to "-tion" after requisi- and after exécut-; 127 (-ion) and 1484 (-tion) also follow exécut-. The exact value of 144 is open.
- 3378 stands in the cipher at five places where the clear copy has no comma (P).
- One reader, one pass plus targeted checks. A second, key-naive reader is needed before any of this enters a key.
