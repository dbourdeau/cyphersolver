# George Lasry's credit and reading requests, 30 December 2026

George Lasry sent `requests.md` by email on 30 December 2026: 409 messages, checked against main, where the credit
here is wrong, where ww1ciphers.com reads at least 20% more groups than this repository, or where this repository has
no reading. Prilep and WAINUT credits stay as they are (his words). Messages after 1922 are left out by him.

## What was done

- `parse.py` splits the list into `records.json` (one record per message); `assign.py` gives each a target and its
  catalogue ids (`assigned.json`).
- `apply_part9_credits.py`: six single-message SWET targets credit George Lasry as prior solution (his ww1ciphers
  commits of 27 Dec 2026 came before the pull requests here; our times checked with `gh`, his as he gives them, his
  site history being private), first_break set to false, "first-ever" dropped on swet1921no315; swet1921 nos. 198, 379,
  208, 424 and the 17 June repeat: "which came first is not known" replaced by the order; swet1921no560: David
  Oranchak credited as prior solution (partial reading of 21 Dec 2026).
- `apply_targets.py`: every other target named in the list gets `ww1ciphers_lasry.md` (his readings and credit lines,
  copied at his request), a credit in profile.json (solution, or pointer for a contemporary clear text), a NOTES.md
  section and a solution step. Our own fraction_read is left as the measure of our reading.
- `apply_pages.py`: the 13 of those targets with a page get a "Readings on the WWI Cipher Repository" section, with
  links and credit lines only.
- `apply_catalogue.py`: a single-message catalogue entry with no target here becomes "read elsewhere" (not counted)
  with his credit line, in the wording of tools/ww1_sync.py; entries with several messages, or held by a target, keep
  their outcome and get a status sentence (`by_catalogue.md` lists their messages).
- research/hunt_2026-12-22/nara_242/held.json: entries 11, 44 and 52 carry `pairing_corrected` (his pairing with the
  diary text).
- Nothing went to decode_updates/queue.json: no message of the list is a DECODE record.
- [credit_order.md](credit_order.md) (30 Dec 2026, after his note that earlier solutions must be credited as such): the messages of
  the list that one of our targets read first, matched by archive reference and groups. His two 1913 letters
  (CEHM LXVIII-1.2.56.1, 2.75.1) moved from gonzalez1913 to cuatrocienegas1913, where they are read, and his credit
  there, on solnze1921c3 (S13) and on five NARA M316 targets of Brice Dudout is now verification (a later reading).

## Count

| Where | Messages |
| --- | --- |
| noted in status | 115 |
| not in the catalogue or a target: listed here | 103 |
| read elsewhere | 78 |
| research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here | 33 |
| targets/pais1915 | 9 |
| targets/colonias1916 | 8 |
| credit changed in targets/swet1921/profile.json | 5 |
| targets/seriesg1922 | 4 |
| targets/solnze1921c1 | 4 |
| research | 3 |
| targets/tellez1913 | 3 |
| targets/sofia1917 | 3 |
| targets/msb1917 | 3 |
| targets/chicherin1920no7424 | 2 |
| targets/kopp1920no467 | 2 |
| targets/swet1921 | 2 |
| targets/cuatrocienegas1913 | 2 |
| targets/noetzlin1907 | 2 |
| targets/qing1909t331 | 2 |
| targets/solnze1921c2 | 2 |
| targets/murguia1917 | 1 |
| targets/kodst1920b | 1 |
| targets/delegat1920 | 1 |
| targets/xviarmy1921 | 1 |
| credit changed in targets/swet1921no560/profile.json | 1 |
| targets/kopp1920no796 | 1 |
| targets/salambo1920no798 | 1 |
| targets/kopp1920no468 | 1 |
| targets/kaspij1920 | 1 |
| targets/kwadrat1921no1445 | 1 |
| targets/baku1921no3 | 1 |
| targets/alvarado1916 | 1 |
| targets/qingsa1909 | 1 |
| targets/ludendorff1917 | 1 |
| targets/dresden1913 | 1 |
| targets/swet1921no555 | 1 |
| credit changed in targets/swet1921latin_apr26/profile.json | 1 |
| credit changed in targets/swet1921no184/profile.json | 1 |
| credit changed in targets/swet1921no315/profile.json | 1 |
| credit changed in targets/swet1921no422/profile.json | 1 |
| credit changed in targets/swet1921no725/profile.json | 1 |
| credit changed in targets/swet1921no400/profile.json | 1 |
| targets/solnze1921c3 | 1 |
| targets/codeb1901 | 1 |

## Every message

