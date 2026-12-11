# Zabłocki, Berlin, No 108: full reading with key v6.2

Version 1.0, 3 Dec 2026. Despatch No 108, Berlin, 29 May 1790 (received Warsaw 4 June). Cipher: AGAD, Zbiór Popielów 14, scans s99 and s100. Clear copy: Zbiór Popielów 372, scans s596 and s597.
Made by an AI agent with `build_reading.py` (python3 -I). No person has checked it. PRIVATE working file: nothing sent, posted or filed.
Key: `key_v6_2.tsv` (frozen, not changed). Cipher: adjudicated transcription `CIPHER_ADJ_No108.txt`; the figure-of-record transcription `CIPHER_No108.txt` is shown where it differs. Clear copy: `CLEAR_No108.txt`. Alignment: scorer ledger `No108_ledger.tsv` (S+P+T line).

Counts at a glance: 917 groups = 53 stops and paragraph marks + 864 word groups (855 in the body, 9 opening or closing groups outside it). Of the 864 word groups: agree 687, differ 64, gap 104, closing 9. Check: 687 + 64 + 104 + 9 = 864.

Marks used in the reading: plain = key value of status S or P; `°` after a value = status T (tentative); `(value?)` = a digit of the group is doubtful in the transcription, value of the digits as read; `(value-~)` = lettered group not in the key, form derived from the bare code by the under-letter rule, not a key value; `[?code]` = the key gives nothing (code absent, or row N); `{...}` = words written in clear on the cipher page.

## 0. Where the adjudicated transcription differs from the figure of record

37 of 917 groups differ (full list; also in `ADJ_DIFFS.tsv`). The reading uses the adjudicated column. A trailing `?` marks a doubtful digit: such a group is scored as no value.

| line | pos | record | key value (record) | adjudicated | key value (adjudicated) | which fits the clear copy |
|---|---|---|---|---|---|---|
| s99R02 | 3 | 128?7 | -ser /P | 1237? | si /S | neither fits |
| s99R02 | 4 | 3252 | none | 2252 | Brandebourg /S | neither fits |
| s99R08 | 4 | 2853 | none | 2855? | donn- /S | adjudicated fits |
| s99R08 | 8 | 3357 | none | 337? | none | neither fits |
| s99R11 | 5 | 55 | ici /S | 5?3? | j'ai /S | RECORD fits, adjudicated does not |
| s99R19 | 10 | 2733 | da- /P | 2735? | di /S | RECORD fits, adjudicated does not |
| s99R22 | 6 | 2321 | cela /S | 2321? | cela /S | same digits; only the doubt mark differs |
| s99R22 | 8 | 2423 | communi- /S | 2423? | communi- /S | same digits; only the doubt mark differs |
| s100L01 | 8 | 30?7 | none | 317? | m' /S | adjudicated fits |
| s100L04 | 2 | 1230 | -s /S | 1230? | -s /S | same digits; only the doubt mark differs |
| s100L04 | 4 | 3036 | écus /P | 3036? | écus /P | same digits; only the doubt mark differs |
| s100L04 | 12 | 2308 | car- /S | 2308? | car- /S | same digits; only the doubt mark differs |
| s100L05 | 1 | 33?03 | Finckenstein /P | 3305? | -ga- /S | neither fits |
| s100L05 | 14 | 1336 | ? /N | 1336? | ? /N | same digits; only the doubt mark differs |
| s100L06 | 6 | 3304 | -g /P | 3304? | -g /P | same digits; only the doubt mark differs |
| s100L06 | 11 | 153?2 | none | 1532 | none | same digits; only the doubt mark differs |
| s100L07 | 8 | 2313 | cas /P | 2315? | none | RECORD fits, adjudicated does not |
| s100L12 | 1 | 2043 | actuel- /S | 2045? | affaire /S | RECORD fits, adjudicated does not |
| s100L13 | 2 | 2332 | cert- /P | 2532? | none | RECORD fits, adjudicated does not |
| s100L13 | 13 | 723 | parce_qu'ils /T | 725? | none | RECORD fits, adjudicated does not |
| s100L14 | 1 | 3073 | ennemi /T | 3075? | none | RECORD fits, adjudicated does not |
| s100L14 | 2 | 1783 | -ze- /T | 1783? | -ze- /T | same digits; only the doubt mark differs |
| s100L17 | 15 | 3304 | -g /P | 3374? | /: /P | not compared (stop, or outside the body) |
| s100L19 | 11 | 1188? | ? /N | 118? | intention /S | neither fits |
| s100L20 | 14 | 13?51 | très /T | 1551 | -u- /S | adjudicated (matched by the scorer) |
| s100L22 | 13 | 1035 | -quelle /P | 103?5? | -quelle /P | same digits; only the doubt mark differs |
| s100R01 | 2 | 13?05 | seul /P | 1505 | tous /S | adjudicated (matched by the scorer) |
| s100R01 | 4 | 2313 | cas /P | 2315? | none | RECORD fits, adjudicated does not |
| s100R04 | 7 | 1350 | Her- /T | 1550? | -tz- /P | adjudicated fits |
| s100R05 | 8 | 2423 | communi- /S | 2423? | communi- /S | same digits; only the doubt mark differs |
| s100R08 | 14 | 2388 | chose /P | 2388? | chose /P | same digits; only the doubt mark differs |
| s100R12 | 12 | 2340 | ceux /P | 2340? | ceux /P | same digits; only the doubt mark differs |
| s100R12 | 15 | 15?76 | va /P | 1576 | va /P | same digits; only the doubt mark differs |
| s100R15 | 7 | 35?38 | ? /N | 3338? | générale- /P | neither fits |
| s100R16 | 6 | 35 | none | 35? | none | same digits; only the doubt mark differs |
| s100R18 | 1 | 1351 | très /T | 1551? | -u- /S | adjudicated fits |
| s100R19 | 2 | 363? | Maître /P | 365? | mal /P | RECORD fits, adjudicated does not |

Which reading fits the clear copy (by the same rule as section 3; a doubtful adjudicated group is tested on its digits as read): RECORD fits, adjudicated does not 9; adjudicated (matched by the scorer) 2; adjudicated fits 4; neither fits 6; not compared (stop, or outside the body) 1; same digits; only the doubt mark differs 15. Sum 37.

## 1. Decode: every group in order

Status: S, P, T = key status; N = key row with no value; none = code not in the key; stop = stop or paragraph mark (codes 3371 to 3383). Lookup is exact, letter included. Check: AGREE = matched to the clear copy by the scorer; DIFFER and GAP subclasses are explained in section 3; TAIL = opening and closing groups around the signature, outside the body. Underlines on the page: `^` straight, `~` wavy.

