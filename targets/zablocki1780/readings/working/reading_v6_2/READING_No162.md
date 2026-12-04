# Zabłocki, Berlin, No 162: full reading with key v6.2

Version 1.0, 3 Dec 2026. Despatch No 162, Berlin, 15 January 1791 (received 21 January). Cipher: AGAD, Zbiór Popielów 14, scans s178 and s179. Clear copy: Zbiór Popielów 373, scans s153 and s154.
Made by an AI agent with `build_reading.py` (python3 -I). No person has checked it. PRIVATE working file: nothing sent, posted or filed.
Key: `key_v6_2.tsv` (frozen, not changed). Cipher: adjudicated transcription `CIPHER_ADJ_No162.txt`; the figure-of-record transcription `CIPHER_No162.txt` is shown where it differs. Clear copy: `CLEAR_No162.txt`. Alignment: scorer ledger `No162_ledger.tsv` (S+P+T line).

Counts at a glance: 607 groups = 35 stops and paragraph marks + 572 word groups (561 in the body, 11 opening or closing groups outside it). Of the 572 word groups: agree 461, differ 49, gap 51, closing 11. Check: 461 + 49 + 51 + 11 = 572.

Marks used in the reading: plain = key value of status S or P; `°` after a value = status T (tentative); `(value?)` = a digit of the group is doubtful in the transcription, value of the digits as read; `(value-~)` = lettered group not in the key, form derived from the bare code by the under-letter rule, not a key value; `[?code]` = the key gives nothing (code absent, or row N); `{...}` = words written in clear on the cipher page.

## 0. Where the adjudicated transcription differs from the figure of record

15 of 607 groups differ (full list; also in `ADJ_DIFFS.tsv`). The reading uses the adjudicated column. A trailing `?` marks a doubtful digit: such a group is scored as no value.

| line | pos | record | key value (record) | adjudicated | key value (adjudicated) | which fits the clear copy |
|---|---|---|---|---|---|---|
| s179L03 | 5 | 3?87 | none | 387 | none | same digits; only the doubt mark differs |
| s179L03 | 12 | 1545? | Turc /T | 15?43? | Thorn /T | RECORD fits, adjudicated does not |
| s179L05 | 6 | 2013? | none | 2015 | -able /P | adjudicated (matched by the scorer) |
| s179L05 | 12 | 1233? | sa /S | 1235 | -se /S | adjudicated (matched by the scorer) |
| s179L10 | 2 | 1231 | -s- /P | 1231? | -s- /P | same digits; only the doubt mark differs |
| s179L12 | 1 | 3?42 | none | 342? | none | same digits; only the doubt mark differs |
| s179L13 | 5 | 237 | ? /N | 257? | lettre /S | adjudicated fits |
| s179L16 | 3 | 1533? | none | 1335? | somme /T | neither fits |
| s179L17 | 12 | 105?3 | -r /S | 1053? | -r /S | same digits; only the doubt mark differs |
| s179L20 | 6 | 1053 | -r /S | 1053? | -r /S | same digits; only the doubt mark differs |
| s179L20 | 10 | 315?3 | -eux /P | 3153? | -eux /P | same digits; only the doubt mark differs |
| s179R02 | 8 | 423 | -mettre /S | 423? | -mettre /S | same digits; only the doubt mark differs |
| s179R09 | 15 | 21?41 | ? /N | 2041? | acqui- /T | not compared (stop, or outside the body) |
| s179R10 | 5 | 1350 | Her- /T | 1350? | Her- /T | not compared (stop, or outside the body) |
| s179R10 | 8 | 3?37. | none | 337? | none | not compared (stop, or outside the body) |

Which reading fits the clear copy (by the same rule as section 3; a doubtful adjudicated group is tested on its digits as read): RECORD fits, adjudicated does not 1; adjudicated (matched by the scorer) 2; adjudicated fits 1; neither fits 1; not compared (stop, or outside the body) 3; same digits; only the doubt mark differs 7. Sum 15.

## 1. Decode: every group in order

Status: S, P, T = key status; N = key row with no value; none = code not in the key; stop = stop or paragraph mark (codes 3371 to 3383). Lookup is exact, letter included. Check: AGREE = matched to the clear copy by the scorer; DIFFER and GAP subclasses are explained in section 3; TAIL = opening and closing groups around the signature, outside the body. Underlines on the page: `^` straight, `~` wavy.