| Message | ww1ciphers | Recorded |
| --- | --- | --- |
| Warsaw to Reval, 4 November 1920 (No. 49667) — caw-wbh-i301-8-640-1-p053 | https://www.ww1ciphers.com/m/1357 | catalogue 6268: read elsewhere |
| Warsaw to Constantinople, 12 November 1920 (No. 50569) — caw-wbh-i301-8-640-1-p078 | https://www.ww1ciphers.com/m/1378 | catalogue 6297: read elsewhere |
| Warsaw to Copenhagen, 29 November 1920 (No. 53625) — caw-wbh-i301-8-640-1-p092 | https://www.ww1ciphers.com/m/1389 | catalogue 6302: read elsewhere |
| Warsaw to Copenhagen, 6 November 1920 (No. 49543) — caw-wbh-i301-8-640-1-p094 | https://www.ww1ciphers.com/m/1391 | catalogue 6304: read elsewhere |
| Warsaw to Riga, 14 November 1920 (No. 51542) — caw-wbh-i301-8-640-1-p106 | https://www.ww1ciphers.com/m/1399 | catalogue 6310: read elsewhere |
| Warsaw to Washington, 18 November 1920 (No. 41969) — caw-wbh-i301-8-640-1-p110 | https://www.ww1ciphers.com/m/1402 | catalogue 6313: read elsewhere |
| Warsaw to Vienna, 25 November 1920 (No. 53967) — caw-wbh-i301-8-640-1-p114 | https://www.ww1ciphers.com/m/1404 | catalogue 6315: read elsewhere |
| Warsaw to Vienna, 6 November 1920 (No. 50586) — caw-wbh-i301-8-640-1-p118 | https://www.ww1ciphers.com/m/1408 | catalogue 6318: read elsewhere |
| Warsaw to Bucharest, 3 November 1920 (No. 49538) — caw-wbh-i301-8-640-1-p128 | https://www.ww1ciphers.com/m/1413 | catalogue 6322: read elsewhere |
| Warsaw to Bucharest, 22 December 1920 (No. 58944) — caw-wbh-i301-8-640-2-p017 | https://www.ww1ciphers.com/m/1428 | catalogue 6364: read elsewhere |
| Warsaw to Vienna, 27 December 1920 (No. 59875) — caw-wbh-i301-8-640-2-p026 | https://www.ww1ciphers.com/m/1436 | catalogue 6365: read elsewhere |
| Warsaw to Vienna, 24 December 1920 (No. 58952) — caw-wbh-i301-8-640-2-p027 | https://www.ww1ciphers.com/m/1437 | catalogue 6366: read elsewhere |
| Warsaw to Tallinn, 28 December 1920 (No. 58789) — caw-wbh-i301-8-640-2-p078 | https://www.ww1ciphers.com/m/1478 | catalogue 6372: read elsewhere |
| Warsaw to Brussels, 12 October 1920 (No. 46303) — caw-wbh-i301-8-640-3-p016 | https://www.ww1ciphers.com/m/1519 | catalogue 6385: read elsewhere |
| Warsaw to Brussels, 10 October 1920 (No. 42496) — caw-wbh-i301-8-640-3-p017 | https://www.ww1ciphers.com/m/1520 | catalogue 6386: read elsewhere |
| Warsaw to Brussels, 5 October 1920 (No. 45950) — caw-wbh-i301-8-640-3-p018 | https://www.ww1ciphers.com/m/1521 | catalogue 6387: read elsewhere |
| Warsaw to Rome, 15 October 1920 (No. 47530) — caw-wbh-i301-8-640-3-p067 | https://www.ww1ciphers.com/m/1559 | catalogue 6407: read elsewhere |
| Warsaw to Paris, 10 October 1920 (No. 44125) — caw-wbh-i301-8-640-3-p081 | https://www.ww1ciphers.com/m/1571 | catalogue 6445: read elsewhere |
| Warsaw to Paris, 6 October 1920 (No. 1603/adj 20) — caw-wbh-i301-8-640-3-p084 | https://www.ww1ciphers.com/m/1574 | catalogue 6446: read elsewhere |
| Warsaw to Riga for Captain Myszkowski, 31 May 1920 (No. 22091) — caw-wbh-i301-8-640-3-p094 | https://www.ww1ciphers.com/m/1582 | catalogue 6427: read elsewhere |
| Warsaw to Bucharest, 31 May 1920 (No. 22082) — caw-wbh-i301-8-640-3-p097 | https://www.ww1ciphers.com/m/1585 | catalogue 6428: read elsewhere |
| Warsaw to Paris for General Rozwadowski, 2 June 1920 (No. 14926) — caw-wbh-i301-8-640-3-p098 | https://www.ww1ciphers.com/m/1586 | catalogue 6448: read elsewhere |
| Warsaw to Constantinople, 7 June 1920 (No. 22387) — caw-wbh-i301-8-640-3-p108 | https://www.ww1ciphers.com/m/1594 | catalogue 6433: read elsewhere |
| Warsaw to Paris, 11 June 1920 (No. 23682) — caw-wbh-i301-8-640-3-p126 | https://www.ww1ciphers.com/m/1605 | catalogue 6450: read elsewhere |
| Warsaw to Riga, 28 November 1920 (No. 53999) — caw-wbh-i301-8-640-1-p060 | https://www.ww1ciphers.com/m/1362 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 27 November 1920 (No. 54600) — caw-wbh-i301-8-640-1-p061 | https://www.ww1ciphers.com/m/1363 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 25 November 1920 (No. 54583) — caw-wbh-i301-8-640-1-p062 | https://www.ww1ciphers.com/m/1364 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 22 November 1920 (No. 54230) — caw-wbh-i301-8-640-1-p065 | https://www.ww1ciphers.com/m/1367 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 21 November 1920 (No. 53652) — caw-wbh-i301-8-640-1-p066 | https://www.ww1ciphers.com/m/1368 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 19 November 1920 (No. 53024) — caw-wbh-i301-8-640-1-p069 | https://www.ww1ciphers.com/m/1371 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 17 November 1920 (No. 52849) — caw-wbh-i301-8-640-1-p073 | https://www.ww1ciphers.com/m/1374 | not in the catalogue or a target: listed here |
| Warsaw to Constantinople, 10 November 1920 (No. 51187) — caw-wbh-i301-8-640-1-p079 | https://www.ww1ciphers.com/m/1379 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 21 November 1920 (No. 53644) — caw-wbh-i301-8-640-1-p085 | https://www.ww1ciphers.com/m/1383 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 23 November 1920 (No. 53671) — caw-wbh-i301-8-640-1-p086 | https://www.ww1ciphers.com/m/1384 | not in the catalogue or a target: listed here |
| Warsaw to Gdańsk, 25 November 1920 (No. 53697) — caw-wbh-i301-8-640-1-p087 | https://www.ww1ciphers.com/m/1385 | not in the catalogue or a target: listed here |
| Warsaw to Gdańsk, 10 November 1920 (No. 50124) — caw-wbh-i301-8-640-1-p089 | https://www.ww1ciphers.com/m/1387 | not in the catalogue or a target: listed here |
| Warsaw to Gdańsk, 2 November 1920 (No. 50124) — caw-wbh-i301-8-640-1-p090 | https://www.ww1ciphers.com/m/1388 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 24 November 1920 (No. 5396[8?]) — caw-wbh-i301-8-640-1-p099 | https://www.ww1ciphers.com/m/1394 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 2 November 1920 (No. 50285) — caw-wbh-i301-8-640-1-p121 | https://www.ww1ciphers.com/m/1410 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 4 November 1920 (No. 50341) — caw-wbh-i301-8-640-2-p002 | https://www.ww1ciphers.com/m/1416 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 19 November 1920 (No. 53369) — caw-wbh-i301-8-640-2-p004 | https://www.ww1ciphers.com/m/1418 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 26 November [1920] (No. 54410) — caw-wbh-i301-8-640-2-p006 | https://www.ww1ciphers.com/m/1420 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 18 December 1920 (No. 57258) — caw-wbh-i301-8-640-2-p010 | https://www.ww1ciphers.com/m/1422 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 2 December 1920 (No. 55037) — caw-wbh-i301-8-640-2-p014 | https://www.ww1ciphers.com/m/1426 | not in the catalogue or a target: listed here |
| Warsaw to Bucharest, 28 December 1920 (No. 57345) — caw-wbh-i301-8-640-2-p018 | https://www.ww1ciphers.com/m/1429 | not in the catalogue or a target: listed here |
| Warsaw to Bucharest, 14 December 1920 (No. 57353) — caw-wbh-i301-8-640-2-p019 | https://www.ww1ciphers.com/m/1430 | not in the catalogue or a target: listed here |
| Warsaw to Bucharest, 11 December 1920 (No. 55617) — caw-wbh-i301-8-640-2-p020 | https://www.ww1ciphers.com/m/1431 | not in the catalogue or a target: listed here |
| Warsaw to Bucharest, 6 December 1920 (No. 55880) — caw-wbh-i301-8-640-2-p021 | https://www.ww1ciphers.com/m/1432 | not in the catalogue or a target: listed here |
| Warsaw to Vienna, 3 December 1920 (No. 55158) — caw-wbh-i301-8-640-2-p024 | https://www.ww1ciphers.com/m/1434 | not in the catalogue or a target: listed here |
| Warsaw to Vienna, 20 December 1920 (No. 57092) — caw-wbh-i301-8-640-2-p025 | https://www.ww1ciphers.com/m/1435 | not in the catalogue or a target: listed here |
| Warsaw to Washington, 18 December 1920 — caw-wbh-i301-8-640-2-p029 | https://www.ww1ciphers.com/m/1438 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 31 December [1920] (No. 60429) — caw-wbh-i301-8-640-2-p031 | https://www.ww1ciphers.com/m/1439 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 31 December 1920 (No. 60039) — caw-wbh-i301-8-640-2-p032 | https://www.ww1ciphers.com/m/1440 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 28 December 1920 (No. 58787) — caw-wbh-i301-8-640-2-p033 | https://www.ww1ciphers.com/m/1441 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 19 December 1920 (No. 58424) — caw-wbh-i301-8-640-2-p034 | https://www.ww1ciphers.com/m/1442 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 18 December [1920] (No. 57876) — caw-wbh-i301-8-640-2-p035 | https://www.ww1ciphers.com/m/1443 | not in the catalogue or a target: listed here |
| Warsaw to Gdańsk, 7 December 1920 (No. 56019) — caw-wbh-i301-8-640-2-p039 | https://www.ww1ciphers.com/m/1445 | not in the catalogue or a target: listed here |
| Warsaw to Budapest, 17 December [1920] (No. 58081) — caw-wbh-i301-8-640-2-p041 | https://www.ww1ciphers.com/m/1446 | not in the catalogue or a target: listed here |
| Warsaw to Constantinople, 31 December 1920 (No. 58948) — caw-wbh-i301-8-640-2-p045 | https://www.ww1ciphers.com/m/1449 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 22 December [1920] (No. 58875) — caw-wbh-i301-8-640-2-p052 | https://www.ww1ciphers.com/m/1455 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 14 December 1920 (No. 57593) — caw-wbh-i301-8-640-2-p055 | https://www.ww1ciphers.com/m/1458 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 13 December 1920 (No. 57593) — caw-wbh-i301-8-640-2-p058 | https://www.ww1ciphers.com/m/1461 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 4 December 1920 (No. 55452) — caw-wbh-i301-8-640-2-p065 | https://www.ww1ciphers.com/m/1468 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 3 December 1920 (No. 55129) — caw-wbh-i301-8-640-2-p066 | https://www.ww1ciphers.com/m/1469 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 17 December 1920 (No. 57433) — caw-wbh-i301-8-640-2-p067 | https://www.ww1ciphers.com/m/1470 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 17 December 1920 (No. 57410) — caw-wbh-i301-8-640-2-p068 | https://www.ww1ciphers.com/m/1471 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 15 December 1920 (No. 57406) — caw-wbh-i301-8-640-2-p069 | https://www.ww1ciphers.com/m/1472 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 2 December 1920 (No. 55135) — caw-wbh-i301-8-640-2-p070 | https://www.ww1ciphers.com/m/1473 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 1 December 1920 (No. 54461) — caw-wbh-i301-8-640-2-p071 | https://www.ww1ciphers.com/m/1474 | not in the catalogue or a target: listed here |
| Warsaw to Berne, 10 December 1920 (No. 57563) — caw-wbh-i301-8-640-2-p074 | https://www.ww1ciphers.com/m/1476 | not in the catalogue or a target: listed here |
| Warsaw to Rewal, 15 December [1920] (No. 57472) — caw-wbh-i301-8-640-2-p081 | https://www.ww1ciphers.com/m/1481 | not in the catalogue or a target: listed here |
| Warsaw to Rewal, 3 December 1920 (No. 55036) — caw-wbh-i301-8-640-2-p082 | https://www.ww1ciphers.com/m/1482 | not in the catalogue or a target: listed here |
| Warsaw to Lwów district command, 28 December [1920] (No. 59698) — caw-wbh-i301-8-640-2-p086 | https://www.ww1ciphers.com/m/1483 | not in the catalogue or a target: listed here |
| Warsaw to 6th Army command, 28 December 1920 (No. 59698) — caw-wbh-i301-8-640-2-p087 | https://www.ww1ciphers.com/m/1484 | not in the catalogue or a target: listed here |
| Warsaw to Pomorze district command, 7 December 1920 (No. 56019) — caw-wbh-i301-8-640-2-p097 | https://www.ww1ciphers.com/m/1488 | not in the catalogue or a target: listed here |
| Warsaw to Stockholm, 28 December 1920 (No. 57063) — caw-wbh-i301-8-640-2-p099 | https://www.ww1ciphers.com/m/1489 | not in the catalogue or a target: listed here |
| Warsaw to 6th Army command, 24 October 1920 (No. 48460/II) — caw-wbh-i301-8-640-2-p110 | https://www.ww1ciphers.com/m/1494 | not in the catalogue or a target: listed here |
| Warsaw to Rewal, 24 October [1920] (No. 48381) — caw-wbh-i301-8-640-2-p112 | https://www.ww1ciphers.com/m/1495 | not in the catalogue or a target: listed here |
| Warsaw to Berne, undated (No. 44901) — caw-wbh-i301-8-640-2-p119 | https://www.ww1ciphers.com/m/1498 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 1 October 1920 (No. 45518) — caw-wbh-i301-8-640-2-p121 | https://www.ww1ciphers.com/m/1499 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 3 October 1920 (No. 45537) — caw-wbh-i301-8-640-2-p122 | https://www.ww1ciphers.com/m/1500 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 7 October 1920 (No. 45994) — caw-wbh-i301-8-640-2-p123 | https://www.ww1ciphers.com/m/1501 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 7 October 1920 (No. 46901) — caw-wbh-i301-8-640-2-p124 | https://www.ww1ciphers.com/m/1502 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 7 October 1920 (No. 45984) — caw-wbh-i301-8-640-2-p125 | https://www.ww1ciphers.com/m/1503 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 9 October 1920 (No. 46764) — caw-wbh-i301-8-640-2-p126 | https://www.ww1ciphers.com/m/1504 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 11 October 1920 (No. 46795) — caw-wbh-i301-8-640-2-p127 | https://www.ww1ciphers.com/m/1505 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 12 October 1920 (No. 46733) — caw-wbh-i301-8-640-2-p128 | https://www.ww1ciphers.com/m/1506 | not in the catalogue or a target: listed here |
| Warsaw to Sevastopol, 20 October 1920 (No. 48233) — caw-wbh-i301-8-640-3-p007 | https://www.ww1ciphers.com/m/1512 | not in the catalogue or a target: listed here |
| Warsaw to Copenhagen, 21 October 1920 (No. 48798) — caw-wbh-i301-8-640-3-p011 | https://www.ww1ciphers.com/m/1515 | not in the catalogue or a target: listed here |
| Warsaw to Belgrade, 16 October 1920 (No. 44486) — caw-wbh-i301-8-640-3-p020 | https://www.ww1ciphers.com/m/1522 | not in the catalogue or a target: listed here |
| Warsaw to Belgrade, 5 October 1920 (No. 44486) — caw-wbh-i301-8-640-3-p022 | https://www.ww1ciphers.com/m/1524 | not in the catalogue or a target: listed here |
| Warsaw to Kamieniec Podolski, 7 October 1920 (No. 4597) — caw-wbh-i301-8-640-3-p035 | https://www.ww1ciphers.com/m/1534 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 5 October 1920 (No. 45945/II) — caw-wbh-i301-8-640-3-p039 | https://www.ww1ciphers.com/m/1535 | not in the catalogue or a target: listed here |
| Warsaw to Vienna, 2 October 1920 (No. 45238) — caw-wbh-i301-8-640-3-p041 | https://www.ww1ciphers.com/m/1536 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 21 February 1920 (No. 48408) — caw-wbh-i301-8-640-3-p046 | https://www.ww1ciphers.com/m/1540 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 15 October 1920 (No. 475[4?]8) — caw-wbh-i301-8-640-3-p047 | https://www.ww1ciphers.com/m/1541 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 12 October 1920 (No. 46792) — caw-wbh-i301-8-640-3-p048 | https://www.ww1ciphers.com/m/1542 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 10 October 1920 (No. 467?0) — caw-wbh-i301-8-640-3-p049 | https://www.ww1ciphers.com/m/1543 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 8 February [1920] (No. 45998) — caw-wbh-i301-8-640-3-p050 | https://www.ww1ciphers.com/m/1544 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 6 October 1920 (No. 45983) — caw-wbh-i301-8-640-3-p051 | https://www.ww1ciphers.com/m/1545 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 4 October 1920 (No. 45551) — caw-wbh-i301-8-640-3-p052 | https://www.ww1ciphers.com/m/1546 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 3 October 1920 (No. 45636) — caw-wbh-i301-8-640-3-p053 | https://www.ww1ciphers.com/m/1547 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 1 October 1920 (No. 44153) — caw-wbh-i301-8-640-3-p054 | https://www.ww1ciphers.com/m/1548 | not in the catalogue or a target: listed here |
| Warsaw to Bucharest, 20 October 1920 (No. 48233) — caw-wbh-i301-8-640-3-p058 | https://www.ww1ciphers.com/m/1551 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 15 October 1920 (No. 47535) — caw-wbh-i301-8-640-3-p060 | https://www.ww1ciphers.com/m/1553 | not in the catalogue or a target: listed here |
| Warsaw to Bucharest, 15 October 1920 (No. 41692) — caw-wbh-i301-8-640-3-p061 | https://www.ww1ciphers.com/m/1554 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 29 October 1920 (No. 50323) — caw-wbh-i301-8-640-3-p069 | https://www.ww1ciphers.com/m/1560 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 4 October 1920 (No. 45467) — caw-wbh-i301-8-640-3-p071 | https://www.ww1ciphers.com/m/1562 | not in the catalogue or a target: listed here |
| Handwritten telegram in figures, undated — caw-wbh-i301-8-640-3-p075 | https://www.ww1ciphers.com/m/1566 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 10 October 1920 (No. 42496) — caw-wbh-i301-8-640-3-p082 | https://www.ww1ciphers.com/m/1572 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 7 October [1920] (No. 4630?) — caw-wbh-i301-8-640-3-p083 | https://www.ww1ciphers.com/m/1573 | not in the catalogue or a target: listed here |
| Warsaw to Paris, 4 October 1920 (No. 46132) — caw-wbh-i301-8-640-3-p086 | https://www.ww1ciphers.com/m/1576 | not in the catalogue or a target: listed here |
| Warsaw to Brussels, 5 January 1920 (No. 21777a/II) — caw-wbh-i301-8-640-3-p087 | https://www.ww1ciphers.com/m/1577 | not in the catalogue or a target: listed here |
| Warsaw to Brussels, 2 January 1920 (No. 21777a/II) — caw-wbh-i301-8-640-3-p089 | https://www.ww1ciphers.com/m/1578 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 6 January 1920 (No. 21797/II) — caw-wbh-i301-8-640-3-p090 | https://www.ww1ciphers.com/m/1579 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 6 January 1920 (No. 21797/II) — caw-wbh-i301-8-640-3-p091 | https://www.ww1ciphers.com/m/1580 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 3 January 1920 (No. 21800/II) — caw-wbh-i301-8-640-3-p095 | https://www.ww1ciphers.com/m/1583 | not in the catalogue or a target: listed here |
| Warsaw to Bucharest, 5 June [1920] (No. 22844) — caw-wbh-i301-8-640-3-p103 | https://www.ww1ciphers.com/m/1591 | not in the catalogue or a target: listed here |
| Warsaw to Sevastopol, 5 June 1920 (No. 22831) — caw-wbh-i301-8-640-3-p104 | https://www.ww1ciphers.com/m/1592 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 7 June 1920 (No. 23510) — caw-wbh-i301-8-640-3-p107 | https://www.ww1ciphers.com/m/1593 | not in the catalogue or a target: listed here |
| Warsaw to Rewal, 7 June 1920 (No. 22670) — caw-wbh-i301-8-640-3-p109 | https://www.ww1ciphers.com/m/1595 | not in the catalogue or a target: listed here |
| Warsaw to Rewal, 10 June 1920 (No. 22670) — caw-wbh-i301-8-640-3-p117 | https://www.ww1ciphers.com/m/1601 | not in the catalogue or a target: listed here |
| Warsaw to multiple destinations, 11 June 1920 (No. 23549) — caw-wbh-i301-8-640-3-p120 | https://www.ww1ciphers.com/m/1602 | not in the catalogue or a target: listed here |
| Warsaw to Rewel, 12 June 1920 (No. 23970) — caw-wbh-i301-8-640-3-p125 | https://www.ww1ciphers.com/m/1604 | not in the catalogue or a target: listed here |
| Warsaw to Riga, 14 June 1920 (No. 23993a) — caw-wbh-i301-8-640-3-p128 | https://www.ww1ciphers.com/m/1607 | not in the catalogue or a target: listed here |
| AHSEDENA XI/481.5/77, part 2, p. 77 — ahsedena-77-2-77 | https://www.ww1ciphers.com/m/463 | targets/murguia1917/ww1ciphers_lasry.md |
| Warsaw to Vienna, 8 January 1920 (No. 434/II) — catalogue 6735 | https://www.ww1ciphers.com/m/2145 | targets/kodst1920b/ww1ciphers_lasry.md |
| Warsaw to Paris, 21 January 1920 (No. 279/II) — catalogue 6732 | https://www.ww1ciphers.com/m/2139 | research/ww1ciphers_lasry_2026-12-30/kodst1920_6732_sheets.md (not documents of targets/kodst1920); catalogue 6732 noted in status |
| Warsaw to Rome, 21 January 1920 (No. 279/II) — catalogue 6732 | https://www.ww1ciphers.com/m/2140 | research/ww1ciphers_lasry_2026-12-30/kodst1920_6732_sheets.md (not documents of targets/kodst1920); catalogue 6732 noted in status |
| Warsaw to Washington, 21 January 1920 (No. 279/II) — catalogue 6732 | https://www.ww1ciphers.com/m/2141 | research/ww1ciphers_lasry_2026-12-30/kodst1920_6732_sheets.md (not documents of targets/kodst1920); catalogue 6732 noted in status |
| Warsaw to Washington, 15 July 1920 (No. 29314) — catalogue 6466 | https://www.ww1ciphers.com/m/1702 | catalogue 6466: read elsewhere |
| Warsaw to Riga, 19 July 1920 (No. 30439) — catalogue 6471 | https://www.ww1ciphers.com/m/1712 | catalogue 6471: read elsewhere |
| Warsaw to Sevastopol, 19 July 1920 (No. 26045) — catalogue 6472 | https://www.ww1ciphers.com/m/1716 | catalogue 6472: read elsewhere |
| Warsaw to Constantinople, 21 July 1920 (No. 31001a) — catalogue 6473 | https://www.ww1ciphers.com/m/1717 | catalogue 6473: read elsewhere |
| Warsaw to Vienna, 23 July 1920 (No. 30880) — catalogue 6477 | https://www.ww1ciphers.com/m/1725 | catalogue 6477: read elsewhere |
| Warsaw to Washington, 24 July 1920 (No. 30223) — catalogue 6479 | https://www.ww1ciphers.com/m/1727 | catalogue 6479: read elsewhere |
| Warsaw to Copenhagen, 26 July 1920 (No. 32051a) — catalogue 6489 | https://www.ww1ciphers.com/m/1734 | catalogue 6489: read elsewhere |
| Warsaw to Riga, 27 July 1920 (No. 31732a) — catalogue 6490 | https://www.ww1ciphers.com/m/1735 | catalogue 6490: read elsewhere |
| Warsaw to Vienna, 28 July 1920 (No. 29250) — catalogue 6492 | https://www.ww1ciphers.com/m/1738 | catalogue 6492: read elsewhere |
| Warsaw to Budapest, 31 July 1920 (No. 33512) — catalogue 6501 | https://www.ww1ciphers.com/m/1750 | catalogue 6501: read elsewhere |
| Warsaw to Riga, 4 August 1920 (No. 31800a) — catalogue 6503 | https://www.ww1ciphers.com/m/1755 | catalogue 6503: read elsewhere |
| Warsaw to Budapest, 9 August 1920 (No. 34460) — catalogue 6508 | https://www.ww1ciphers.com/m/1768 | catalogue 6508: read elsewhere |
| Warsaw to Bucharest, 10 August 1920 (No. 34817) — catalogue 6509 | https://www.ww1ciphers.com/m/1771 | catalogue 6509: read elsewhere |
| Warsaw to Helsinki, 10 August 1920 (No. 35251) — catalogue 6512 | https://www.ww1ciphers.com/m/1774 | catalogue 6512: read elsewhere |
| Warsaw to Bucharest, 11 August 1920 (No. 35232a) — catalogue 6515 | https://www.ww1ciphers.com/m/1780 | catalogue 6515: read elsewhere |
| Warsaw to Budapest, 12 August 1920 (No. 34979) — catalogue 6517 | https://www.ww1ciphers.com/m/1783 | catalogue 6517: read elsewhere |
| Warsaw to Tallinn, 18 August 1920 (No. 35944) — catalogue 6549 | https://www.ww1ciphers.com/m/1792 | catalogue 6549: read elsewhere |
| Warsaw to Bucharest, 21 August 1920 (No. 36983) — catalogue 6554 | https://www.ww1ciphers.com/m/1809 | catalogue 6554: read elsewhere |
| Warsaw to Riga, 26 August 1920 (No. 37290) — catalogue 6558 | https://www.ww1ciphers.com/m/1822 | catalogue 6558: read elsewhere |
| Warsaw to Bucharest, 23 August 1920 (No. 37585) — catalogue 6563 | https://www.ww1ciphers.com/m/1834 | catalogue 6563: read elsewhere |
| Warsaw to Riga, 30 August 1920 (No. 39055) — catalogue 6567 | https://www.ww1ciphers.com/m/1848 | catalogue 6567: read elsewhere |
| Warsaw to Riga, 28 August 1920 (No. 38911) — catalogue 6568 | https://www.ww1ciphers.com/m/1849 | catalogue 6568: read elsewhere |
| Warsaw to Belgrade, 30 August 1920 (No. 39189a) — catalogue 6569 | https://www.ww1ciphers.com/m/1852 | catalogue 6569: read elsewhere |
| Warsaw to Bucharest, 30 August 1920 (No. 38902a) — catalogue 6570 | https://www.ww1ciphers.com/m/1853 | catalogue 6570: read elsewhere |
| Warsaw to Tallinn, 30 August 1920 (No. 37380) — catalogue 6571 | https://www.ww1ciphers.com/m/1854 | catalogue 6571: read elsewhere |
| Warsaw to Belgrade, 1 September 1920 (No. 39701a) — catalogue 6572 | https://www.ww1ciphers.com/m/1855 | catalogue 6572: read elsewhere |
| Warsaw to Budapest, 3 September 1920 (No. 38968) — catalogue 6580 | https://www.ww1ciphers.com/m/1874 | catalogue 6580: read elsewhere |
| Warsaw to London, 17 July 1920 (No. 29457) — catalogue 6585 | https://www.ww1ciphers.com/m/1713 | catalogue 6585: read elsewhere |
| Warsaw to Washington, 14 September 1920 (No. 41100) — catalogue 6654 | https://www.ww1ciphers.com/m/1902 | catalogue 6654: read elsewhere |
| Warsaw to Budapest, 17 September 1920 (No. 42523) — catalogue 6665 | https://www.ww1ciphers.com/m/1916 | catalogue 6665: read elsewhere |
| Warsaw to Riga via Wilno, 22 January 1920 (No. 1348/II) — catalogue 6743 | https://www.ww1ciphers.com/m/2163 | catalogue 6743: read elsewhere |
| Warsaw to Brussels, 25 January 1920 (No. 3173/II) — catalogue 6751 | https://www.ww1ciphers.com/m/2183 | catalogue 6751: read elsewhere |
| Warsaw to Constantinople, 23 June 1920 (No. 23319) — catalogue 7012 | https://www.ww1ciphers.com/m/1622 | catalogue 7012: read elsewhere |
| Warsaw to Washington, 16 June 1920 (No. 24394) — catalogue 7015 | https://www.ww1ciphers.com/m/1625 | catalogue 7015: read elsewhere |
| Warsaw to Helsinki, 19 June 1920 (No. 25540) — catalogue 7017 | https://www.ww1ciphers.com/m/1628 | catalogue 7017: read elsewhere |
| Warsaw to Paris, 3 July 1920 (No. 27749) — catalogue 7036 | https://www.ww1ciphers.com/m/1658 | catalogue 7036: read elsewhere |
| Warsaw to Brussels, 4 July 1920 (No. 27396) — catalogue 7038 | https://www.ww1ciphers.com/m/1661 | catalogue 7038: read elsewhere |
| Warsaw to Seventh Army command, 27 June 1920 (No. 26497/II) — catalogue 7056 | https://www.ww1ciphers.com/m/1644 | catalogue 7056: read elsewhere |
| Warsaw to Równe, 4 July 1920 (No. 7261/III) — catalogue 7061 | https://www.ww1ciphers.com/m/1662 | catalogue 7061: read elsewhere |
| Warsaw to Taganrog via Mikołajów, 9 January 1920 (No. 479/II) — catalogue 11071 | https://www.ww1ciphers.com/m/2146 | catalogue 11071: read elsewhere |
| Document 6959 = ww1ciphers m/2448 | https://www.ww1ciphers.com/m/2448 | targets/seriesg1922/ww1ciphers_lasry.md |
| Document 6960 = ww1ciphers m/2449 | https://www.ww1ciphers.com/m/2449 | targets/seriesg1922/ww1ciphers_lasry.md |
| Document 6962 = ww1ciphers m/2450 | https://www.ww1ciphers.com/m/2450 | targets/seriesg1922/ww1ciphers_lasry.md |
| Document 6963 = ww1ciphers m/2451 | https://www.ww1ciphers.com/m/2451 | targets/seriesg1922/ww1ciphers_lasry.md |
| Document 10643 = ww1ciphers m/15046 | https://www.ww1ciphers.com/m/15046 | targets/delegat1920/ww1ciphers_lasry.md |
| Document 10642 = ww1ciphers m/15053 | https://www.ww1ciphers.com/m/15053 | targets/xviarmy1921/ww1ciphers_lasry.md |
| ww1ciphers m/15342 | https://www.ww1ciphers.com/m/15342 | credit changed in targets/swet1921no560/profile.json |
| ww1ciphers m/2682 | https://www.ww1ciphers.com/m/2682 | targets/solnze1921c1/ww1ciphers_lasry.md |
| ww1ciphers m/15596 | https://www.ww1ciphers.com/m/15596 | targets/solnze1921c1/ww1ciphers_lasry.md |
| ww1ciphers m/15164 | https://www.ww1ciphers.com/m/15164 | targets/kopp1920no796/ww1ciphers_lasry.md |
| ww1ciphers m/15310 | https://www.ww1ciphers.com/m/15310 | targets/salambo1920no798/ww1ciphers_lasry.md |
| ww1ciphers m/15628 | https://www.ww1ciphers.com/m/15628 | targets/chicherin1920no7424/ww1ciphers_lasry.md |
| ww1ciphers m/15629 | https://www.ww1ciphers.com/m/15629 | targets/chicherin1920no7424/ww1ciphers_lasry.md |
| ww1ciphers m/15316 | https://www.ww1ciphers.com/m/15316 | targets/kopp1920no467/ww1ciphers_lasry.md |
| ww1ciphers m/15315 | https://www.ww1ciphers.com/m/15315 | targets/kopp1920no467/ww1ciphers_lasry.md |
| ww1ciphers m/15317 | https://www.ww1ciphers.com/m/15317 | targets/kopp1920no468/ww1ciphers_lasry.md |
| ww1ciphers m/15301 | https://www.ww1ciphers.com/m/15301 | targets/swet1921/ww1ciphers_lasry.md |
| CAW-WBH, I.301.8.665/1, p. 15, 8 November 1920 (year probable) | https://www.ww1ciphers.com/m/15680 | catalogue 9513: read elsewhere |
| CAW-WBH, I.301.8.665/1, p. 40, 17 November 1920 | https://www.ww1ciphers.com/m/15681 | catalogue 9537: read elsewhere |
| CAW-WBH, I.301.8.665/1, p. 107, 10 December 1920 | https://www.ww1ciphers.com/m/15686 | catalogue 9562: read elsewhere |
| CAW-WBH, I.301.8.665/1, p. 115, 22 January 1921 | https://www.ww1ciphers.com/m/15687 | catalogue 9564: read elsewhere |
| CAW-WBH, I.301.8.665/2, p. 88, 13 December 1920 (year inferred) | https://www.ww1ciphers.com/m/15411 | targets/kaspij1920/ww1ciphers_lasry.md |
| CAW-WBH, I.301.8.665/2, p. 113, 20 December 1920 | https://www.ww1ciphers.com/m/15690 | catalogue 9544: read elsewhere |
| CAW-WBH, I.301.8.665/4, p. 21, 7 January 1921 (year inferred) | https://www.ww1ciphers.com/m/15694 | catalogue 9554: read elsewhere |
| CAW-WBH, I.301.8.666/1, p. 37, 24 May 1920 | https://www.ww1ciphers.com/m/15412 | catalogue 6996: read elsewhere |
| CAW-WBH, I.301.8.666/1, p. 38, 24 May 1920 | https://www.ww1ciphers.com/m/15413 | catalogue 6997: read elsewhere |
| CAW-WBH, I.301.8.666/2, p. 137, 29 May 1920 | https://www.ww1ciphers.com/m/15699 | catalogue 6998: read elsewhere |
| CAW-WBH, I.301.8.667/2, p. 131, 13 July 1920 | https://www.ww1ciphers.com/m/2993 | catalogue 6967: read elsewhere |
| CAW-WBH, I.301.8.670/2, p. 48, 16 July [1920] | https://www.ww1ciphers.com/m/3011 | catalogue 6975: read elsewhere |
| CAW-WBH, I.301.8.671/1, p. 13, 12 July 1920 | https://www.ww1ciphers.com/m/15416 | catalogue 6987: read elsewhere |
| CAW-WBH, I.301.8.664/3, p. 109, 19 November 1921 | https://www.ww1ciphers.com/m/2926 | targets/kwadrat1921no1445/ww1ciphers_lasry.md |
| CAW-WBH, I.301.8.665/2, p. 93, 4 January 1921, 17.10 | https://www.ww1ciphers.com/m/15216 | targets/baku1921no3/ww1ciphers_lasry.md |
| CEHM, DLXXIII.1.29.12-30, 1913 (file) | https://www.ww1ciphers.com/m/3444 | targets/tellez1913/ww1ciphers_lasry.md |
| CEHM, DLXXIII.1.32.3-41, 8 October 1913 | https://www.ww1ciphers.com/m/3449 | targets/tellez1913/ww1ciphers_lasry.md |
| CEHM, DLXXIII.1.30.17-49, 19 July 1913 | https://www.ww1ciphers.com/m/3446 | targets/tellez1913/ww1ciphers_lasry.md |
| CEHM, LXVIII-1.2.56.1, 27 January 1913 | https://www.ww1ciphers.com/m/3458 | targets/cuatrocienegas1913/ww1ciphers_lasry.md |
| CEHM, LXVIII-1.2.75.1, 28 February 1913 | https://www.ww1ciphers.com/m/3459 | targets/cuatrocienegas1913/ww1ciphers_lasry.md |
| CEHM, Fondo MXV, leaf 2, 27 April 1917 | https://www.ww1ciphers.com/m/3465 | not in the catalogue or a target: listed here |
| CEHM, DCXXI.3.256.2, 2 November 1921 | https://www.ww1ciphers.com/m/3384 | catalogue 1445: noted in status |
| CEHM, DCXXI.3.263.1, 8 November 1921 | https://www.ww1ciphers.com/m/3385 | catalogue 1445: noted in status |
| CEHM, DCXXI.3.278.1, 30 November 1921 | https://www.ww1ciphers.com/m/3386 | catalogue 1445: noted in status |
| CEHM, DCXXI.5.474.2, 10 May 1922 | https://www.ww1ciphers.com/m/3398 | catalogue 1445: noted in status |
| Ch. (Charles Moneglia) to Unnamed correspondent, 2 June [1922] | https://www.ww1ciphers.com/m/15788 | not in the catalogue or a target: listed here |
| CEHM, DCXXI.5.514.1, 10 June 1922 (catalogue) | https://www.ww1ciphers.com/m/3400 | catalogue 1445: noted in status |
| Telegram 204, Noetzlin, Paris, to Limantour, 21 May 1907 (CEHM-Carso CDLIV.2a.1907.18.7, image 2) | https://www.ww1ciphers.com/m/4278 | targets/noetzlin1907/ww1ciphers_lasry.md |
| Catalogue 10773, Absalon to Noetzlin, 15 Dec 1903 (CEHM-Carso CDLIV.2a.1903.11.129) | https://www.ww1ciphers.com/m/4242 | targets/noetzlin1907/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/7251 (1 December 1916 [?]) | https://www.ww1ciphers.com/m/7251 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/7292 (14 July 1916) | https://www.ww1ciphers.com/m/7292 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/7362 (22 May 1916) | https://www.ww1ciphers.com/m/7362 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/7407 (23 December 1916) | https://www.ww1ciphers.com/m/7407 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/7409 (6 March 1917) | https://www.ww1ciphers.com/m/7409 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/14952 (21 May 1916) | https://www.ww1ciphers.com/m/14952 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/7421 (27 May 1916) | https://www.ww1ciphers.com/m/7421 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/14953 (15 May 1916) | https://www.ww1ciphers.com/m/14953 | targets/colonias1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/15279 (5 May 1916) | https://www.ww1ciphers.com/m/15279 | targets/alvarado1916/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/6986 (1 February 1909) | https://www.ww1ciphers.com/m/6986 | targets/qing1909t331/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/6997 (1 June 1909) | https://www.ww1ciphers.com/m/6997 | targets/qing1909t331/ww1ciphers_lasry.md |
| https://www.ww1ciphers.com/m/6988 (1 September 1909 (cover sheet)) | https://www.ww1ciphers.com/m/6988 | targets/qingsa1909/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 240, frame 0552, December 20, 1915, message 1820 | https://www.ww1ciphers.com/m/8075 | catalogue 12015: noted in status |
| NARA, RG 242, T1022, roll 240, frame 0553–0554, December 21, 1915, message 1120 | https://www.ww1ciphers.com/m/8076 | catalogue 12015: noted in status |
| NARA, RG 242, T1022, roll 278, frame 0272, May 25, 1917 | https://www.ww1ciphers.com/m/8080 | catalogue 12026: noted in status |
| NARA, RG 242, T1022, roll 278, frame 0279, May 20, 1917 | https://www.ww1ciphers.com/m/8082 | catalogue 12026: noted in status |
| NARA, RG 242, T1022, roll 278, frame 0286, May 11, 1917 | https://www.ww1ciphers.com/m/8084 | catalogue 12026: noted in status |
| NARA, RG 242, T1022, roll 380, frame 0014, March 14, 1916 | https://www.ww1ciphers.com/m/8137 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 380, frame 0014, March 14, 1916 | https://www.ww1ciphers.com/m/8138 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 380, frame 0016, March 14, 1916 | https://www.ww1ciphers.com/m/8142 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 380, frames 0016–0017, March 14, 1916 | https://www.ww1ciphers.com/m/8143 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 380, frame 0054, April 2, 1916 | https://www.ww1ciphers.com/m/8146 | catalogue 12008: noted in status |
| NARA, RG 242, T1022, roll 380, frame 0055, April 2, 1916 | https://www.ww1ciphers.com/m/8147 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 380, frames 0063–0064, April 4, 1916 | https://www.ww1ciphers.com/m/8161 | catalogue 12006: noted in status |
| NARA, RG 242, T1022, roll 380, frame 0065, April 4, 1916 | https://www.ww1ciphers.com/m/8165 | catalogue 12006: noted in status |
| NARA, RG 242, T1022, roll 411, frame 0701, November 4, 1916 | https://www.ww1ciphers.com/m/8183 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0702, November 4, 1916 | https://www.ww1ciphers.com/m/8186 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0703, November 4, 1916 | https://www.ww1ciphers.com/m/8188 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0703, November 4, 1916 | https://www.ww1ciphers.com/m/8190 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0705, November 5, 1916 | https://www.ww1ciphers.com/m/8195 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0706, November 5, 1916 | https://www.ww1ciphers.com/m/8200 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0706, November 5, 1916 | https://www.ww1ciphers.com/m/8201 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frames 0708–0709, November 5, 1916 | https://www.ww1ciphers.com/m/8205 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0709, November 5, 1916 | https://www.ww1ciphers.com/m/8209 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frames 0709–0710, November 5, 1916 | https://www.ww1ciphers.com/m/8210 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0710, November 5, 1916 | https://www.ww1ciphers.com/m/8211 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0710, November 5, 1916 | https://www.ww1ciphers.com/m/8213 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0711, November 5, 1916 | https://www.ww1ciphers.com/m/8214 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0711, November 5, 1916 | https://www.ww1ciphers.com/m/8215 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0714, November 5, 1916 | https://www.ww1ciphers.com/m/8223 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0716, November 5, 1916 | https://www.ww1ciphers.com/m/8229 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frames 0716–0717, November 5, 1916 | https://www.ww1ciphers.com/m/8231 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0718, November 5, 1916 | https://www.ww1ciphers.com/m/8236 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0719, November 5, 1916 | https://www.ww1ciphers.com/m/8238 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0719, November 5, 1916 | https://www.ww1ciphers.com/m/8240 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0720, November 5, 1916 | https://www.ww1ciphers.com/m/8242 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0720, November 5, 1916 | https://www.ww1ciphers.com/m/8243 | catalogue 12002: noted in status |
| NARA, RG 242, T1022, roll 411, frames 0721–0722, November 5, 1916 | https://www.ww1ciphers.com/m/8245 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0721, November 5, 1916 | https://www.ww1ciphers.com/m/8246 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0723, November 5, 1916 | https://www.ww1ciphers.com/m/8251 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frames 0725–0726, November 5, 1916 | https://www.ww1ciphers.com/m/8258 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frames 0727–0728, November 5, 1916 | https://www.ww1ciphers.com/m/8265 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0727, November 5, 1916 | https://www.ww1ciphers.com/m/8266 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0730, November 5, 1916 | https://www.ww1ciphers.com/m/8277 | research/hunt_2026-12-22/nara_242 (not in the catalogue): listed here |
| NARA, RG 242, T1022, roll 411, frame 0731, November 5, 1916 | https://www.ww1ciphers.com/m/8279 | catalogue 12002: noted in status |
| NARA, RG 242, T1022, roll 278, frame 0278, May 20, 1917 | https://www.ww1ciphers.com/m/8081 | targets/sofia1917/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 278, frame 0285, May 19, 1917 | https://www.ww1ciphers.com/m/8083 | targets/sofia1917/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 278, frame 0300, May 16, 1917 | https://www.ww1ciphers.com/m/8090 | targets/sofia1917/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 278, frame 0377, March 29, 1917 | https://www.ww1ciphers.com/m/8104 | targets/msb1917/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 278, frame 0384, March 24, 1917 | https://www.ww1ciphers.com/m/8105 | targets/msb1917/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 278, frame 0399, March 11, 1917 | https://www.ww1ciphers.com/m/8106 | targets/msb1917/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 948, frame 0788, December 17, 1917 | https://www.ww1ciphers.com/m/8296 | targets/ludendorff1917/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 1126, frame 0041, April 12, 1913 | https://www.ww1ciphers.com/m/8354 | targets/dresden1913/ww1ciphers_lasry.md |
| NARA, RG 242, T1022, roll 1265, frames 0803–0806, May 28, 1917 | https://www.ww1ciphers.com/m/8469 | catalogue 3364: read elsewhere |
| NARA, RG 59, M316, roll 40, frame 0891, [1]4 March 1921 | https://www.ww1ciphers.com/m/9278 | catalogue 12071: noted in status; catalogue 669: noted in status |
| NARA, RG 59, M316, roll 40, frame 0892, March 9, 1921 | https://www.ww1ciphers.com/m/9279 | catalogue 12071: noted in status; catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0550, March 30, 1921 | https://www.ww1ciphers.com/m/9291 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0551, March 30, 1921 | https://www.ww1ciphers.com/m/9293 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0556, March 31, 1921 | https://www.ww1ciphers.com/m/9299 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0778, April 2, 1921 | https://www.ww1ciphers.com/m/9317 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0781, April 4, 1921 | https://www.ww1ciphers.com/m/9322 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0781, April 4, 1921 | https://www.ww1ciphers.com/m/9323 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0784, April 5, 1921 | https://www.ww1ciphers.com/m/9329 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0784, April 6, 1921 | https://www.ww1ciphers.com/m/9330 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0789, April 4, 1921 | https://www.ww1ciphers.com/m/9340 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0790, April 6, 1921 | https://www.ww1ciphers.com/m/9341 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0794, April 4, 1921 | https://www.ww1ciphers.com/m/9344 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0873, April 16, 1921 | https://www.ww1ciphers.com/m/9349 | targets/swet1921/ww1ciphers_lasry.md |
| NARA, RG 59, M316, roll 41, frame 0875, April 16, 1921 | https://www.ww1ciphers.com/m/9352 | targets/swet1921no555/ww1ciphers_lasry.md |
| NARA, RG 59, M316, roll 41, frame 0879, April 16, 1921 | https://www.ww1ciphers.com/m/9357 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0879, April 16, 1921 | https://www.ww1ciphers.com/m/9358 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0880, April 16, 1921 | https://www.ww1ciphers.com/m/9359 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0881, April 16, 1921 | https://www.ww1ciphers.com/m/9360 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0882, March 23, 1921 | https://www.ww1ciphers.com/m/9363 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0885, April 9, 1921 | https://www.ww1ciphers.com/m/9369 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0886, April 12, 1921 | https://www.ww1ciphers.com/m/9371 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0888, March 1, 1921 | https://www.ww1ciphers.com/m/9375 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 0889, April 9, 1921 | https://www.ww1ciphers.com/m/9377 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 1058, April 20, 1921 | https://www.ww1ciphers.com/m/9384 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 1059, April 21, 1921 | https://www.ww1ciphers.com/m/9385 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 1061, April 21, 1921 | https://www.ww1ciphers.com/m/9390 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 1062, April 20, 1921 | https://www.ww1ciphers.com/m/9392 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0247, April 23, 1921 (ww1ciphers m9413) | https://www.ww1ciphers.com/m/9413 | credit changed in targets/swet1921latin_apr26/profile.json |
| NARA, RG 59, M316, roll 42, frame 0611, May 8, 1921 (ww1ciphers m9460) | https://www.ww1ciphers.com/m/9460 | credit changed in targets/swet1921no184/profile.json |
| NARA, RG 59, M316, roll 42, frames 0615–0616, April 29, 1921 (ww1ciphers m9465) | https://www.ww1ciphers.com/m/9465 | credit changed in targets/swet1921no315/profile.json |
| NARA, RG 59, M316, roll 42, frame 0955, May 26, 1921 (ww1ciphers m9546) | https://www.ww1ciphers.com/m/9546 | credit changed in targets/swet1921no422/profile.json |
| NARA, RG 59, M316, roll 44, frame 0498, August 2, 1921 (ww1ciphers m9695) | https://www.ww1ciphers.com/m/9695 | credit changed in targets/swet1921no725/profile.json |
| NARA, RG 59, M316, roll 42, frame 0874, May 21, 1921 (ww1ciphers m9520) | https://www.ww1ciphers.com/m/9520 | credit changed in targets/swet1921no400/profile.json |
| NARA, RG 59, M316, roll 42, frame 0621, May 13, 1921 (ww1ciphers m9479) | https://www.ww1ciphers.com/m/9479 | credit changed in targets/swet1921/profile.json |
| NARA, RG 59, M316, roll 42, frame 0862, May 14, 1921 (ww1ciphers m9500) | https://www.ww1ciphers.com/m/9500 | credit changed in targets/swet1921/profile.json |
| NARA, RG 59, M316, roll 43, frame 0437, June 17, 1921 (ww1ciphers m9601) | https://www.ww1ciphers.com/m/9601 | credit changed in targets/swet1921/profile.json |
| NARA, RG 59, M316, roll 42, frame 0862, May 17, 1921 (ww1ciphers m9499) | https://www.ww1ciphers.com/m/9499 | credit changed in targets/swet1921/profile.json |
| NARA, RG 59, M316, roll 42, frame 0958, May 27, 1921 (ww1ciphers m9549) | https://www.ww1ciphers.com/m/9549 | credit changed in targets/swet1921/profile.json |
| NARA, RG 59, M316, roll 42, frame 0618, May 10, 1921 (ww1ciphers m9473) | https://www.ww1ciphers.com/m/9473 | targets/solnze1921c1/ww1ciphers_lasry.md |
| NARA, RG 59, M316, roll 42, frame 0868, May 16, 1921 (ww1ciphers m9512) | https://www.ww1ciphers.com/m/9512 | targets/solnze1921c1/ww1ciphers_lasry.md |
| NARA, RG 59, M316, roll 42, frame 0864, May 17, 1921 (ww1ciphers m9503) | https://www.ww1ciphers.com/m/9503 | targets/solnze1921c2/ww1ciphers_lasry.md |
| NARA, RG 59, M316, roll 42, frame 1261, May 31, 1921 (ww1ciphers m9560) | https://www.ww1ciphers.com/m/9560 | targets/solnze1921c2/ww1ciphers_lasry.md |
| NARA, RG 59, M316, roll 42, frame 1260, May 31, 1921 (ww1ciphers m9558) | https://www.ww1ciphers.com/m/9558 | targets/solnze1921c3/ww1ciphers_lasry.md |
| NARA, RG 59, M316, roll 41, frame 1066, April 18, 1921 (ww1ciphers m9400) | https://www.ww1ciphers.com/m/9400 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 41, frame 1067, April 25, 1921 (ww1ciphers m9401) | https://www.ww1ciphers.com/m/9401 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0250, April 26, 1921 (ww1ciphers m9418) | https://www.ww1ciphers.com/m/9418 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0250, April 26, 1921 (ww1ciphers m9419) | https://www.ww1ciphers.com/m/9419 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0251, April 28, 1921 (ww1ciphers m9421) | https://www.ww1ciphers.com/m/9421 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0269, May 1, 1921 (ww1ciphers m9449) | https://www.ww1ciphers.com/m/9449 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0613, May 12, 1921 (ww1ciphers m9461) | https://www.ww1ciphers.com/m/9461 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0617, May 13, 1921 (ww1ciphers m9469) | https://www.ww1ciphers.com/m/9469 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0618, May 12, 1921 (ww1ciphers m9471) | https://www.ww1ciphers.com/m/9471 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0618, May 12, 1921 (ww1ciphers m9472) | https://www.ww1ciphers.com/m/9472 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0620, May 13, 1921 (ww1ciphers m9476) | https://www.ww1ciphers.com/m/9476 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0626, May 17, 1921 (ww1ciphers m9488) | https://www.ww1ciphers.com/m/9488 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0626, May 17, 1921 (ww1ciphers m9489) | https://www.ww1ciphers.com/m/9489 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0861, May 19, 1921 (ww1ciphers m9497) | https://www.ww1ciphers.com/m/9497 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0861, May 19, 1921 (ww1ciphers m9498) | https://www.ww1ciphers.com/m/9498 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0870, May 19, 1921 (ww1ciphers m9514) | https://www.ww1ciphers.com/m/9514 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0876, May 21, 1921 (ww1ciphers m9522) | https://www.ww1ciphers.com/m/9522 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0879, May 24, 1921 (ww1ciphers m9526) | https://www.ww1ciphers.com/m/9526 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0879, May 24, 1921 (ww1ciphers m9527) | https://www.ww1ciphers.com/m/9527 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0879, May 24, 1921 (ww1ciphers m9528) | https://www.ww1ciphers.com/m/9528 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0880, May 24, 1921 (ww1ciphers m9531) | https://www.ww1ciphers.com/m/9531 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0950, May 23, 1921 (ww1ciphers m9533) | https://www.ww1ciphers.com/m/9533 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0950, May 23, 1921 (ww1ciphers m9535) | https://www.ww1ciphers.com/m/9535 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0953, May 23, 1921 (ww1ciphers m9541) | https://www.ww1ciphers.com/m/9541 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 0959, May 28, 1921 (ww1ciphers m9551) | https://www.ww1ciphers.com/m/9551 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 42, frame 1269, May 30, 1921 (ww1ciphers m9569) | https://www.ww1ciphers.com/m/9569 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 0428, June 14, 1921 (ww1ciphers m9584) | https://www.ww1ciphers.com/m/9584 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 0429, June 16, 1921 (ww1ciphers m9586) | https://www.ww1ciphers.com/m/9586 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 0432, June 16, 1921 (ww1ciphers m9592) | https://www.ww1ciphers.com/m/9592 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 0436, June 17, 1921 (ww1ciphers m9597) | https://www.ww1ciphers.com/m/9597 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 0436, June 17, 1921 (ww1ciphers m9598) | https://www.ww1ciphers.com/m/9598 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 0440, June 21, 1921 (ww1ciphers m9606) | https://www.ww1ciphers.com/m/9606 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 0582, June 25, 1921 (ww1ciphers m9624) | https://www.ww1ciphers.com/m/9624 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 1090, June 30, 1921 (ww1ciphers m9635) | https://www.ww1ciphers.com/m/9635 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 1090, July 2, 1921 (ww1ciphers m9636) | https://www.ww1ciphers.com/m/9636 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 1092, July 3, 1921 (ww1ciphers m9640) | https://www.ww1ciphers.com/m/9640 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 43, frame 1204, July 16, 1921 (ww1ciphers m9668) | https://www.ww1ciphers.com/m/9668 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 0494, July 30, 1921 (ww1ciphers m9689) | https://www.ww1ciphers.com/m/9689 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 0505, August 4, 1921 (ww1ciphers m9703) | https://www.ww1ciphers.com/m/9703 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 0511, July 29, 1921 (ww1ciphers m9711) | https://www.ww1ciphers.com/m/9711 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 0511, July 29, 1921 (ww1ciphers m9712) | https://www.ww1ciphers.com/m/9712 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 0515, July 28, 1921 (ww1ciphers m9714) | https://www.ww1ciphers.com/m/9714 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 0515, July 31, 1921 (ww1ciphers m9717) | https://www.ww1ciphers.com/m/9717 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 1072, August 21, 1921 (ww1ciphers m9739) | https://www.ww1ciphers.com/m/9739 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 44, frame 1073, August 23, 1921 (ww1ciphers m9740) | https://www.ww1ciphers.com/m/9740 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 45, frame 0048, August 23, 1921 (ww1ciphers m9741) | https://www.ww1ciphers.com/m/9741 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 45, frame 0048, August 23, 1921 (ww1ciphers m9742) | https://www.ww1ciphers.com/m/9742 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 45, frame 0049, August 25, 1921 (ww1ciphers m9746) | https://www.ww1ciphers.com/m/9746 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 45, frame 0050, August 25, 1921 (ww1ciphers m9748) | https://www.ww1ciphers.com/m/9748 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 45, frame 0243, September 1, 1921 — nara-rg59-m316-r45-0243-1-unidentified | https://www.ww1ciphers.com/m/9751 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 45, frame 0247, September 6, 1921 — nara-rg59-m316-r45-0247-1-unidentified | https://www.ww1ciphers.com/m/9758 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 45, frame 0638, September 26, 1921 — nara-rg59-m316-r45-0638-1-unidentified | https://www.ww1ciphers.com/m/9781 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 0179, September 27, 1921 — nara-rg59-m316-r46-0179-1-unidentified | https://www.ww1ciphers.com/m/9785 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 0179, September 27, 1921 — nara-rg59-m316-r46-0179-2-unidentified | https://www.ww1ciphers.com/m/9786 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 0184, September 29, 1921 — nara-rg59-m316-r46-0184-2-unidentified | https://www.ww1ciphers.com/m/9801 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 0255, October 3, 1921 — nara-rg59-m316-r46-0255-2-unidentified | https://www.ww1ciphers.com/m/9805 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 0260, October 11, 1921 — nara-rg59-m316-r46-0260-2-unidentified | https://www.ww1ciphers.com/m/9821 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 0260, October 12, 1921 — nara-rg59-m316-r46-0260-3-unidentified | https://www.ww1ciphers.com/m/9822 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 0261, October 12, 1921 — nara-rg59-m316-r46-0261-1-unidentified | https://www.ww1ciphers.com/m/9823 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 1130, October 18, 1921 — nara-rg59-m316-r46-1130-1-unidentified | https://www.ww1ciphers.com/m/9842 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 1132, October 22, 1921 — nara-rg59-m316-r46-1132-1-unidentified | https://www.ww1ciphers.com/m/9850 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 1132, October 22, 1921 — nara-rg59-m316-r46-1132-2-unidentified | https://www.ww1ciphers.com/m/9851 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 46, frame 1134, October 25, 1921 — nara-rg59-m316-r46-1134-2-unidentified | https://www.ww1ciphers.com/m/9855 | catalogue 12054: noted in status |
| NARA, RG 59, M316, roll 45, frame 0243, September 3, 1921 — nara-rg59-m316-r45-0243-2-unidentified | https://www.ww1ciphers.com/m/9752 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 45, frame 0247, September 6, 1921 — nara-rg59-m316-r45-0247-2-unidentified | https://www.ww1ciphers.com/m/9759 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 45, frame 0249, September 8, 1921 — nara-rg59-m316-r45-0249-2-unidentified | https://www.ww1ciphers.com/m/9763 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 46, frame 0180, September 28, 1921 — nara-rg59-m316-r46-0180-1-unidentified | https://www.ww1ciphers.com/m/9787 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 46, frame 0180, September 28, 1921 — nara-rg59-m316-r46-0180-3-unidentified | https://www.ww1ciphers.com/m/9789 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 46, frame 0182, September 30, 1921 — nara-rg59-m316-r46-0182-1-unidentified | https://www.ww1ciphers.com/m/9792 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 46, frame 1132, October 24, 1921 — nara-rg59-m316-r46-1132-3-unidentified | https://www.ww1ciphers.com/m/9852 | catalogue 669: noted in status |
| NARA, RG 59, M316, roll 46, frame 0257, October 6, 1921 — nara-rg59-m316-r46-0257-4-unidentified | https://www.ww1ciphers.com/m/9812 | catalogue 12052: noted in status |
| NARA, RG 59, M316, roll 46, frame 1135, October 29, 1921 — nara-rg59-m316-r46-1135-1-unidentified | https://www.ww1ciphers.com/m/9856 | catalogue 12052: noted in status |
| NARA, RG 59, M316, roll 46, frame 1136, October 27, 1921 — nara-rg59-m316-r46-1136-1-unidentified | https://www.ww1ciphers.com/m/9857 | catalogue 12052: noted in status |
| NARA, RG 59, M316, roll 47, frame 0200, November 20, 1921 — nara-rg59-m316-r47-0200-2-unidentified | https://www.ww1ciphers.com/m/9909 | catalogue 12052: noted in status |
| NARA, RG 59, M316, roll 47, frame 0185, November 13, 1921 — nara-rg59-m316-r47-0185-unidentified | https://www.ww1ciphers.com/m/9896 | catalogue 9594: read elsewhere |
| PAAA RZ 201/20567, image 229, January 21, 1915 — paaa-rz201-20567-img229-unidentified | https://www.ww1ciphers.com/m/12177 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20567, image 238, February 2, 1915 — paaa-rz201-20567-img238-unidentified | https://www.ww1ciphers.com/m/12178 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20570, image 061, June 2, 1915 — paaa-rz201-20570-img061-unidentified | https://www.ww1ciphers.com/m/12179 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20570, image 169, June 8, 1915 — paaa-rz201-20570-img169-unidentified | https://www.ww1ciphers.com/m/12182 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20570, image 170, June 9, 1915 — paaa-rz201-20570-img170-unidentified | https://www.ww1ciphers.com/m/12183 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20188, images 023–028, June 10, 1915 — paaa-rz201-20188-img023-unidentified | https://www.ww1ciphers.com/m/11652 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20570, image 159, June 11, 1915 — paaa-rz201-20570-img159-unidentified | https://www.ww1ciphers.com/m/12180 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20570, images 163–164, June 12, 1915 — paaa-rz201-20570-img163-unidentified | https://www.ww1ciphers.com/m/12181 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/20570, image 173, June 12, 1915 — paaa-rz201-20570-img173-unidentified | https://www.ww1ciphers.com/m/12185 | targets/pais1915/ww1ciphers_lasry.md |
| PAAA RZ 201/18444, image 66, May 29, 1901 (received in Berlin) — paaa-rz201-18444-img066 | https://www.ww1ciphers.com/m/11002 | targets/codeb1901/ww1ciphers_lasry.md |