| # | line.pos | group | key value | status | check | clear copy (matched text, or the slot the unmatched run sits in) |
|---|---|---|---|---|---|---|
| 1 | s99R01.1 | 256 | les | S | AGREE | Les |
| 2 | s99R01.2 | 380 | marqu- | P | AGREE | marqu |
| 3 | s99R01.3 | 3018 | -s | S | AGREE | s |
| 4 | s99R01.4 | 2732 | d' | S | AGREE | d |
| 5 | s99R01.5 | 27 |  | none | GAP G1 | slot: 'honneur |
| 6 | s99R01.6 | 3378 | , | stop |  |  |
| 7 | s99R01.7 | 2856 | dont | S | AGREE | dont |
| 8 | s99R01.8 | 63\_c | il_a | P | AGREE | il a |
| 9 | s99R01.9 | 686 |  | none | GAP G1 | slot: plû |
| 10 | s99R01.10 | 1806 | a | S | AGREE | à |
| 11 | s99R01.11 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 12 | s99R01.12 | 2734 | de | S | AGREE | de |
| 13 | s99R01.13 | 2844 |  | none | GAP G1 | slot: distingu |
| 14 | s99R02.1 | 3017 | -er | S | AGREE | er |
| 15 | s99R02.2 | 242 | le | S | AGREE | le |
| 16 | s99R02.3 | 1237? | (si?) doubtful digit | S | GAP G3 | slot: Sr [shared by 2 groups] |
| 17 | s99R02.4 | 2252 | Brandebourg | S | DIFFER D4 | slot: Sr [shared by 2 groups] |
| 18 | s99R02.5 | 2735 | di | S | AGREE | Di |
| 19 | s99R02.6 | 1060 | -ri- | S | AGREE | ri |
| 20 | s99R02.7 | 481 | -n | P | AGREE | n |
| 21 | s99R02.8 | 3304 | -g | P | AGREE | g |
| 22 | s99R02.9 | 1230 | -s | S | AGREE | s |
| 23 | s99R02.10 | 5 | ho- | P | AGREE | ho |
| 24 | s99R02.11 | 3185 | fe- | P | AGREE | fe |
| 25 | s99R02.12 | 481 | -n | P | AGREE | n |
| 26 | s99R02.13 | 3378 | , | stop |  |  |
| 27 | s99R02.14 | 1806 | a | S | AGREE | a |
| 28 | s99R03.1 | 318 | ma | S | AGREE | ma |
| 29 | s99R03.2 | 1531 | très | S | AGREE | très |
| 30 | s99R03.3 | 36\_c | hum- | P | AGREE | hum |
| 31 | s99R03.4 | 2210 | -ble | P | AGREE | ble |
| 32 | s99R03.5 | 852 | pri- | T | AGREE | pri |
| 33 | s99R03.6 | 3017 | -er | S | AGREE | er |
| 34 | s99R03.7 | 3000 | -é | S | AGREE | e |
| 35 | s99R03.8 | 3378 | , | stop |  |  |
| 36 | s99R03.9 | 301 | lui | S | AGREE | lui |
| 37 | s99R03.10 | 2178 | ayant | S | AGREE | ayant |
| 38 | s99R03.11 | 3355 | gracieux | T | DIFFER D2 | slot: gracieuse [shared by 2 groups] |
| 39 | s99R03.12 | 3353? | (gouverne?) doubtful digit | T | GAP G3 | slot: gracieuse [shared by 2 groups] |
| 40 | s99R03.13 | 411 | -ment | S | AGREE | ment |
| 41 | s99R04.1 | 2026 | accor- | T | AGREE | accor |
| 42 | s99R04.2 | 1337 | son | S | AGREE | son |
| 43 | s99R04.3 | 644 | ordre | S | AGREE | Ordre |
| 44 | s99R04.4 | 2734 | de | S | AGREE | de |
| 45 | s99R04.5 | 650 |  | none | GAP G1 | slot: St. Stanislas |
| 46 | s99R04.6 | 3378 | , | stop |  |  |
| 47 | s99R04.7 | 3166 | exige- | P | AGREE | exige |
| 48 | s99R04.8 | 2634 |  | none | GAP G1 | slot: nt de |
| 49 | s99R04.9 | 318 | ma | S | AGREE | ma |
| 50 | s99R04.10 | 732 | part | S | AGREE | part |
| 51 | s99R04.11 | 218 | l' | S | AGREE | l |
| 52 | s99R04.12 | 25\_b | homm- | T | AGREE | homm |
| 53 | s99R04.13 | 2051 | -age | S | AGREE | age |
| 54 | s99R05.1 | 2734 | de | S | AGREE | de |
| 55 | s99R05.2 | 418 | -mes | S | AGREE | mes |
| 56 | s99R05.3 | 784 | plus | S | AGREE | plus |
| 57 | s99R05.4 | 36\_c | hum- | P | AGREE | hum |
| 58 | s99R05.5 | 2232\_a | -bles | T | AGREE | bles |
| 59 | s99R05.6 | 3020 | et | S | AGREE | et |
| 60 | s99R05.7 | 1160 | respect- | P | AGREE | respect |
| 61 | s99R05.8 | 1552 | -u- | T | AGREE | u |
| 62 | s99R05.9 | 3153 | -eux | P | AGREE | eux |
| 63 | s99R05.10 | 1130 | remis | P | DIFFER D2 | slot: rem |
| 64 | s99R05.11 | 3017 | -er | S | AGREE | er |
| 65 | s99R05.12 | 2267 | -ci- | S | AGREE | ci |
| 66 | s99R05.13 | 410 | -mens | P | AGREE | mens |
| 67 | s99R06.1 | 3377 | : | stop |  |  |
| 68 | s99R06.2 | 65 | il_est | S | AGREE | il est |
| 69 | s99R06.3 | 2043 | actuel- | S | AGREE | actuel |
| 70 | s99R06.4 | 411 | -ment | S | AGREE | ment |
| 71 | s99R06.5 | 1403 | sur | S | AGREE | sur |
| 72 | s99R06.6 | 1560 | une | S | AGREE | une |
| 73 | s99R06.7 | 2734 | de | S | AGREE | de |
| 74 | s99R06.8 | 1303 | ses | S | AGREE | ses |
| 75 | s99R06.9 | 1473 | -tes | T | DIFFER D4 | slot: terres |
| 76 | s99R06.10 | 1806 | a | S | AGREE | a |
| 77 | s99R06.11 | 3416 | 15 | T | AGREE | 15 |
| 78 | s99R06.12 | 428 | mille | P | AGREE | mille |
| 79 | s99R06.13 | 1230 | -s | S | AGREE | s |
| 80 | s99R07.1 | 2732 | d' | S | AGREE | d |
| 81 | s99R07.2 | 55 | ici | S | AGREE | ici |
| 82 | s99R07.3 | 3378 | , | stop |  |  |
| 83 | s99R07.4 | 361 | mais | S | AGREE | mais |
| 84 | s99R07.5 | 62 | il | S | AGREE | il |
| 85 | s99R07.6 | 484 | -né | S | AGREE | ne |
| 86 | s99R07.7 | 373 | manqu- | P | AGREE | manqu |
| 87 | s99R07.8 | 1055 | -ra | S | AGREE | ra |
| 88 | s99R07.9 | 741 | pas | S | AGREE | pas |
| 89 | s99R07.10 | 1403 | sur | S | AGREE | sur |
| 90 | s99R07.11 | 240 | la | S | AGREE | la |
| 91 | s99R07.12 | 543 | nouvelle | S | AGREE | nouvelle |
| 92 | s99R07.13 | 3378 | , | stop |  |  |
| 93 | s99R08.1 | 1021 | que | S | AGREE | que |
| 94 | s99R08.2 | 44 | je | S | AGREE | je |
| 95 | s99R08.3 | 301 | lui | S | AGREE | lui |
| 96 | s99R08.4 | 2855? | (donn-?) doubtful digit | S | GAP G3 | slot: donne aujourd'hui [shared by 2 groups] |
| 97 | s99R08.5 | 2133 | audience | P | DIFFER D4 | slot: donne aujourd'hui [shared by 2 groups] |
| 98 | s99R08.6 | 2803 | des | S | AGREE | des |
| 99 | s99R08.7 | 3355 | gracieux | T | DIFFER D2 | slot: gracieuses dispo [shared by 2 groups] |
| 100 | s99R08.8 | 337? |  | none | GAP G4 | slot: gracieuses dispo [shared by 2 groups] |
| 101 | s99R08.9 | 3018 | -s | S | AGREE | s |
| 102 | s99R08.10 | 2852 | doit | S | DIFFER D2 | slot: (empty) |
| 103 | s99R08.11 | 144 | -ition | P | AGREE | ition |
| 104 | s99R08.12 | 2734 | de | S | AGREE | de |
| 105 | s99R09.1 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 106 | s99R09.2 | 1806 | a | S | AGREE | à |
| 107 | s99R09.3 | 1337 | son | S | AGREE | son |
| 108 | s99R09.4 | 3045 | égard | S | AGREE | égard |
| 109 | s99R09.5 | 2734 | de | S | AGREE | de |
| 110 | s99R09.6 | 425 |  | none | GAP G1 | slot: mettre |
| 111 | s99R09.7 | 1806 | a | S | AGREE | à |
| 112 | s99R09.8 | 1303 | ses | S | AGREE | ses |
| 113 | s99R09.9 | 770 | pieds | T | AGREE | pieds |
| 114 | s99R09.10 | 242 | le | S | AGREE | le |
| 115 | s99R09.11 | 1333\_c |  | none | GAP G6 | slot: tribu |
| 116 | s99R09.12 | 1435 | -t- | S | AGREE | t |
| 117 | s99R10.1 | 2737 | -du | S | AGREE | dû |
| 118 | s99R10.2 | 2734 | de | S | AGREE | de |
| 119 | s99R10.3 | 1233 | sa | S | AGREE | sa |
| 120 | s99R10.4 | 864 |  | none | GAP G1 | slot: profonde |
| 121 | s99R10.5 | 1088 | recon- | S | AGREE | recon |
| 122 | s99R10.6 | 2082 | -ence | S | DIFFER D2 | slot: noissance |
| 123 | s99R10.7 | 3381 | . | stop |  |  |
| 124 | s99R10.8 | 3371 | [¶] | stop |  |  |
| 125 | s99R10.9 | 256 | les | S | AGREE | Les |
| 126 | s99R10.10 | 1118 | régiments | P | AGREE | regiments |
| 127 | s99R10.11 | 2734 | de | S | AGREE | de |
| 128 | s99R10.12 | 540 | notre | S | AGREE | Notre |
| 129 | s99R11.1 | 333?7 | (garni-?) doubtful digit | P | GAP G3 | slot: garnison [shared by 2 groups] |
| 130 | s99R11.2 | 1137 | rendu | T | DIFFER D4 | slot: garnison [shared by 2 groups] |
| 131 | s99R11.3 | 1342 | sont | S | AGREE | sont |
| 132 | s99R11.4 | 3065 | encore | S | DIFFER D2 | slot: encor ici [shared by 2 groups] |
| 133 | s99R11.5 | 5?3? | (j'ai?) doubtful digit | S | GAP G3 | slot: encor ici [shared by 2 groups] |
| 134 | s99R11.6 | 3378 | , | stop |  |  |
| 135 | s99R11.7 | ^361 | mais | S | AGREE | mais |
| 136 | s99R11.8 | ^587 | on | S | AGREE | on |
| 137 | s99R11.9 | 1637 | voir | S | DIFFER D2 | slot: voit |
| 138 | s99R11.10 | 131 | jour | S | AGREE | jour |
| 139 | s99R11.11 | 484 | -né | S | AGREE | ne |
| 140 | s99R11.12 | 217 | -l- | S | AGREE | l |
| 141 | s99R11.13 | 242 | le | S | AGREE | le |
| 142 | s99R12.1 | ^411 | -ment | S | AGREE | ment |
| 143 | s99R12.2 | 2803 | des | S | AGREE | des |
| 144 | s99R12.3 | 83?7 | (préparatif?) doubtful digit | T | GAP G3 | slot: preparatifs |
| 145 | s99R12.4 | 3378 | , | stop |  |  |
| 146 | s99R12.5 | 1022 | qui | S | AGREE | qui |
| 147 | s99R12.6 | 2085 | annonç- | T | AGREE | annonc |
| 148 | s99R12.7 | 3077 | -ent | S | AGREE | ent |
| 149 | s99R12.8 | 1560 | une | S | AGREE | une |
| 150 | s99R12.9 | 374 | marche | P | AGREE | marche |
| 151 | s99R12.10 | 870 |  | none | GAP G1 | slot: prompte |
| 152 | s99R12.11 | 3020 | et | S | AGREE | et |
| 153 | s99R12.12 | 407 | même | S | AGREE | même |
| 154 | s99R12.13 | 1240 | su- | T | AGREE | su |
| 155 | s99R13.1 | 2205 | Bi- | S | AGREE | bi |
| 156 | s99R13.2 | 1440 | -te- | S | AGREE | te |
| 157 | s99R13.3 | 3378 | , | stop |  |  |
| 158 | s99R13.4 | 2232 | -bon- | T | DIFFER D4 | slot: d' |
| 159 | s99R13.5 | 2113 | après | S | AGREE | après |
| 160 | s99R13.6 | 1021 | que | S | AGREE | que |
| 161 | s99R13.7 | 256 | les | S | AGREE | les |
| 162 | s99R13.8 | 2405 | circonstances | S | AGREE | circonstances |
| 163 | s99R13.9 | 218 | l' | S | AGREE | l |
| 164 | s99R13.10 | 3166 | exige- | P | AGREE | exige |
| 165 | s99R13.11 | 1062 | Ro- | P | AGREE | ro |
| 166 | s99R13.12 | 546 | -nt | S | AGREE | nt |
| 167 | s99R13.13 | 3377 | : | stop |  |  |
| 168 | s99R14.1 | 1021 | que | S | AGREE | que |
| 169 | s99R14.2 | 280 | l'on | S | AGREE | l'on |
| 170 | s99R14.3 | 2470 | continu- | S | AGREE | continu |
| 171 | s99R14.4 | 2327 | cependant | S | AGREE | cependant |
| 172 | s99R14.5 | 256 | les | S | AGREE | les |
| 173 | s99R14.6 | 514 | négoci- | P | AGREE | negoci |
| 174 | s99R14.7 | 2126 | -ation | S | AGREE | ation |
| 175 | s99R14.8 | 3378 | , | stop |  |  |
| 176 | s99R14.9 | 2335\_c | c'est | S | AGREE | c'est |
| 177 | s99R14.10 | 2266 | ce | S | AGREE | ce |
| 178 | s99R14.11 | 1022 | qui | S | AGREE | qui |
| 179 | s99R14.12 | 484 | -né | S | AGREE | ne |
| 180 | s99R14.13 | 1345 |  | none | GAP G1 | slot: souffre aucun [shared by 2 groups] |
| 181 | s99R15.1 | 2132 | aucune | S | DIFFER D2 | slot: souffre aucun [shared by 2 groups] |
| 182 | s99R15.2 | 2858 | doute | S | AGREE | doute |
| 183 | s99R15.3 | 3378 | , | stop |  |  |
| 184 | s99R15.4 | 240 | la | S | AGREE | la |
| 185 | s99R15.5 | 3284 |  | none | GAP G1 | slot: frequente |
| 186 | s99R15.6 | 3168 | expédi- | P | AGREE | expedi |
| 187 | s99R15.7 | 1484 | -tion | S | AGREE | tion |
| 188 | s99R15.8 | 2803 | des | S | AGREE | des |
| 189 | s99R15.9 | 2703 | Courier | S | AGREE | Courier |
| 190 | s99R15.10 | 2734 | de | S | AGREE | de |
| 191 | s99R15.11 | 732 | part | S | AGREE | part |
| 192 | s99R15.12 | 3020 | et | S | AGREE | et |
| 193 | s99R15.13 | 2732 | d' | S | AGREE | d |
| 194 | s99R16.1 | 2163 | autre | S | AGREE | autre |
| 195 | s99R16.2 | 3014 | en | S | AGREE | en |
| 196 | s99R16.3 | 3264 | font | P | DIFFER D4 | slot: fait |
| 197 | s99R16.4 | 850 | preuve | S | AGREE | preuve |
| 198 | s99R16.5 | 3020 | et | S | AGREE | et |
| 199 | s99R16.6 | 256 | les | S | AGREE | les |
| 200 | s99R16.7 | 758 | personne | S | AGREE | personne |
| 201 | s99R16.8 | 3378 | , | stop |  |  |
| 202 | s99R16.9 | 1022 | qui | S | AGREE | qui |
| 203 | s99R16.10 | 172 | jusqu'ici | S | AGREE | jusqu'ici |
| 204 | s99R16.11 | 484 | -né | S | AGREE | ne |
| 205 | s99R16.12 | 728 | parl- | S | AGREE | parl |
| 206 | s99R16.13 | 632 | -oient | S | AGREE | oient |
| 207 | s99R17.1 | 2770 | de_la | S | AGREE | de la |
| 208 | s99R17.2 | 3362 |  | none | GAP G1 | slot: guerre |
| 209 | s99R17.3 | 1018 | qu' | S | AGREE | qu |
| 210 | s99R17.4 | 2170 | avec | S | AGREE | avec |
| 211 | s99R17.5 | 2331 |  | none | GAP G1 | slot: certitude |
| 212 | s99R17.6 | 3378 | , | stop |  |  |
| 213 | s99R17.7 | 2348 | changé | P | AGREE | change |
| 214 | s99R17.8 | 3077 | -ent | S | DIFFER D4 | slot: nt |
| 215 | s99R17.9 | 360 | mainten- | S | AGREE | mainten |
| 216 | s99R17.10 | 2087 | -ant | S | AGREE | ant |
| 217 | s99R17.11 | 2138 | aussi | S | AGREE | aussi |
| 218 | s99R17.12 | 2734 | de | S | AGREE | de |
| 219 | s99R18.1 | 251 |  | none | GAP G1 | slot: langage |
| 220 | s99R18.2 | 3377 | : | stop |  |  |
| 221 | s99R18.3 | 44 | je | S | AGREE | je |
| 222 | s99R18.4 | 482 | n' | S | AGREE | n |
| 223 | s99R18.5 | 1816 | ai | S | AGREE | ai |
| 224 | s99R18.6 | 741 | pas | S | AGREE | pas |
| 225 | s99R18.7 | 532 |  | none | GAP G1 | slot: non plus |
| 226 | s99R18.8 | 240 | la | S | AGREE | la |
| 227 | s99R18.9 | 451 | moins | S | DIFFER D2 | slot: moindre |
| 228 | s99R18.10 | 1066 | raison | S | AGREE | raison |
| 229 | s99R18.11 | 2732 | d' | S | AGREE | d |
| 230 | s99R18.12 | 3145 | être | S | AGREE | être |
| 231 | s99R18.13 | 3014 | en | S | AGREE | en |
| 232 | s99R19.1 | 2858 | doute | S | AGREE | doute |
| 233 | s99R19.2 | 1403 | sur | S | AGREE | sur |
| 234 | s99R19.3 | 256 | les | S | AGREE | les |
| 235 | s99R19.4 | 543 | nouvelle | S | AGREE | nouvelle |
| 236 | s99R19.5 | 1021 | que | S | AGREE | que |
| 237 | s99R19.6 | 53 | j'ai | S | AGREE | j'ai |
| 238 | s99R19.7 | 3035 | écrit | S | AGREE | écrit |
| 239 | s99R19.8 | 1475 | -tes | P | DIFFER D4 | slot: es |
| 240 | s99R19.9 | 1360 | sous | S | AGREE | sous |
| 241 | s99R19.10 | 2735? | (di?) doubtful digit | S | GAP G3 | slot: da |
| 242 | s99R19.11 | 1440 | -te- | S | AGREE | te |
| 243 | s99R19.12 | 2737 | -du | S | AGREE | du |
| 244 | s99R19.13 | 3416 | 15 | T | AGREE | 15 |
| 245 | s99R20.1 | 2731 | -d- | P | AGREE | d |
| 246 | s99R20.2 | 3378 | , | stop |  |  |
| 247 | s99R20.3 | 2262 | -c | S | AGREE | c |
| 248 | s99R20.4 | 1806 | a | S | AGREE | a |
| 249 | s99R20.5 | 456 | Mr | S | AGREE | Mr |
| 250 | s99R20.6 | 216 |  | none | GAP G1 | slot: Kiciński |
| 251 | s99R20.7 | 3014 | en | S | AGREE | en |
| 252 | s99R20.8 | 242 | le | S | AGREE | le |
| 253 | s99R20.9 | 852 | pri- | T | AGREE | pri |
| 254 | s99R20.10 | 2087 | -ant | S | AGREE | ant |
| 255 | s99R20.11 | 2734 | de | S | AGREE | de |
| 256 | s99R20.12 | 256 | les | S | AGREE | les |
| 257 | s99R20.13 | 244 | li- | S | AGREE | li |
| 258 | s99R21.1 | 1057 | -re | S | AGREE | re |
| 259 | s99R21.2 | 301 | lui | S | AGREE | lui |
| 260 | s99R21.3 | 407 | même | S | AGREE | même |
| 261 | s99R21.4 | 1806 | a | S | AGREE | à |
| 262 | s99R21.5 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 263 | s99R21.6 | 3378 | , | stop |  |  |
| 264 | s99R21.7 | 3014 | en | S | AGREE | en |
| 265 | s99R21.8 | 2130 | attend | S | AGREE | attend |
| 266 | s99R21.9 | 2087 | -ant | S | AGREE | ant |
| 267 | s99R21.10 | 62 | il | S | AGREE | il |
| 268 | s99R21.11 | 1288 | ser- | S | AGREE | ser |
| 269 | s99R21.12 | 630 | -oit | S | AGREE | oit |
| 270 | s99R21.13 | 3178 | ? | N | GAP G2 | slot: extreme |
| 271 | s99R22.1 | 411 | -ment | S | AGREE | ment |
| 272 | s99R22.2 | 2834 | difficile | T | DIFFER D2 | slot: difficil |
| 273 | s99R22.3 | 2732 | d' | S | AGREE | d |
| 274 | s99R22.4 | 2175 | avoir | S | AGREE | avoir |
| 275 | s99R22.5 | 1403 | sur | S | AGREE | sur |
| 276 | s99R22.6 | 2321? | (cela?) doubtful digit | S | GAP G3 | slot: cela |
| 277 | s99R22.7 | 1560 | une | S | AGREE | une |
| 278 | s99R22.8 | 2423? | (communi-?) doubtful digit | S | GAP G3 | slot: communi |
| 279 | s99R22.9 | 2264 | ca- | S | AGREE | ca |
| 280 | s99R22.10 | 1484 | -tion | S | AGREE | tion |
| 281 | s99R22.11 | 1388 | suiv- | P | AGREE | suiv |
| 282 | s99R22.12 | 245 | -lo- | T | DIFFER D4 | slot: ie |
| 283 | s100L01.1 | 3378 | , | stop |  |  |
| 284 | s100L01.2 | 2266 | ce | S | AGREE | ce |
| 285 | s100L01.3 | 501 | n'est | S | AGREE | n'est |
| 286 | s100L01.4 | 1021 | que | S | AGREE | que |
| 287 | s100L01.5 | 242 | le | S | AGREE | le |
| 288 | s100L01.6 | 17 | hazard- | T | AGREE | hazard |
| 289 | s100L01.7 | 1022 | qui | S | AGREE | qui |
| 290 | s100L01.8 | 317? | (m'?) doubtful digit | S | GAP G3 | slot: m' |
| 291 | s100L01.9 | 1806 | a | S | AGREE | a |
| 292 | s100L01.10 | 3232 | favori- | P | AGREE | favori |
| 293 | s100L01.11 | 1235 | -se | S | AGREE | sé |
| 294 | s100L01.12 | 2751 | dans | S | AGREE | dans |
| 295 | s100L01.13 | 218 | l' | S | AGREE | l |
| 296 | s100L01.14 | 618 | occasion | S | AGREE | occasion |
| 297 | s100L01.15 | 2734 | de | S | AGREE | de |
| 298 | s100L02.1 | 2337 | cet | S | AGREE | cet |
| 299 | s100L02.2 | 2174 | avis | S | AGREE | avis |
| 300 | s100L02.3 | 1502 | toujours | S | AGREE | toujours |
| 301 | s100L02.4 | 2231 | bien | S | AGREE | bien |
| 302 | s100L02.5 | 3262 | fonde- | S | AGREE | fondé |
| 303 | s100L02.6 | 3381 | . | stop |  |  |
| 304 | s100L02.7 | 3371 | [¶] | stop |  |  |
| 305 | s100L02.8 | 65 | il_est | S | AGREE | Il est |
| 306 | s100L02.9 | 484 | -né | S | DIFFER D4 | slot: plus |
| 307 | s100L02.10 | 1021 | que | S | AGREE | que |
| 308 | s100L02.11 | 701 | -pro- | S | AGREE | pro |
| 309 | s100L02.12 | 2203 | Ba- | P | AGREE | ba |
| 310 | s100L02.13 | 2210 | -ble | P | AGREE | ble |
| 311 | s100L02.14 | 3378 | , | stop |  |  |
| 312 | s100L03.1 | 1021 | que | S | AGREE | que |
| 313 | s100L03.2 | 242 | le | S | AGREE | le |
| 314 | s100L03.3 | 1207 | Roi | S | AGREE | Roi |
| 315 | s100L03.4 | 2734 | de | S | AGREE | de |
| 316 | s100L03.5 | 1424 | Suède | T | DIFFER D2 | slot: (empty) |
| 317 | s100L03.6 | 1806 | a | S | AGREE | a |
| 318 | s100L03.7 | 617 | obten- | P | AGREE | obten |
| 319 | s100L03.8 | 218 | l' | S | AGREE | l |
| 320 | s100L03.9 | 3013 | -em- | P | AGREE | em |
| 321 | s100L03.10 | 702 |  | none | GAP G1 | slot: pru |
| 322 | s100L03.11 | 546 | -nt | S | AGREE | nt |
| 323 | s100L03.12 | 2734 | de | S | AGREE | de |
| 324 | s100L03.13 | 2830 | deux | S | AGREE | deux |
| 325 | s100L03.14 | 428\_a | mill- | P | AGREE | mill |
| 326 | s100L03.15 | 127 | -ion | S | AGREE | ion |
| 327 | s100L04.1 | 1230 | -s | S | AGREE | s |
| 328 | s100L04.2 | 1230? | (-s?) doubtful digit | S | GAP G3 | slot: (empty) |
| 329 | s100L04.3 | 2732 | d' | S | AGREE | d |
| 330 | s100L04.4 | 3036? | (écus?) doubtful digit | P | GAP G3 | slot: 'écus |
| 331 | s100L04.5 | 2770 | de_la | S | AGREE | de la |
| 332 | s100L04.6 | 2203 | Ba- | P | AGREE | ba |
| 333 | s100L04.7 | 481 | -n | P | AGREE | n |
| 334 | s100L04.8 | 1021 | que | S | AGREE | que |
| 335 | s100L04.9 | 1208\_c | Royal | T | AGREE | Royal |
| 336 | s100L04.10 | ^242 | le | S | DIFFER D4 | slot: e, car [shared by 2 groups] |
| 337 | s100L04.11 | ^3378 | , | stop |  |  |
| 338 | s100L04.12 | 2308? | (car-?) doubtful digit | S | GAP G3 | slot: e, car [shared by 2 groups] |
| 339 | s100L04.13 | 242 | le | S | AGREE | le |
| 340 | s100L04.14 | 1207 | Roi | S | AGREE | Roi |
| 341 | s100L04.15 | 482 | n' | S | AGREE | n |
| 342 | s100L05.1 | 3305? | (-ga-?) doubtful digit | S | GAP G3 | slot: tre |
| 343 | s100L05.2 | 741 | pas | S | AGREE | pas |
| 344 | s100L05.3 | 2840 | directe | S | AGREE | directe |
| 345 | s100L05.4 | 411 | -ment | S | AGREE | ment |
| 346 | s100L05.5 | 2751 | dans | S | AGREE | dans |
| 347 | s100L05.6 | 2734 | de | S | AGREE | de |
| 348 | s100L05.7 | 724 | pareils | P | DIFFER D2 | slot: pareilles |
| 349 | s100L05.8 | 514 | négoci- | P | AGREE | negoci |
| 350 | s100L05.9 | 2126 | -ation | S | AGREE | ation |
| 351 | s100L05.10 | 3378 | , | stop |  |  |
| 352 | s100L05.11 | 2226 | beaucoup | S | AGREE | beaucoup |
| 353 | s100L05.12 | 451 | moins | S | AGREE | moins |
| 354 | s100L05.13 | 2338 | cette | S | AGREE | cette |
| 355 | s100L05.14 | 1336? | ? | N | GAP G4 | slot: somme |
| 356 | s100L06.1 | 2137 | aur- | P | AGREE | aur |
| 357 | s100L06.2 | 630 | -oit | S | AGREE | oit |
| 358 | s100L06.3 | 3053 | elle | S | AGREE | elle |
| 359 | s100L06.4 | 3134 | été | S | AGREE | été |
| 360 | s100L06.5 | 2124\_b | none; bare 2124=assister/T; rule gives (assist-~) | none | GAP G5 | slot: assig [shared by 2 groups] |
| 361 | s100L06.6 | 3304? | (-g?) doubtful digit | P | GAP G3 | slot: assig [shared by 2 groups] |
| 362 | s100L06.7 | 482 | n' | S | AGREE | n |
| 363 | s100L06.8 | 3000 | -é | S | AGREE | e |
| 364 | s100L06.9 | 1403 | sur | S | AGREE | sur |
| 365 | s100L06.10 | 1337 | son | S | AGREE | son |
| 366 | s100L06.11 | 1532 |  | none | GAP G1 | slot: trésor |
| 367 | s100L06.12 | 3377 | : | stop |  |  |
| 368 | s100L06.13 | 240 | la | S | AGREE | la |
| 369 | s100L06.14 | 2840 | directe | S | DIFFER D2 | slot: direct |
| 370 | s100L07.1 | 127 | -ion | S | AGREE | ion |
| 371 | s100L07.2 | 2770 | de_la | S | AGREE | de la |
| 372 | s100L07.3 | 2203 | Ba- | P | AGREE | ba |
| 373 | s100L07.4 | 481 | -n | P | AGREE | n |
| 374 | s100L07.5 | 1021 | que | S | AGREE | que |
| 375 | s100L07.6 | 2751 | dans | S | AGREE | dans |
| 376 | s100L07.7 | 2266 | ce | S | AGREE | ce |
| 377 | s100L07.8 | 2315? |  | none | GAP G4 | slot: cas |
| 378 | s100L07.9 | 240 | la | S | AGREE | là |
| 379 | s100L07.10 | 2842 | dispos- | P | DIFFER D4 | slot: doit song [shared by 2 groups] |
| 380 | s100L07.11 | 1340 |  | none | GAP G1 | slot: doit song [shared by 2 groups] |
| 381 | s100L07.12 | 3017 | -er | S | AGREE | er |
| 382 | s100L07.13 | 1806 | a | S | AGREE | à |
| 383 | s100L07.14 | 240 | la | S | AGREE | la |
| 384 | s100L07.15 | 1404 | sûre | S | AGREE | sure |
| 385 | s100L08.1 | 1440 | -te- | S | AGREE | té |
| 386 | s100L08.2 | 2803 | des | S | AGREE | des |
| 387 | s100L08.3 | 3071 | engag- | P | AGREE | engag |
| 388 | s100L08.4 | 410 | -mens | P | AGREE | mens |
| 389 | s100L08.5 | 3020 | et | S | AGREE | et |
| 390 | s100L08.6 | 407 | même | S | AGREE | même |
| 391 | s100L08.7 | 3014 | en | S | AGREE | en |
| 392 | s100L08.8 | 3145 | être | S | AGREE | être |
| 393 | s100L08.9 | 301 | lui | S | AGREE | lui |
| 394 | s100L08.10 | 407 | même | S | AGREE | même |
| 395 | s100L08.11 | 1158 | -res | P | AGREE | res |
| 396 | s100L08.12 | 680 | -po- | P | AGREE | po |
| 397 | s100L08.13 | 481 | -n | P | AGREE | n |
| 398 | s100L08.14 | 1233 | sa | S | AGREE | sa |
| 399 | s100L08.15 | 2210 | -ble | P | AGREE | ble |
| 400 | s100L08.16 | 3377 | : | stop |  |  |
| 401 | s100L09.1 | 70 | il_y_a | S | AGREE | il y a |
| 402 | s100L09.2 | 2848 |  | none | GAP G1 | slot: diverse |
| 403 | s100L09.3 | 3018 | -s | S | AGREE | s |
| 404 | s100L09.4 | 838 | pré- | T | AGREE | pre |
| 405 | s100L09.5 | 586 | -som- | T | AGREE | som |
| 406 | s100L09.6 | 1484 | -tion | S | AGREE | tion |
| 407 | s100L09.7 | 1021 | que | S | AGREE | que |
| 408 | s100L09.8 | 2337 | cet | S | AGREE | cet |
| 409 | s100L09.9 | 3013 | -em- | P | AGREE | em |
| 410 | s100L09.10 | 878\_c | pru- | P | AGREE | pru |
| 411 | s100L09.11 | 546 | -nt | S | AGREE | nt |
| 412 | s100L09.12 | 2770 | de_la | S | AGREE | de la |
| 413 | s100L09.13 | 2203 | Ba- | P | AGREE | ba |
| 414 | s100L09.14 | 481 | -n | P | AGREE | n |
| 415 | s100L09.15 | 1021 | que | S | AGREE | que |
| 416 | s100L09.16 | 3128 | est | S | AGREE | est |
| 417 | s100L10.1 | 3038 | effecti- | P | AGREE | effecti |
| 418 | s100L10.2 | 1577 | -ve | S | AGREE | ve |
| 419 | s100L10.3 | 411 | -ment | S | AGREE | ment |
| 420 | s100L10.4 | 2118 | arriv- | S | AGREE | arriv |
| 421 | s100L10.5 | 3020 | et | S | AGREE | et |
| 422 | s100L10.6 | 407 | même | S | AGREE | même |
| 423 | s100L10.7 | 1303 | ses | S | AGREE | ses |
| 424 | s100L10.8 | 638 | opér- | T | AGREE | oper |
| 425 | s100L10.9 | 2126 | -ation | S | AGREE | ation |
| 426 | s100L10.10 | 2788 | depuis | S | AGREE | depuis |
| 427 | s100L10.11 | 784 | plus | S | AGREE | plus |
| 428 | s100L10.12 | 2734 | de | S | AGREE | de |
| 429 | s100L10.13 | 3406 |  | none | GAP G1 | slot: 6 |
| 430 | s100L10.14 | 1273 | semaine | P | AGREE | semaine |
| 431 | s100L10.15 | 242 | le | S | AGREE | le |
| 432 | s100L11.1 | 3264 | font | P | AGREE | font |
| 433 | s100L11.2 | 844 | présum- | S | AGREE | presum |
| 434 | s100L11.3 | 3017 | -er | S | AGREE | er |
| 435 | s100L11.4 | \~3377 | : | stop |  |  |
| 436 | s100L11.5 | 280 | l'on | S | AGREE | l'on |
| 437 | s100L11.6 | 1127 | remarque | S | AGREE | remarque |
| 438 | s100L11.7 | 2732 | d' | S | AGREE | d |
| 439 | s100L11.8 | 2057 | ailleurs | S | AGREE | ailleurs |
| 440 | s100L11.9 | 1021 | que | S | AGREE | que |
| 441 | s100L11.10 | 242 | le | S | AGREE | le |
| 442 | s100L11.11 | 1207 | Roi | S | AGREE | Roi |
| 443 | s100L11.12 | 2734 | de | S | AGREE | de |
| 444 | s100L11.13 | 1424 | Suède | T | DIFFER D2 | slot: (empty) |
| 445 | s100L11.14 | 3128 | est | S | AGREE | est |
| 446 | s100L12.1 | 2045? | (affaire?) doubtful digit | S | GAP G3 | slot: actuelle |
| 447 | s100L12.2 | 411 | -ment | S | AGREE | ment |
| 448 | s100L12.3 | 784 | plus | S | AGREE | plus |
| 449 | s100L12.4 | 3014 | en | S | AGREE | en |
| 450 | s100L12.5 | 2460 | considér- | P | AGREE | consi: der |
| 451 | s100L12.6 | 2126 | -ation | S | AGREE | ation |
| 452 | s100L12.7 | 1021 | que | S | AGREE | que |
| 453 | s100L12.8 | 50 | jamais | S | AGREE | jamais |
| 454 | s100L12.9 | 2136 | auprès | S | AGREE | auprès |
| 455 | s100L12.10 | 2737 | -du | S | AGREE | du |
| 456 | s100L12.11 | 1207 | Roi | S | AGREE | Roi |
| 457 | s100L12.12 | 2734 | de | S | AGREE | de |
| 458 | s100L12.13 | 878 | Prusse | S | AGREE | Prusse |
| 459 | s100L12.14 | 3378 | , | stop |  |  |
| 460 | s100L13.1 | 361 | mais | S | AGREE | mais |
| 461 | s100L13.2 | 2532? |  | none | GAP G4 | slot: certaine |
| 462 | s100L13.3 | 411 | -ment | S | AGREE | ment |
| 463 | s100L13.4 | 2038 |  | none | GAP G1 | slot: cette |
| 464 | s100L13.5 | 2460 | considér- | P | AGREE | consider |
| 465 | s100L13.6 | 2126 | -ation | S | AGREE | ation |
| 466 | s100L13.7 | 482 | n' | S | AGREE | n |
| 467 | s100L13.8 | 1806 | a | S | AGREE | a |
| 468 | s100L13.9 | 2132 | aucune | S | DIFFER D2 | slot: ucun |
| 469 | s100L13.10 | 3262 | fonde- | S | AGREE | fonde |
| 470 | s100L13.11 | 411 | -ment | S | AGREE | ment |
| 471 | s100L13.12 | 1021 | que | S | AGREE | que |
| 472 | s100L13.13 | 725? |  | none | GAP G4 | slot: par ce qu'il |
| 473 | s100L13.14 | 1235 | -se | S | AGREE | se |
| 474 | s100L13.15 | 458 | montr- | T | AGREE | montr |
| 475 | s100L14.1 | 3075? |  | none | GAP G4 | slot: e ennemi ze [shared by 2 groups] |
| 476 | s100L14.2 | 1783? | (-ze-?) doubtful digit | T | GAP G3 | slot: e ennemi ze [shared by 2 groups] |
| 477 | s100L14.3 | 242 | le | S | AGREE | lé |
| 478 | s100L14.4 | 2770\_a | de_l' | S | AGREE | de l |
| 479 | s100L14.5 | 76 | Impératrice | S | AGREE | Imperatrice |
| 480 | s100L14.6 | 2734 | de | S | AGREE | de |
| 481 | s100L14.7 | 1222 | Russe | S | DIFFER D2 | slot: Russie [shared by 2 groups] |
| 482 | s100L14.8 | 43? | (ja-?) doubtful digit | P | GAP G3 | slot: Russie [shared by 2 groups] |
| 483 | s100L14.9 | 3381 | . | stop |  |  |
| 484 | s100L14.10 | 256 | les | S | AGREE | Les |
| 485 | s100L14.11 | 2168 | avant | S | AGREE | avant |
| 486 | s100L14.12 | 1021 | que | S | AGREE | que |
| 487 | s100L14.13 | 242 | le | S | AGREE | le |
| 488 | s100L14.14 | 33?38 | (générale-?) doubtful digit | P | GAP G3 | slot: General Num [shared by 2 groups] |
| 489 | s100L14.15 | 5?48\_c |  | none | GAP G4 | slot: General Num [shared by 2 groups] |
| 490 | s100L15.1 | 1275 | -sen | P | AGREE | sen |
| 491 | s100L15.2 | 1806 | a | S | AGREE | a |
| 492 | s100L15.3 | 617 | obten- | P | AGREE | obten |
| 493 | s100L15.4 | 1551 | -u- | S | AGREE | u |
| 494 | s100L15.5 | 1403 | sur | S | AGREE | sur |
| 495 | s100L15.6 | 256 | les | S | AGREE | les |
| 496 | s100L15.7 | 1424\_a | Suéd- | T | DIFFER D2 | slot: Sved |
| 497 | s100L15.8 | 627 | -ois | S | AGREE | ois |
| 498 | s100L15.9 | 2751 | dans | S | AGREE | dans |
| 499 | s100L15.10 | 240 | la | S | AGREE | la |
| 500 | s100L15.11 | 2802 | dernier | S | AGREE | dernier |
| 501 | s100L15.12 | 2126 | -ation | S | DIFFER D2 | slot: e action |
| 502 | s100L15.13 | 3020 | et | S | AGREE | et |
| 503 | s100L15.14 | 218 | l' | S | AGREE | l |
| 504 | s100L15.15 | 3000 | -é | S | AGREE | é |
| 505 | s100L15.16 | 2272 | -che- | S | AGREE | che |
| 506 | s100L16.1 | 2262 | -c | S | AGREE | c |
| 507 | s100L16.2 | 1021 | que | S | AGREE | que |
| 508 | s100L16.3 | 240 | la | S | AGREE | la |
| 509 | s100L16.4 | 3256\_c | flo- | T | AGREE | flo |
| 510 | s100L16.5 | 1435 | -t- | S | AGREE | t |
| 511 | s100L16.6 | 1440 | -te- | S | AGREE | te |
| 512 | s100L16.7 | 1424\_a | Suéd- | T | DIFFER D2 | slot: Svedoise [shared by 2 groups] |
| 513 | s100L16.8 | 628 |  | none | GAP G1 | slot: Svedoise [shared by 2 groups] |
| 514 | s100L16.9 | 2852 | doit | S | AGREE | doit |
| 515 | s100L16.10 | 2175 | avoir | S | AGREE | avoir |
| 516 | s100L16.11 | 1343? |  | none | GAP G4 | slot: souff |
| 517 | s100L16.12 | 3017 | -er | S | AGREE | er |
| 518 | s100L16.13 | 1440 | -te- | S | AGREE | te |
| 519 | s100L16.14 | 3014 | en | S | AGREE | en |
| 520 | s100L17.1 | 2802 | dernier | S | AGREE | dernier |
| 521 | s100L17.2 | 267 | lieu | S | AGREE | lieu |
| 522 | s100L17.3 | 838 | pré- | T | AGREE | prè |
| 523 | s100L17.4 | 2734 | de | S | AGREE | de |
| 524 | s100L17.5 | 105?7 | (-re?) doubtful digit | S | GAP G3 | slot: Reval [shared by 2 groups] |
| 525 | s100L17.6 | 1605\_c |  | none | GAP G6 | slot: Reval [shared by 2 groups] |
| 526 | s100L17.7 | 3378 | , | stop |  |  |
| 527 | s100L17.8 | 1403 | sur | S | AGREE | sur |
| 528 | s100L17.9 | 1044 | quoi | S | AGREE | quoi |
| 529 | s100L17.10 | 456 | Mr | S | AGREE | Mr |
| 530 | s100L17.11 | 20\_c | He- | S | AGREE | He |
| 531 | s100L17.12 | 1051 | qu'on | S | DIFFER D4 | slot: r |
| 532 | s100L17.13 | 1550 | -tz- | P | AGREE | tz |
| 533 | s100L17.14 | 2250\_c | -ber- | S | AGREE | ber |
| 534 | s100L17.15 | 3374? | /: | stop |  |  |
| 535 | s100L17.16 | 1806 | a | S | AGREE | a |
| 536 | s100L17.17 | 2768 | déjà | S | AGREE | deja |
| 537 | s100L18.1 | 242 | le | S | AGREE | le |
| 538 | s100L18.2 | 2816 | détail | P | AGREE | detail |
| 539 | s100L18.3 | 3378 | , | stop |  |  |
| 540 | s100L18.4 | 1064 |  | none | GAP G1 | slot: rabais |
| 541 | s100L18.5 | 1281 | sent- | P | AGREE | sent |
| 542 | s100L18.6 | 2734 | de | S | AGREE | de |
| 543 | s100L18.7 | 2226 | beaucoup | S | AGREE | beaucoup |
| 544 | s100L18.8 | 256 | les | S | AGREE | les |
| 545 | s100L18.9 | 2830 | deux | S | AGREE | deux |
| 546 | s100L18.10 | 834 | premier | S | AGREE | premier |
| 547 | s100L18.11 | 1382 | succès | S | AGREE | succés |
| 548 | s100L18.12 | 2734 | de | S | AGREE | de |
| 549 | s100L18.13 | 2266 | ce | S | AGREE | ce |
| 550 | s100L18.14 | 853\_b | prin- | T | AGREE | prin |
| 551 | s100L19.1 | 1466 | temps | S | DIFFER D2 | slot: tems |
| 552 | s100L19.2 | 2803 | des | S | AGREE | des |
| 553 | s100L19.3 | 1424\_a | Suéd- | T | DIFFER D2 | slot: Sved |
| 554 | s100L19.4 | 627 | -ois | S | AGREE | ois |
| 555 | s100L19.5 | 1403 | sur | S | AGREE | sur |
| 556 | s100L19.6 | 256 | les | S | AGREE | les |
| 557 | s100L19.7 | 1222 | Russe | S | AGREE | Russe |
| 558 | s100L19.8 | 3018 | -s | S | AGREE | s |
| 559 | s100L19.9 | 3381 | . | stop |  |  |
| 560 | s100L19.10 | 550 | ? | N | GAP G2 | slot: (empty) [shared by 2 groups] |
| 561 | s100L19.11 | 118? | (intention?) doubtful digit | S | GAP G3 | slot: (empty) [shared by 2 groups] |
| 562 | s100L19.12 | 3371 | [¶] | stop |  |  |
| 563 | s100L19.13 | 62 | il | S | AGREE | Il |
| 564 | s100L19.14 | 701 | -pro- | S | DIFFER D4 | slot: paroitra [shared by 2 groups] |
| 565 | s100L19.15 | 1445 |  | none | GAP G1 | slot: paroitra [shared by 2 groups] |
| 566 | s100L20.1 | 2751 | dans | S | AGREE | dans |
| 567 | s100L20.2 | 763 | peu | S | AGREE | peu |
| 568 | s100L20.3 | 1560 | une | S | AGREE | une |
| 569 | s100L20.4 | 2073 |  | none | GAP G1 | slot: ample ordonnance [shared by 3 groups] |
| 570 | s100L20.5 | 643 |  | none | GAP G1 | slot: ample ordonnance [shared by 3 groups] |
| 571 | s100L20.6 | 2082 | -ence | S | DIFFER D2 | slot: ample ordonnance [shared by 3 groups] |
| 572 | s100L20.7 | 2737 | -du | S | AGREE | du |
| 573 | s100L20.8 | 1207 | Roi | S | AGREE | Roi |
| 574 | s100L20.9 | 2734 | de | S | AGREE | de |
| 575 | s100L20.10 | 878 | Prusse | S | AGREE | Prusse |
| 576 | s100L20.11 | 3014 | en | S | AGREE | en |
| 577 | s100L20.12 | 1037 | quelque | S | AGREE | quelque |
| 578 | s100L20.13 | 3185 | fe- | P | AGREE | fe |
| 579 | s100L20.14 | 1551 | -u- | S | AGREE | u |
| 580 | s100L21.1 | 62 | il | S | AGREE | il |
| 581 | s100L21.2 | 256 | les | S | AGREE | les |
| 582 | s100L21.3 | ^3378 | , | stop |  |  |
| 583 | s100L21.4 | 1022 | qui | S | AGREE | qui |
| 584 | s100L21.5 | 2852 | doit | S | AGREE | doit |
| 585 | s100L21.6 | 2467\_a | none; bare 2467=contenu/S; rule gives (conten-~) | none | GAP G5 | slot: conten |
| 586 | s100L21.7 | 134 | -ir | S | AGREE | ir |
| 587 | s100L21.8 | 256 | les | S | AGREE | les |
| 588 | s100L21.9 | 114\_a | instru- | P | AGREE | instru |
| 589 | s100L21.10 | 2262 | -c | S | AGREE | c |
| 590 | s100L21.11 | 1484 | -tion | S | AGREE | tion |
| 591 | s100L21.12 | 2816 | détail | P | AGREE | detail |
| 592 | s100L21.13 | 242 | le | S | AGREE | lé |
| 593 | s100L21.14 | 3018 | -s | S | AGREE | s |
| 594 | s100L21.15 | 814 | pour | S | AGREE | pour |
| 595 | s100L22.1 | 242 | le | S | AGREE | le |
| 596 | s100L22.2 | 431 | Ministère | S | AGREE | Ministère |
| 597 | s100L22.3 | 1022 | qui | S | AGREE | qui |
| 598 | s100L22.4 | 2424 |  | none | GAP G1 | slot: compose |
| 599 | s100L22.5 | 242 | le | S | AGREE | le |
| 600 | s100L22.6 | 2453 |  | none | GAP G1 | slot: Conseil |
| 601 | s100L22.7 | 2732 | d' | S | AGREE | d |
| 602 | s100L22.8 | 3133 | état | S | DIFFER D3 | slot: '[État?] |
| 603 | s100L22.9 | 3020 | et | S | AGREE | et |
| 604 | s100L22.10 | 1388 | suiv- | P | AGREE | suiv |
| 605 | s100L22.11 | 2087 | -ant | S | AGREE | ant |
| 606 | s100L22.12 | 256 | les | S | AGREE | les |
| 607 | s100L22.13 | 103?5? | (-quelle?) doubtful digit | P | GAP G3 | slot: (empty) |
| 608 | s100L22.14 | 242 | le | S | AGREE | le |
| 609 | s100L22.15 | 1207 | Roi | S | AGREE | Roi |
| 610 | s100L23.1 | 2855 | donn- | S | AGREE | donn |
| 611 | s100L23.2 | 788 | point | S | DIFFER D4 | slot: e plus d' |
| 612 | s100L23.3 | 2008 | au | S | AGREE | au |
| 613 | s100L23.4 | 1443 | -to- | P | AGREE | to |
| 614 | s100L23.5 | 1060 | -ri- | S | AGREE | ri |
| 615 | s100L23.6 | 1440 | -te- | S | AGREE | té |
| 616 | s100L23.7 | 2008 | au | S | AGREE | au |
| 617 | s100L23.8 | 2847 | dit | S | AGREE | dit |
| 618 | s100L23.9 | 2433 | concerne | P | DIFFER D4 | slot: Conseil |
| 619 | s100L23.10 | 3378 | , | stop |  |  |
| 620 | s100L23.11 | 2732 | d' | S | AGREE | d |
| 621 | s100L23.12 | 2032 |  | none | GAP G1 | slot: 'agi |
| 622 | s100L23.13 | 1054 | -r- | P | AGREE | r |
| 623 | s100L24.1 | 3020 | et | S | AGREE | et |
| 624 | s100L24.2 | 2734 | de | S | AGREE | de |
| 625 | s100L24.3 | 2760 | déci- | P | AGREE | deci |
| 626 | s100L24.4 | 2801 | der- | S | AGREE | der |
| 627 | s100L24.5 | 780 | pleine- | T | AGREE | pleine |
| 628 | s100L24.6 | 411 | -ment | S | AGREE | ment |
| 629 | s100L24.7 | 2737 | -du | S | AGREE | du |
| 630 | s100L24.8 | 1072\_a |  | none | GAP G6 | slot: ran |
| 631 | s100L24.9 | 1435 | -t- | S | AGREE | t |
| 632 | s100L24.10 | 1337 | son | S | AGREE | son |
| 633 | s100L24.11 | 2020 |  | none | GAP G1 | slot: absen |
| 634 | s100L24.12 | 2266 | ce | S | AGREE | ce |
| 635 | s100R01.1 | 2751 | dans | S | AGREE | dans |
| 636 | s100R01.2 | 1505 | tous | S | AGREE | tous |
| 637 | s100R01.3 | 256 | les | S | AGREE | les |
| 638 | s100R01.4 | 2315? |  | none | GAP G4 | slot: cas |
| 639 | s100R01.5 | 1022 | qui | S | AGREE | qui |
| 640 | s100R01.6 | 2433 | concerne | P | AGREE | concerne |
| 641 | s100R01.7 | 3077 | -ent | S | DIFFER D4 | slot: nt |
| 642 | s100R01.8 | 218 | l' | S | AGREE | l |
| 643 | s100R01.9 | 1811 | ad- | S | AGREE | ad |
| 644 | s100R01.10 | 432\_a | -ministr- | T | AGREE | ministr |
| 645 | s100R01.11 | 2126 | -ation | S | AGREE | ation |
| 646 | s100R01.12 | 116 | in- | S | AGREE | in |
| 647 | s100R01.13 | 1440 | -te- | S | AGREE | te |
| 648 | s100R01.14 | 1060 | -ri- | S | AGREE | ri |
| 649 | s100R01.15 | 3152 | -eur | S | AGREE | eur |
| 650 | s100R02.1 | 3000 | -é | S | AGREE | e |
| 651 | s100R02.2 | 2734 | de | S | AGREE | de |
| 652 | s100R02.3 | 1303 | ses | S | AGREE | ses |
| 653 | s100R02.4 | 3133 | état | S | AGREE | état |
| 654 | s100R02.5 | 3020 | et | S | DIFFER D4 | slot: s |
| 655 | s100R02.6 | 604 | ou | S | AGREE | où |
| 656 | s100R02.7 | 62 | il | S | AGREE | il |
| 657 | s100R02.8 | 482 | n' | S | AGREE | n |
| 658 | s100R02.9 | 3014 | en | S | AGREE | en |
| 659 | s100R02.10 | 3158\_c | none; bare 3158=exceptions/T; rule gives (excepti-~) | none | GAP G5 | slot: except |
| 660 | s100R02.11 | 3000 | -é | S | AGREE | e |
| 661 | s100R02.12 | \~1021 | que | S | AGREE | que |
| 662 | s100R02.13 | \~256 | les | S | AGREE | les |
| 663 | s100R02.14 | 2045 | affaire | S | AGREE | affaire |
| 664 | s100R02.15 | 881 | publi- | P | AGREE | publi |
| 665 | s100R02.16 | 1021 | que | S | AGREE | que |
| 666 | s100R03.1 | 604 | ou | S | AGREE | ou |
| 667 | s100R03.2 | 800 | politique | P | AGREE | politique |
| 668 | s100R03.3 | 1022 | qui | S | AGREE | qui |
| 669 | s100R03.4 | 1166 | reste | P | AGREE | reste |
| 670 | s100R03.5 | 2008 | au | S | AGREE | au |
| 671 | s100R03.6 | 1164 |  | none | GAP G1 | slot: ressort |
| 672 | s100R03.7 | 2737 | -du | S | AGREE | du |
| 673 | s100R03.8 | 431 | Ministère | S | AGREE | Ministère |
| 674 | s100R03.9 | 2734 | de | S | DIFFER D4 | slot: du Cabinet [shared by 2 groups] |
| 675 | s100R03.10 | 2787 |  | none | GAP G1 | slot: du Cabinet [shared by 2 groups] |
| 676 | s100R03.11 | 604 | ou | S | AGREE | ou |
| 677 | s100R03.12 | 714 | par | S | AGREE | par |
| 678 | s100R03.13 | 2457 | conséquent | S | AGREE | consequent |
| 679 | s100R03.14 | 218 | l' | S | AGREE | l |
| 680 | s100R03.15 | 2008 | au | S | AGREE | au |
| 681 | s100R03.16 | 1441 |  | none | GAP G1 | slot: to |
| 682 | s100R04.1 | 1060 | -ri- | S | AGREE | ri |
| 683 | s100R04.2 | 1440 | -te- | S | AGREE | té |
| 684 | s100R04.3 | 2734 | de | S | AGREE | de |
| 685 | s100R04.4 | 456 | Mr | S | AGREE | Mr |
| 686 | s100R04.5 | 1 | -h- | P | AGREE | H |
| 687 | s100R04.6 | 3017 | -er | S | AGREE | er |
| 688 | s100R04.7 | 1550? | (-tz-?) doubtful digit | P | GAP G3 | slot: tz |
| 689 | s100R04.8 | 2204 | -be | P | AGREE | be |
| 690 | s100R04.9 | 1054 | -r- | P | AGREE | r |
| 691 | s100R04.10 | 3304 | -g | P | AGREE | g |
| 692 | s100R04.11 | 1288 | ser- | S | AGREE | ser |
| 693 | s100R04.12 | 2021 | absolu- | P | AGREE | absolu |
| 694 | s100R04.13 | 3000 | -é | S | AGREE | ë |
| 695 | s100R04.14 | 3381 | . | stop |  |  |
| 696 | s100R04.15 | 242 | le | S | AGREE | Le |
| 697 | s100R05.1 | 853 | Prince | S | DIFFER D1 | slot: Pce |
| 698 | s100R05.2 | 43 | ja- | P | AGREE | Ja |
| 699 | s100R05.3 | 2212 | -blo- | P | AGREE | bło |
| 700 | s100R05.4 | 486 | -no- | P | AGREE | no |
| 701 | s100R05.5 | 1755 | -wski | P | AGREE | wski |
| 702 | s100R05.6 | 317 | m' | S | AGREE | m |
| 703 | s100R05.7 | 1806 | a | S | AGREE | a |
| 704 | s100R05.8 | 2423? | (communi-?) doubtful digit | S | GAP G3 | slot: communi |
| 705 | s100R05.9 | 1021 | que | S | AGREE | qué |
| 706 | s100R05.10 | 240 | la | S | AGREE | la |
| 707 | s100R05.11 | 540\_b | none; bare 540=notre/S; rule gives (not-~) | none | GAP G5 | slot: not |
| 708 | s100R05.12 | 3000 | -é | S | AGREE | e |
| 709 | s100R05.13 | 1130 | remis | P | AGREE | remis |
| 710 | s100R05.14 | 2008 | au | S | AGREE | au |
| 711 | s100R05.15 | 380 | marqu- | P | AGREE | Marqu |
| 712 | s100R05.16 | 136 | -mis- | T | DIFFER D4 | slot: is |
| 713 | s100R06.1 | 246 | Lu- | P | AGREE | Lu |
| 714 | s100R06.2 | 2272 | -che- | S | AGREE | che |
| 715 | s100R06.3 | 1237 | si | S | AGREE | si |
| 716 | s100R06.4 | 485 | -ni | S | AGREE | ni |
| 717 | s100R06.5 | 3377 | : | stop |  |  |
| 718 | s100R06.6 | 3053 | elle | S | AGREE | elle |
| 719 | s100R06.7 | 1806 | a | S | AGREE | a |
| 720 | s100R06.8 | 1250 | sans | S | AGREE | sans |
| 721 | s100R06.9 | 2858 | doute | S | AGREE | doute |
| 722 | s100R06.10 | 1055 | -ra | S | AGREE | ra |
| 723 | s100R06.11 | 804 | -port- | S | AGREE | port |
| 724 | s100R06.12 | 1806 | a | S | AGREE | à |
| 725 | s100R06.13 | 218 | l' | S | AGREE | l |
| 726 | s100R06.14 | 114 | instrui- | S | DIFFER D2 | slot: 'instru |
| 727 | s100R06.15 | 2262 | -c | S | AGREE | c |
| 728 | s100R06.16 | 1484 | -tion | S | AGREE | tion |
| 729 | s100R07.1 | 2734 | de | S | AGREE | de |
| 730 | s100R07.2 | 540 | notre | S | AGREE | notre |
| 731 | s100R07.3 | 2438 | conduite | P | AGREE | conduite |
| 732 | s100R07.4 | 1440 | -te- | S | DIFFER D4 | slot: ici [shared by 2 groups] |
| 733 | s100R07.5 | 35 |  | none | GAP G1 | slot: ici [shared by 2 groups] |
| 734 | s100R07.6 | 2751 | dans | S | AGREE | dans |
| 735 | s100R07.7 | 1508 | tout_ce_que | P | DIFFER D2 | slot: tout ce qui |
| 736 | s100R07.8 | 2433 | concerne | P | AGREE | concerne |
| 737 | s100R07.9 | 540 | notre | S | AGREE | Notre |
| 738 | s100R07.10 | 2421 |  | none | GAP G1 | slot: commerce |
| 739 | s100R07.11 | 604 | ou | S | AGREE | où |
| 740 | s100R07.12 | 240 | la | S | AGREE | la |
| 741 | s100R07.13 | 1374\_c | ? | N | GAP G2 | slot: st |
| 742 | s100R07.14 | 1060 | -ri- | S | AGREE | ri |
| 743 | s100R07.15 | 2262 | -c | S | AGREE | c |
| 744 | s100R08.1 | 1440 | -te- | S | AGREE | te |
| 745 | s100R08.2 | 613? | (objet?) doubtful digit | S | GAP G3 | slot: observ |
| 746 | s100R08.3 | 2126 | -ation | S | AGREE | ation |
| 747 | s100R08.4 | 2803 | des | S | AGREE | des |
| 748 | s100R08.5 | 3071 | engag- | P | AGREE | engag |
| 749 | s100R08.6 | 410 | -mens | P | AGREE | mens |
| 750 | s100R08.7 | 2737 | -du | S | AGREE | du |
| 751 | s100R08.8 | 1522 |  | none | GAP G1 | slot: Traité |
| 752 | s100R08.9 | 2734 | de | S | AGREE | de |
| 753 | s100R08.10 | 3454 |  | none | GAP G1 | slot: 1775. doit [shared by 2 groups] |
| 754 | s100R08.11 | 2882 |  | none | GAP G1 | slot: 1775. doit [shared by 2 groups] |
| 755 | s100R08.12 | 3145 | être | S | AGREE | être |
| 756 | s100R08.13 | 240 | la | S | AGREE | la |
| 757 | s100R08.14 | 2388? | (chose?) doubtful digit | P | GAP G3 | slot: chose princip [shared by 2 groups] |
| 758 | s100R09.1 | 855 |  | none | GAP G1 | slot: chose princip [shared by 2 groups] |
| 759 | s100R09.2 | 1818 | -ale | P | AGREE | ale |
| 760 | s100R09.3 | 3000 | -é | S | DIFFER D5 | slot: (empty) |
| 761 | s100R09.4 | 3381 | . | stop |  |  |
| 762 | s100R09.5 | 53 | j'ai | S | AGREE | J'ai |
| 763 | s100R09.6 | 1066 | raison | S | AGREE | raison |
| 764 | s100R09.7 | 2732 | d' | S | AGREE | d |
| 765 | s100R09.8 | 3145 | être | S | AGREE | être |
| 766 | s100R09.9 | 2466 | content | P | AGREE | content |
| 767 | s100R09.10 | 2737 | -du | S | AGREE | du |
| 768 | s100R09.11 | 853 | Prince | S | DIFFER D1 | slot: Pce |
| 769 | s100R09.12 | 43 | ja- | P | AGREE | Ja |
| 770 | s100R09.13 | 2213 |  | none | GAP G1 | slot: błono [shared by 2 groups] |
| 771 | s100R09.14 | 537\_a | -now- | T | DIFFER D4 | slot: błono [shared by 2 groups] |
| 772 | s100R09.15 | 1755 | -wski | P | AGREE | wski |
| 773 | s100R10.1 | 3020 | et | S | AGREE | et |
| 774 | s100R10.2 | 44 | je | S | AGREE | je |
| 775 | s100R10.3 | 218 | l' | S | AGREE | l |
| 776 | s100R10.4 | 2058 | aim- | T | AGREE | aim |
| 777 | s100R10.5 | 723 | parce_qu'ils | T | DIFFER D2 | slot: e par ce qu'il |
| 778 | s100R10.6 | 1482 | tien- | P | AGREE | tien |
| 779 | s100R10.7 | 1435 | -t- | S | AGREE | t |
| 780 | s100R10.8 | 242 | le | S | AGREE | le |
| 781 | s100R10.9 | 251 |  | none | GAP G1 | slot: langage |
| 782 | s100R10.10 | 2770 | de_la | S | AGREE | de la |
| 783 | s100R10.11 | 1088 | recon- | S | AGREE | recon |
| 784 | s100R10.12 | 2082 | -ence | S | DIFFER D2 | slot: noissance |
| 785 | s100R10.13 | 3110 | envers | P | AGREE | envers |
| 786 | s100R10.14 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 787 | s100R10.15 | 3377 | : | stop |  |  |
| 788 | s100R11.1 | 62 | il | S | AGREE | Il |
| 789 | s100R11.2 | 317 | m' | S | AGREE | m |
| 790 | s100R11.3 | 1806 | a | S | AGREE | a |
| 791 | s100R11.4 | 2847 | dit | S | AGREE | dit |
| 792 | s100R11.5 | 3065 | encore | S | DIFFER D2 | slot: encor |
| 793 | s100R11.6 | 2334 | ces | S | AGREE | ces |
| 794 | s100R11.7 | 131 | jour | S | AGREE | jour |
| 795 | s100R11.8 | 2267 | -ci- | S | AGREE | ci |
| 796 | s100R11.9 | 2170 | avec | S | AGREE | avec |
| 797 | s100R11.10 | 2226 | beaucoup | S | AGREE | beaucoup |
| 798 | s100R11.11 | 2734 | de | S | AGREE | de |
| 799 | s100R11.12 | 1113\_a |  | none | GAP G6 | slot: sincer |
| 800 | s100R11.13 | 143 | -ité | P | AGREE | ité |
| 801 | s100R11.14 | 3378 | , | stop |  |  |
| 802 | s100R11.15 | 1021 | que | S | AGREE | que |
| 803 | s100R12.1 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 804 | s100R12.2 | 2176 | avoit | S | AGREE | avoit |
| 805 | s100R12.3 | 3221 | fait | S | AGREE | fait |
| 806 | s100R12.4 | 1506 | tout | S | AGREE | tout |
| 807 | s100R12.5 | 814 | pour | S | AGREE | pour |
| 808 | s100R12.6 | 301 | lui | S | AGREE | lui |
| 809 | s100R12.7 | 3378 | , | stop |  |  |
| 810 | s100R12.8 | 407 | même | S | AGREE | même |
| 811 | s100R12.9 | 240 | la | S | AGREE | là |
| 812 | s100R12.10 | 3378 | , | stop |  |  |
| 813 | s100R12.11 | 604 | ou | S | AGREE | où |
| 814 | s100R12.12 | 2340? | (ceux?) doubtful digit | P | GAP G3 | slot: ceux |
| 815 | s100R12.13 | 1022 | qui | S | AGREE | qui |
| 816 | s100R12.14 | 1235 | -se | S | AGREE | se |
| 817 | s100R12.15 | 1576 | va | P | AGREE | va |
| 818 | s100R13.1 | 546 | -nt | S | AGREE | nt |
| 819 | s100R13.2 | 632 | -oient | S | AGREE | oient |
| 820 | s100R13.3 | 2732 | d' | S | AGREE | d |
| 821 | s100R13.4 | 3145 | être | S | AGREE | être |
| 822 | s100R13.5 | 2734 | de | S | AGREE | de |
| 823 | s100R13.6 | 1303 | ses | S | AGREE | ses |
| 824 | s100R13.7 | 2071 | ami- | S | AGREE | ami |
| 825 | s100R13.8 | 125?0 | (sans?) doubtful digit | S | GAP G3 | slot: s, étoient [shared by 2 groups] |
| 826 | s100R13.9 | 3378 | , | stop |  |  |
| 827 | s100R13.10 | 3140 | ? | N | GAP G2 | slot: s, étoient [shared by 2 groups] |
| 828 | s100R13.11 | 1166 | reste | P | AGREE | resté |
| 829 | s100R13.12 | 3018 | -s | S | AGREE | s |
| 830 | s100R13.13 | 3014 | en | S | AGREE | en |
| 831 | s100R13.14 | 2118\_a | none; bare 2118=arriv-/S; rule gives (arri-~) | none | GAP G5 | slot: arri |
| 832 | s100R14.1 | 3017 | -er | S | AGREE | er |
| 833 | s100R14.2 | 3000 | -é | S | AGREE | e |
| 834 | s100R14.3 | 3377 | : | stop |  |  |
| 835 | s100R14.4 | 1021 | que | S | AGREE | que |
| 836 | s100R14.5 | 2265\_a | -ç- | T | AGREE | c |
| 837 | s100R14.6 | 313?8 | (étoit?) doubtful digit | S | GAP G3 | slot: 'étoit VMté [shared by 2 groups] |
| 838 | s100R14.7 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: 'étoit VMté [shared by 2 groups] |
| 839 | s100R14.8 | 3378 | , | stop |  |  |
| 840 | s100R14.9 | 1022 | qui | S | AGREE | qui |
| 841 | s100R14.10 | 218 | l' | S | AGREE | l |
| 842 | s100R14.11 | 1806 | a | S | AGREE | a |
| 843 | s100R14.12 | 3221 | fait | S | AGREE | fait |
| 844 | s100R14.13 | 2167 | avanc- | S | AGREE | avanc |
| 845 | s100R14.14 | 3017 | -er | S | AGREE | er |
| 846 | s100R14.15 | 2008 | au | S | AGREE | au |
| 847 | s100R15.1 | 3322 | gra- | P | AGREE | gra |
| 848 | s100R15.2 | 2734 | de | S | AGREE | de |
| 849 | s100R15.3 | 2734 | de | S | AGREE | de |
| 850 | s100R15.4 | 318 | ma | S | AGREE | Ma |
| 851 | s100R15.5 | 46 |  | none | GAP G1 | slot: jor Gene |
| 852 | s100R15.6 | 1053 | -r | S | AGREE | r |
| 853 | s100R15.7 | 3338? | (générale-?) doubtful digit | P | GAP G3 | slot: al: VMté [shared by 2 groups] |
| 854 | s100R15.8 | 3377 | : | stop |  |  |
| 855 | s100R15.9 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: al: VMté [shared by 2 groups] |
| 856 | s100R15.10 | 1305 | seul | P | AGREE | seul |
| 857 | s100R15.11 | 3378 | , | stop |  |  |
| 858 | s100R15.12 | 1022 | qui | S | AGREE | qui |
| 859 | s100R15.13 | 218 | l' | S | AGREE | l |
| 860 | s100R15.14 | 2176 | avoit | S | AGREE | avoit |
| 861 | s100R16.1 | 528 | nomme | S | AGREE | nommé |
| 862 | s100R16.2 | 3000 | -é | S | DIFFER D5 | slot: (empty) |
| 863 | s100R16.3 | 814 | pour | S | AGREE | pour |
| 864 | s100R16.4 | 2266 | ce | S | AGREE | ce |
| 865 | s100R16.5 | 812 | poste | P | AGREE | poste |
| 866 | s100R16.6 | 35? |  | none | GAP G4 | slot: ici |
| 867 | s100R16.7 | 3020 | et | S | AGREE | et |
| 868 | s100R16.8 | 3070 | enfin | T | AGREE | enfin |
| 869 | s100R16.9 | 1021 | que | S | AGREE | que |
| 870 | s100R16.10 | 2265\_a | -ç- | T | AGREE | c |
| 871 | s100R16.11 | 3138 | étoit | S | AGREE | étoit |
| 872 | s100R16.12 | 17?06 | (Votre_Majesté?) doubtful digit | S | GAP G3 | slot: VMté [shared by 2 groups] |
| 873 | s100R16.13 | 3778 |  | none | GAP G1 | slot: VMté [shared by 2 groups] |
| 874 | s100R16.14 | 1022 | qui | S | AGREE | qui |
| 875 | s100R16.15 | 2734 | de | S | AGREE | de |
| 876 | s100R17.1 | 133?7 | (son?) doubtful digit | S | GAP G3 | slot: son |
| 877 | s100R17.2 | 701 | -pro- | S | AGREE | pro |
| 878 | s100R17.3 | 688 | pré- | P | AGREE | pre |
| 879 | s100R17.4 | 464 | mouvement | S | AGREE | mouvement |
| 880 | s100R17.5 | 218 | l' | S | AGREE | l |
| 881 | s100R17.6 | 2176 | avoit | S | AGREE | avoit |
| 882 | s100R17.7 | 2734 | de | S | AGREE | dé |
| 883 | s100R17.8 | 2268 | co- | P | AGREE | co |
| 884 | s100R17.9 | 1057 | -re | S | AGREE | re |
| 885 | s100R17.10 | 2734 | de | S | AGREE | de |
| 886 | s100R17.11 | 645? |  | none | GAP G4 | slot: l'aigle blanc [shared by 2 groups] |
| 887 | s100R17.12 | 651 |  | none | GAP G1 | slot: l'aigle blanc [shared by 2 groups] |
| 888 | s100R17.13 | 3377 | : | stop |  |  |
| 889 | s100R17.14 | 62 | il | S | AGREE | il |
| 890 | s100R17.15 | 2176\_a | none; bare 2176=avoit/S; rule gives (avoi-~) | none | GAP G5 | slot: avou [shared by 2 groups] |
| 891 | s100R18.1 | 1551? | (-u-?) doubtful digit | S | GAP G3 | slot: avou [shared by 2 groups] |
| 892 | s100R18.2 | 630 | -oit | S | AGREE | oit |
| 893 | s100R18.3 | 3014 | en | S | AGREE | en |
| 894 | s100R18.4 | 3338 | générale- | P | DIFFER D4 | slot: eral |
| 895 | s100R18.5 | 3378 | , | stop |  |  |
| 896 | s100R18.6 | 1041 | qu'il | S | AGREE | qu'il |
| 897 | s100R18.7 | 2826 | devoit | S | AGREE | devoit |
| 898 | s100R18.8 | 240 | la | S | AGREE | la |
| 899 | s100R18.9 | 784 | plus | S | AGREE | plus |
| 900 | s100R18.10 | 335?6 | (grand?) doubtful digit | S | GAP G3 | slot: grande |
| 901 | s100R18.11 | 1088 | recon- | S | AGREE | recon |
| 902 | s100R18.12 | 2082 | -ence | S | DIFFER D2 | slot: noissance |
| 903 | s100R18.13 | 1806 | a | S | AGREE | à |
| 904 | s100R18.14 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 905 | s100R18.15 | 1337 | son | S | AGREE | Son |
| 906 | s100R19.1 | 3355 | gracieux | T | AGREE | gracieux |
| 907 | s100R19.2 | 365? | (mal?) doubtful digit | P | GAP G3 | slot: Maitre |
| 908 | s100R19.3 | 3381 | . | stop |  |  |
| 909 | s100R19.4 | 557 | ? | N | TAIL T2 |  |
| 910 | s100R19.5 | 1686 | ? | N | TAIL T2 |  |
| 911 | s100R19.6 | 1781 | Za- | P | TAIL T1 |  |
| 912 | s100R19.7 | 2212 | -blo- | P | TAIL T1 |  |
| 913 | s100R19.8 | 2262 | -c | S | TAIL T1 |  |
| 914 | s100R19.9 | 183 | -ki | P | TAIL T1 |  |
| 915 | s100R19.10 | 1820 | ? | N | TAIL T2 |  |
| 916 | s100R19.11 | 3078 | ? | N | TAIL T2 |  |
| 917 | s100R19.12 | 1357. | ? | N | TAIL T2 |  |

## 2. Reading: the French as decoded from the cipher alone

Fragments are joined where the key marks them as word parts. Spelling is the key's (modern), not the clerk's. Paragraphs break at the cipher's own paragraph mark 3371.

les marqus d'- [?27], dont il a [?686] a Votre Majesté de [?2844] -er le (si?) Brandebourg di·rin·g·s ho·fen, a ma très humble pri°er·é, lui ayant gracieux° (gouverne?)·ment accor°·son ordre de [?650], exige- [?2634] ma part l'homm°age de·mes plus humbles° et respectu°eux remis·er·cimens: il est actuelment sur une de ses·tes° a 15° mille·s d'ici, mais il·né manqura pas sur la nouvelle, que je lui (donn?)·audience des gracieux° [?337?] -s doit·ition de Votre Majesté a son égard de [?425] a ses pieds° le [?1333c] -tdu de sa [?864] reconence.

les régiments de notre (garni?)·rendu° sont encore (j'ai?), mais on voir jour·né·l·le·ment des (préparatif?), qui annonç°ent une marche [?870] et même su°·Bite, -bon°·après que les circonstances l'exige·Ront: que l'on continu·cependant les négociation, c'est ce qui·né [?1345] aucune doute, la [?3284] expédition des Courier de part et d'autre en font preuve et les personne, qui jusqu'ici·né parloient de la [?3362] qu'avec [?2331], changé·ent maintenant aussi de [?251]: je n'ai pas [?532] la moins raison d'être en doute sur les nouvelle que j'ai écrit·tes sous (di?)·tedu 15°·d, -c a Mr [?216] en le pri°ant de les lire lui même a Votre Majesté, en attend·ant il seroit [?3178] -ment difficile° d'avoir sur (cela?) une (communi?)·cation suivlo°, ce n'est que le hazard°·qui (m'?)a favorise dans l'occasion de cet avis toujours bien fonde.

il est·né que·pro·Bable, que le Roi de Suède° a obten·l'em- [?702] -nt de deux million·s·(s?) d'(écus?) de la Ban que Royal° le, (car?)·le Roi n'(ga?)·pas directe·ment dans de pareils négociation, beaucoup moins cette [?1336?] auroit elle été (assist~)(g?) n'é sur son [?1532]: la directe·ion de la Ban que dans ce [?2315?] la dispos- [?1340] -er a la sûre·te·des engagmens et même en être lui même·res·pon sa·ble: il y a [?2848] -s pré°som°tion que cet·em·prunt de la Ban que est effective·ment arriv·et même ses opér°ation depuis plus de [?3406] semaine le font présumer: l'on remarque d'ailleurs que le Roi de Suède° est (affaire?)·ment plus en considération que jamais auprès·du Roi de Prusse, mais [?2532?] -ment [?2038] considération n'a aucune fondement que [?725?] -se montr°- [?3075?] (-ze?)·le de l'Impératrice de Russe (ja?). les avant que le (générale?)- [?548c?] -sen a obtenu·sur les Suéd°ois dans la dernier·ation et l'é·chec que la flo°tte·Suéd°- [?628] doit avoir [?1343?] -er·te·en dernier lieu pré°·de·(re?) [?1605c], sur quoi Mr He·qu'on·tzber /: a déjà le détail, [?1064] sent·de beaucoup les deux premier succès de ce prin°·temps des Suéd°ois sur les Russe·s. [?550] (intention?)

il·pro- [?1445] dans peu une [?2073] [?643] -ence·du Roi de Prusse en quelque feu·il les, qui doit (conten~)ir les instruc·tion détail le·s pour le Ministère qui [?2424] le [?2453] d'état et suivant les·(quelle?) le Roi donn·point au·torite·au dit concerne, d'- [?2032] -r·et de déci·der·pleine°ment·du [?1072a] -t·son [?2020] ce dans tous les [?2315?] qui concerne·ent l'administr°ation interieur·é de ses état et ou il n'en (excepti~)é que les affaire publi·que ou politique qui reste au [?1164] -du Ministère de [?2787] ou par conséquent l'au [?1441] -rite·de Mr·her·(tz?)be·rg ser·absolué. le Prince jablonowski m'a (communi?)·que la (not~)é remis au marqumis°·Luche·si·ni: elle a sans doute·ra·port·a l'instruic·tion de notre conduite·te- [?35] dans tout ce que concerne notre [?2421] ou la [?1374c] -ric·te·(objet?)·ation des engagmens·du [?1522] de [?3454] [?2882] être la (chose?) [?855] -ale·é. j'ai raison d'être content·du Prince ja- [?2213] -now°wski et je l'aim°·parce qu'ils° tient·le [?251] de la reconence envers Votre Majesté: il m'a dit encore ces jour·ci·avec beaucoup de [?1113a] -ité, que Votre Majesté avoit fait tout pour lui, même la, ou (ceux?) qui·se va·nt·oient d'être de ses ami·(sans?), [?3140] reste·s en (arri~)er·é: que·ç°·(étoit?) Votre Majesté, qui l'a fait avancer au gra·de de ma [?46] -r (générale?): Votre Majesté seul, qui l'avoit nomme·é pour ce poste [?35?] et enfin° que·ç°·étoit (Votre Majesté?) [?3778] qui de (son?)·pro·pré·mouvement l'avoit de core de [?645?] [?651]: il (avoi~)(u?)oit en générale, qu'il devoit la plus (grand?) reconence a Votre Majesté son gracieux° (mal?). [?557] [?1686] Zabloc·ki [?1820] [?3078] [?1357]

## 3. Check against the clear copy

Counted by script over the 864 word groups (stops left out, as scorer A does). AGREE = the scorer matched the group's key value (S, P or T) to the clear copy in order. DIFFER = the group has a key value (exact lookup, digits sure) but the scorer did not match it. GAP = no key value (code absent, row N, lettered code absent, or a doubtful digit, which scorer rule A13 counts as no value). CLOSING = the opening and closing groups around the signature (hand list in `zr_text.py`; for Nos 108 and 162 the same groups as the cut of scorer rule A11), which have no counterpart in the clear body.

| class | groups | share of 864 |
|---|---|---|
| agree | 687 | 79.5% |
| differ | 64 | 7.4% |
| gap | 104 | 12.0% |
| closing | 9 | 1.0% |
| total | 864 | check 687 + 64 + 104 + 9 = 864 |

Subclasses (rule in `build_reading.py`, function `fit`; hand overrides are listed in section 5 and in `zr_text.py`):

| class | subclass | groups |
|---|---|---|
| agree | A matched by scorer A (S+P+T line) | 687 |
| differ | D1 clear copy abbreviates the same word | 10 |
| differ | D2 same word, other spelling or ending | 28 |
| differ | D3 fits the clear text (scorer left it unmatched) | 1 |
| differ | D4 key value does not fit the clear text | 23 |
| differ | D5 no clear text at this place | 2 |
| gap | G1 code not in key | 44 |
| gap | G2 key row N (seen in training, no value) | 4 |
| gap | G3 doubtful digit; value as read does not fit the clear text | 11 |
| gap | G3 doubtful digit; value as read fits (clear abbreviates) | 1 |
| gap | G3 doubtful digit; value as read fits as a variant | 1 |
| gap | G3 doubtful digit; value as read fits the clear text | 19 |
| gap | G3 doubtful digit; value as read has no clear text at this place | 3 |
| gap | G4 doubtful digit and no key value for the digits as read | 11 |
| gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | 3 |
| gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | 3 |
| gap | G6 lettered code not in key; bare code not valued either | 4 |
| tail | T1 closing: signature group | 4 |
| tail | T2 closing or opening: group with no usable value | 5 |

Differ, taken apart: 39 are the same word in the clear copy (abbreviated, spelt or inflected differently, or standing in a doubtful bracketed clear reading); 23 do not fit the clear text; 2 have no clear text at their place. Check: 39 + 23 + 2 = 64.
Gap: 24 of the 104 gap groups carry a doubtful-digit or rule-derived value that fits the clear text at its place (not counted as agree).
Agreement with the scorer's headline: S+P hits in this ledger 662 (scorer report R numerator, closing included: see SUMMARY).

Clear copy covered by matched groups: 2174 of 3004 characters (72.4%); 433 of 637 clear words fully covered, 106 partly, 98 not at all (check 433 + 106 + 98 = 637).
Clear-copy words the clear transcriber marked doubtful (left out of the scorer's stream): z372_s597R02 [État?]. What the cipher says at each is in section 5.

## 4. English translation of the clear copy, with the decoded passages

The translation is mine (AI), from the clear copy, not from the decode. Under each paragraph: the clear French, the decode of the cipher groups that fall in that paragraph, and the count for the paragraph.

### Paragraph 1 (z372_s596R01 to z372_s596R09)

**English.** The marks of honour with which it has pleased Your Majesty to distinguish Mr Diringshoffen, at my most humble request, having graciously granted him your Order of St Stanislas, call on my part for the homage of my most humble and respectful thanks. He is at present on one of his estates 15 miles from here, but on the news I am giving him today of Your Majesty's gracious dispositions towards him, he will not fail to lay at your feet the tribute due of his deep gratitude.

**Clear copy.** Les marques d'honneur dont il a plû à VMté de distinguer le Sr. Diringshoffen, a ma très-humble priere, lui ayant gracieusement accordé son Ordre de St. Stanislas, exigent de ma part l'hommage de mes plus humbles et respectueux remercimens: il est actuellement sur une de ses terres a 15. milles d'ici, mais il ne manquera pas sur la nouvelle, que je lui donne aujourd'hui des gracieuses dispositions de VMté à son égard, de mettre à ses pieds le tribut dû de sa profonde reconnoissance.

**Decoded from the cipher.** les marqus d'- [?27], dont il a [?686] a Votre Majesté de [?2844] -er le (si?) Brandebourg di·rin·g·s ho·fen, a ma très humble pri°er·é, lui ayant gracieux° (gouverne?)·ment accor°·son ordre de [?650], exige- [?2634] ma part l'homm°age de·mes plus humbles° et respectu°eux remis·er·cimens: il est actuelment sur une de ses·tes° a 15° mille·s d'ici, mais il·né manqura pas sur la nouvelle, que je lui (donn?)·audience des gracieux° [?337?] -s doit·ition de Votre Majesté a son égard de [?425] a ses pieds° le [?1333c] -tdu de sa [?864] reconence.

Groups in this paragraph: 115 word groups: agree 93, differ 10, gap 12 (check 93 + 10 + 12 = 115).

### Paragraph 2 (z372_s596R10 to z372_s597L04)

**English.** The regiments of our garrison are still here, but preparations are seen daily which announce a prompt and even sudden march, according as circumstances require it. That the negotiations are nevertheless being continued admits of no doubt: the frequent despatch of couriers on both sides is proof of it, and the persons who until now spoke of war only as a certainty are now also changing their language. Nor have I the least reason to be in doubt about the news I wrote under date of the 15th of this month to Mr Kiciński, asking him to read it himself to Your Majesty. Meanwhile it would be extremely difficult to have a continuous communication on that matter; it is only chance that favoured me in the occasion of this report, which is always well founded.

**Clear copy.** Les regiments de Notre garnison sont encor ici, mais on voit journellement des preparatifs, qui annoncent une marche prompte et même subite, d'après que les circonstances l'exigeront: que l'on continue cependant les negociations, c'est ce qui ne souffre aucun doute, la frequente expedition des Couriers de part et d'autre en fait preuve, et les personnes qui jusqu'ici ne parloient de la guerre qu'avec certitude, changent maintenant aussi de langage: je n'ai pas non plus la moindre raison d'être en doute sur les nouvelles que j'ai écrites sous date du 15. d: c: a Mr. Kiciński en le priant de les lire lui même à VMté, en attendant il seroit extremement difficil d'avoir sur cela une communication suivie, ce n'est que le hazard qui m'a favorisé dans l'occasion de cet avis toujours bien fondé.

**Decoded from the cipher.** les régiments de notre (garni?)·rendu° sont encore (j'ai?), mais on voir jour·né·l·le·ment des (préparatif?), qui annonç°ent une marche [?870] et même su°·Bite, -bon°·après que les circonstances l'exige·Ront: que l'on continu·cependant les négociation, c'est ce qui·né [?1345] aucune doute, la [?3284] expédition des Courier de part et d'autre en font preuve et les personne, qui jusqu'ici·né parloient de la [?3362] qu'avec [?2331], changé·ent maintenant aussi de [?251]: je n'ai pas [?532] la moins raison d'être en doute sur les nouvelle que j'ai écrit·tes sous (di?)·tedu 15°·d, -c a Mr [?216] en le pri°ant de les lire lui même a Votre Majesté, en attend·ant il seroit [?3178] -ment difficile° d'avoir sur (cela?) une (communi?)·cation suivlo°, ce n'est que le hazard°·qui (m'?)a favorise dans l'occasion de cet avis toujours bien fonde.

Groups in this paragraph: 166 word groups: agree 138, differ 12, gap 16 (check 138 + 12 + 16 = 166).

### Paragraph 3 (z372_s597L05 to z372_s597L22)

**English.** It is more than probable that the King of Sweden has obtained the loan of two million écus from the Royal Bank, for the King does not enter directly into such negotiations, and much less would this sum have been assigned on his treasury. The directorate of the bank must in that case look to the security of the commitments and even be itself answerable for them. There are various presumptions that this loan from the bank has in fact been made, and its very operations for more than 6 weeks past lead one to presume it. It is noticed besides that the King of Sweden is at present held in more consideration than ever by the King of Prussia, but certainly this consideration has no foundation other than that he shows himself a zealous enemy of the Empress of Russia. The advantages which General Numsen has obtained over the Swedes in the last action, and the check which the Swedish fleet is said to have suffered lately near Reval, of which Mr Hertzberg already has the details, greatly lessen the first two successes of the Swedes over the Russians this spring.

**Clear copy.** Il est plus que probable, que le Roi de Svede a obtenu l'emprunt de deux millions d'écus de la banque Royale, car le Roi n'entre pas directement dans de pareilles negociations, beaucoup moins cette somme auroit-elle été assignée sur son trésor: la direction de la banque dans ce cas là doit songer à la sureté des engagemens et même en être lui même responsable: il y a diverses presomptions que cet emprunt de la banque est effectivement arrivé, et même ses operations depuis plus de 6. semaines le font presumer: l'on remarque d'ailleurs que le Roi de Svede est actuellement plus en consideration que jamais auprès du Roi de Prusse, mais certainement cette consideration n'a aucun fondement que par ce qu'il se montre ennemi zelé de l'Imperatrice de Russie. Les avantages que le General Numsen a obtenu sur les Svedois dans la derniere action et l'échec que la flotte Svedoise doit avoir soufferte en dernier lieu près de Reval, sur quoi Mr. Hertzberg a deja le detail, rabaissent de beaucoup les deux premiers succés de ce printems des Svedois sur les Russes.

**Decoded from the cipher.** il est·né que·pro·Bable, que le Roi de Suède° a obten·l'em- [?702] -nt de deux million·s·(s?) d'(écus?) de la Ban que Royal° le, (car?)·le Roi n'(ga?)·pas directe·ment dans de pareils négociation, beaucoup moins cette [?1336?] auroit elle été (assist~)(g?) n'é sur son [?1532]: la directe·ion de la Ban que dans ce [?2315?] la dispos- [?1340] -er a la sûre·te·des engagmens et même en être lui même·res·pon sa·ble: il y a [?2848] -s pré°som°tion que cet·em·prunt de la Ban que est effective·ment arriv·et même ses opér°ation depuis plus de [?3406] semaine le font présumer: l'on remarque d'ailleurs que le Roi de Suède° est (affaire?)·ment plus en considération que jamais auprès·du Roi de Prusse, mais [?2532?] -ment [?2038] considération n'a aucune fondement que [?725?] -se montr°- [?3075?] (-ze?)·le de l'Impératrice de Russe (ja?). les avant que le (générale?)- [?548c?] -sen a obtenu·sur les Suéd°ois dans la dernier·ation et l'é·chec que la flo°tte·Suéd°- [?628] doit avoir [?1343?] -er·te·en dernier lieu pré°·de·(re?) [?1605c], sur quoi Mr He·qu'on·tzber /: a déjà le détail, [?1064] sent·de beaucoup les deux premier succès de ce prin°·temps des Suéd°ois sur les Russe·s.

Groups in this paragraph: 243 word groups: agree 201, differ 15, gap 27 (check 201 + 15 + 27 = 243).

### Paragraph 4 (z372_s597L23 to z372_s597R08)

**English.** There will shortly appear an ample ordinance of the King of Prussia, in several sheets, which is to contain the detailed instructions for the Ministry that composes the Council of [State?], and by which the King gives the said Council more authority to act and to decide fully during his absence in all cases that concern the internal administration of his states. He excepts from it only public or political affairs, which remain within the province of the Cabinet Ministry, where consequently Mr Hertzberg's authority will be absolute.

**Clear copy.** Il paroitra dans peu une ample ordonnance du Roi de Prusse en quelques feuilles, qui doit contenir les instructions detaillées pour le Ministère qui compose le Conseil d'[État?] et suivant les quelles le Roi donne plus d'autorité au dit Conseil, d'agir et de decider pleinement durant son absence dans tous les cas qui concernent l'administration interieure de ses états, où il n'en excepte que les affaires publiques ou politiques, qui restent au ressort du Ministère du Cabinet ou par consequent l'autorité de Mr. Hertzberg sera absoluë:

**Decoded from the cipher.** [?550] (intention?) ¶ il·pro- [?1445] dans peu une [?2073] [?643] -ence·du Roi de Prusse en quelque feu·il les, qui doit (conten~)ir les instruc·tion détail le·s pour le Ministère qui [?2424] le [?2453] d'état et suivant les·(quelle?) le Roi donn·point au·torite·au dit concerne, d'- [?2032] -r·et de déci·der·pleine°ment·du [?1072a] -t·son [?2020] ce dans tous les [?2315?] qui concerne·ent l'administr°ation interieur·é de ses état et ou il n'en (excepti~)é que les affaire publi·que ou politique qui reste au [?1164] -du Ministère de [?2787] ou par conséquent l'au [?1441] -rite·de Mr·her·(tz?)be·rg ser·absolué.

Groups in this paragraph: 132 word groups: agree 106, differ 8, gap 18 (check 106 + 8 + 18 = 132).

### Paragraph 5 (z372_s597R09 to z372_s597R23)

**English.** Prince Jabłonowski has communicated to me the note delivered to Marquis Luchesini. It doubtless relates to the instruction for our conduct here in everything that concerns our trade, in which the strict observance of the commitments of the Treaty of 1775 must be the principal thing. I have reason to be content with Prince Jabłonowski and I like him because he speaks the language of gratitude towards Your Majesty. He told me again these last days, with much sincerity, that Your Majesty had done everything for him, even where those who boasted of being his friends had hung back: that it was Your Majesty who had him advanced to the rank of Major General; Your Majesty alone who had named him to this post here; and finally that it was Your Majesty who of your own motion had decorated him with the Order of the White Eagle. He avowed in general that he owed the greatest gratitude to Your Majesty, his gracious Master.

**Clear copy.** Le Pce. Jabłonowski m'a communiqué la note remise au Marquis Luchesini: elle a sans doute rapport à l'instruction de notre conduite ici dans tout ce qui concerne Notre commerce où la stricte observation des engagemens du Traité de 1775. doit être la chose principale. J'ai raison d'être content du Pce. Jabłonowski et je l'aime par ce qu'il tient le langage de la reconnoissance envers VMté: Il m'a dit encor ces jours-ci avec beaucoup de sincerité, que VMté avoit fait tout pour lui, même là, où ceux qui se vantoient d'être de ses amis, étoient restés en arriere: que c'étoit VMté, qui l'a fait avancer au grade de Major General: VMté seule, qui l'avoit nommé pour ce poste ici et enfin que c'étoit VMté qui de son propre mouvement l'avoit décoré de l'Ordre de l'aigle blanc: il avouoit en general qu'il devoit la plus grande reconnoissance à VMté Son gracieux Maitre. —

**Decoded from the cipher.** le Prince jablonowski m'a (communi?)·que la (not~)é remis au marqumis°·Luche·si·ni: elle a sans doute·ra·port·a l'instruic·tion de notre conduite·te- [?35] dans tout ce que concerne notre [?2421] ou la [?1374c] -ric·te·(objet?)·ation des engagmens·du [?1522] de [?3454] [?2882] être la (chose?) [?855] -ale·é. j'ai raison d'être content·du Prince ja- [?2213] -now°wski et je l'aim°·parce qu'ils° tient·le [?251] de la reconence envers Votre Majesté: il m'a dit encore ces jour·ci·avec beaucoup de [?1113a] -ité, que Votre Majesté avoit fait tout pour lui, même la, ou (ceux?) qui·se va·nt·oient d'être de ses ami·(sans?), [?3140] reste·s en (arri~)er·é: que·ç°·(étoit?) Votre Majesté, qui l'a fait avancer au gra·de de ma [?46] -r (générale?): Votre Majesté seul, qui l'avoit nomme·é pour ce poste [?35?] et enfin° que·ç°·étoit (Votre Majesté?) [?3778] qui de (son?)·pro·pré·mouvement l'avoit de core de [?645?] [?651]: il (avoi~)(u?)oit en générale, qu'il devoit la plus (grand?) reconence a Votre Majesté son gracieux° (mal?).

Groups in this paragraph: 199 word groups: agree 149, differ 19, gap 31 (check 149 + 19 + 31 = 199).

### Opening and closing groups (around the signature; not in the clear body)

**Decoded from the cipher.** [?557] [?1686] Zabloc·ki [?1820] [?3078] [?1357]

The nine groups after the last stop are 557 1686, then 1781 2212 2262 183 = Za-blo-c-ki, then 1820 3078 1357. The clear copy ends with the signature "Zabłocki" in the copyist's hand, so the four signature groups are confirmed. The other five are rows N in the key (seen 2 to 9 times in the openings and closings of the training despatches, never with a counterpart): not read.

## 5. Remaining gaps, each with its reason

Every group that is not AGREE, in order (64 differ + 104 gap + 9 closing = 177). Reason = the subclass, plus a note where one was added by hand. "Slot" is the clear text between the matched groups on either side; a slot shared by several groups is repeated.

| # | line.pos | group | key gives | class | reason | clear copy at this place | note |
|---|---|---|---|---|---|---|---|
| 5 | s99R01.5 | 27 | none | gap | G1 code not in key | 'honneur |  |
| 9 | s99R01.9 | 686 | none | gap | G1 code not in key | plû |  |
| 11 | s99R01.11 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 13 | s99R01.13 | 2844 | none | gap | G1 code not in key | distingu |  |
| 16 | s99R02.3 | 1237? | si/S | gap | G3 doubtful digit; value as read does not fit the clear text | Sr [2 groups] |  |
| 17 | s99R02.4 | 2252 | Brandebourg/S | differ | D4 key value does not fit the clear text | Sr [2 groups] |  |
| 38 | s99R03.11 | 3355 | gracieux/T | differ | D2 same word, other spelling or ending | gracieuse [2 groups] |  |
| 39 | s99R03.12 | 3353? | gouverne/T | gap | G3 doubtful digit; value as read does not fit the clear text | gracieuse [2 groups] |  |
| 45 | s99R04.5 | 650 | none | gap | G1 code not in key | St. Stanislas |  |
| 48 | s99R04.8 | 2634 | none | gap | G1 code not in key | nt de |  |
| 63 | s99R05.10 | 1130 | remis/P | differ | D2 same word, other spelling or ending | rem |  |
| 75 | s99R06.9 | 1473 | -tes/T | differ | D4 key value does not fit the clear text | terres |  |
| 96 | s99R08.4 | 2855? | donn-/S | gap | G3 doubtful digit; value as read fits the clear text | donne aujourd'hui [2 groups] |  |
| 97 | s99R08.5 | 2133 | audience/P | differ | D4 key value does not fit the clear text | donne aujourd'hui [2 groups] |  |
| 99 | s99R08.7 | 3355 | gracieux/T | differ | D2 same word, other spelling or ending | gracieuses dispo [2 groups] |  |
| 100 | s99R08.8 | 337? | none | gap | G4 doubtful digit and no key value for the digits as read | gracieuses dispo [2 groups] |  |
| 102 | s99R08.10 | 2852 | doit/S | differ | D2 same word, other spelling or ending | (none) |  |
| 105 | s99R09.1 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 110 | s99R09.6 | 425 | none | gap | G1 code not in key | mettre |  |
| 115 | s99R09.11 | 1333\_c | none | gap | G6 lettered code not in key; bare code not valued either | tribu |  |
| 120 | s99R10.4 | 864 | none | gap | G1 code not in key | profonde |  |
| 122 | s99R10.6 | 2082 | -ence/S | differ | D2 same word, other spelling or ending | noissance |  |
| 129 | s99R11.1 | 333?7 | garni-/P | gap | G3 doubtful digit; value as read fits the clear text | garnison [2 groups] |  |
| 130 | s99R11.2 | 1137 | rendu/T | differ | D4 key value does not fit the clear text | garnison [2 groups] |  |
| 132 | s99R11.4 | 3065 | encore/S | differ | D2 same word, other spelling or ending | encor ici [2 groups] |  |
| 133 | s99R11.5 | 5?3? | j'ai/S | gap | G3 doubtful digit; value as read does not fit the clear text | encor ici [2 groups] |  |
| 137 | s99R11.9 | 1637 | voir/S | differ | D2 same word, other spelling or ending | voit |  |
| 144 | s99R12.3 | 83?7 | préparatif/T | gap | G3 doubtful digit; value as read fits the clear text | preparatifs |  |
| 151 | s99R12.10 | 870 | none | gap | G1 code not in key | prompte |  |
| 158 | s99R13.4 | 2232 | -bon-/T | differ | D4 key value does not fit the clear text | d' |  |
| 180 | s99R14.13 | 1345 | none | gap | G1 code not in key | souffre aucun [2 groups] |  |
| 181 | s99R15.1 | 2132 | aucune/S | differ | D2 same word, other spelling or ending | souffre aucun [2 groups] |  |
| 185 | s99R15.5 | 3284 | none | gap | G1 code not in key | frequente |  |
| 196 | s99R16.3 | 3264 | font/P | differ | D4 key value does not fit the clear text | fait |  |
| 208 | s99R17.2 | 3362 | none | gap | G1 code not in key | guerre |  |
| 211 | s99R17.5 | 2331 | none | gap | G1 code not in key | certitude |  |
| 214 | s99R17.8 | 3077 | -ent/S | differ | D4 key value does not fit the clear text | nt |  |
| 219 | s99R18.1 | 251 | none | gap | G1 code not in key | langage |  |
| 225 | s99R18.7 | 532 | none | gap | G1 code not in key | non plus |  |
| 227 | s99R18.9 | 451 | moins/S | differ | D2 same word, other spelling or ending | moindre |  |
| 239 | s99R19.8 | 1475 | -tes/P | differ | D4 key value does not fit the clear text | es |  |
| 241 | s99R19.10 | 2735? | di/S | gap | G3 doubtful digit; value as read does not fit the clear text | da |  |
| 250 | s99R20.6 | 216 | none | gap | G1 code not in key | Kiciński |  |
| 262 | s99R21.5 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 270 | s99R21.13 | 3178 | ?/N | gap | G2 key row N (seen in training, no value) | extreme |  |
| 272 | s99R22.2 | 2834 | difficile/T | differ | D2 same word, other spelling or ending | difficil |  |
| 276 | s99R22.6 | 2321? | cela/S | gap | G3 doubtful digit; value as read fits the clear text | cela |  |
| 278 | s99R22.8 | 2423? | communi-/S | gap | G3 doubtful digit; value as read fits the clear text | communi |  |
| 282 | s99R22.12 | 245 | -lo-/T | differ | D4 key value does not fit the clear text | ie |  |
| 290 | s100L01.8 | 317? | m'/S | gap | G3 doubtful digit; value as read fits the clear text | m' |  |
| 306 | s100L02.9 | 484 | -né/S | differ | D4 key value does not fit the clear text | plus |  |
| 316 | s100L03.5 | 1424 | Suède/T | differ | D2 same word, other spelling or ending | (none) |  |
| 321 | s100L03.10 | 702 | none | gap | G1 code not in key | pru |  |
| 328 | s100L04.2 | 1230? | -s/S | gap | G3 doubtful digit; value as read has no clear text at this place | (none) |  |
| 330 | s100L04.4 | 3036? | écus/P | gap | G3 doubtful digit; value as read fits the clear text | 'écus |  |
| 336 | s100L04.10 | ^242 | le/S | differ | D4 key value does not fit the clear text | e, car [2 groups] |  |
| 338 | s100L04.12 | 2308? | car-/S | gap | G3 doubtful digit; value as read fits the clear text | e, car [2 groups] |  |
| 342 | s100L05.1 | 3305? | -ga-/S | gap | G3 doubtful digit; value as read does not fit the clear text | tre |  |
| 348 | s100L05.7 | 724 | pareils/P | differ | D2 same word, other spelling or ending | pareilles |  |
| 355 | s100L05.14 | 1336? | ?/N | gap | G4 doubtful digit and no key value for the digits as read | somme |  |
| 360 | s100L06.5 | 2124\_b | none (bare 2124=assister/T; rule: assist-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | assig [2 groups] |  |
| 361 | s100L06.6 | 3304? | -g/P | gap | G3 doubtful digit; value as read fits the clear text | assig [2 groups] |  |
| 366 | s100L06.11 | 1532 | none | gap | G1 code not in key | trésor |  |
| 369 | s100L06.14 | 2840 | directe/S | differ | D2 same word, other spelling or ending | direct |  |
| 377 | s100L07.8 | 2315? | none | gap | G4 doubtful digit and no key value for the digits as read | cas |  |
| 379 | s100L07.10 | 2842 | dispos-/P | differ | D4 key value does not fit the clear text | doit song [2 groups] |  |
| 380 | s100L07.11 | 1340 | none | gap | G1 code not in key | doit song [2 groups] |  |
| 402 | s100L09.2 | 2848 | none | gap | G1 code not in key | diverse |  |
| 429 | s100L10.13 | 3406 | none | gap | G1 code not in key | 6 |  |
| 444 | s100L11.13 | 1424 | Suède/T | differ | D2 same word, other spelling or ending | (none) |  |
| 446 | s100L12.1 | 2045? | affaire/S | gap | G3 doubtful digit; value as read does not fit the clear text | actuelle |  |
| 461 | s100L13.2 | 2532? | none | gap | G4 doubtful digit and no key value for the digits as read | certaine |  |
| 463 | s100L13.4 | 2038 | none | gap | G1 code not in key | cette |  |
| 468 | s100L13.9 | 2132 | aucune/S | differ | D2 same word, other spelling or ending | ucun |  |
| 472 | s100L13.13 | 725? | none | gap | G4 doubtful digit and no key value for the digits as read | par ce qu'il |  |
| 475 | s100L14.1 | 3075? | none | gap | G4 doubtful digit and no key value for the digits as read | e ennemi ze [2 groups] |  |
| 476 | s100L14.2 | 1783? | -ze-/T | gap | G3 doubtful digit; value as read fits the clear text | e ennemi ze [2 groups] |  |
| 481 | s100L14.7 | 1222 | Russe/S | differ | D2 same word, other spelling or ending | Russie [2 groups] |  |
| 482 | s100L14.8 | 43? | ja-/P | gap | G3 doubtful digit; value as read does not fit the clear text | Russie [2 groups] |  |
| 488 | s100L14.14 | 33?38 | générale-/P | gap | G3 doubtful digit; value as read fits as a variant | General Num [2 groups] |  |
| 489 | s100L14.15 | 5?48\_c | none | gap | G4 doubtful digit and no key value for the digits as read | General Num [2 groups] |  |
| 496 | s100L15.7 | 1424\_a | Suéd-/T | differ | D2 same word, other spelling or ending | Sved |  |
| 501 | s100L15.12 | 2126 | -ation/S | differ | D2 same word, other spelling or ending | e action |  |
| 512 | s100L16.7 | 1424\_a | Suéd-/T | differ | D2 same word, other spelling or ending | Svedoise [2 groups] |  |
| 513 | s100L16.8 | 628 | none | gap | G1 code not in key | Svedoise [2 groups] |  |
| 516 | s100L16.11 | 1343? | none | gap | G4 doubtful digit and no key value for the digits as read | souff |  |
| 524 | s100L17.5 | 105?7 | -re/S | gap | G3 doubtful digit; value as read fits the clear text | Reval [2 groups] |  |
| 525 | s100L17.6 | 1605\_c | none | gap | G6 lettered code not in key; bare code not valued either | Reval [2 groups] |  |
| 531 | s100L17.12 | 1051 | qu'on/S | differ | D4 key value does not fit the clear text | r |  |
| 540 | s100L18.4 | 1064 | none | gap | G1 code not in key | rabais |  |
| 551 | s100L19.1 | 1466 | temps/S | differ | D2 same word, other spelling or ending | tems |  |
| 553 | s100L19.3 | 1424\_a | Suéd-/T | differ | D2 same word, other spelling or ending | Sved |  |
| 560 | s100L19.10 | 550 | ?/N | gap | G2 key row N (seen in training, no value) | (none) [2 groups] |  |
| 561 | s100L19.11 | 118? | intention/S | gap | G3 doubtful digit; value as read has no clear text at this place | (none) [2 groups] |  |
| 564 | s100L19.14 | 701 | -pro-/S | differ | D4 key value does not fit the clear text | paroitra [2 groups] |  |
| 565 | s100L19.15 | 1445 | none | gap | G1 code not in key | paroitra [2 groups] |  |
| 569 | s100L20.4 | 2073 | none | gap | G1 code not in key | ample ordonnance [3 groups] |  |
| 570 | s100L20.5 | 643 | none | gap | G1 code not in key | ample ordonnance [3 groups] |  |
| 571 | s100L20.6 | 2082 | -ence/S | differ | D2 same word, other spelling or ending | ample ordonnance [3 groups] |  |
| 585 | s100L21.6 | 2467\_a | none (bare 2467=contenu/S; rule: conten-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | conten |  |
| 598 | s100L22.4 | 2424 | none | gap | G1 code not in key | compose |  |
| 600 | s100L22.6 | 2453 | none | gap | G1 code not in key | Conseil |  |
| 602 | s100L22.8 | 3133 | état/S | differ | D3 fits the clear text (scorer left it unmatched) | '[État?] |  |
| 607 | s100L22.13 | 103?5? | -quelle/P | gap | G3 doubtful digit; value as read has no clear text at this place | (none) |  |
| 611 | s100L23.2 | 788 | point/S | differ | D4 key value does not fit the clear text | e plus d' |  |
| 618 | s100L23.9 | 2433 | concerne/P | differ | D4 key value does not fit the clear text | Conseil |  |
| 621 | s100L23.12 | 2032 | none | gap | G1 code not in key | 'agi |  |
| 630 | s100L24.8 | 1072\_a | none | gap | G6 lettered code not in key; bare code not valued either | ran |  |
| 633 | s100L24.11 | 2020 | none | gap | G1 code not in key | absen |  |
| 638 | s100R01.4 | 2315? | none | gap | G4 doubtful digit and no key value for the digits as read | cas |  |
| 641 | s100R01.7 | 3077 | -ent/S | differ | D4 key value does not fit the clear text | nt |  |
| 654 | s100R02.5 | 3020 | et/S | differ | D4 key value does not fit the clear text | s |  |
| 659 | s100R02.10 | 3158\_c | none (bare 3158=exceptions/T; rule: excepti-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | except |  |
| 671 | s100R03.6 | 1164 | none | gap | G1 code not in key | ressort |  |
| 674 | s100R03.9 | 2734 | de/S | differ | D4 key value does not fit the clear text | du Cabinet [2 groups] |  |
| 675 | s100R03.10 | 2787 | none | gap | G1 code not in key | du Cabinet [2 groups] |  |
| 681 | s100R03.16 | 1441 | none | gap | G1 code not in key | to |  |
| 688 | s100R04.7 | 1550? | -tz-/P | gap | G3 doubtful digit; value as read fits the clear text | tz |  |
| 697 | s100R05.1 | 853 | Prince/S | differ | D1 clear copy abbreviates the same word | Pce |  |
| 704 | s100R05.8 | 2423? | communi-/S | gap | G3 doubtful digit; value as read fits the clear text | communi |  |
| 707 | s100R05.11 | 540\_b | none (bare 540=notre/S; rule: not-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | not |  |
| 712 | s100R05.16 | 136 | -mis-/T | differ | D4 key value does not fit the clear text | is |  |
| 726 | s100R06.14 | 114 | instrui-/S | differ | D2 same word, other spelling or ending | 'instru |  |
| 732 | s100R07.4 | 1440 | -te-/S | differ | D4 key value does not fit the clear text | ici [2 groups] |  |
| 733 | s100R07.5 | 35 | none | gap | G1 code not in key | ici [2 groups] |  |
| 735 | s100R07.7 | 1508 | tout_ce_que/P | differ | D2 same word, other spelling or ending | tout ce qui |  |
| 738 | s100R07.10 | 2421 | none | gap | G1 code not in key | commerce |  |
| 741 | s100R07.13 | 1374\_c | ?/N | gap | G2 key row N (seen in training, no value) | st |  |
| 745 | s100R08.2 | 613? | objet/S | gap | G3 doubtful digit; value as read does not fit the clear text | observ |  |
| 751 | s100R08.8 | 1522 | none | gap | G1 code not in key | Traité |  |
| 753 | s100R08.10 | 3454 | none | gap | G1 code not in key | 1775. doit [2 groups] |  |
| 754 | s100R08.11 | 2882 | none | gap | G1 code not in key | 1775. doit [2 groups] |  |
| 757 | s100R08.14 | 2388? | chose/P | gap | G3 doubtful digit; value as read fits the clear text | chose princip [2 groups] |  |
| 758 | s100R09.1 | 855 | none | gap | G1 code not in key | chose princip [2 groups] |  |
| 760 | s100R09.3 | 3000 | -é/S | differ | D5 no clear text at this place | (none) |  |
| 768 | s100R09.11 | 853 | Prince/S | differ | D1 clear copy abbreviates the same word | Pce |  |
| 770 | s100R09.13 | 2213 | none | gap | G1 code not in key | błono [2 groups] |  |
| 771 | s100R09.14 | 537\_a | -now-/T | differ | D4 key value does not fit the clear text | błono [2 groups] |  |
| 777 | s100R10.5 | 723 | parce_qu'ils/T | differ | D2 same word, other spelling or ending | e par ce qu'il |  |
| 781 | s100R10.9 | 251 | none | gap | G1 code not in key | langage |  |
| 784 | s100R10.12 | 2082 | -ence/S | differ | D2 same word, other spelling or ending | noissance |  |
| 786 | s100R10.14 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 792 | s100R11.5 | 3065 | encore/S | differ | D2 same word, other spelling or ending | encor |  |
| 799 | s100R11.12 | 1113\_a | none | gap | G6 lettered code not in key; bare code not valued either | sincer |  |
| 803 | s100R12.1 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 814 | s100R12.12 | 2340? | ceux/P | gap | G3 doubtful digit; value as read fits the clear text | ceux |  |
| 825 | s100R13.8 | 125?0 | sans/S | gap | G3 doubtful digit; value as read does not fit the clear text | s, étoient [2 groups] |  |
| 827 | s100R13.10 | 3140 | ?/N | gap | G2 key row N (seen in training, no value) | s, étoient [2 groups] |  |
| 831 | s100R13.14 | 2118\_a | none (bare 2118=arriv-/S; rule: arri-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | arri |  |
| 837 | s100R14.6 | 313?8 | étoit/S | gap | G3 doubtful digit; value as read fits the clear text | 'étoit VMté [2 groups] |  |
| 838 | s100R14.7 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | 'étoit VMté [2 groups] |  |
| 851 | s100R15.5 | 46 | none | gap | G1 code not in key | jor Gene |  |
| 853 | s100R15.7 | 3338? | générale-/P | gap | G3 doubtful digit; value as read does not fit the clear text | al: VMté [2 groups] |  |
| 855 | s100R15.9 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | al: VMté [2 groups] |  |
| 862 | s100R16.2 | 3000 | -é/S | differ | D5 no clear text at this place | (none) |  |
| 866 | s100R16.6 | 35? | none | gap | G4 doubtful digit and no key value for the digits as read | ici |  |
| 872 | s100R16.12 | 17?06 | Votre_Majesté/S | gap | G3 doubtful digit; value as read fits (clear abbreviates) | VMté [2 groups] |  |
| 873 | s100R16.13 | 3778 | none | gap | G1 code not in key | VMté [2 groups] | slip suspected: 3778 has no row in the key (the only 37xx rows are 3734 and 3781, both N) and stands where a comma is expected after Votre Majesté; probably 3378. Clerk or transcription: not decided, image not opened |
| 876 | s100R17.1 | 133?7 | son/S | gap | G3 doubtful digit; value as read fits the clear text | son |  |
| 886 | s100R17.11 | 645? | none | gap | G4 doubtful digit and no key value for the digits as read | l'aigle blanc [2 groups] |  |
| 887 | s100R17.12 | 651 | none | gap | G1 code not in key | l'aigle blanc [2 groups] |  |
| 890 | s100R17.15 | 2176\_a | none (bare 2176=avoit/S; rule: avoi-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | avou [2 groups] |  |
| 891 | s100R18.1 | 1551? | -u-/S | gap | G3 doubtful digit; value as read fits the clear text | avou [2 groups] |  |
| 894 | s100R18.4 | 3338 | générale-/P | differ | D4 key value does not fit the clear text | eral |  |
| 900 | s100R18.10 | 335?6 | grand/S | gap | G3 doubtful digit; value as read fits the clear text | grande |  |
| 902 | s100R18.12 | 2082 | -ence/S | differ | D2 same word, other spelling or ending | noissance |  |
| 904 | s100R18.14 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 907 | s100R19.2 | 365? | mal/P | gap | G3 doubtful digit; value as read does not fit the clear text | Maitre |  |
| 909 | s100R19.4 | 557 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 910 | s100R19.5 | 1686 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 911 | s100R19.6 | 1781 | Za-/P | tail | T1 closing: signature group | (closing) |  |
| 912 | s100R19.7 | 2212 | -blo-/P | tail | T1 closing: signature group | (closing) |  |
| 913 | s100R19.8 | 2262 | -c/S | tail | T1 closing: signature group | (closing) |  |
| 914 | s100R19.9 | 183 | -ki/P | tail | T1 closing: signature group | (closing) |  |
| 915 | s100R19.10 | 1820 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 916 | s100R19.11 | 3078 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 917 | s100R19.12 | 1357. | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |

### By reason

| reason | groups |
|---|---|
| code not in key | 47 |
| doubtful reading of a digit | 46 |
| same word, clear copy abbreviates or spells or inflects differently | 39 |
| key value does not fit the clear copy (key, transcription or copyist: not decided) | 23 |
| opening and closing groups (signature and groups of no known value) | 9 |
| lettered code not in key (bare code valued) | 6 |
| code in key with no value (N) | 4 |
| no clear text at this place (clear-copy omission or surplus group) | 2 |
| clerk's or reader's slip suspected (hand note) | 1 |
| total | 177 (= 177 not-agree groups) |

- Largest unread words (code not in key, row N, or digit doubtful): honneur (27), plû (686), distingu- (2844), mettre (425), profonde (864), prompte (870), frequente (3284), guerre (3362), certitude (2331), langage (251, twice), Kiciński (216), trésor (1532), ample ordonnance (2073 643), compose (2424), Conseil (2453), ressort (1164), Cabinet (2787), commerce (2421), Traité (1522), 1775 (3454 or 3454 2882), aigle blanc (645? 651). The clear copy fills every one.
- Doubtful digits cost most here: 46 groups (11 doubtful digit; value as read does not fit the clear text; 1 doubtful digit; value as read fits (clear abbreviates); 1 doubtful digit; value as read fits as a variant; 19 doubtful digit; value as read fits the clear text; 3 doubtful digit; value as read has no clear text at this place; 11 doubtful digit and no key value for the digits as read). Where the value of the digits as read fits the clear copy the transcription is probably right, but it is still counted as a gap.
- Words where the key value and the clear copy part ways (D4), and which side is wrong is not decided: "le Sr." against (si?) Brandebourg (1237? 2252; the record transcription has 3252, which the key lacks); "aujourd'hui" against audience (2133); "garnison" against garni- + rendu (1137); "plus que probable" against -né (484); "Conseil" against concerne (2433; the same at "Conseiller" in No 162, so probably the key).
- Clear-copy doubt settled by the cipher: Conseil d'[État?] is 3133 état (S).

## What was not done

- No image was opened: the 46 doubtful groups were not re-read.
- The five closing groups without a value were not read.
- The private letter of the same date in the clear volume (St Stanislas order for Diringshofen) was not used.