| # | line.pos | group | key value | status | check | clear copy (matched text, or the slot the unmatched run sits in) |
|---|---|---|---|---|---|---|
| 1 | s178R01.1 | 53 | j'ai | S | AGREE | J'ai |
| 2 | s178R01.2 | 246 | Lu- | P | AGREE | lû |
| 3 | s178R01.3 | 1531 | très | S | AGREE | très |
| 4 | s178R01.4 | 1160 | respect- | P | AGREE | respect |
| 5 | s178R01.5 | 3021 | eu | S | AGREE | eu |
| 6 | s178R01.6 | 1235 | -se | S | AGREE | se |
| 7 | s178R01.7 | 411 | -ment | S | AGREE | ment |
| 8 | s178R01.8 | 2751 | dans | S | AGREE | dans |
| 9 | s178R01.9 | 256 | les | S | AGREE | les |
| 10 | s178R01.10 | 2802 | dernier | S | AGREE | dernier |
| 11 | s178R01.11 | 644 | ordre | S | AGREE | ordre |
| 12 | s178R01.12 | 2734 | de | S | AGREE | de |
| 13 | s178R02.1 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 14 | s178R02.2 | 1018 | qu' | S | AGREE | qu |
| 15 | s178R02.3 | 1806 | a | S | AGREE | à |
| 16 | s178R02.4 | 240 | la | S | AGREE | la |
| 17 | s178R02.5 | 1263 | séances | P | DIFFER D2 | slot: Séance |
| 18 | s178R02.6 | 2770 | de_la | S | AGREE | de la |
| 19 | s178R02.7 | 2832 | Diète | S | DIFFER D2 | slot: Diette |
| 20 | s178R02.8 | 2737 | -du | S | AGREE | du |
| 21 | s178R02.9 | 3433\_a | none; bare 3433=30/T; rule gives (3-~) | none | GAP G5 | slot: 31. Xbre [shared by 3 groups] |
| 22 | s178R02.10 | 340?1 |  | none | GAP G4 | slot: 31. Xbre [shared by 3 groups] |
| 23 | s178R02.11 | 2758 |  | none | GAP G1 | slot: 31. Xbre [shared by 3 groups] |
| 24 | s178R03.1 | 2802 | dernier | S | AGREE | dernier |
| 25 | s178R03.2 | 3378 | , | stop |  |  |
| 26 | s178R03.3 | 587 | on | S | AGREE | on |
| 27 | s178R03.4 | 1806 | a | S | AGREE | a |
| 28 | s178R03.5 | 1340 |  | none | GAP G1 | slot: trouvé |
| 29 | s178R03.6 | 256 | les | S | AGREE | les |
| 30 | s178R03.7 | 850 | preuve | S | AGREE | preuve |
| 31 | s178R03.8 | 2770\_a | de_l' | S | AGREE | de l |
| 32 | s178R03.9 | 116 | in- | S | AGREE | in |
| 33 | s178R03.10 | 1384 | suffi- | S | AGREE | suffi |
| 34 | s178R03.11 | 1248 | -oissan- | T | DIFFER D4 | slot: san |
| 35 | s178R03.12 | 2266 | ce | S | AGREE | ce |
| 36 | s178R04.1 | 2770 | de_la | S | AGREE | de la |
| 37 | s178R04.2 | ^242 | le | S | AGREE | le |
| 38 | s178R04.3 | ^1757 | -x | S | AGREE | x |
| 39 | s178R04.4 | ^2270 | -çu | S | AGREE | cu |
| 40 | s178R04.5 | ^1060 | -ri- | S | AGREE | ri |
| 41 | s178R04.6 | ^1806 | a | S | AGREE | a |
| 42 | s178R04.7 | ^1437 | -ta- | P | AGREE | ta |
| 43 | s178R04.8 | 3377 | : | stop |  |  |
| 44 | s178R04.9 | 2413 | combien | P | AGREE | Combien |
| 45 | s178R04.10 | 3020 | et | S | AGREE | et |
| 46 | s178R04.11 | 2413 | combien | P | AGREE | combien |
| 47 | s178R05.1 | 1160 | respect- | P | AGREE | respect |
| 48 | s178R05.2 | 15?51 | (-u-?) doubtful digit | S | GAP G3 | slot: u |
| 49 | s178R05.3 | 3021 | eu | S | AGREE | eu |
| 50 | s178R05.4 | 1235 | -se | S | AGREE | se |
| 51 | s178R05.5 | 411 | -ment | S | AGREE | ment |
| 52 | s178R05.6 | 482 | n' | S | AGREE | n |
| 53 | s178R05.7 | 1816 | ai | S | AGREE | ai |
| 54 | s178R05.8 | 44 | je | S | AGREE | je |
| 55 | s178R05.9 | 741 | pas | S | AGREE | pas |
| 56 | s178R05.10 | 1346 | ? | N | GAP G2 | slot: souhaité |
| 57 | s178R05.11 | 2751 | dans | S | AGREE | dans |
| 58 | s178R05.12 | 242 | le | S | AGREE | le |
| 59 | s178R06.1 | 1466 | temps | S | DIFFER D2 | slot: tems |
| 60 | s178R06.2 | 3378 | , | stop |  |  |
| 61 | s178R06.3 | 1021 | que | S | AGREE | que |
| 62 | s178R06.4 | 240 | la | S | AGREE | la |
| 63 | s178R06.5 | 2832 | Diète | S | DIFFER D2 | slot: Diette |
| 64 | s178R06.6 | 1232 | s' | S | AGREE | s |
| 65 | s178R06.7 | 620 | occup- | P | AGREE | occup |
| 66 | s178R06.8 | 630 | -oit | S | AGREE | oit |
| 67 | s178R06.9 | 2732 | d' | S | AGREE | d |
| 68 | s178R06.10 | 3131 | établie | S | DIFFER D2 | slot: 'etablir |
| 69 | s178R06.11 | 2338 | cette | S | AGREE | cette |
| 70 | s178R07.1 | 277 | loix | T | DIFFER D2 | slot: loi |
| 71 | s178R07.2 | 3378 | , | stop |  |  |
| 72 | s178R07.3 | 1018 | qu' | S | AGREE | qu |
| 73 | s178R07.4 | 3014 | en | S | AGREE | en |
| 74 | s178R07.5 | 218 | l' | S | AGREE | l |
| 75 | s178R07.6 | 3131 | établie | S | DIFFER D4 | slot: i |
| 76 | s178R07.7 | 1368 | -ss- | P | AGREE | ss |
| 77 | s178R07.8 | 2087 | -ant | S | AGREE | ant |
| 78 | s178R07.9 | 1233 | sa | S | AGREE | sa |
| 79 | s178R07.10 | 834 | premier | S | AGREE | premier |
| 80 | s178R07.11 | 1248 | -oissan- | T | DIFFER D4 | slot: e sanc [shared by 2 groups] |
| 81 | s178R08.1 | 1262 | tant | T | DIFFER D4 | slot: e sanc [shared by 2 groups] |
| 82 | s178R08.2 | 1484 | -tion | S | AGREE | tion |
| 83 | s178R08.3 | 3154 | -euse- | T | DIFFER D4 | slot: eut |
| 84 | s178R08.4 | 681 | pu | S | AGREE | pû |
| 85 | s178R08.5 | 3145 | être | S | AGREE | être |
| 86 | s178R08.6 | 240 | la | S | AGREE | la |
| 87 | s178R08.7 | 407 | même | S | AGREE | même |
| 88 | s178R08.8 | 3378 | , | stop |  |  |
| 89 | s178R08.9 | 1040 | qu'elle | S | AGREE | qu'elle |
| 90 | s178R08.10 | 1806 | a | S | AGREE | a |
| 91 | s178R08.11 | 3134 | été | S | AGREE | eté |
| 92 | s178R09.1 | 3178 | ? | N | GAP G2 | slot: (empty) |
| 93 | s178R09.2 | 284 | lors- | P | AGREE | lors |
| 94 | s178R09.3 | 2734 | de | S | AGREE | de |
| 95 | s178R09.4 | 1337 | son | S | AGREE | son |
| 96 | s178R09.5 | 601 | or- | P | AGREE | or |
| 97 | s178R09.6 | 40 | -i- | S | AGREE | i |
| 98 | s178R09.7 | 3307 | -gi- | P | AGREE | gi |
| 99 | s178R09.8 | 484 | -né | S | AGREE | ne |
| 100 | s178R09.9 | 3378 | , | stop |  |  |
| 101 | s178R09.10 | 2856 | dont | S | AGREE | dont |
| 102 | s178R09.11 | 242 | le | S | AGREE | le |
| 103 | s178R10.1 | 1242 | -ti- | T | AGREE | ti |
| 104 | s178R10.2 | 1447 | -tre | S | AGREE | tre |
| 105 | s178R10.3 | 3128 | est | S | AGREE | est |
| 106 | s178R10.4 | 3177 | ex- | T | DIFFER D5 | slot: (empty) |
| 107 | s178R10.5 | ^2734 | de | S | AGREE | de |
| 108 | s178R10.6 | ^2752\_a |  | none | GAP G6 | slot: dan |
| 109 | s178R10.7 | ^2736 | do- | S | AGREE | do |
| 110 | s178R10.8 | ^115 | -im | T | AGREE | im |
| 111 | s178R10.9 | ^676 | -pe- | P | AGREE | pe |
| 112 | s178R10.10 | ^1060 | -ri- | S | AGREE | ri |
| 113 | s178R10.11 | ^572 | -o- | S | AGREE | o |
| 114 | s178R11.1 | ^3381 | . | stop |  |  |
| 115 | s178R11.2 | 1034 | quel | S | AGREE | Quel |
| 116 | s178R11.3 | 21 | -eu- | T | AGREE | eu |
| 117 | s178R11.4 | 838 | pré- | T | AGREE | pré |
| 118 | s178R11.5 | 2051 | -age | S | AGREE | age |
| 119 | s178R11.6 | 484 | -né | S | AGREE | ne |
| 120 | s178R11.7 | 1288 | ser- | S | AGREE | ser |
| 121 | s178R11.8 | 630 | -oit | S | AGREE | oit |
| 122 | s178R11.9 | 741 | pas | S | AGREE | pas |
| 123 | s178R11.10 | 2337 | cet | S | AGREE | cet |
| 124 | s178R11.11 | 2005 | ar- | P | AGREE | ar |
| 125 | s178R11.12 | 1072 |  | none | GAP G1 | slot: range |
| 126 | s178R12.1 | 411 | -ment | S | AGREE | ment |
| 127 | s178R12.2 | 814 | pour | S | AGREE | pour |
| 128 | s178R12.3 | 218 | l' | S | AGREE | l |
| 129 | s178R12.4 | 2048 |  | none | GAP G1 | slot: 'affer |
| 130 | s178R12.5 | 136 | -mis- | T | AGREE | mis |
| 131 | s178R12.6 | 1235 | -se | S | AGREE | se |
| 132 | s178R12.7 | 411 | -ment | S | AGREE | ment |
| 133 | s178R12.8 | 1237 | si | S | AGREE | si |
| 134 | s178R12.9 | 512 | nécess- | P | AGREE | necess |
| 135 | s178R12.10 | 1816 | ai | S | AGREE | ai |
| 136 | s178R12.11 | 1057 | -re | S | AGREE | re |
| 137 | s178R12.12 | 2734 | de | S | AGREE | de |
| 138 | s178R13.1 | 540 | notre | S | AGREE | Notre |
| 139 | s178R13.2 | 2464 | constitu- | S | AGREE | Constitu |
| 140 | s178R13.3 | 1484 | -tion | S | AGREE | tion |
| 141 | s178R13.4 | 2060 | ainsi | P | AGREE | ainsi |
| 142 | s178R13.5 | 1021 | que | S | AGREE | que |
| 143 | s178R13.6 | 2734 | de | S | AGREE | de |
| 144 | s178R13.7 | 2320 | ceci | P | DIFFER D4 | slot: celui |
| 145 | s178R13.8 | 2737 | -du | S | AGREE | du |
| 146 | s178R13.9 | 2233 | bon | S | AGREE | bon |
| 147 | s178R13.10 | 21\_a | none; bare 21=-eu-/T; rule gives (e-~) | none | GAP G5 | slot: heur |
| 148 | s178R13.11 | 2737 | -du | S | AGREE | du |
| 149 | s178R14.1 | 1208 |  | none | GAP G1 | slot: royaume |
| 150 | s178R14.2 | 407 | même | S | AGREE | meme |
| 151 | s178R14.3 | 3381 | . | stop |  |  |
| 152 | s178R14.4 | 3371 | [¶] | stop |  |  |
| 153 | s178R14.5 | 1045 | quoique | S | AGREE | Quoique |
| 154 | s178R14.6 | 44 | je | S | AGREE | je |
| 155 | s178R14.7 | 484 | -né | S | AGREE | ne |
| 156 | s178R14.8 | 368\_a | -man | T | AGREE | man |
| 157 | s178R14.9 | 1021 | que | S | AGREE | que |
| 158 | s178R14.10 | 741 | pas | S | AGREE | pas |
| 159 | s178R14.11 | 2732 | d' | S | AGREE | d |
| 160 | s178R14.12 | 3145 | être | S | AGREE | etre |
| 161 | s178R15.1 | 2131 | attenti- | P | AGREE | attenti |
| 162 | s178R15.2 | 1403 | sur | S | AGREE | sur |
| 163 | s178R15.3 | 256 | les | S | AGREE | les |
| 164 | s178R15.4 | 2842 | dispos- | P | AGREE | dispos |
| 165 | s178R15.5 | 144 | -ition | P | AGREE | ition |
| 166 | s178R15.6 | 2770 | de_la | S | AGREE | de la |
| 167 | s178R15.7 | 2701 | cour | S | AGREE | Cour |
| 168 | s178R15.8 | 2734 | de | S | AGREE | de |
| 169 | s178R15.9 | 2250 | Berlin | S | AGREE | Berlin |
| 170 | s178R15.10 | 3110 | envers | P | AGREE | envers |
| 171 | s178R15.11 | 242 | le | S | AGREE | le |
| 172 | s178R15.12 | 1207 | Roi | S | AGREE | Roi |
| 173 | s178R16.1 | 2734 | de | S | AGREE | de |
| 174 | s178R16.2 | 1424 | Suède | T | AGREE | Suede |
| 175 | s178R16.3 | 3378 | , | stop |  |  |
| 176 | s178R16.4 | 2327 | cependant | S | AGREE | cependant |
| 177 | s178R16.5 | 2266 | ce | S | AGREE | ce |
| 178 | s178R16.6 | 1021 | que | S | AGREE | que |
| 179 | s178R16.7 | 44 | je | S | AGREE | je |
| 180 | s178R16.8 | 368 | mandé | S | AGREE | mande |
| 181 | s178R16.9 | 2135 | aujourd'hui | P | AGREE | aujourd'hui |
| 182 | s178R16.10 | 3378 | , | stop |  |  |
| 183 | s178R16.11 | 1235 | -se | S | AGREE | se |
| 184 | s178R17.1 | 2235 |  | none | GAP G1 | slot: borne |
| 185 | s178R17.2 | 1806 | a | S | AGREE | à |
| 186 | s178R17.3 | 2838 | dire | S | AGREE | dire |
| 187 | s178R17.4 | 3378 | , | stop |  |  |
| 188 | s178R17.5 | 1021 | que | S | AGREE | que |
| 189 | s178R17.6 | 242 | le | S | AGREE | le |
| 190 | s178R17.7 | 431 | Ministère | S | AGREE | Ministère |
| 191 | s178R17.8 | 407 | même | S | AGREE | meme |
| 192 | s178R17.9 | 484 | -né | S | AGREE | ne |
| 193 | s178R17.10 | 1245 | sait | P | DIFFER D2 | slot: sçait |
| 194 | s178R17.11 | 741 | pas | S | AGREE | pas |
| 195 | s178R17.12 | 604 | ou | S | AGREE | où |
| 196 | s179L01.1 | 65 | il_est | S | AGREE | il est |
| 197 | s179L01.2 | 2170 | avec | S | AGREE | avec |
| 198 | s179L01.3 | 301 | lui | S | AGREE | lui |
| 199 | s179L01.4 | 3020 | et | S | AGREE | et |
| 200 | s179L01.5 | 1308 | s'il | S | AGREE | s'il |
| 201 | s179L01.6 | 3233 | faute- | T | DIFFER D2 | slot: [faut se?] [shared by 2 groups] |
| 202 | s179L01.7 | 1235 | -se | S | DIFFER D3 | slot: [faut se?] [shared by 2 groups] |
| 203 | s179L01.8 | 2442 | confi- | P | AGREE | confi |
| 204 | s179L01.9 | 3017 | -er | S | AGREE | er |
| 205 | s179L01.10 | 1806 | a | S | AGREE | à |
| 206 | s179L01.11 | 301 | lui | S | AGREE | lui |
| 207 | s179L01.12 | 604 | ou | S | AGREE | ou |
| 208 | s179L01.13 | 530 | non | P | AGREE | non |
| 209 | s179L02.1 | 3372 |  | none | GAP G1 | slot: (empty) |
| 210 | s179L02.2 | 44 | je | S | AGREE | Je |
| 211 | s179L02.3 | 484 | -né | S | AGREE | ne |
| 212 | s179L02.4 | 817 | pourr- | S | AGREE | pourr |
| 213 | s179L02.5 | 627 | -ois | S | DIFFER D4 | slot: ai |
| 214 | s179L02.6 | 2854 | donc | S | AGREE | donc |
| 215 | s179L02.7 | 1204 | rien | S | AGREE | rien |
| 216 | s179L02.8 | 2838 | dire | S | AGREE | dire |
| 217 | s179L02.9 | 3065 | encore | S | DIFFER D2 | slot: encor |
| 218 | s179L02.10 | 2734 | de | S | AGREE | de |
| 219 | s179L02.11 | 2266 | ce | S | AGREE | ce |
| 220 | s179L02.12 | 3378 | , | stop |  |  |
| 221 | s179L02.13 | 1022 | qui | S | AGREE | qui |
| 222 | s179L02.14 | 817 | pourr- | S | AGREE | pourr |
| 223 | s179L03.1 | 630 | -oit | S | AGREE | oit |
| 224 | s179L03.2 | 2175 | avoir | S | AGREE | avoir |
| 225 | s179L03.3 | 1037 | quelque | S | AGREE | quelque |
| 226 | s179L03.4 | 1125? | (relatif?) doubtful digit | P | GAP G3 | slot: relation [shared by 2 groups] |
| 227 | s179L03.5 | 387 |  | none | GAP G1 | slot: relation [shared by 2 groups] |
| 228 | s179L03.6 | 1403 | sur | S | AGREE | sur |
| 229 | s179L03.7 | 240 | la | S | AGREE | la |
| 230 | s179L03.8 | 2470 | continu- | S | AGREE | continu |
| 231 | s179L03.9 | 2126 | -ation | S | AGREE | ation |
| 232 | s179L03.10 | 2803 | des | S | AGREE | des |
| 233 | s179L03.11 | 1377 | -sive | T | DIFFER D4 | slot: [Turcs?] [shared by 2 groups] |
| 234 | s179L03.12 | 15?43? | (Thorn?) doubtful digit | T | GAP G3 | slot: [Turcs?] [shared by 2 groups] |
| 235 | s179L03.13 | 3378 | , | stop |  |  |
| 236 | s179L03.14 | 2856 | dont | S | AGREE | dont |
| 237 | s179L04.1 | 2266 | ce | S | AGREE | ce |
| 238 | s179L04.2 | 853 | Prince | S | AGREE | Prince |
| 239 | s179L04.3 | 1806 | a | S | AGREE | a |
| 240 | s179L04.4 | 2776 | demande | S | AGREE | demandé |
| 241 | s179L04.5 | 218 | l' | S | AGREE | l |
| 242 | s179L04.6 | 3104 | entremise | T | AGREE | entremise |
| 243 | s179L04.7 | 2803 | des | S | AGREE | des |
| 244 | s179L04.8 | 2701 | cour | S | AGREE | Cour |
| 245 | s179L04.9 | 2734 | de | S | AGREE | de |
| 246 | s179L04.10 | 281 | Londres | S | AGREE | Londres |
| 247 | s179L04.11 | 3020 | et | S | AGREE | et |
| 248 | s179L04.12 | 2734 | de | S | AGREE | de |
| 249 | s179L04.13 | 2250 | Berlin | S | AGREE | Berlin |
| 250 | s179L04.14 | 3377 | : | stop |  |  |
| 251 | s179L05.1 | 1560 | une | S | AGREE | Une |
| 252 | s179L05.2 | 2405 | circonstances | S | DIFFER D2 | slot: circonstance |
| 253 | s179L05.3 | 2327 | cependant | S | AGREE | cependant |
| 254 | s179L05.4 | 2123? | (assez?) doubtful digit | S | GAP G3 | slot: assez remarqu [shared by 2 groups] |
| 255 | s179L05.5 | 1127 | remarque | S | DIFFER D2 | slot: assez remarqu [shared by 2 groups] |
| 256 | s179L05.6 | 2015 | -able | P | AGREE | able |
| 257 | s179L05.7 | 2751 | dans | S | AGREE | dans |
| 258 | s179L05.8 | 240 | la | S | AGREE | la |
| 259 | s179L05.9 | 1322 | situ- | T | AGREE | situ |
| 260 | s179L05.10 | 2126 | -ation | S | AGREE | ation |
| 261 | s179L05.11 | 604 | ou | S | AGREE | où |
| 262 | s179L05.12 | 1235 | -se | S | AGREE | se |
| 263 | s179L05.13 | 1540 | trouve | S | AGREE | trouve |
| 264 | s179L05.14 | 2043 | actuel- | S | AGREE | actuel |
| 265 | s179L06.1 | 240 | la | S | AGREE | la |
| 266 | s179L06.2 | 1424 | Suède | T | AGREE | Suede |
| 267 | s179L06.3 | 3378 | , | stop |  |  |
| 268 | s179L06.4 | 3128 | est | S | AGREE | est |
| 269 | s179L06.5 | 3178 | ? | N | GAP G2 | slot: (empty) |
| 270 | s179L06.6 | 1018 | qu' | S | AGREE | qu |
| 271 | s179L06.7 | 1806 | a | S | AGREE | à |
| 272 | s179L06.8 | 185 | -ko- | P | DIFFER D3 | slot: [Kongsberg?], ville [shared by 7 groups] |
| 273 | s179L06.9 | 481 | -n | P | DIFFER D3 | slot: [Kongsberg?], ville [shared by 7 groups] |
| 274 | s179L06.10 | 3304 | -g | P | DIFFER D3 | slot: [Kongsberg?], ville [shared by 7 groups] |
| 275 | s179L06.11 | 1230 | -s | S | DIFFER D3 | slot: [Kongsberg?], ville [shared by 7 groups] |
| 276 | s179L06.12 | 2250\_c | -ber- | S | DIFFER D3 | slot: [Kongsberg?], ville [shared by 7 groups] |
| 277 | s179L06.13 | 3304 | -g | P | DIFFER D3 | slot: [Kongsberg?], ville [shared by 7 groups] |
| 278 | s179L06.14 | 3378 | , | stop |  |  |
| 279 | s179L07.1 | 1634 |  | none | GAP G1 | slot: [Kongsberg?], ville [shared by 7 groups] |
| 280 | s179L07.2 | 1322 | situ- | T | AGREE | situ |
| 281 | s179L07.3 | 3005 | -ée | S | AGREE | ée |
| 282 | s179L07.4 | 2751 | dans | S | AGREE | dans |
| 283 | s179L07.5 | 240 | la | S | DIFFER D4 | slot: le |
| 284 | s179L07.6 | 2735 | di | S | AGREE | Di |
| 285 | s179L07.7 | 572 | -o- | S | AGREE | o |
| 286 | s179L07.8 | 2266 | ce | S | AGREE | ce |
| 287 | s179L07.9 | 1235? | (-se?) doubtful digit | S | GAP G3 | slot: se |
| 288 | s179L07.10 | 2734 | de | S | AGREE | de |
| 289 | s179L07.11 | 2271\_a | -ch | T | AGREE | Ch |
| 290 | s179L07.12 | 1060 | -ri- | S | AGREE | ri |
| 291 | s179L07.13 | 1376\_c | none; bare 1376=stipul-/T; rule gives (sti-~) | none | GAP G5 | slot: sti |
| 292 | s179L08.1 | 1806 | a | S | AGREE | a |
| 293 | s179L08.2 | 485 | -ni | S | AGREE | ni |
| 294 | s179L08.3 | 1806 | a | S | AGREE | a |
| 295 | s179L08.4 | 3014 | en | S | AGREE | en |
| 296 | s179L08.5 | 536\_a | Nor- | T | AGREE | Nor |
| 297 | s179L08.6 | 1577 | -ve | S | AGREE | vè |
| 298 | s179L08.7 | 3306 | -ge | S | AGREE | ge |
| 299 | s179L08.8 | 3378 | , | stop |  |  |
| 300 | s179L08.9 | 604 | ou | S | AGREE | où |
| 301 | s179L08.10 | 2768 | déjà | S | AGREE | deja |
| 302 | s179L08.11 | 2168 | avant | S | AGREE | avant |
| 303 | s179L08.12 | 242 | le | S | AGREE | le |
| 304 | s179L08.13 | 1467 | tems | P | AGREE | tems |
| 305 | s179L09.1 | 2737 | -du | S | AGREE | du |
| 306 | s179L09.2 | 1117\_b |  | none | GAP G6 | slot: reg |
| 307 | s179L09.3 | 484 | -né | S | AGREE | ne |
| 308 | s179L09.4 | 2770 | de_la | S | AGREE | de la |
| 309 | s179L09.5 | 362 | maison | S | AGREE | Maison |
| 310 | s179L09.6 | 2732 | d' | S | AGREE | d |
| 311 | s179L09.7 | 1734 | We- | T | DIFFER D4 | slot: e Va |
| 312 | s179L09.8 | 1233 | sa | S | AGREE | sa |
| 313 | s179L09.9 | 3378 | , | stop |  |  |
| 314 | s179L09.10 | 70 | il_y_a | S | AGREE | il y a |
| 315 | s179L09.11 | 3021 | eu | S | AGREE | eu |
| 316 | s179L09.12 | 2803 | des | S | AGREE | des |
| 317 | s179L09.13 | 321 | mi- | P | AGREE | mi |
| 318 | s179L10.1 | 484 | -né | S | AGREE | ne |
| 319 | s179L10.2 | 1231? | (-s-?) doubtful digit | P | GAP G3 | slot: s |
| 320 | s179L10.3 | 2732 | d' | S | AGREE | d |
| 321 | s179L10.4 | 2114 | -ge- | T | AGREE | ge |
| 322 | s179L10.5 | 1531 | très | S | AGREE | très |
| 323 | s179L10.6 | 1060 | -ri- | S | AGREE | ri |
| 324 | s179L10.7 | 2272 | -che- | S | AGREE | che |
| 325 | s179L10.8 | 1230 | -s | S | AGREE | s |
| 326 | s179L10.9 | 3378 | , | stop |  |  |
| 327 | s179L10.10 | 361 | mais | S | AGREE | mais |
| 328 | s179L10.11 | 1022 | qui | S | AGREE | qui |
| 329 | s179L10.12 | 2788 | depuis | S | AGREE | depuis |
| 330 | s179L10.13 | 1342 | sont | S | AGREE | sont |
| 331 | s179L11.1 | 1487 | tombe | T | AGREE | tombé |
| 332 | s179L11.2 | 3005 | -ée | S | DIFFER D4 | slot: e |
| 333 | s179L11.3 | 1230 | -s | S | AGREE | s |
| 334 | s179L11.4 | 3014 | en | S | AGREE | en |
| 335 | s179L11.5 | 2734 | de | S | AGREE | de |
| 336 | s179L11.6 | 2264 | ca- | S | AGREE | ca |
| 337 | s179L11.7 | 2782\_a |  | none | GAP G6 | slot: den |
| 338 | s179L11.8 | 2266 | ce | S | AGREE | ce |
| 339 | s179L11.9 | 3378 | , | stop |  |  |
| 340 | s179L11.10 | 587 | on | S | AGREE | on |
| 341 | s179L11.11 | 2420 | commence- | S | AGREE | commence |
| 342 | s179L11.12 | 2734 | de | S | AGREE | de |
| 343 | s179L12.1 | 342? |  | none | GAP G4 | slot: nouveau |
| 344 | s179L12.2 | 1806 | a | S | AGREE | à |
| 345 | s179L12.3 | 1232 | s' | S | AGREE | s |
| 346 | s179L12.4 | 620 | occup- | P | AGREE | occup |
| 347 | s179L12.5 | 3017 | -er | S | AGREE | er |
| 348 | s179L12.6 | 2770\_a | de_l' | S | DIFFER D4 | slot: d' |
| 349 | s179L12.7 | 3172\_a | exp- | T | AGREE | exp |
| 350 | s179L12.8 | 630 | -oit | S | AGREE | oit |
| 351 | s179L12.9 | 2126 | -ation | S | AGREE | ation |
| 352 | s179L12.10 | 2732 | d' | S | AGREE | d |
| 353 | s179L12.11 | 2266 | ce | S | AGREE | ce |
| 354 | s179L12.12 | 430 | -miné | T | AGREE | mine |
| 355 | s179L12.13 | 1066\_c | -rai- | P | AGREE | rai |
| 356 | s179L13.1 | 3020 | et | S | AGREE | et |
| 357 | s179L13.2 | 2732 | d' | S | AGREE | d |
| 358 | s179L13.3 | 2113 | après | S | AGREE | après |
| 359 | s179L13.4 | 1560 | une | S | AGREE | une |
| 360 | s179L13.5 | 257? | (lettre?) doubtful digit | S | GAP G3 | slot: lettre authentique [shared by 2 groups] |
| 361 | s179L13.6 | 2161 |  | none | GAP G1 | slot: lettre authentique [shared by 2 groups] |
| 362 | s179L13.7 | 2737 | -du | S | AGREE | du |
| 363 | s179L13.8 | 243?3 | (concerne?) doubtful digit | P | GAP G3 | slot: Conseiller |
| 364 | s179L13.9 | 3378 | , | stop |  |  |
| 365 | s179L13.10 | 1022 | qui | S | AGREE | qui |
| 366 | s179L13.11 | 3014 | en | S | AGREE | en |
| 367 | s179L13.12 | 1806\_m | none; bare 1806=a/S; rule gives nothing | none | GAP G5 | slot: dir [shared by 5 groups] |
| 368 | s179L13.13 | 240\_n | none; bare 240=la/S; rule gives nothing | none | GAP G5 | slot: dir [shared by 5 groups] |
| 369 | s179L14.1 | 2840\_o | none; bare 2840=directe/S; rule gives nothing | none | GAP G5 | slot: dir [shared by 5 groups] |
| 370 | s179L14.2 | 127\_p | none; bare 127=-ion/S; rule gives nothing | none | GAP G5 | slot: dir [shared by 5 groups] |
| 371 | s179L14.3 | 2838 | dire | S | DIFFER D2 | slot: dir [shared by 5 groups] |
| 372 | s179L14.4 | 40 | -i- | S | AGREE | i |
| 373 | s179L14.5 | 3306 | -ge | S | AGREE | ge |
| 374 | s179L14.6 | 256 | les | S | AGREE | les |
| 375 | s179L14.7 | 638 | opér- | T | AGREE | oper |
| 376 | s179L14.8 | 2126 | -ation | S | AGREE | ation |
| 377 | s179L14.9 | 1230 | -s | S | AGREE | s |
| 378 | s179L14.10 | 3378 | , | stop |  |  |
| 379 | s179L14.11 | 587 | on | S | AGREE | on |
| 380 | s179L14.12 | 1235 | -se | S | AGREE | se |
| 381 | s179L14.13 | 867 |  | none | GAP G1 | slot: prome |
| 382 | s179L15.1 | 1435 | -t- | S | AGREE | t |
| 383 | s179L15.2 | 2803 | des | S | AGREE | des |
| 384 | s179L15.3 | 701 | -pro- | S | AGREE | pro |
| 385 | s179L15.4 | 2737 | -du | S | AGREE | du |
| 386 | s179L15.5 | 141 | -it | P | AGREE | it |
| 387 | s179L15.6 | 1230 | -s | S | AGREE | s |
| 388 | s179L15.7 | 1531 | très | S | AGREE | très |
| 389 | s179L15.8 | 2460 | considér- | P | AGREE | consider |
| 390 | s179L15.9 | 2015 | -able | P | AGREE | able |
| 391 | s179L15.10 | 1230 | -s | S | AGREE | s |
| 392 | s179L15.11 | 3381 | . | stop |  |  |
| 393 | s179L15.12 | 3371 | [¶] | stop |  |  |
| 394 | s179L15.13 | 62 | il | S | AGREE | Il |
| 395 | s179L16.1 | 1232 | s' | S | AGREE | s |
| 396 | s179L16.2 | 2052 | agi- | P | AGREE | agi |
| 397 | s179L16.3 | 1335? | (somme?) doubtful digit | T | GAP G3 | slot: t |
| 398 | s179L16.4 | 360 | mainten- | S | AGREE | mainten |
| 399 | s179L16.5 | 2087 | -ant | S | AGREE | ant |
| 400 | s179L16.6 | 55 | ici | S | AGREE | ici |
| 401 | s179L16.7 | 2734 | de | S | AGREE | de |
| 402 | s179L16.8 | 2436 | conclue | T | DIFFER D2 | slot: conclur |
| 403 | s179L16.9 | 1057 | -re | S | AGREE | re |
| 404 | s179L16.10 | 1337 | son | S | DIFFER D4 | slot: un |
| 405 | s179L16.11 | 1521 | Traité | P | AGREE | Traité |
| 406 | s179L16.12 | 2734 | de | S | AGREE | de |
| 407 | s179L16.13 | 2421 |  | none | GAP G1 | slot: Commerce entre [shared by 2 groups] |
| 408 | s179L17.1 | 2470 | continu- | S | DIFFER D4 | slot: Commerce entre [shared by 2 groups] |
| 409 | s179L17.2 | 256 | les | S | AGREE | les |
| 410 | s179L17.3 | 886 | Puissance | P | AGREE | puissance |
| 411 | s179L17.4 | 2222\_e |  | none | GAP G6 | slot: s bar |
| 412 | s179L17.5 | 2203 | Ba- | P | AGREE | ba |
| 413 | s179L17.6 | 1158 | -res | P | AGREE | res |
| 414 | s179L17.7 | 1021 | que | S | AGREE | que |
| 415 | s179L17.8 | 1230 | -s | S | AGREE | s |
| 416 | s179L17.9 | 2732 | d' | S | AGREE | d |
| 417 | s179L17.10 | 1818 | -ale | P | DIFFER D4 | slot: 'Al |
| 418 | s179L17.11 | 3306 | -ge | S | AGREE | ge |
| 419 | s179L17.12 | 1053? | (-r?) doubtful digit | S | GAP G3 | slot: r |
| 420 | s179L17.13 | 3378 | , | stop |  |  |
| 421 | s179L17.14 | 1444 | -tu- | P | AGREE | Tu |
| 422 | s179L18.1 | 483 | -na | P | DIFFER D4 | slot: ni |
| 423 | s179L18.2 | 1230 | -s | S | AGREE | s |
| 424 | s179L18.3 | 3020 | et | S | AGREE | et |
| 425 | s179L18.4 | 1450 | -tri- | P | AGREE | Tri |
| 426 | s179L18.5 | 680 | -po- | P | AGREE | po |
| 427 | s179L18.6 | 244 | li- | S | AGREE | li |
| 428 | s179L18.7 | 1?230 | (-s?) doubtful digit | S | GAP G3 | slot: (empty) |
| 429 | s179L18.8 | 3377 | : | stop |  |  |
| 430 | s179L18.9 | 242 | le | S | AGREE | Le |
| 431 | s179L18.10 | 866 | projet | S | AGREE | projet |
| 432 | s179L18.11 | 3014 | en | S | AGREE | en |
| 433 | s179L18.12 | 3128 | est | S | AGREE | est |
| 434 | s179L18.13 | 1611 | -ven- | P | AGREE | ven |
| 435 | s179L18.14 | 1551 | -u- | S | AGREE | u |
| 436 | s179L19.1 | 2734 | de | S | AGREE | de |
| 437 | s179L19.2 | 2718 | Constantinople | T | AGREE | Constantinople |
| 438 | s179L19.3 | 3378 | , | stop |  |  |
| 439 | s179L19.4 | 587 | on | S | AGREE | on |
| 440 | s179L19.5 | 1232 | s' | S | AGREE | s |
| 441 | s179L19.6 | 3043\_a |  | none | GAP G6 | slot: 'effor |
| 442 | s179L19.7 | 2266 | ce | S | AGREE | ce |
| 443 | s179L19.8 | 2043 | actuel- | S | AGREE | actuel |
| 444 | s179L19.9 | 1806 | a | S | AGREE | à |
| 445 | s179L19.10 | 1337 | son | S | AGREE | son |
| 446 | s179L19.11 | 3157 |  | none | GAP G1 | slot: exam |
| 447 | s179L19.12 | 3014 | en | S | AGREE | en |
| 448 | s179L19.13 | 3020 | et | S | AGREE | et |
| 449 | s179L20.1 | 2732 | d' | S | AGREE | d |
| 450 | s179L20.2 | 218 | l' | S | AGREE | l |
| 451 | s179L20.3 | 2103\_c |  | none | GAP G6 | slot: (empty) |
| 452 | s179L20.4 | 40 | -i- | S | AGREE | i |
| 453 | s179L20.5 | 1021 | que | S | AGREE | que |
| 454 | s179L20.6 | 1053? | (-r?) doubtful digit | S | GAP G3 | slot: r |
| 455 | s179L20.7 | 426 | mieux | P | AGREE | mieux |
| 456 | s179L20.8 | 1806 | a | S | AGREE | à |
| 457 | s179L20.9 | 218 | l' | S | AGREE | l |
| 458 | s179L20.10 | 3153? | (-eux?) doubtful digit | P | GAP G3 | slot: 'etat |
| 459 | s179L20.11 | 2734 | de | S | AGREE | de |
| 460 | s179L20.12 | 878 | Prusse | S | AGREE | Prusse |
| 461 | s179L20.13 | 3020 | et | S | AGREE | et |
| 462 | s179L20.14 | 1026 | quand | P | AGREE | quand |
| 463 | s179R01.1 | 2321 | cela | S | AGREE | cela |
| 464 | s179R01.2 | 1288 | ser- | S | AGREE | ser |
| 465 | s179R01.3 | 3221 | fait | S | AGREE | fait |
| 466 | s179R01.4 | 3377 | : | stop |  |  |
| 467 | s179R01.5 | 456 | Mr | S | AGREE | Mr |
| 468 | s179R01.6 | 2734 | de | S | DIFFER D3 | slot: d'[Etry?] [shared by 4 groups] |
| 469 | s179R01.7 | 3000 | -é | S | DIFFER D3 | slot: d'[Etry?] [shared by 4 groups] |
| 470 | s179R01.8 | 1450 | -tri- | P | DIFFER D3 | slot: d'[Etry?] [shared by 4 groups] |
| 471 | s179R01.9 | 17?66 | (-y-?) doubtful digit | S | GAP G3 | slot: d'[Etry?] [shared by 4 groups] |
| 472 | s179R01.10 | 40 | -i- | S | AGREE | i |
| 473 | s179R01.11 | 1055 | -ra | S | AGREE | ra |
| 474 | s179R01.12 | 3014 | en | S | AGREE | en |
| 475 | s179R01.13 | 1024 | qualité | S | AGREE | qualité |
| 476 | s179R01.14 | 2732 | d' | S | AGREE | d |
| 477 | s179R02.1 | 3114 | envoyé | P | AGREE | Envoyé |
| 478 | s179R02.2 | 2737 | -du | S | AGREE | du |
| 479 | s179R02.3 | 1207 | Roi | S | AGREE | Roi |
| 480 | s179R02.4 | 2734 | de | S | AGREE | de |
| 481 | s179R02.5 | 878 | Prusse | S | AGREE | Prusse |
| 482 | s179R02.6 | 814 | pour | S | AGREE | pour |
| 483 | s179R02.7 | 242 | le | S | AGREE | le |
| 484 | s179R02.8 | 423? | (-mettre?) doubtful digit | S | GAP G3 | slot: mettre |
| 485 | s179R02.9 | 3014 | en | S | AGREE | en |
| 486 | s179R02.10 | 3162 | exécut- | S | AGREE | execut |
| 487 | s179R02.11 | 1484 | -tion | S | DIFFER D2 | slot: ion |
| 488 | s179R02.12 | 3381 | . | stop |  |  |
| 489 | s179R02.13 | 3371 | [¶] | stop |  |  |
| 490 | s179R02.14 | 1045 | quoique | S | AGREE | Quoique |
| 491 | s179R02.15 | 218 | l' | S | AGREE | l |
| 492 | s179R02.16 | 3060 | Empereur | S | AGREE | Empereur |
| 493 | s179R03.1 | 2737 | -du | S | AGREE | du |
| 494 | s179R03.2 | 2420 | commence- | S | AGREE | commence |
| 495 | s179R03.3 | 411 | -ment | S | AGREE | ment |
| 496 | s179R03.4 | 2063 | ait | P | AGREE | ait |
| 497 | s179R03.5 | 2855 | donn- | S | AGREE | donn |
| 498 | s179R03.6 | 814 | pour | S | AGREE | pour |
| 499 | s179R03.7 | 1145 | répon- | S | AGREE | repon |
| 500 | s179R03.8 | 1021 | que | S | AGREE | que |
| 501 | s179R03.9 | 218 | l' | S | AGREE | l |
| 502 | s179R03.10 | 620 | occup- | P | AGREE | occup |
| 503 | s179R03.11 | 2126 | -ation | S | AGREE | ation |
| 504 | s179R03.12 | 2734 | de | S | AGREE | de |
| 505 | s179R03.13 | 266 | -li- | P | AGREE | Li |
| 506 | s179R03.14 | 3000 | -é | S | AGREE | e |
| 507 | s179R03.15 | 3306 | -ge | S | AGREE | ge |
| 508 | s179R03.16 | 714 | par | S | AGREE | par |
| 509 | s179R04.1 | 1303 | ses | S | AGREE | ses |
| 510 | s179R04.2 | 1338 |  | none | GAP G1 | slot: trouppes |
| 511 | s179R04.3 | 2176 | avoit | S | AGREE | avoit |
| 512 | s179R04.4 | 3021 | eu | S | AGREE | eu |
| 513 | s179R04.5 | 267 | lieu | S | AGREE | lieu |
| 514 | s179R04.6 | 2472 | contre | S | AGREE | contre |
| 515 | s179R04.7 | 1337 | son | S | AGREE | son |
| 516 | s179R04.8 | 1237\_c | none; bare 1237=si/S; rule gives nothing | none | GAP G5 | slot: sç |
| 517 | s179R04.9 | 1551 | -u- | S | AGREE | u |
| 518 | s179R04.10 | 3378 | , | stop |  |  |
| 519 | s179R04.11 | 63 | il_a_été | P | DIFFER D2 | slot: il est |
| 520 | s179R04.12 | 2332 | cert- | P | AGREE | cert |
| 521 | s179R04.13 | 2327 | cependant | S | AGREE | cependant |
| 522 | s179R04.14 | 1021 | que | S | AGREE | que |
| 523 | s179R04.15 | 2751 | dans | S | AGREE | dans |
| 524 | s179R05.1 | 1233 | sa | S | AGREE | sa |
| 525 | s179R05.2 | 1264 | second | P | AGREE | second |
| 526 | s179R05.3 | 1145 | répon- | S | AGREE | repon |
| 527 | s179R05.4 | 1041 | qu'il | S | AGREE | qu'il |
| 528 | s179R05.5 | 1806 | a | S | AGREE | a |
| 529 | s179R05.6 | 2855 | donn- | S | AGREE | donn |
| 530 | s179R05.7 | 1806 | a | S | AGREE | à |
| 531 | s179R05.8 | 240 | la | S | AGREE | la |
| 532 | s179R05.9 | 2701 | cour | S | AGREE | Cour |
| 533 | s179R05.10 | 2734 | de | S | AGREE | de |
| 534 | s179R05.11 | 2250 | Berlin | S | AGREE | Berlin |
| 535 | s179R05.12 | 3378 | , | stop |  |  |
| 536 | s179R05.13 | 62 | il | S | AGREE | il |
| 537 | s179R05.14 | 2111 | approuvé | T | AGREE | approuve |
| 538 | s179R05.15 | 1510 | tout_ce_qui | T | AGREE | tout ce qui |
| 539 | s179R05.16 | 1022 | qui | S | DIFFER D5 | slot: (empty) |
| 540 | s179R06.1 | 1232 | s' | S | AGREE | s |
| 541 | s179R06.2 | 3128 | est | S | AGREE | est |
| 542 | s179R06.3 | 3221 | fait | S | AGREE | fait |
| 543 | s179R06.4 | 2751 | dans | S | AGREE | dans |
| 544 | s179R06.5 | 2266 | ce | S | AGREE | ce |
| 545 | s179R06.6 | 711 | Pais | S | AGREE | païs |
| 546 | s179R06.7 | 3377 | : | stop |  |  |
| 547 | s179R06.8 | 62 | il | S | AGREE | Il |
| 548 | s179R06.9 | 123?2 | (s'?) doubtful digit | S | GAP G3 | slot: s' |
| 549 | s179R06.10 | 3014 | en | S | AGREE | en |
| 550 | s179R06.11 | 1387\_b | sui- | P | AGREE | sui |
| 551 | s179R06.12 | 1382 | succès | S | DIFFER D4 | slot: vra |
| 552 | s179R06.13 | 714 | par | S | AGREE | par |
| 553 | s179R06.14 | 2457 | conséquent | S | AGREE | consequent |
| 554 | s179R06.15 | 3065 | encore | S | DIFFER D2 | slot: encor |
| 555 | s179R07.1 | 328 | main | S | AGREE | main |
| 556 | s179R07.2 | 1440 | -te- | S | AGREE | te |
| 557 | s179R07.3 | 3172 | expli- | P | AGREE | expli |
| 558 | s179R07.4 | 2264 | ca- | S | AGREE | ca |
| 559 | s179R07.5 | 1484 | -tion | S | AGREE | tion |
| 560 | s179R07.6 | 2734 | de | S | AGREE | de |
| 561 | s179R07.7 | 240 | la | S | AGREE | la |
| 562 | s179R07.8 | 732 | part | S | AGREE | part |
| 563 | s179R07.9 | 2734 | de | S | AGREE | de |
| 564 | s179R07.10 | 2334 | ces | S | AGREE | ces |
| 565 | s179R07.11 | 2701 | cour | S | AGREE | Cour |
| 566 | s179R07.12 | 2168 | avant | S | AGREE | avant |
| 567 | s179R07.13 | 1021 | que | S | AGREE | que |
| 568 | s179R07.14 | 256 | les | S | AGREE | les |
| 569 | s179R07.15 | 2045 | affaire | S | AGREE | affaire |
| 570 | s179R08.1 | 1022 | qui | S | AGREE | qui |
| 571 | s179R08.2 | 2433 | concerne | P | AGREE | concerne |
| 572 | s179R08.3 | 3077 | -ent | S | DIFFER D4 | slot: nt |
| 573 | s179R08.4 | 242 | le | S | AGREE | le |
| 574 | s179R08.5 | 711 | Pais | S | AGREE | païs |
| 575 | s179R08.6 | 2734 | de | S | AGREE | de |
| 576 | s179R08.7 | 263\_a | none; bare 263=libre/P; rule gives (libr-~) | none | GAP G5 | slot: Lie |
| 577 | s179R08.8 | 3306 | -ge | S | AGREE | ge |
| 578 | s179R08.9 | 3020 | et | S | AGREE | et |
| 579 | s179R08.10 | 407 | même | S | AGREE | meme |
| 580 | s179R08.11 | 2320 | ceci | P | DIFFER D4 | slot: celui |
| 581 | s179R08.12 | 2734 | de | S | AGREE | de |
| 582 | s179R08.13 | 2233\_e | none; bare 2233=bon/S; rule gives nothing | none | GAP G5 | slot: Bra |
| 583 | s179R08.14 | 2203 | Ba- | P | AGREE | ba |
| 584 | s179R09.1 | 546 | -nt | S | AGREE | nt |
| 585 | s179R09.2 | 883 | puis | P | AGREE | puis |
| 586 | s179R09.3 | 1281 | sent- | P | AGREE | sent |
| 587 | s179R09.4 | 3145 | être | S | AGREE | être |
| 588 | s179R09.5 | 1116 | regarde | S | AGREE | regardé |
| 589 | s179R09.6 | 3005 | -ée | S | DIFFER D4 | slot: es |
| 590 | s179R09.7 | 2411 | comme | S | AGREE | comme |
| 591 | s179R09.8 | 3101 | entière- | P | AGREE | entiere |
| 592 | s179R09.9 | 411 | -ment | S | AGREE | ment |
| 593 | s179R09.10 | 1472 | ter- | S | AGREE | ter |
| 594 | s179R09.11 | 430 | -miné | T | AGREE | miné |
| 595 | s179R09.12 | 3018 | -s | S | AGREE | s |
| 596 | s179R09.13 | 3381 | . | stop |  |  |
| 597 | s179R09.14 | 2160 | ? | N | TAIL T2 |  |
| 598 | s179R09.15 | 2041? | (acqui-?) doubtful digit | T | TAIL T2 |  |
| 599 | s179R09.16 | 1781 | Za- | P | TAIL T1 |  |
| 600 | s179R10.1 | 2213 |  | none | TAIL T2 |  |
| 601 | s179R10.2 | 2262 | -c | S | TAIL T1 |  |
| 602 | s179R10.3 | 183 | -ki | P | TAIL T1 |  |
| 603 | s179R10.4 | 2500 | ? | N | TAIL T2 |  |
| 604 | s179R10.5 | 1350? | (Her-?) doubtful digit | T | TAIL T2 |  |
| 605 | s179R10.6 | 220 |  | none | TAIL T2 |  |
| 606 | s179R10.7 | 3088 | ? | N | TAIL T2 |  |
| 607 | s179R10.8 | 337? |  | none | TAIL T2 |  |

## 2. Reading: the French as decoded from the cipher alone

Fragments are joined where the key marks them as word parts. Spelling is the key's (modern), not the clerk's. Paragraphs break at the cipher's own paragraph mark 3371.

j'ai Lu·très respect·eu·se·ment dans les dernier ordre de Votre Majesté qu'a la séances de la Diète·du (3~)- [?3401?] [?2758] dernier, on a [?1340] les preuve de l'in·suffioissan°·ce de la le·x·çu·ri·a·ta: combien et combien respect(u?)·eu·se·ment n'ai je pas [?1346] dans le temps, que la Diète s'occupoit d'établie cette loix°, qu'en l'établie·ssant sa premier·oissan°·tant°·tion·euse°·pu être la même, qu'elle a été [?3178] lors·de son originé, dont le·ti°tre est ex°·de [?2752a] doim°·perio. quel·eu°·pré°age·né seroit pas cet ar- [?1072] -ment pour l'- [?2048] -mis°se·ment si nécess·ai·re de notre constitution ainsi que de ceci·du bon (e~)du [?1208] même.

quoique je·né·man° que pas d'être attenti·sur les disposition de la cour de Berlin envers le Roi de Suède°, cependant ce que je mandé aujourd'hui, -se [?2235] a dire, que le Ministère même·né sait pas ou il est avec lui et s'il faute°se confier a lui ou non [?3372] je·né pourrois donc rien dire encore de ce, qui pourroit avoir quelque (relatif?) [?387] sur la continuation des·sive° (Thorn?), dont ce Prince a demande l'entremise° des cour de Londres et de Berlin: une circonstances cependant (assez?) remarque·able dans la situ°ation ou·se trouve actuel·la Suède°, est [?3178] qu'a·kon·g·s·berg, [?1634] situ°ée dans la di·o·ce·(se?) de·ch°·ri·(sti~)·a·ni a en Nor°ve·ge, ou déjà avant le tems·du [?1117b] -né de la maison d'We°·sa, il y a eu des miné·(s?)·d'ge°·très·riches, mais qui depuis sont tombe°·ée·s en de ca- [?2782a] ce, on commence·de [?342?] a s'occuper de l'exp°oit·ation d'ce·miné°·rai·et d'après une (lettre?) [?2161] -du (concerne?), qui en [?1806m] [?240n] [?2840o] [?127p] dire·ige les opér°ation·s, on·se [?867] -t·des·produ·it·s très considérable·s.

il s'agi·(somme?) maintenant ici de conclue°·re son Traité de [?2421] continu·les Puissance [?2222e] Bares que·s d'ale·ge·(r?), -tuna·s et·tripo·li(s?): le projet en est·venu·de Constantinople°, on s'- [?3043a] ce actuel·a son [?3157] en et d'l'- [?2103c] -i·que·(r?) mieux a l'(eux?) de Prusse et quand cela ser·fait: Mr de·é·tri(y?)ira en qualité d'envoyé·du Roi de Prusse pour le·(mettre?) en exécuttion.

quoique l'Empereur·du commencement ait donn·pour répon·que l'occupation de·lié·ge par ses [?1338] avoit eu lieu contre son [?1237c] -u, il a été cert·cependant que dans sa second répon·qu'il a donn·a la cour de Berlin, il approuvé° tout ce qui° qui s'est fait dans ce Pais: il (s'?)en sui·succès par conséquent encore main·te·expli·cation de la part de ces cour avant que les affaire qui concerne·ent le Pais de (libr~)ge et même ceci de [?2233e] Bant puis sent·être regarde·ée comme entièrement terminé°·s. [?2160] (acqui?)·Za- [?2213] -c·ki [?2500] (Her?)- [?220] [?3088] [?337?]

## 3. Check against the clear copy

Counted by script over the 572 word groups (stops left out, as scorer A does). AGREE = the scorer matched the group's key value (S, P or T) to the clear copy in order. DIFFER = the group has a key value (exact lookup, digits sure) but the scorer did not match it. GAP = no key value (code absent, row N, lettered code absent, or a doubtful digit, which scorer rule A13 counts as no value). CLOSING = the opening and closing groups around the signature (hand list in `zr_text.py`; for Nos 108 and 162 the same groups as the cut of scorer rule A11), which have no counterpart in the clear body.

| class | groups | share of 572 |
|---|---|---|
| agree | 461 | 80.6% |
| differ | 49 | 8.6% |
| gap | 51 | 8.9% |
| closing | 11 | 1.9% |
| total | 572 | check 461 + 49 + 51 + 11 = 572 |

Subclasses (rule in `build_reading.py`, function `fit`; hand overrides are listed in section 5 and in `zr_text.py`):

| class | subclass | groups |
|---|---|---|
| agree | A matched by scorer A (S+P+T line) | 461 |
| differ | D1 clear copy abbreviates the same word | 1 |
| differ | D2 same word, other spelling or ending | 16 |
| differ | D3 fits the clear text (scorer left it unmatched) | 10 |
| differ | D4 key value does not fit the clear text | 20 |
| differ | D5 no clear text at this place | 2 |
| gap | G1 code not in key | 14 |
| gap | G2 key row N (seen in training, no value) | 3 |
| gap | G3 doubtful digit; value as read does not fit the clear text | 4 |
| gap | G3 doubtful digit; value as read fits as a variant | 1 |
| gap | G3 doubtful digit; value as read fits the clear text | 10 |
| gap | G3 doubtful digit; value as read has no clear text at this place | 1 |
| gap | G4 doubtful digit and no key value for the digits as read | 2 |
| gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | 3 |
| gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | 7 |
| gap | G6 lettered code not in key; bare code not valued either | 6 |
| tail | T1 closing: signature group | 3 |
| tail | T2 closing or opening: group with no usable value | 8 |

Differ, taken apart: 27 are the same word in the clear copy (abbreviated, spelt or inflected differently, or standing in a doubtful bracketed clear reading); 20 do not fit the clear text; 2 have no clear text at their place. Check: 27 + 20 + 2 = 49.
Gap: 14 of the 51 gap groups carry a doubtful-digit or rule-derived value that fits the clear text at its place (not counted as agree).
Agreement with the scorer's headline: S+P hits in this ledger 442 (scorer report R numerator, closing included: see SUMMARY).

Clear copy covered by matched groups: 1489 of 1866 characters (79.8%); 294 of 400 clear words fully covered, 70 partly, 36 not at all (check 294 + 70 + 36 = 400).
Clear-copy words the clear transcriber marked doubtful (left out of the scorer's stream): z373_s153R14 [faut se?]; z373_s153R16 [Turcs?]; z373_s154L01 [Kongsberg?]; z373_s154L12 [Etry?]. What the cipher says at each is in section 5.

## 4. English translation of the clear copy, with the decoded passages

The translation is mine (AI), from the clear copy, not from the decode. Under each paragraph: the clear French, the decode of the cipher groups that fall in that paragraph, and the count for the paragraph.

### Paragraph 1 (z373_s153R01 to z373_s153R10)

**English.** I have read most respectfully in Your Majesty's last orders that at the sitting of the Diet of 31 December last the proofs of the insufficiency of the lex curiata were found. How much, and how respectfully, did I not wish, at the time when the Diet was occupied in establishing this law, that in establishing it its first sanction might have been the same as it was at its origin, whose title is: de dando imperio. What a happy omen would this arrangement not be for the so necessary strengthening of our Constitution, as well as for that of the happiness of the kingdom itself?

**Clear copy.** J'ai lû très-respectueusement dans les derniers ordres de VMté qu'à la Séance de la Diette du 31. Xbre dernier on a trouvé les preuves de l'insuffisance de la lex curiata. Combien et combien respectueusement n'ai-je pas souhaité dans le tems, que la Diette s'occupoit d'etablir cette loi, qu'en l'etablissant sa premiere sanction eut pû être la même, qu'elle a eté, lors de son origine, dont le titre est: de dando imperio. Quel heureux présage ne seroit pas cet arrangement pour l'affermissement si necessaire de Notre Constitution, ainsi que de celui du bonheur du royaume meme?

**Decoded from the cipher.** j'ai Lu·très respect·eu·se·ment dans les dernier ordre de Votre Majesté qu'a la séances de la Diète·du (3~)- [?3401?] [?2758] dernier, on a [?1340] les preuve de l'in·suffioissan°·ce de la le·x·çu·ri·a·ta: combien et combien respect(u?)·eu·se·ment n'ai je pas [?1346] dans le temps, que la Diète s'occupoit d'établie cette loix°, qu'en l'établie·ssant sa premier·oissan°·tant°·tion·euse°·pu être la même, qu'elle a été [?3178] lors·de son originé, dont le·ti°tre est ex°·de [?2752a] doim°·perio. quel·eu°·pré°age·né seroit pas cet ar- [?1072] -ment pour l'- [?2048] -mis°se·ment si nécess·ai·re de notre constitution ainsi que de ceci·du bon (e~)du [?1208] même.

Groups in this paragraph: 143 word groups: agree 117, differ 14, gap 12 (check 117 + 14 + 12 = 143).

### Paragraph 2 (z373_s153R11 to z373_s154L07)

**English.** Although I do not fail to be attentive to the dispositions of the Court of Berlin towards the King of Sweden, what I report today is nevertheless limited to saying that the Ministry itself does not know where it stands with him, and whether it [should?] trust him or not. I shall therefore not yet be able to say anything of what might bear on the continuation of the [Turkish?] subsidies, for which this Prince has asked the good offices of the Courts of London and Berlin. A rather remarkable circumstance, however, in the situation in which Sweden now finds itself, is that at [Kongsberg?], a town in the diocese of Christiania in Norway, where already before the time of the reign of the House of Vasa there were very rich silver mines, which have since fallen into decay, they are beginning anew to take up the working of these ores, and according to an authentic letter from the Councillor who directs the operations, very considerable yields are expected.

**Clear copy.** Quoique je ne manque pas d'etre attentif sur les dispositions de la Cour de Berlin envers le Roi de Suede, cependant ce que je mande aujourd'hui, se borne à dire, que le Ministère meme ne sçait pas, où il est avec lui, et s'il [faut se?] confier à lui ou non. Je ne pourrai donc rien dire encor de ce qui pourroit avoir quelque relation sur la continuation des subsides [Turcs?], dont ce Prince a demandé l'entremise des Cours de Londres et de Berlin: Une circonstance cependant assez remarquable dans la situation, où se trouve actuellement la Suede, est qu'à [Kongsberg?], ville située dans le Diocese de Christiania en Norvège, où deja avant le tems du regne de la Maison de Vasa, il y a eu des mines d'argent très riches, mais qui depuis sont tombées en decadence, on commence de nouveau à s'occuper d'exploitation de ces minerailles, et d'après une lettre authentique du Conseiller, qui en dirige les operations, on se promet des produits très considerables.

**Decoded from the cipher.** quoique je·né·man° que pas d'être attenti·sur les disposition de la cour de Berlin envers le Roi de Suède°, cependant ce que je mandé aujourd'hui, -se [?2235] a dire, que le Ministère même·né sait pas ou il est avec lui et s'il faute°se confier a lui ou non [?3372] je·né pourrois donc rien dire encore de ce, qui pourroit avoir quelque (relatif?) [?387] sur la continuation des·sive° (Thorn?), dont ce Prince a demande l'entremise° des cour de Londres et de Berlin: une circonstances cependant (assez?) remarque·able dans la situ°ation ou·se trouve actuel·la Suède°, est [?3178] qu'a·kon·g·s·berg, [?1634] situ°ée dans la di·o·ce·(se?) de·ch°·ri·(sti~)·a·ni a en Nor°ve·ge, ou déjà avant le tems·du [?1117b] -né de la maison d'We°·sa, il y a eu des miné·(s?)·d'ge°·très·riches, mais qui depuis sont tombe°·ée·s en de ca- [?2782a] ce, on commence·de [?342?] a s'occuper de l'exp°oit·ation d'ce·miné°·rai·et d'après une (lettre?) [?2161] -du (concerne?), qui en [?1806m] [?240n] [?2840o] [?127p] dire·ige les opér°ation·s, on·se [?867] -t·des·produ·it·s très considérable·s.

Groups in this paragraph: 225 word groups: agree 184, differ 19, gap 22 (check 184 + 19 + 22 = 225).

### Paragraph 3 (z373_s154L08 to z373_s154L13)

**English.** The business now in hand here is to conclude a treaty of commerce between the Barbary powers of Algiers, Tunis and Tripoli [the other party, Prussia, is not named in the sentence as written]. The draft of it has come from Constantinople; they are now hard at work examining it and fitting it better to the state of Prussia, and when that is done, Mr d'[Etry?] will go as Envoy of the King of Prussia to put it into execution.

**Clear copy.** Il s'agit maintenant ici de conclurre un Traité de Commerce entre les puissances barbaresques d'Alger, Tunis et Tripoli: Le projet en est venu de Constantinople, on s'efforce actuellemt à son examen, et de l'appliquer mieux à l'etat de Prusse, et quand cela sera fait, Mr d'[Etry?] ira en qualité d'Envoyé du Roi de Prusse pour le mettre en execution.

**Decoded from the cipher.** il s'agi·(somme?) maintenant ici de conclue°·re son Traité de [?2421] continu·les Puissance [?2222e] Bares que·s d'ale·ge·(r?), -tuna·s et·tripo·li(s?): le projet en est·venu·de Constantinople°, on s'- [?3043a] ce actuel·a son [?3157] en et d'l'- [?2103c] -i·que·(r?) mieux a l'(eux?) de Prusse et quand cela ser·fait: Mr de·é·tri(y?)ira en qualité d'envoyé·du Roi de Prusse pour le·(mettre?) en exécuttion.

Groups in this paragraph: 90 word groups: agree 69, differ 9, gap 12 (check 69 + 9 + 12 = 90).

### Paragraph 4 (z373_s154L14 to z373_s154L22)

**English.** Although the Emperor at first gave for answer that the occupation of Liège by his troops had taken place without his knowledge, it is nevertheless certain that in his second answer, which he gave to the Court of Berlin, he approves everything that has been done in that country. Many more explanations will consequently follow on the part of these Courts before the affairs that concern the country of Liège, and even that of Brabant, can be regarded as entirely finished.

**Clear copy.** Quoique l'Empereur du commencement ait donné pour reponse que l'occupation de Liege par ses trouppes avoit eu lieu contre son sçu, il est certain cependant que dans sa seconde reponse, qu'il a donnée à la Cour de Berlin il approuve tout ce qui s'est fait dans ce païs: Il s'en suivra par consequent encor maintes explications de la part de ces Cours avant que les affaires, qui concernent le païs de Liege et meme celui de Brabant puissent être regardées comme entierement terminées.

**Decoded from the cipher.** quoique l'Empereur·du commencement ait donn·pour répon·que l'occupation de·lié·ge par ses [?1338] avoit eu lieu contre son [?1237c] -u, il a été cert·cependant que dans sa second répon·qu'il a donn·a la cour de Berlin, il approuvé° tout ce qui° qui s'est fait dans ce Pais: il (s'?)en sui·succès par conséquent encore main·te·expli·cation de la part de ces cour avant que les affaire qui concerne·ent le Pais de (libr~)ge et même ceci de [?2233e] Bant puis sent·être regarde·ée comme entièrement terminé°·s.

Groups in this paragraph: 103 word groups: agree 91, differ 7, gap 5 (check 91 + 7 + 5 = 103).

### Opening and closing groups (around the signature; not in the clear body)

**Decoded from the cipher.** [?2160] (acqui?)·Za- [?2213] -c·ki [?2500] (Her?)- [?220] [?3088] [?337?]

The eleven groups after the last stop are 2160 2041?, then 1781 2213 2262 183 = Za-[?2213]-c-ki, then 2500 1350? 220 3088 337?. The clear copy ends with the signature "Zabłocki:". 2213 is not in the key; it stands for bło in Jabłonowski in No 108 too (proposed as a twin of 2212). The rest are rows N or absent: not read. No annexe follows in cipher on these scans.

## 5. Remaining gaps, each with its reason

Every group that is not AGREE, in order (49 differ + 51 gap + 11 closing = 111). Reason = the subclass, plus a note where one was added by hand. "Slot" is the clear text between the matched groups on either side; a slot shared by several groups is repeated.

| # | line.pos | group | key gives | class | reason | clear copy at this place | note |
|---|---|---|---|---|---|---|---|
| 13 | s178R02.1 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 17 | s178R02.5 | 1263 | séances/P | differ | D2 same word, other spelling or ending | Séance |  |
| 19 | s178R02.7 | 2832 | Diète/S | differ | D2 same word, other spelling or ending | Diette |  |
| 21 | s178R02.9 | 3433\_a | none (bare 3433=30/T; rule: 3-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | 31. Xbre [3 groups] |  |
| 22 | s178R02.10 | 340?1 | none | gap | G4 doubtful digit and no key value for the digits as read | 31. Xbre [3 groups] |  |
| 23 | s178R02.11 | 2758 | none | gap | G1 code not in key | 31. Xbre [3 groups] |  |
| 28 | s178R03.5 | 1340 | none | gap | G1 code not in key | trouvé |  |
| 34 | s178R03.11 | 1248 | -oissan-/T | differ | D4 key value does not fit the clear text | san |  |
| 48 | s178R05.2 | 15?51 | -u-/S | gap | G3 doubtful digit; value as read fits the clear text | u |  |
| 56 | s178R05.10 | 1346 | ?/N | gap | G2 key row N (seen in training, no value) | souhaité |  |
| 59 | s178R06.1 | 1466 | temps/S | differ | D2 same word, other spelling or ending | tems |  |
| 63 | s178R06.5 | 2832 | Diète/S | differ | D2 same word, other spelling or ending | Diette |  |
| 68 | s178R06.10 | 3131 | établie/S | differ | D2 same word, other spelling or ending | 'etablir |  |
| 70 | s178R07.1 | 277 | loix/T | differ | D2 same word, other spelling or ending | loi |  |
| 75 | s178R07.6 | 3131 | établie/S | differ | D4 key value does not fit the clear text | i |  |
| 80 | s178R07.11 | 1248 | -oissan-/T | differ | D4 key value does not fit the clear text | e sanc [2 groups] |  |
| 81 | s178R08.1 | 1262 | tant/T | differ | D4 key value does not fit the clear text | e sanc [2 groups] |  |
| 83 | s178R08.3 | 3154 | -euse-/T | differ | D4 key value does not fit the clear text | eut |  |
| 92 | s178R09.1 | 3178 | ?/N | gap | G2 key row N (seen in training, no value) | (none) |  |
| 106 | s178R10.4 | 3177 | ex-/T | differ | D5 no clear text at this place | (none) |  |
| 108 | s178R10.6 | ^2752\_a | none | gap | G6 lettered code not in key; bare code not valued either | dan |  |
| 125 | s178R11.12 | 1072 | none | gap | G1 code not in key | range |  |
| 129 | s178R12.4 | 2048 | none | gap | G1 code not in key | 'affer |  |
| 144 | s178R13.7 | 2320 | ceci/P | differ | D4 key value does not fit the clear text | celui |  |
| 147 | s178R13.10 | 21\_a | none (bare 21=-eu-/T; rule: e-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | heur |  |
| 149 | s178R14.1 | 1208 | none | gap | G1 code not in key | royaume |  |
| 184 | s178R17.1 | 2235 | none | gap | G1 code not in key | borne |  |
| 193 | s178R17.10 | 1245 | sait/P | differ | D2 same word, other spelling or ending | sçait |  |
| 201 | s179L01.6 | 3233 | faute-/T | differ | D2 same word, other spelling or ending | [faut se?] [2 groups] |  |
| 202 | s179L01.7 | 1235 | -se/S | differ | D3 fits the clear text (scorer left it unmatched) | [faut se?] [2 groups] |  |
| 209 | s179L02.1 | 3372 | none | gap | G1 code not in key | (none) | hand: stands where the clear copy has a full stop ("ou non. Je ne"); probably a stop mark, between 3371 and 3373 |
| 213 | s179L02.5 | 627 | -ois/S | differ | D4 key value does not fit the clear text | ai |  |
| 217 | s179L02.9 | 3065 | encore/S | differ | D2 same word, other spelling or ending | encor |  |
| 226 | s179L03.4 | 1125? | relatif/P | gap | G3 doubtful digit; value as read fits as a variant | relation [2 groups] |  |
| 227 | s179L03.5 | 387 | none | gap | G1 code not in key | relation [2 groups] |  |
| 233 | s179L03.11 | 1377 | -sive/T | differ | D4 key value does not fit the clear text | [Turcs?] [2 groups] | hand: the clear copy has "subsides [Turcs?]" here; the scorer matched the "des" before it inside "subsides", so the slot shows only Turcs. 1377 is probably subsides (see PROPOSED_VALUES.tsv). The record transcription reads the next group 1545?, which the key has as Turc (T); the adjudicated 15?43? gives Thorn (T), which does not fit |
| 234 | s179L03.12 | 15?43? | Thorn/T | gap | G3 doubtful digit; value as read does not fit the clear text | [Turcs?] [2 groups] |  |
| 252 | s179L05.2 | 2405 | circonstances/S | differ | D2 same word, other spelling or ending | circonstance |  |
| 254 | s179L05.4 | 2123? | assez/S | gap | G3 doubtful digit; value as read fits the clear text | assez remarqu [2 groups] |  |
| 255 | s179L05.5 | 1127 | remarque/S | differ | D2 same word, other spelling or ending | assez remarqu [2 groups] |  |
| 269 | s179L06.5 | 3178 | ?/N | gap | G2 key row N (seen in training, no value) | (none) |  |
| 272 | s179L06.8 | 185 | -ko-/P | differ | D3 fits the clear text (scorer left it unmatched) | [Kongsberg?], ville [7 groups] |  |
| 273 | s179L06.9 | 481 | -n/P | differ | D3 fits the clear text (scorer left it unmatched) | [Kongsberg?], ville [7 groups] |  |
| 274 | s179L06.10 | 3304 | -g/P | differ | D3 fits the clear text (scorer left it unmatched) | [Kongsberg?], ville [7 groups] |  |
| 275 | s179L06.11 | 1230 | -s/S | differ | D3 fits the clear text (scorer left it unmatched) | [Kongsberg?], ville [7 groups] |  |
| 276 | s179L06.12 | 2250\_c | -ber-/S | differ | D3 fits the clear text (scorer left it unmatched) | [Kongsberg?], ville [7 groups] |  |
| 277 | s179L06.13 | 3304 | -g/P | differ | D3 fits the clear text (scorer left it unmatched) | [Kongsberg?], ville [7 groups] |  |
| 279 | s179L07.1 | 1634 | none | gap | G1 code not in key | [Kongsberg?], ville [7 groups] |  |
| 283 | s179L07.5 | 240 | la/S | differ | D4 key value does not fit the clear text | le |  |
| 287 | s179L07.9 | 1235? | -se/S | gap | G3 doubtful digit; value as read fits the clear text | se |  |
| 291 | s179L07.13 | 1376\_c | none (bare 1376=stipul-/T; rule: sti-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | sti |  |
| 306 | s179L09.2 | 1117\_b | none | gap | G6 lettered code not in key; bare code not valued either | reg |  |
| 311 | s179L09.7 | 1734 | We-/T | differ | D4 key value does not fit the clear text | e Va |  |
| 319 | s179L10.2 | 1231? | -s-/P | gap | G3 doubtful digit; value as read fits the clear text | s |  |
| 332 | s179L11.2 | 3005 | -ée/S | differ | D4 key value does not fit the clear text | e |  |
| 337 | s179L11.7 | 2782\_a | none | gap | G6 lettered code not in key; bare code not valued either | den |  |
| 343 | s179L12.1 | 342? | none | gap | G4 doubtful digit and no key value for the digits as read | nouveau |  |
| 348 | s179L12.6 | 2770\_a | de_l'/S | differ | D4 key value does not fit the clear text | d' |  |
| 360 | s179L13.5 | 257? | lettre/S | gap | G3 doubtful digit; value as read fits the clear text | lettre authentique [2 groups] |  |
| 361 | s179L13.6 | 2161 | none | gap | G1 code not in key | lettre authentique [2 groups] |  |
| 363 | s179L13.8 | 243?3 | concerne/P | gap | G3 doubtful digit; value as read does not fit the clear text | Conseiller |  |
| 367 | s179L13.12 | 1806\_m | none (bare 1806=a/S; rule: n/a) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | dir [5 groups] |  |
| 368 | s179L13.13 | 240\_n | none (bare 240=la/S; rule: n/a) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | dir [5 groups] |  |
| 369 | s179L14.1 | 2840\_o | none (bare 2840=directe/S; rule: n/a) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | dir [5 groups] |  |
| 370 | s179L14.2 | 127\_p | none (bare 127=-ion/S; rule: n/a) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | dir [5 groups] |  |
| 371 | s179L14.3 | 2838 | dire/S | differ | D2 same word, other spelling or ending | dir [5 groups] |  |
| 381 | s179L14.13 | 867 | none | gap | G1 code not in key | prome |  |
| 397 | s179L16.3 | 1335? | somme/T | gap | G3 doubtful digit; value as read does not fit the clear text | t |  |
| 402 | s179L16.8 | 2436 | conclue/T | differ | D2 same word, other spelling or ending | conclur |  |
| 404 | s179L16.10 | 1337 | son/S | differ | D4 key value does not fit the clear text | un |  |
| 407 | s179L16.13 | 2421 | none | gap | G1 code not in key | Commerce entre [2 groups] |  |
| 408 | s179L17.1 | 2470 | continu-/S | differ | D4 key value does not fit the clear text | Commerce entre [2 groups] |  |
| 411 | s179L17.4 | 2222\_e | none | gap | G6 lettered code not in key; bare code not valued either | s bar |  |
| 417 | s179L17.10 | 1818 | -ale/P | differ | D4 key value does not fit the clear text | 'Al |  |
| 419 | s179L17.12 | 1053? | -r/S | gap | G3 doubtful digit; value as read fits the clear text | r |  |
| 422 | s179L18.1 | 483 | -na/P | differ | D4 key value does not fit the clear text | ni |  |
| 428 | s179L18.7 | 1?230 | -s/S | gap | G3 doubtful digit; value as read has no clear text at this place | (none) |  |
| 441 | s179L19.6 | 3043\_a | none | gap | G6 lettered code not in key; bare code not valued either | 'effor |  |
| 446 | s179L19.11 | 3157 | none | gap | G1 code not in key | exam |  |
| 451 | s179L20.3 | 2103\_c | none | gap | G6 lettered code not in key; bare code not valued either | (none) |  |
| 454 | s179L20.6 | 1053? | -r/S | gap | G3 doubtful digit; value as read fits the clear text | r |  |
| 458 | s179L20.10 | 3153? | -eux/P | gap | G3 doubtful digit; value as read does not fit the clear text | 'etat |  |
| 468 | s179R01.6 | 2734 | de/S | differ | D3 fits the clear text (scorer left it unmatched) | d'[Etry?] [4 groups] |  |
| 469 | s179R01.7 | 3000 | -é/S | differ | D3 fits the clear text (scorer left it unmatched) | d'[Etry?] [4 groups] |  |
| 470 | s179R01.8 | 1450 | -tri-/P | differ | D3 fits the clear text (scorer left it unmatched) | d'[Etry?] [4 groups] | hand: the clear transcriber gives Etry, Etris or Etriy for this name; the cipher spells de + é + tri + y |
| 471 | s179R01.9 | 17?66 | -y-/S | gap | G3 doubtful digit; value as read fits the clear text | d'[Etry?] [4 groups] |  |
| 484 | s179R02.8 | 423? | -mettre/S | gap | G3 doubtful digit; value as read fits the clear text | mettre |  |
| 487 | s179R02.11 | 1484 | -tion/S | differ | D2 same word, other spelling or ending | ion |  |
| 510 | s179R04.2 | 1338 | none | gap | G1 code not in key | trouppes |  |
| 516 | s179R04.8 | 1237\_c | none (bare 1237=si/S; rule: n/a) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | sç |  |
| 519 | s179R04.11 | 63 | il_a_été/P | differ | D2 same word, other spelling or ending | il est |  |
| 539 | s179R05.16 | 1022 | qui/S | differ | D5 no clear text at this place | (none) |  |
| 548 | s179R06.9 | 123?2 | s'/S | gap | G3 doubtful digit; value as read fits the clear text | s' |  |
| 551 | s179R06.12 | 1382 | succès/S | differ | D4 key value does not fit the clear text | vra |  |
| 554 | s179R06.15 | 3065 | encore/S | differ | D2 same word, other spelling or ending | encor |  |
| 572 | s179R08.3 | 3077 | -ent/S | differ | D4 key value does not fit the clear text | nt |  |
| 576 | s179R08.7 | 263\_a | none (bare 263=libre/P; rule: libr-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | Lie |  |
| 580 | s179R08.11 | 2320 | ceci/P | differ | D4 key value does not fit the clear text | celui |  |
| 582 | s179R08.13 | 2233\_e | none (bare 2233=bon/S; rule: n/a) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | Bra |  |
| 589 | s179R09.6 | 3005 | -ée/S | differ | D4 key value does not fit the clear text | es |  |
| 597 | s179R09.14 | 2160 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 598 | s179R09.15 | 2041? | acqui-/T | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 599 | s179R09.16 | 1781 | Za-/P | tail | T1 closing: signature group | (closing) |  |
| 600 | s179R10.1 | 2213 | none | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 601 | s179R10.2 | 2262 | -c/S | tail | T1 closing: signature group | (closing) |  |
| 602 | s179R10.3 | 183 | -ki/P | tail | T1 closing: signature group | (closing) |  |
| 603 | s179R10.4 | 2500 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 604 | s179R10.5 | 1350? | Her-/T | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 605 | s179R10.6 | 220 | none | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 606 | s179R10.7 | 3088 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 607 | s179R10.8 | 337? | none | tail | T2 closing or opening: group with no usable value | (closing) |  |

### By reason

| reason | groups |
|---|---|
| same word, clear copy abbreviates or spells or inflects differently | 27 |
| code not in key | 20 |
| key value does not fit the clear copy (key, transcription or copyist: not decided) | 20 |
| doubtful reading of a digit | 18 |
| opening and closing groups (signature and groups of no known value) | 11 |
| lettered code not in key (bare code valued) | 10 |
| code in key with no value (N) | 3 |
| no clear text at this place (clear-copy omission or surplus group) | 2 |
| total | 111 (= 111 not-agree groups) |

- Largest unread words (code not in key, row N, or digit doubtful): 31 Xbre (3433a 3401? 2758), trouvé (1340), souhaité (1346, row N), arrangement (1072), affermissement (2048), royaume (1208), borne (2235), ville (1634), nouveau (342?), authentique (2161), promet (867), Commerce (2421), examen (3157), trouppes (1338).
- Clear-copy doubts settled or narrowed by the cipher: "s'il [faut se?] confier" is 3233 faute- (T) + 1235 -se; "[Kongsberg?]" is spelt ko-n-g-s-ber-g; "Mr d'[Etry?]" is spelt de-é-tri-y, which supports the transcriber's alternative Etriy; "subsides [Turcs?]" is 1377 + 15?43?: the key has -sive (T) and Thorn (T), neither fits; the figure-of-record reading of the second group, 1545?, is Turc (T) in the key and does fit.
- Four lettered groups in a row before "dirige" (1806m 240n 2840o 127p; letters m n o p in sequence) have no counterpart in the clear copy. Their bare codes read a + la + directe + -ion, that is "a la direction": possibly a first wording ("qui en a la direction") that was cancelled for "dirige", with the letters marking the cancelled groups. Not decided; image not opened.
- Latin words are spelt out and read: lex curiata as le-x-çu-ri-a-ta; "de dando imperio" as de [?2752a] do-im-perio.

## What was not done

- No image was opened: the doubtful groups (18 in the body, 3 in the closing) were not re-read.
- The Annexe au No 162 (Hertzberg's illness, clear copy z373_s155) is not in cipher on these scans and was not read here.
- The eight closing groups without a value were not read.

