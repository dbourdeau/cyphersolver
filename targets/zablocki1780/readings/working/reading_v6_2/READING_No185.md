# Zabłocki, Berlin, No 185: full reading with key v6.2

Version 1.0, 3 Dec 2026. Despatch No 185, Berlin, 5 April 1791 (received 11 April). Cipher: AGAD, Zbiór Popielów 14, scans s221 and s222. Clear copy: Zbiór Popielów 373, scans s254 to s256.
Made by an AI agent with `build_reading.py` (python3 -I). No person has checked it. PRIVATE working file: nothing sent, posted or filed.
Key: `key_v6_2.tsv` (frozen, not changed). Cipher: adjudicated transcription `CIPHER_ADJ_No185.txt`; the figure-of-record transcription `CIPHER_No185.txt` is shown where it differs. Clear copy: `CLEAR_No185.txt`. Alignment: scorer ledger `No185_ledger.tsv` (S+P+T line).

Counts at a glance: 779 groups = 46 stops and paragraph marks + 733 word groups (719 in the body, 14 opening or closing groups outside it). Of the 733 word groups: agree 615, differ 42, gap 62, closing 14. Check: 615 + 42 + 62 + 14 = 733.

Marks used in the reading: plain = key value of status S or P; `°` after a value = status T (tentative); `(value?)` = a digit of the group is doubtful in the transcription, value of the digits as read; `(value-~)` = lettered group not in the key, form derived from the bare code by the under-letter rule, not a key value; `[?code]` = the key gives nothing (code absent, or row N); `{...}` = words written in clear on the cipher page.

## 0. Where the adjudicated transcription differs from the figure of record

17 of 779 groups differ (full list; also in `ADJ_DIFFS.tsv`). The reading uses the adjudicated column. A trailing `?` marks a doubtful digit: such a group is scored as no value.

| line | pos | record | key value (record) | adjudicated | key value (adjudicated) | which fits the clear copy |
|---|---|---|---|---|---|---|
| s221R01 | 11 | 1537 | un /T | 1557 | un /S | adjudicated (matched by the scorer) |
| s221R02 | 4 | 113?6 | none | 1156? | résolu- /T | adjudicated fits |
| s221R03 | 5 | ^1074_d | none | ^1374_d? | none | neither fits |
| s221R09 | 15 | 105?3 | -r /S | 1053 | -r /S | same digits; only the doubt mark differs |
| s221R20 | 14 | 711 | Pais /S | 711? | Pais /S | same digits; only the doubt mark differs |
| s222L14 | 7 | 1537 | un /T | 1557 | un /S | adjudicated (matched by the scorer) |
| s222L15 | 5 | 714 | par /S | 1440 | -te- /S | neither fits |
| s222L16 | 1 | 1551 | -u- /S | 1351? | très /T | RECORD fits, adjudicated does not |
| s222L17 | 15 | 1250 | sans /S | 1250? | sans /S | same digits; only the doubt mark differs |
| s222L18 | 12 | 2835 | difficulté /T | 2855 | donn- /S | adjudicated (matched by the scorer) |
| s222L20 | 6 | 1500 | none | 1500? | none | same digits; only the doubt mark differs |
| s222L20 | 9 | 3130? | none | 3233? | faute- /T | neither fits |
| s222L20 | 14 | 2071_a | none | 2371_a? | none | neither fits |
| s222L23 | 11 | 145 | Italie /T | 143? | -ité /P | adjudicated fits |
| s222L24 | 15 | 437_a | none | 437_a? | none | same digits; only the doubt mark differs |
| s222R01 | 16 | 1260 | scène /T | 1250? | sans /S | RECORD fits, adjudicated does not |
| s222R04 | 8 | 3120 | none | 3123? | espér- /S | adjudicated fits |

Which reading fits the clear copy (by the same rule as section 3; a doubtful adjudicated group is tested on its digits as read): RECORD fits, adjudicated does not 2; adjudicated (matched by the scorer) 3; adjudicated fits 3; neither fits 4; same digits; only the doubt mark differs 5. Sum 17.

## 1. Decode: every group in order

Status: S, P, T = key status; N = key row with no value; none = code not in the key; stop = stop or paragraph mark (codes 3371 to 3383). Lookup is exact, letter included. Check: AGREE = matched to the clear copy by the scorer; DIFFER and GAP subclasses are explained in section 3; TAIL = opening and closing groups around the signature, outside the body. Underlines on the page: `^` straight, `~` wavy.

| # | line.pos | group | key value | status | check | clear copy (matched text, or the slot the unmatched run sits in) |
|---|---|---|---|---|---|---|
| 1 | s221R01.1 | 3078 | ? | N | TAIL T2 |  |
| 2 | s221R01.2 | 220 |  | none | TAIL T2 |  |
| 3 | s221R01.3 | 237 | ? | N | TAIL T2 |  |
| 4 | s221R01.4 | 3371 | [¶] | stop |  |  |
| 5 | s221R01.5 | 22 | hier | S | AGREE | Hier |
| 6 | s221R01.6 | 384 |  | none | GAP G1 | slot: matin |
| 7 | s221R01.7 | 1806 | a | S | AGREE | à |
| 8 | s221R01.8 | 21 | -eu- | T | AGREE | eu |
| 9 | s221R01.9 | 1230 | -s | S | AGREE | s |
| 10 | s221R01.10 | 2118 | arriv- | S | AGREE | arriv |
| 11 | s221R01.11 | 1557 | un | S | AGREE | un |
| 12 | s221R01.12 | 2703 | Courier | S | AGREE | Courier |
| 13 | s221R01.13 | 2187 | Anglois | T | AGREE | Anglois |
| 14 | s221R01.14 | 3380 | ; | stop |  |  |
| 15 | s221R01.15 | 63\_c | il_a | P | AGREE | il a |
| 16 | s221R01.16 | 2003 | ap- | P | AGREE | ap |
| 17 | s221R02.1 | 804 | -port- | S | AGREE | port |
| 18 | s221R02.2 | 240 | la | S | AGREE | la |
| 19 | s221R02.3 | 2802 | dernier | S | AGREE | dernier |
| 20 | s221R02.4 | 1156? | (résolu-?) doubtful digit | T | GAP G3 | slot: e resol |
| 21 | s221R02.5 | 1551 | -u- | S | AGREE | u |
| 22 | s221R02.6 | 1484 | -tion | S | AGREE | tion |
| 23 | s221R02.7 | 814 | pour | S | AGREE | pour |
| 24 | s221R02.8 | 1233 | sa | S | AGREE | Sa |
| 25 | s221R02.9 | 327 | Majesté | S | DIFFER D1 | slot: Mté |
| 26 | s221R02.10 | 218 | l' | S | AGREE | l |
| 27 | s221R02.11 | 76 | Impératrice | S | AGREE | Imperatrice |
| 28 | s221R02.12 | 2734 | de | S | AGREE | de |
| 29 | s221R02.13 | 1222 | Russe | S | DIFFER D2 | slot: Russie |
| 30 | s221R02.14 | 3380 | ; | stop |  |  |
| 31 | s221R02.15 | 240 | la | S | AGREE | La |
| 32 | s221R02.16 | 2701 | cour | S | AGREE | Cour |
| 33 | s221R02.17 | 2734 | de | S | AGREE | de |
| 34 | s221R03.1 | 281 | Londres | S | AGREE | Londres |
| 35 | s221R03.2 | 111 | insist- | P | AGREE | insist |
| 36 | s221R03.3 | ^1403 | sur | S | AGREE | sur |
| 37 | s221R03.4 | ^242 | le | S | AGREE | le |
| 38 | s221R03.5 | ^1374\_d? |  | none | GAP G4 | slot: Sta |
| 39 | s221R03.6 | ^1444 | -tu- | P | AGREE | tu |
| 40 | s221R03.7 | ^1230 | -s | S | AGREE | s |
| 41 | s221R03.8 | ^1023 | que | P | DIFFER D4 | slot: quò |
| 42 | s221R03.9 | ^242 | le | S | AGREE | le |
| 43 | s221R03.10 | ^784 | plus | S | AGREE | plus |
| 44 | s221R03.11 | ^1376\_d | st- | T | AGREE | st |
| 45 | s221R03.12 | ^1060 | -ri- | S | AGREE | ri |
| 46 | s221R03.13 | ^2262 | -c | S | AGREE | c |
| 47 | s221R03.14 | ^1435 | -t- | S | AGREE | t |
| 48 | s221R03.15 | 3020 | et | S | AGREE | et |
| 49 | s221R03.16 | 3053 | elle | S | AGREE | elle |
| 50 | s221R03.17 | 846 | préten- | S | AGREE | preten |
| 51 | s221R04.1 | 277 | loix | T | DIFFER D4 | slot: d là dessus |
| 52 | s221R04.2 | 1560 | une | S | AGREE | une |
| 53 | s221R04.3 | 1145 | répon- | S | AGREE | repon |
| 54 | s221R04.4 | 1235 | -se | S | AGREE | se |
| 55 | s221R04.5 | 2264 | ca- | S | AGREE | ca |
| 56 | s221R04.6 | 1435 | -t- | S | AGREE | t |
| 57 | s221R04.7 | 3? | (He-?) doubtful digit | S | GAP G3 | slot: he |
| 58 | s221R04.8 | 3308 | -go- | P | AGREE | go |
| 59 | s221R04.9 | 1060 | -ri- | S | AGREE | ri |
| 60 | s221R04.10 | 1021 | que | S | AGREE | que |
| 61 | s221R04.11 | 2770\_a | de_l' | S | AGREE | de l |
| 62 | s221R04.12 | 76 | Impératrice | S | AGREE | Imperatrice |
| 63 | s221R04.13 | 2008 | au | S | AGREE | au |
| 64 | s221R04.14 | 2236 |  | none | GAP G1 | slot: bout |
| 65 | s221R04.15 | 2734 | de | S | AGREE | de |
| 66 | s221R04.16 | 2851 | ? | N | GAP G2 | slot: dix |
| 67 | s221R05.1 | 131 | jour | S | AGREE | jour |
| 68 | s221R05.2 | 3020 | et | S | AGREE | et |
| 69 | s221R05.3 | 2008 | au | S | AGREE | au |
| 70 | s221R05.4 | 2313 | cas | P | AGREE | cas |
| 71 | s221R05.5 | 1021 | que | S | AGREE | que |
| 72 | s221R05.6 | 2038 |  | none | GAP G1 | slot: cette |
| 73 | s221R05.7 | 1364 | Souveraine | P | AGREE | Souveraine |
| 74 | s221R05.8 | 114 | instrui- | S | DIFFER D4 | slot: refuse |
| 75 | s221R05.9 | 2334 | ces | S | AGREE | ces |
| 76 | s221R05.10 | 2437 | condition | S | AGREE | condition |
| 77 | s221R05.11 | 3378 | , | stop |  |  |
| 78 | s221R05.12 | 1560 | une | S | AGREE | une |
| 79 | s221R05.13 | 3256\_c | flo- | T | AGREE | flo |
| 80 | s221R05.14 | 1436 | -t | P | AGREE | t |
| 81 | s221R06.1 | 1440 | -te- | S | AGREE | te |
| 82 | s221R06.2 | 2187 | Anglois | T | AGREE | Anglois |
| 83 | s221R06.3 | 1343 |  | none | GAP G1 | slot: e sort |
| 84 | s221R06.4 | 40 | -i- | S | AGREE | i |
| 85 | s221R06.5 | 1055 | -ra | S | AGREE | ra |
| 86 | s221R06.6 | 75 |  | none | GAP G1 | slot: immediate |
| 87 | s221R06.7 | 411 | -ment | S | AGREE | ment |
| 88 | s221R06.8 | 814 | pour | S | AGREE | pour |
| 89 | s221R06.9 | 240 | la | S | AGREE | la |
| 90 | s221R06.10 | 2221\_c | Bal- | T | AGREE | Bal |
| 91 | s221R06.11 | 1442 | ti- | S | AGREE | ti |
| 92 | s221R06.12 | 1021 | que | S | AGREE | que |
| 93 | s221R06.13 | 3377 | : | stop |  |  |
| 94 | s221R06.14 | 242 | le | S | AGREE | Le |
| 95 | s221R06.15 | 2703 | Courier | S | AGREE | Courier |
| 96 | s221R06.16 | 2130 | attend | S | AGREE | attend |
| 97 | s221R07.1 | 1055 | -ra | S | AGREE | ra |
| 98 | s221R07.2 | 55 | ici | S | AGREE | ici |
| 99 | s221R07.3 | 256 | les | S | AGREE | les |
| 100 | s221R07.4 | 114\_a | instru- | P | AGREE | instru |
| 101 | s221R07.5 | 2262 | -c | S | AGREE | c |
| 102 | s221R07.6 | 1484 | -tion | S | AGREE | tion |
| 103 | s221R07.7 | 2737 | -du | S | AGREE | du |
| 104 | s221R07.8 | 1207 | Roi | S | AGREE | Roi |
| 105 | s221R07.9 | 2734 | de | S | AGREE | de |
| 106 | s221R07.10 | 878 | Prusse | S | AGREE | Prusse |
| 107 | s221R07.11 | 814 | pour | S | AGREE | pour |
| 108 | s221R07.12 | 1337 | son | S | AGREE | son |
| 109 | s221R07.13 | 432 | ministre | S | AGREE | Ministre |
| 110 | s221R07.14 | 1806 | a | S | AGREE | à |
| 111 | s221R07.15 | 761 | Pétersbourg | S | AGREE | Petersbourg |
| 112 | s221R07.16 | 3020 | et | S | AGREE | et |
| 113 | s221R08.1 | 484 | -né | S | AGREE | ne |
| 114 | s221R08.2 | 733 | parti | S | AGREE | parti |
| 115 | s221R08.3 | 1055 | -ra | S | AGREE | ra |
| 116 | s221R08.4 | 714 | par | S | AGREE | par |
| 117 | s221R08.5 | 2457 | conséquent | S | AGREE | consequent |
| 118 | s221R08.6 | 1021 | que | S | AGREE | que |
| 119 | s221R08.7 | 2775 | demain | P | AGREE | demain |
| 120 | s221R08.8 | 3381 | . | stop |  |  |
| 121 | s221R08.9 | 456 | Mr | S | AGREE | Mr |
| 122 | s221R08.10 | 242 | le | S | AGREE | le |
| 123 | s221R08.11 | 853 | Prince | S | DIFFER D1 | slot: Pce |
| 124 | s221R08.12 | 43 | ja- | P | AGREE | Ja |
| 125 | s221R08.13 | 2212 | -blo- | P | AGREE | bło |
| 126 | s221R08.14 | 486 | -no- | P | AGREE | no |
| 127 | s221R08.15 | 1755 | -wski | P | AGREE | wski |
| 128 | s221R09.1 | 2327 | cependant | S | AGREE | cependant |
| 129 | s221R09.2 | 2178 | ayant | S | AGREE | ayant |
| 130 | s221R09.3 | 2776 | demande | S | AGREE | demandé |
| 131 | s221R09.4 | 1560 | une | S | AGREE | une |
| 132 | s221R09.5 | 2133 | audience | P | AGREE | audience |
| 133 | s221R09.6 | 2737 | -du | S | AGREE | du |
| 134 | s221R09.7 | 1207 | Roi | S | AGREE | Roi |
| 135 | s221R09.8 | 1806 | a | S | AGREE | à |
| 136 | s221R09.9 | 1011 | Potzdam | T | AGREE | Potzdam |
| 137 | s221R09.10 | 814 | pour | S | AGREE | pour |
| 138 | s221R09.11 | 604 | ou | S | AGREE | où |
| 139 | s221R09.12 | 456 | Mr | S | AGREE | Mr |
| 140 | s221R09.13 | 2734 | de | S | AGREE | de |
| 141 | s221R09.14 | 20 | ? | N | GAP G2 | slot: He |
| 142 | s221R09.15 | 1053 | -r | S | AGREE | r |
| 143 | s221R10.1 | 15?50 | (-tz-?) doubtful digit | P | GAP G3 | slot: tz |
| 144 | s221R10.2 | 2250\_c | -ber- | S | AGREE | ber |
| 145 | s221R10.3 | 3304 | -g | P | AGREE | g |
| 146 | s221R10.4 | 218 | l' | S | AGREE | l |
| 147 | s221R10.5 | 2024\_b | none; bare 2024=accommod-/T; rule gives (accomm-~) | none | GAP G5 | slot: 'accom |
| 148 | s221R10.6 | 674 | pa- | S | AGREE | pa |
| 149 | s221R10.7 | 3304 | -g | P | AGREE | g |
| 150 | s221R10.8 | 484 | -né | S | AGREE | ne |
| 151 | s221R10.9 | 1055 | -ra | S | AGREE | ra |
| 152 | s221R10.10 | 3020 | et | S | AGREE | et |
| 153 | s221R10.11 | 1035 | -quelle | P | AGREE | quelle |
| 154 | s221R10.12 | 3128 | est | S | AGREE | est |
| 155 | s221R10.13 | 3186 | -fi- | P | AGREE | fi |
| 156 | s221R10.14 | 1761 | -xe | P | AGREE | xé |
| 157 | s221R11.1 | 3000 | -é | S | AGREE | e |
| 158 | s221R11.2 | 814 | pour | S | AGREE | pour |
| 159 | s221R11.3 | 58 | ? | N | GAP G2 | slot: jeudi |
| 160 | s221R11.4 | 2113 | après | S | AGREE | après |
| 161 | s221R11.5 | 2775 | demain | P | AGREE | demain |
| 162 | s221R11.6 | 3378 | , | stop |  |  |
| 163 | s221R11.7 | 62 | il | S | AGREE | il |
| 164 | s221R11.8 | 1235 | -se | S | AGREE | se |
| 165 | s221R11.9 | 817 | pourr- | S | AGREE | pourr |
| 166 | s221R11.10 | 630 | -oit | S | AGREE | oit |
| 167 | s221R11.11 | 2231 | bien | S | AGREE | bien |
| 168 | s221R11.12 | 1021 | que | S | AGREE | que |
| 169 | s221R11.13 | 242 | le | S | AGREE | le |
| 170 | s221R11.14 | 2783 | départ | S | AGREE | depart |
| 171 | s221R11.15 | 2734 | de | S | AGREE | de |
| 172 | s221R12.1 | 2266 | ce | S | AGREE | ce |
| 173 | s221R12.2 | 2703 | Courier | S | AGREE | Courier |
| 174 | s221R12.3 | 1235 | -se | S | AGREE | se |
| 175 | s221R12.4 | 2833 | différ- | P | AGREE | differ |
| 176 | s221R12.5 | 2007 | -at- | P | AGREE | at |
| 177 | s221R12.6 | 3065 | encore | S | DIFFER D2 | slot: encor |
| 178 | s221R12.7 | 814 | pour | S | AGREE | pour |
| 179 | s221R12.8 | 1537 | un | T | AGREE | un |
| 180 | s221R12.9 | 604 | ou | S | AGREE | ou |
| 181 | s221R12.10 | 2830 | deux | S | AGREE | deux |
| 182 | s221R12.11 | 131 | jour | S | AGREE | jour |
| 183 | s221R12.12 | 3378 | , | stop |  |  |
| 184 | s221R12.13 | 2308 | car- | S | AGREE | car |
| 185 | s221R12.14 | 65 | il_est | S | AGREE | il est |
| 186 | s221R13.1 | 2231 | bien | S | AGREE | bien |
| 187 | s221R13.2 | 1806 | a | S | AGREE | à |
| 188 | s221R13.3 | 844 | présum- | S | AGREE | présum |
| 189 | s221R13.4 | 3017 | -er | S | AGREE | er |
| 190 | s221R13.5 | 3378 | , | stop |  |  |
| 191 | s221R13.6 | 1021 | que | S | AGREE | que |
| 192 | s221R13.7 | 242 | le | S | AGREE | le |
| 193 | s221R13.8 | 1207 | Roi | S | AGREE | Roi |
| 194 | s221R13.9 | 2734 | de | S | AGREE | de |
| 195 | s221R13.10 | 878 | Prusse | S | AGREE | Prusse |
| 196 | s221R13.11 | 2058 | aim- | T | AGREE | aim |
| 197 | s221R13.12 | 1055 | -ra | S | AGREE | ra |
| 198 | s221R13.13 | 426 | mieux | P | AGREE | mieux |
| 199 | s221R13.14 | 1232 | s' | S | AGREE | s |
| 200 | s221R14.1 | 1808 | ab- | P | AGREE | ab |
| 201 | s221R14.2 | 604 | ou | S | AGREE | ou |
| 202 | s221R14.3 | 2380 | cher- | S | AGREE | cher |
| 203 | s221R14.4 | 2170 | avec | S | AGREE | avec |
| 204 | s221R14.5 | 1337 | son | S | AGREE | son |
| 205 | s221R14.6 | 432 | ministre | S | AGREE | Ministre |
| 206 | s221R14.7 | 2751 | dans | S | AGREE | dans |
| 207 | s221R14.8 | 2338 | cette | S | AGREE | cette |
| 208 | s221R14.9 | 2045 | affaire | S | AGREE | affaire |
| 209 | s221R14.10 | 1237 | si | S | AGREE | si |
| 210 | s221R14.11 | 78 | import- | S | AGREE | import |
| 211 | s221R14.12 | 2100 |  | none | GAP G1 | slot: ante |
| 212 | s221R14.13 | 3378 | , | stop |  |  |
| 213 | s221R14.14 | 1021 | que | S | AGREE | que |
| 214 | s221R15.1 | 2734 | de | S | AGREE | de |
| 215 | s221R15.2 | 835 | pren- | P | AGREE | pren |
| 216 | s221R15.3 | 2740 | -dre | S | AGREE | dre |
| 217 | s221R15.4 | 240 | la | S | AGREE | la |
| 218 | s221R15.5 | 1156 | résolu- | T | AGREE | resolu |
| 219 | s221R15.6 | 1551 | -u- | S | DIFFER D5 | slot: (empty) |
| 220 | s221R15.7 | 1484 | -tion | S | AGREE | tion |
| 221 | s221R15.8 | 3020 | et | S | AGREE | et |
| 222 | s221R15.9 | 2732 | d' | S | AGREE | d |
| 223 | s221R15.10 | 2052 | agi- | P | AGREE | agi |
| 224 | s221R15.11 | 1053 | -r | S | AGREE | r |
| 225 | s221R15.12 | 1556 | unique- | T | AGREE | unique |
| 226 | s221R15.13 | 411 | -ment | S | AGREE | ment |
| 227 | s221R15.14 | ^2751 | dans | S | AGREE | dans |
| 228 | s221R16.1 | ^2137 | aur- | P | DIFFER D4 | slot: cet |
| 229 | s221R16.2 | ^1551 | -u- | S | AGREE | U |
| 230 | s221R16.3 | ^217 | -l- | S | AGREE | l |
| 231 | s221R16.4 | ^1442 | ti- | S | AGREE | ti |
| 232 | s221R16.5 | ^318 | ma | S | AGREE | ma |
| 233 | s221R16.6 | ^1444 | -tu- | P | AGREE | tu |
| 234 | s221R16.7 | ^316 | -m | P | AGREE | m |
| 235 | s221R16.8 | 1403 | sur | S | AGREE | sur |
| 236 | s221R16.9 | 2803 | des | S | AGREE | des |
| 237 | s221R16.10 | 114\_a | instru- | P | AGREE | instru |
| 238 | s221R16.11 | 2262 | -c | S | AGREE | c |
| 239 | s221R16.12 | 1484 | -tion | S | AGREE | tion |
| 240 | s221R16.13 | 714 | par | S | AGREE | par |
| 241 | s221R16.14 | 3035 | écrit | S | AGREE | ecrit |
| 242 | s221R16.15 | 1435 | -t- | S | AGREE | t |
| 243 | s221R17.1 | 3381 | . | stop |  |  |
| 244 | s221R17.2 | 1706 | Votre_Majesté | S | DIFFER D4 | slot: é |
| 245 | s221R17.3 | 2747 | -daigne | P | AGREE | daigne |
| 246 | s221R17.4 | 1055 | -ra | S | AGREE | ra |
| 247 | s221R17.5 | 2854 | donc | S | AGREE | donc |
| 248 | s221R17.6 | 1116 | regarde | S | AGREE | regarde |
| 249 | s221R17.7 | 3017 | -er | S | DIFFER D4 | slot: r |
| 250 | s221R17.8 | 2266 | ce | S | AGREE | ce |
| 251 | s221R17.9 | 1021 | que | S | AGREE | que |
| 252 | s221R17.10 | 53 | j'ai | S | AGREE | j'ai |
| 253 | s221R17.11 | 368 | mandé | S | AGREE | mandé |
| 254 | s221R17.12 | 2751 | dans | S | AGREE | dans |
| 255 | s221R17.13 | 454 | mon | S | AGREE | mon |
| 256 | s221R17.14 | 2802 | dernier | S | AGREE | dernier |
| 257 | s221R18.1 | 1055 | -ra | S | AGREE | ra |
| 258 | s221R18.2 | 804 | -port- | S | AGREE | port |
| 259 | s221R18.3 | 3178 | ? | N | GAP G2 | slot: (empty) |
| 260 | s221R18.4 | 2411 | comme | S | AGREE | comme |
| 261 | s221R18.5 | 256 | les | S | AGREE | les |
| 262 | s221R18.6 | 833 | Prince | T | DIFFER D4 | slot: preliminaire |
| 263 | s221R18.7 | 3018 | -s | S | AGREE | s |
| 264 | s221R18.8 | 2770 | de_la | S | AGREE | de la |
| 265 | s221R18.9 | 1156 | résolu- | T | AGREE | resolu |
| 266 | s221R18.10 | 1551 | -u- | S | DIFFER D5 | slot: (empty) |
| 267 | s221R18.11 | 1484 | -tion | S | AGREE | tion |
| 268 | s221R18.12 | 2770 | de_la | S | AGREE | de la |
| 269 | s221R18.13 | 2701 | cour | S | AGREE | Cour |
| 270 | s221R18.14 | 2734 | de | S | AGREE | de |
| 271 | s221R19.1 | 281 | Londres | S | AGREE | Londres |
| 272 | s221R19.2 | 3378 | , | stop |  |  |
| 273 | s221R19.3 | 1022 | qui | S | AGREE | qui |
| 274 | s221R19.4 | 2732 | d' | S | AGREE | d |
| 275 | s221R19.5 | 2057 | ailleurs | S | AGREE | ailleurs |
| 276 | s221R19.6 | 1235 | -se | S | AGREE | se |
| 277 | s221R19.7 | 2444 | confirm- | P | AGREE | confirm |
| 278 | s221R19.8 | 170 | jusqu' | S | AGREE | jusqu |
| 279 | s221R19.9 | 1806 | a | S | AGREE | à |
| 280 | s221R19.10 | 240 | la | S | AGREE | la |
| 281 | s221R19.11 | 2405 | circonstances | S | DIFFER D2 | slot: circonstance |
| 282 | s221R19.12 | 763 | peu | S | AGREE | peu |
| 283 | s221R19.13 | 78 | import- | S | AGREE | import |
| 284 | s221R19.14 | 2100 |  | none | GAP G1 | slot: ante [shared by 2 groups] |
| 285 | s221R20.1 | 3178 | ? | N | GAP G2 | slot: ante [shared by 2 groups] |
| 286 | s221R20.2 | 1021 | que | S | AGREE | que |
| 287 | s221R20.3 | 242 | le | S | AGREE | le |
| 288 | s221R20.4 | 2703 | Courier | S | AGREE | Courier |
| 289 | s221R20.5 | 3378 | , | stop |  |  |
| 290 | s221R20.6 | 2856 | dont | S | AGREE | dont |
| 291 | s221R20.7 | 53 | j'ai | S | AGREE | j'ai |
| 292 | s221R20.8 | 3221 | fait | S | AGREE | fait |
| 293 | s221R20.9 | 414 | mention | P | AGREE | mention |
| 294 | s221R20.10 | 2068 | alors | P | AGREE | alors |
| 295 | s221R20.11 | 3378 | , | stop |  |  |
| 296 | s221R20.12 | 482 | n' | S | AGREE | n |
| 297 | s221R20.13 | 1806 | a | S | AGREE | a |
| 298 | s221R20.14 | 711? | (Pais?) doubtful digit | S | GAP G3 | slot: s |
| 299 | s221R21.1 | 3134 | été | S | AGREE | été |
| 300 | s221R21.2 | 3168 | expédi- | P | AGREE | expedi |
| 301 | s221R21.3 | 714 | par | S | AGREE | par |
| 302 | s221R21.4 | 242 | le | S | AGREE | le |
| 303 | s221R21.5 | 2287 | Cabinet | S | AGREE | Cabinet |
| 304 | s221R21.6 | 2734 | de | S | AGREE | de |
| 305 | s221R21.7 | 281 | Londres | S | AGREE | Londres |
| 306 | s221R21.8 | 3378 | , | stop |  |  |
| 307 | s221R21.9 | 361 | mais | S | AGREE | mais |
| 308 | s221R21.10 | 714 | par | S | AGREE | par |
| 309 | s221R21.11 | 218 | l' | S | AGREE | l |
| 310 | s221R21.12 | 3114 | envoyé | P | AGREE | Envoyé |
| 311 | s221R21.13 | 2737 | -du | S | AGREE | du |
| 312 | s221R21.14 | 1207 | Roi | S | AGREE | Roi |
| 313 | s221R22.1 | 2734 | de | S | AGREE | de |
| 314 | s221R22.2 | 878 | Prusse | S | AGREE | Prusse |
| 315 | s221R22.3 | 456 | Mr | S | AGREE | Mr |
| 316 | s221R22.4 | 242 | le | S | AGREE | le |
| 317 | s221R22.5 | 2420 | commence- | S | DIFFER D4 | slot: Cte |
| 318 | s221R22.6 | 2734 | de | S | AGREE | de |
| 319 | s221R22.7 | 1057 | -re | S | AGREE | Re |
| 320 | s221R22.8 | 2801 | der- | S | AGREE | der |
| 321 | s221R22.9 | 3181 | . | P | DIFFER D5 | slot: (empty) |
| 322 | s221R22.10 | 1021 | que | S | AGREE | Que |
| 323 | s221R22.11 | 456 | Mr | S | AGREE | Mr |
| 324 | s221R22.12 | 18\_c | He- | P | AGREE | He |
| 325 | s221R22.13 | 1053 | -r | S | AGREE | r |
| 326 | s222L01.1 | 1435 | -t- | S | AGREE | t |
| 327 | s222L01.2 | 1778 | Z- | P | AGREE | z |
| 328 | s222L01.3 | 2204 | -be | P | AGREE | be |
| 329 | s222L01.4 | 1054 | -r- | P | AGREE | r |
| 330 | s222L01.5 | 3304 | -g | P | AGREE | g |
| 331 | s222L01.6 | 2751 | dans | S | AGREE | dans |
| 332 | s222L01.7 | 2337 | cet | S | AGREE | cet |
| 333 | s222L01.8 | 113\_b | ins- | T | AGREE | ins |
| 334 | s222L01.9 | 1435 | -t- | S | AGREE | t |
| 335 | s222L01.10 | 407 | même | S | AGREE | même |
| 336 | s222L01.11 | 1346 | ? | N | GAP G2 | slot: souhaite, que [shared by 2 groups] |
| 337 | s222L01.12 | 3378 | , | stop |  |  |
| 338 | s222L01.13 | 1081 |  | none | GAP G1 | slot: souhaite, que [shared by 2 groups] |
| 339 | s222L01.14 | 240 | la | S | AGREE | la |
| 340 | s222L01.15 | 400 | média- | P | AGREE | media |
| 341 | s222L02.1 | 127 | -ion | S | AGREE | ion |
| 342 | s222L02.2 | 604 | ou | S | AGREE | ou |
| 343 | s222L02.3 | 1087 |  | none | GAP G1 | slot: reconcili |
| 344 | s222L02.4 | 2126 | -ation | S | AGREE | ation |
| 345 | s222L02.5 | 3103 | entre | S | AGREE | entre |
| 346 | s222L02.6 | 256 | les | S | AGREE | les |
| 347 | s222L02.7 | 2701 | cour | S | AGREE | Cour |
| 348 | s222L02.8 | 400 | média- | P | AGREE | media |
| 349 | s222L02.9 | 1060 | -ri- | S | AGREE | ri |
| 350 | s222L02.10 | 2334 | ces | S | AGREE | ces |
| 351 | s222L02.11 | 3020 | et | S | AGREE | et |
| 352 | s222L02.12 | 2322 | celle | S | AGREE | celle |
| 353 | s222L02.13 | 2734 | de | S | AGREE | de |
| 354 | s222L02.14 | 761 | Pétersbourg | S | AGREE | Petersbourg |
| 355 | s222L02.15 | 885 | puisse | S | AGREE | puisse |
| 356 | s222L02.16 | 2175 | avoir | S | AGREE | avoir |
| 357 | s222L03.1 | 267 | lieu | S | AGREE | lieu |
| 358 | s222L03.2 | 3378 | , | stop |  |  |
| 359 | s222L03.3 | 2335 | c'est | P | AGREE | c'est |
| 360 | s222L03.4 | 2266 | ce | S | AGREE | ce |
| 361 | s222L03.5 | 1022 | qui | S | AGREE | qui |
| 362 | s222L03.6 | 3128 | est | S | AGREE | est |
| 363 | s222L03.7 | 2131 | attenti- | P | DIFFER D4 | slot: bien |
| 364 | s222L03.8 | 3262 | fonde- | S | AGREE | fondé |
| 365 | s222L03.9 | 3377 | : | stop |  |  |
| 366 | s222L03.10 | 62 | il | S | AGREE | il |
| 367 | s222L03.11 | 2706 | crain- | P | AGREE | crain |
| 368 | s222L03.12 | 1435 | -t- | S | AGREE | t |
| 369 | s222L03.13 | 256 | les | S | AGREE | les |
| 370 | s222L03.14 | 1387 | suite | S | AGREE | suite |
| 371 | s222L03.15 | 3020 | et | S | AGREE | et |
| 372 | s222L03.16 | 256 | les | S | AGREE | les |
| 373 | s222L04.1 | 2822\_b |  | none | GAP G6 | slot: devas [shared by 2 groups] |
| 374 | s222L04.2 | 2006 |  | none | GAP G1 | slot: devas [shared by 2 groups] |
| 375 | s222L04.3 | 1437 | -ta- | P | AGREE | ta |
| 376 | s222L04.4 | 1484 | -tion | S | AGREE | tion |
| 377 | s222L04.5 | 3020 | et | S | AGREE | et |
| 378 | s222L04.6 | 242 | le | S | AGREE | le |
| 379 | s222L04.7 | 3247 | fin | P | AGREE | fin |
| 380 | s222L04.8 | 2002 | an- | P | AGREE | an |
| 381 | s222L04.9 | 2267 | -ci- | S | AGREE | ci |
| 382 | s222L04.10 | 3017 | -er | S | AGREE | er |
| 383 | s222L04.11 | 880 | Prussienne | P | DIFFER D2 | slot: Prussien calcule [shared by 2 groups] |
| 384 | s222L04.12 | 2300 | ? | N | GAP G2 | slot: Prussien calcule [shared by 2 groups] |
| 385 | s222L04.13 | 3014 | en | S | AGREE | en |
| 386 | s222L04.14 | 407 | même | S | AGREE | même |
| 387 | s222L04.15 | 1466 | temps | S | DIFFER D2 | slot: tems |
| 388 | s222L04.16 | 240 | la | S | AGREE | la |
| 389 | s222L05.1 | 752 |  | none | GAP G1 | slot: perte |
| 390 | s222L05.2 | 1462 | tant | S | AGREE | tant |
| 391 | s222L05.3 | 3014 | en | S | AGREE | en |
| 392 | s222L05.4 | 2114 | -ge- | T | AGREE | ge |
| 393 | s222L05.5 | 1018 | qu' | S | AGREE | qu |
| 394 | s222L05.6 | 3014 | en | S | AGREE | en |
| 395 | s222L05.7 | 25 | homme | T | AGREE | homme |
| 396 | s222L05.8 | 3381 | . | stop |  |  |
| 397 | s222L05.9 | 1237 | si | S | AGREE | Si |
| 398 | s222L05.10 | 2327 | cependant | S | DIFFER D2 | slot: (empty) |
| 399 | s222L05.11 | 2327 | cependant | S | AGREE | cependant |
| 400 | s222L05.12 | 256 | les | S | AGREE | les |
| 401 | s222L05.13 | 2045 | affaire | S | AGREE | affaire |
| 402 | s222L05.14 | 835 | pren- | P | AGREE | pren |
| 403 | s222L05.15 | 632 | -oient | S | AGREE | oient |
| 404 | s222L05.16 | 1440 | -te- | S | AGREE | te |
| 405 | s222L06.1 | 217 | -l- | S | AGREE | l |
| 406 | s222L06.2 | 242 | le | S | AGREE | le |
| 407 | s222L06.3 | 1504 | tourn- | T | AGREE | tourn |
| 408 | s222L06.4 | 1551 | -u- | S | AGREE | u |
| 409 | s222L06.5 | 1053 | -r | S | AGREE | r |
| 410 | s222L06.6 | 3378 | , | stop |  |  |
| 411 | s222L06.7 | 1021 | que | S | AGREE | que |
| 412 | s222L06.8 | 240 | la | S | AGREE | la |
| 413 | s222L06.9 | 802 | Pologne | S | AGREE | Pologne |
| 414 | s222L06.10 | 482 | n' | S | AGREE | n |
| 415 | s222L06.11 | 1766 | -y- | S | AGREE | y |
| 416 | s222L06.12 | 3300 | fut | S | AGREE | fût |
| 417 | s222L06.13 | 2737 | -du | S | AGREE | du |
| 418 | s222L06.14 | 1506 | tout | S | AGREE | tout |
| 419 | s222L06.15 | 788 | point | S | AGREE | point |
| 420 | s222L06.16 | 74\_b | im- | T | AGREE | im |
| 421 | s222L06.17 | 684 | pli- | P | AGREE | pli |
| 422 | s222L07.1 | 1021 | que | S | AGREE | qué |
| 423 | s222L07.2 | 2751 | dans | S | AGREE | dans |
| 424 | s222L07.3 | 2338 | cette | S | AGREE | cette |
| 425 | s222L07.4 | 3362 |  | none | GAP G1 | slot: guerre |
| 426 | s222L07.5 | 3020 | et | S | AGREE | et |
| 427 | s222L07.6 | 1021 | que | S | AGREE | que |
| 428 | s222L07.7 | 240 | la | S | AGREE | la |
| 429 | s222L07.8 | 1222 | Russe | S | DIFFER D2 | slot: Russ |
| 430 | s222L07.9 | 45 | -ie | S | AGREE | ie |
| 431 | s222L07.10 | 3300 | fut | S | AGREE | fût |
| 432 | s222L07.11 | 2473\_a |  | none | GAP G6 | slot: contrai |
| 433 | s222L07.12 | 546 | -nt | S | AGREE | nt |
| 434 | s222L07.13 | 3000 | -é | S | AGREE | e |
| 435 | s222L07.14 | 2732 | d' | S | AGREE | d |
| 436 | s222L07.15 | 2022 | acce- | P | AGREE | acce |
| 437 | s222L07.16 | 673 | -p- | P | AGREE | p |
| 438 | s222L08.1 | 1472 | ter- | S | AGREE | ter |
| 439 | s222L08.2 | 242 | le | S | AGREE | le |
| 440 | s222L08.3 | 1374\_c | ? | N | GAP G2 | slot: sta |
| 441 | s222L08.4 | 1444 | -tu- | P | AGREE | tu |
| 442 | s222L08.5 | 1230 | -s | S | AGREE | s |
| 443 | s222L08.6 | 1023 | que | P | DIFFER D4 | slot: quò |
| 444 | s222L08.7 | 3378 | , | stop |  |  |
| 445 | s222L08.8 | 1337 | son | S | AGREE | son |
| 446 | s222L08.9 | 2421 |  | none | GAP G1 | slot: commerce |
| 447 | s222L08.10 | 1403 | sur | S | AGREE | sur |
| 448 | s222L08.11 | 240 | la | S | AGREE | la |
| 449 | s222L08.12 | 415 | -mér- | P | AGREE | mer |
| 450 | s222L08.13 | 525 | noire | T | AGREE | noire |
| 451 | s222L08.14 | 3378 | , | stop |  |  |
| 452 | s222L08.15 | 407 | même | S | AGREE | même |
| 453 | s222L08.16 | 3014 | en | S | AGREE | en |
| 454 | s222L09.1 | 2783\_c | none; bare 2783=départ/S; rule gives (dép-~) | none | GAP G5 | slot: dep |
| 455 | s222L09.2 | 141 | -it | P | AGREE | it |
| 456 | s222L09.3 | 2770 | de_la | S | AGREE | de la |
| 457 | s222L09.4 | 878 | Prusse | S | DIFFER D3 | slot: [Prusse?] |
| 458 | s222L09.5 | 3378 | , | stop |  |  |
| 459 | s222L09.6 | 817 | pourr- | S | AGREE | pourr |
| 460 | s222L09.7 | 630 | -oit | S | AGREE | oit |
| 461 | s222L09.8 | 2226 | beaucoup | S | AGREE | beaucoup |
| 462 | s222L09.9 | 3334 | gagné | S | AGREE | gagne |
| 463 | s222L09.10 | 3017 | -er | S | DIFFER D4 | slot: r |
| 464 | s222L09.11 | 3378 | , | stop |  |  |
| 465 | s222L09.12 | 2308 | car- | S | AGREE | car |
| 466 | s222L09.13 | 2751 | dans | S | AGREE | dans |
| 467 | s222L09.14 | 2266 | ce | S | AGREE | ce |
| 468 | s222L09.15 | 2313 | cas | P | AGREE | cas |
| 469 | s222L10.1 | 1506 | tout | S | AGREE | tout |
| 470 | s222L10.2 | 3306 | -ge | S | AGREE | gê |
| 471 | s222L10.3 | 484 | -né | S | AGREE | ne |
| 472 | s222L10.4 | 2336 | cess- | T | AGREE | cess |
| 473 | s222L10.5 | 3000 | -é | S | AGREE | e |
| 474 | s222L10.6 | 1211 | -roit | S | AGREE | roit |
| 475 | s222L10.7 | 3378 | , | stop |  |  |
| 476 | s222L10.8 | 1806 | a | S | AGREE | à |
| 477 | s222L10.9 | 240 | la | S | AGREE | la |
| 478 | s222L10.10 | 1035 | -quelle | P | AGREE | quelle |
| 479 | s222L10.11 | 3053 | elle | S | AGREE | Elle |
| 480 | s222L10.12 | 1288 | ser- | S | AGREE | ser |
| 481 | s222L10.13 | 630 | -oit | S | AGREE | oit |
| 482 | s222L10.14 | 3173 | expos- | P | AGREE | expos |
| 483 | s222L10.15 | 3378 | , | stop |  |  |
| 484 | s222L11.1 | 1237 | si | S | AGREE | si |
| 485 | s222L11.2 | 240 | la | S | AGREE | la |
| 486 | s222L11.3 | 1222 | Russe | S | DIFFER D2 | slot: Russ |
| 487 | s222L11.4 | 45 | -ie | S | AGREE | ie |
| 488 | s222L11.5 | 3337\_b | none; bare 3337=garni-/P; rule gives (gar-~) | none | GAP G5 | slot: gar |
| 489 | s222L11.6 | 2734 | de | S | AGREE | de |
| 490 | s222L11.7 | 1211 | -roit | S | AGREE | roit |
| 491 | s222L11.8 | 664 |  | none | GAP G1 | slot: [Oczakow?] |
| 492 | s222L11.9 | 3020 | et | S | AGREE | et |
| 493 | s222L11.10 | 1817 |  | none | GAP G1 | slot: [Akerman?] [shared by 4 groups] |
| 494 | s222L11.11 | 45 | -ie | S | DIFFER D3 | slot: [Akerman?] [shared by 4 groups] |
| 495 | s222L11.12 | 1054 | -r- | P | DIFFER D3 | slot: [Akerman?] [shared by 4 groups] |
| 496 | s222L11.13 | 373?\_b |  | none | GAP G4 | slot: [Akerman?] [shared by 4 groups] |
| 497 | s222L11.14 | 3381 | . | stop |  |  |
| 498 | s222L11.15 | 3371 | [¶] | stop |  |  |
| 499 | s222L11.16 | 1044 | quoi | S | AGREE | Quoi |
| 500 | s222L12.1 | 1051 | qu'on | S | AGREE | qu'on |
| 501 | s222L12.2 | 2063 | ait | P | AGREE | ait |
| 502 | s222L12.3 | 2847 | dit | S | AGREE | dit |
| 503 | s222L12.4 | 33?38 | (générale-?) doubtful digit | P | GAP G3 | slot: generale |
| 504 | s222L12.5 | 411 | -ment | S | AGREE | ment |
| 505 | s222L12.6 | 3020 | et | S | AGREE | et |
| 506 | s222L12.7 | 456 | Mr | S | AGREE | Mr |
| 507 | s222L12.8 | 3 | He- | S | AGREE | He |
| 508 | s222L12.9 | 1053 | -r | S | AGREE | r |
| 509 | s222L12.10 | 1550 | -tz- | P | AGREE | tz |
| 510 | s222L12.11 | 2227\_c |  | none | GAP G6 | slot: be |
| 511 | s222L12.12 | 1054 | -r- | P | AGREE | r |
| 512 | s222L12.13 | 3304 | -g | P | AGREE | g |
| 513 | s222L12.14 | 3014 | en | S | AGREE | en |
| 514 | s222L12.15 | 2063 | ait | P | AGREE | ait |
| 515 | s222L13.1 | 2138 | aussi | S | AGREE | aussi |
| 516 | s222L13.2 | 3221 | fait | S | AGREE | fait |
| 517 | s222L13.3 | 732 | part | S | AGREE | part |
| 518 | s222L13.4 | 1806 | a | S | AGREE | à |
| 519 | s222L13.5 | 1303 | ses | S | AGREE | ses |
| 520 | s222L13.6 | 2071 | ami- | S | AGREE | ami |
| 521 | s222L13.7 | 1230 | -s | S | AGREE | s |
| 522 | s222L13.8 | 2170 | avec | S | AGREE | avec |
| 523 | s222L13.9 | 360\_b | none; bare 360=mainten-/S; rule gives (maint-~) | none | GAP G5 | slot: mainte |
| 524 | s222L13.10 | 3018 | -s | S | AGREE | s |
| 525 | s222L13.11 | 2405 | circonstances | S | AGREE | circonstances |
| 526 | s222L13.12 | 3378 | , | stop |  |  |
| 527 | s222L13.13 | 1021 | que | S | AGREE | que |
| 528 | s222L13.14 | 1 | -h- | P | AGREE | H |
| 529 | s222L13.15 | 3014 | en | S | AGREE | en |
| 530 | s222L13.16 | 1060 | -ri- | S | AGREE | ri |
| 531 | s222L14.1 | 2218 |  | none | GAP G1 | slot: Brü |
| 532 | s222L14.2 | 1 | -h- | P | AGREE | h |
| 533 | s222L14.3 | 217 | -l- | S | AGREE | l |
| 534 | s222L14.4 | 2063 | ait | P | AGREE | ait |
| 535 | s222L14.5 | 617 | obten- | P | AGREE | obten |
| 536 | s222L14.6 | 1551 | -u- | S | AGREE | û |
| 537 | s222L14.7 | 1557 | un | S | AGREE | un |
| 538 | s222L14.8 | 1118 | régiments | P | DIFFER D2 | slot: Regiment |
| 539 | s222L14.9 | 3337 | garni- | P | AGREE | Garni |
| 540 | s222L14.10 | 1337 | son | S | AGREE | son |
| 541 | s222L14.11 | 2087 | -ant | S | AGREE | ant |
| 542 | s222L14.12 | 1806 | a | S | AGREE | à |
| 543 | s222L14.13 | 2254 | Breslau | T | AGREE | Breslau |
| 544 | s222L14.14 | 3378 | , | stop |  |  |
| 545 | s222L14.15 | 240 | la | S | AGREE | la |
| 546 | s222L14.16 | 2388 | chose | P | AGREE | chose |
| 547 | s222L15.1 | 484 | -né | S | AGREE | ne |
| 548 | s222L15.2 | 1235 | -se | S | AGREE | se |
| 549 | s222L15.3 | 1540 | trouve | S | AGREE | trouve |
| 550 | s222L15.4 | 2327 | cependant | S | AGREE | cependant |
| 551 | s222L15.5 | 1440 | -te- | S | DIFFER D4 | slot: pas |
| 552 | s222L15.6 | 1440 | -te- | S | AGREE | te |
| 553 | s222L15.7 | 217 | -l- | S | AGREE | l |
| 554 | s222L15.8 | 242 | le | S | AGREE | le |
| 555 | s222L15.9 | 3378 | , | stop |  |  |
| 556 | s222L15.10 | 361 | mais | S | AGREE | mais |
| 557 | s222L15.11 | 587 | on | S | AGREE | on |
| 558 | s222L15.12 | 301 | lui | S | AGREE | lui |
| 559 | s222L15.13 | 2855 | donn- | S | AGREE | donn |
| 560 | s222L15.14 | 360 | mainten- | S | AGREE | mainten |
| 561 | s222L15.15 | 2087 | -ant | S | AGREE | ant |
| 562 | s222L15.16 | 2338 | cette | S | AGREE | cette |
| 563 | s222L15.17 | 1504 | tourn- | T | AGREE | tourn |
| 564 | s222L16.1 | 1351? | (très?) doubtful digit | T | GAP G3 | slot: u |
| 565 | s222L16.2 | 1057 | -re | S | AGREE | re |
| 566 | s222L16.3 | 3378 | , | stop |  |  |
| 567 | s222L16.4 | 2411 | comme | S | AGREE | comme |
| 568 | s222L16.5 | 1237 | si | S | AGREE | si |
| 569 | s222L16.6 | 1233 | sa | S | DIFFER D4 | slot: S.Mté [shared by 2 groups] |
| 570 | s222L16.7 | 327 | Majesté | S | DIFFER D1 | slot: S.Mté [shared by 2 groups] |
| 571 | s222L16.8 | 242 | le | S | AGREE | Le |
| 572 | s222L16.9 | 1207 | Roi | S | AGREE | Roi |
| 573 | s222L16.10 | 2734 | de | S | AGREE | de |
| 574 | s222L16.11 | 878 | Prusse | S | AGREE | Prusse |
| 575 | s222L16.12 | 1232 | s' | S | AGREE | s |
| 576 | s222L16.13 | 3138 | étoit | S | AGREE | etoit |
| 577 | s222L16.14 | 871 | propos | P | AGREE | propos |
| 578 | s222L16.15 | 2734 | de | S | AGREE | de |
| 579 | s222L16.16 | 301 | lui | S | AGREE | lui |
| 580 | s222L17.1 | 2855 | donn- | S | AGREE | donn |
| 581 | s222L17.2 | 1537 | un | T | AGREE | un |
| 582 | s222L17.3 | 1118 | régiments | P | DIFFER D2 | slot: Regiment |
| 583 | s222L17.4 | 361 | mais | S | AGREE | mais |
| 584 | s222L17.5 | 1250 | sans | S | AGREE | sans |
| 585 | s222L17.6 | 242 | le | S | AGREE | le |
| 586 | s222L17.7 | 2818 | déterminer | T | AGREE | determiner |
| 587 | s222L17.8 | 3065 | encore | S | DIFFER D2 | slot: encor |
| 588 | s222L17.9 | 3380 | ; | stop |  |  |
| 589 | s222L17.10 | 242 | le | S | AGREE | le |
| 590 | s222L17.11 | 1715 | vrai- | S | AGREE | vrai |
| 591 | s222L17.12 | 273?4 | (de?) doubtful digit | S | GAP G3 | slot: de |
| 592 | s222L17.13 | 2321 | cela | S | AGREE | cela |
| 593 | s222L17.14 | 3128 | est | S | AGREE | est |
| 594 | s222L17.15 | 1250? | (sans?) doubtful digit | S | GAP G3 | slot: sans |
| 595 | s222L18.1 | 2858 | doute | S | AGREE | doute |
| 596 | s222L18.2 | 3378 | , | stop |  |  |
| 597 | s222L18.3 | 1021 | que | S | AGREE | que |
| 598 | s222L18.4 | 242 | le | S | AGREE | le |
| 599 | s222L18.5 | 1207 | Roi | S | AGREE | Roi |
| 600 | s222L18.6 | 242 | le | S | AGREE | le |
| 601 | s222L18.7 | 301 | lui | S | AGREE | lui |
| 602 | s222L18.8 | 2176 | avoit | S | AGREE | avoit |
| 603 | s222L18.9 | 1057 | -re | S | AGREE | re |
| 604 | s222L18.10 | 3053 | elle | S | AGREE | elle |
| 605 | s222L18.11 | 411 | -ment | S | AGREE | ment |
| 606 | s222L18.12 | 2855 | donn- | S | AGREE | donn |
| 607 | s222L18.13 | 3378 | , | stop |  |  |
| 608 | s222L18.14 | 361 | mais | S | AGREE | mais |
| 609 | s222L18.15 | 1018 | qu' | S | AGREE | qu |
| 610 | s222L19.1 | 1557 | un | S | AGREE | un |
| 611 | s222L19.2 | 388 | mécontente- | P | AGREE | mecontente |
| 612 | s222L19.3 | 411 | -ment | S | AGREE | ment |
| 613 | s222L19.4 | 1278 | -z- | T | DIFFER D4 | slot: sensible |
| 614 | s222L19.5 | 1304 | s'est | S | AGREE | s'est |
| 615 | s222L19.6 | 371 | manifeste | P | AGREE | manifesté |
| 616 | s222L19.7 | 2770 | de_la | S | AGREE | de la |
| 617 | s222L19.8 | 732 | part | S | AGREE | part |
| 618 | s222L19.9 | 2803 | des | S | AGREE | des |
| 619 | s222L19.10 | 3338\_b | none; bare 3338=générale-/P; rule gives (généra-~) | none | GAP G5 | slot: Gener |
| 620 | s222L19.11 | 2164 | aux | S | AGREE | aux |
| 621 | s222L19.12 | 2164 | aux | S | AGREE | aux |
| 622 | s222L19.13 | 1022 | qui | S | DIFFER D3 | slot: [quels?] |
| 623 | s222L19.14 | 2337 | cet | S | AGREE | cet |
| 624 | s222L20.1 | 2167 | avanc- | S | AGREE | avanc |
| 625 | s222L20.2 | 411 | -ment | S | AGREE | ment |
| 626 | s222L20.3 | 2137 | aur- | P | AGREE | aur |
| 627 | s222L20.4 | 630 | -oit | S | AGREE | oit |
| 628 | s222L20.5 | 3221 | fait | S | AGREE | fait |
| 629 | s222L20.6 | 1500? |  | none | GAP G4 | slot: tort |
| 630 | s222L20.7 | 3381 | . | stop |  |  |
| 631 | s222L20.8 | 218 | l' | S | AGREE | L |
| 632 | s222L20.9 | 3233? | (faute-?) doubtful digit | T | GAP G3 | slot: 'état |
| 633 | s222L20.10 | 2770 | de_la | S | AGREE | de la |
| 634 | s222L20.11 | 1252 | sant- | P | AGREE | sant |
| 635 | s222L20.12 | 2737 | -du | S | AGREE | du |
| 636 | s222L20.13 | 2428 | Comte | S | DIFFER D1 | slot: Cte. Char [shared by 2 groups] |
| 637 | s222L20.14 | 2371\_a? |  | none | GAP G4 | slot: Cte. Char [shared by 2 groups] |
| 638 | s222L20.15 | 256 | les | S | AGREE | les |
| 639 | s222L21.1 | 2218 |  | none | GAP G1 | slot: Brü |
| 640 | s222L21.2 | 1 | -h- | P | AGREE | h |
| 641 | s222L21.3 | 217 | -l- | S | AGREE | l |
| 642 | s222L21.4 | 3378 | , | stop |  |  |
| 643 | s222L21.5 | 484 | -né | S | AGREE | ne |
| 644 | s222L21.6 | 1304 | s'est | S | AGREE | s'est |
| 645 | s222L21.7 | 711 | Pais | S | DIFFER D2 | slot: pas encor ame [shared by 3 groups] |
| 646 | s222L21.8 | 3063 | encore | S | DIFFER D2 | slot: pas encor ame [shared by 3 groups] |
| 647 | s222L21.9 | 2075 |  | none | GAP G1 | slot: pas encor ame [shared by 3 groups] |
| 648 | s222L21.10 | 244 | li- | S | AGREE | li |
| 649 | s222L21.11 | 601 | or- | P | AGREE | or |
| 650 | s222L21.12 | 3000 | -é | S | AGREE | é |
| 651 | s222L21.13 | 3381 | . | stop |  |  |
| 652 | s222L21.14 | 3371 | [¶] | stop |  |  |
| 653 | s222L21.15 | 242 | le | S | AGREE | Le |
| 654 | s222L21.16 | 2845 | dis- | S | AGREE | dis |
| 655 | s222L22.1 | 2701 | cour | S | AGREE | cour |
| 656 | s222L22.2 | 1230 | -s | S | DIFFER D5 | slot: (empty) |
| 657 | s222L22.3 | 2734 | de | S | AGREE | de |
| 658 | s222L22.4 | 456 | Mr | S | AGREE | Mr |
| 659 | s222L22.5 | 216 |  | none | GAP G1 | slot: [Kicinski?] |
| 660 | s222L22.6 | 3378 | , | stop |  |  |
| 661 | s222L22.7 | 1470 | -ten- | P | AGREE | ten |
| 662 | s222L22.8 | 1551 | -u- | S | AGREE | u |
| 663 | s222L22.9 | 242 | le | S | AGREE | le |
| 664 | s222L22.10 | 2802 | dernier | S | AGREE | dernier |
| 665 | s222L22.11 | 452 | mois | S | AGREE | mois |
| 666 | s222L22.12 | 1286 | Septembre | T | AGREE | Septembre |
| 667 | s222L22.13 | 3378 | , | stop |  |  |
| 668 | s222L22.14 | 3138 | étoit | S | AGREE | étoit |
| 669 | s222L22.15 | 2768 | déjà | S | AGREE | déjà |
| 670 | s222L23.1 | 1560 | une | S | AGREE | une |
| 671 | s222L23.2 | 850 | preuve | S | AGREE | preuve |
| 672 | s222L23.3 | 2770 | de_la | S | AGREE | de la |
| 673 | s222L23.4 | 3265 | force | P | AGREE | force |
| 674 | s222L23.5 | 2734 | de | S | AGREE | de |
| 675 | s222L23.6 | 1337 | son | S | AGREE | son |
| 676 | s222L23.7 | 2075 |  | none | GAP G1 | slot: ame |
| 677 | s222L23.8 | 3020 | et | S | AGREE | et |
| 678 | s222L23.9 | 2770 | de_la | S | AGREE | de la |
| 679 | s222L23.10 | 3242 | fidèle | T | DIFFER D2 | slot: fidelité [shared by 2 groups] |
| 680 | s222L23.11 | 143? | (-ité?) doubtful digit | P | GAP G3 | slot: fidelité [shared by 2 groups] |
| 681 | s222L23.12 | 1250 | sans | S | AGREE | sans |
| 682 | s222L23.13 | 38\_e | none; bare 38=jeudi/T; rule gives nothing | none | GAP G5 | slot: hypo |
| 683 | s222L23.14 | 2284 | cri- | P | AGREE | cri |
| 684 | s222L23.15 | 1237 | si | S | AGREE | si |
| 685 | s222L24.1 | 3000 | -é | S | AGREE | e |
| 686 | s222L24.2 | 814 | pour | S | AGREE | pour |
| 687 | s222L24.3 | 1706 | Votre_Majesté | S | DIFFER D1 | slot: VMté |
| 688 | s222L24.4 | 3377 | : | stop |  |  |
| 689 | s222L24.5 | 318 | ma | S | AGREE | ma |
| 690 | s222L24.6 | 760\_a | none; bare 760=persuadé/T; rule gives (persuad-~) | none | GAP G5 | slot: persua |
| 691 | s222L24.7 | 1317 | -sion | S | AGREE | sion |
| 692 | s222L24.8 | 320 | me- | S | AGREE | me |
| 693 | s222L24.9 | 218 | l' | S | AGREE | l |
| 694 | s222L24.10 | 78\_c | imp- | T | AGREE | imp |
| 695 | s222L24.11 | 1060 | -ri- | S | AGREE | ri |
| 696 | s222L24.12 | 318 | ma | S | AGREE | ma |
| 697 | s222L24.13 | 2411 | comme | S | AGREE | comme |
| 698 | s222L24.14 | 1557 | un | S | AGREE | un |
| 699 | s222L24.15 | 437\_a? |  | none | GAP G4 | slot: mode |
| 700 | s222R01.1 | 242 | le | S | AGREE | le |
| 701 | s222R01.2 | 2732 | d' | S | AGREE | d |
| 702 | s222R01.3 | 115 | -im | T | AGREE | im |
| 703 | s222R01.4 | 142 |  | none | GAP G1 | slot: ita |
| 704 | s222R01.5 | 1484 | -tion | S | AGREE | tion |
| 705 | s222R01.6 | 3020 | et | S | AGREE | et |
| 706 | s222R01.7 | 44 | je | S | AGREE | je |
| 707 | s222R01.8 | 1460 | tâché | T | DIFFER D2 | slot: tach |
| 708 | s222R01.9 | 1816 | ai | S | AGREE | ai |
| 709 | s222R01.10 | 2734 | de | S | AGREE | de |
| 710 | s222R01.11 | 301 | lui | S | AGREE | Lui |
| 711 | s222R01.12 | 1465 | témoign- | P | AGREE | temoign |
| 712 | s222R01.13 | 3017 | -er | S | AGREE | er |
| 713 | s222R01.14 | 2068 | alors | P | AGREE | alors |
| 714 | s222R01.15 | 256 | les | S | AGREE | les |
| 715 | s222R01.16 | 1250? | (sans?) doubtful digit | S | GAP G3 | slot: sentimens |
| 716 | s222R01.17 | 2734 | de | S | AGREE | de |
| 717 | s222R01.18 | 454 | mon | S | AGREE | Mon |
| 718 | s222R01.19 | 3130 |  | none | GAP G1 | slot: estime |
| 719 | s222R02.1 | 3377 | : | stop |  |  |
| 720 | s222R02.2 | 2335\_c | c'est | S | AGREE | c'est |
| 721 | s222R02.3 | 2854 | donc | S | AGREE | donc |
| 722 | s222R02.4 | 2170 | avec | S | AGREE | avec |
| 723 | s222R02.5 | 1560 | une | S | AGREE | une |
| 724 | s222R02.6 | 1624 |  | none | GAP G1 | slot: vi |
| 725 | s222R02.7 | 1577 | -ve | S | AGREE | ve |
| 726 | s222R02.8 | 132 |  | none | GAP G1 | slot: joye |
| 727 | s222R02.9 | 1021 | que | S | AGREE | que |
| 728 | s222R02.10 | 44 | je | S | AGREE | je |
| 729 | s222R02.11 | 1602 | -va- | T | AGREE | va |
| 730 | s222R02.12 | 2008 | au | S | AGREE | au |
| 731 | s222R02.13 | 2822 |  | none | GAP G1 | slot: devant |
| 732 | s222R02.14 | 2737 | -du | S | AGREE | du |
| 733 | s222R02.15 | 2841 |  | none | GAP G1 | slot: discours |
| 734 | s222R02.16 | 3378 | , | stop |  |  |
| 735 | s222R02.17 | 2856 | dont | S | AGREE | dont |
| 736 | s222R02.18 | 256 | les | S | AGREE | les |
| 737 | s222R03.1 | 644 | ordre | S | AGREE | ordre |
| | s222R03 | {du 26de Mars} | clear words on the cipher page | | | |
| 738 | s222R03.2 | 636 | ont | S | AGREE | ont |
| 739 | s222R03.3 | 3221 | fait | S | AGREE | fait |
| 740 | s222R03.4 | 414 | mention | P | AGREE | mention |
| 741 | s222R03.5 | 3378 | , | stop |  |  |
| 742 | s222R03.6 | 604 | ou | S | AGREE | où |
| 743 | s222R03.7 | 1304 | s'est | S | AGREE | s'est |
| 744 | s222R03.8 | 2734 | de | S | AGREE | de |
| 745 | s222R03.9 | 685 | -plo- | S | AGREE | plo |
| 746 | s222R03.10 | 1771 | -yé | P | AGREE | yé |
| 747 | s222R03.11 | 242 | le | S | AGREE | le |
| 748 | s222R03.12 | 407 | même | S | AGREE | même |
| 749 | s222R03.13 | 2310 | caractère | T | AGREE | caractere |
| 750 | s222R03.14 | 2734 | de | S | AGREE | de |
| 751 | s222R03.15 | 2701 | cour | S | AGREE | cour |
| 752 | s222R03.16 | 2051 | -age | S | AGREE | age |
| 753 | s222R04.1 | 3020 | et | S | AGREE | et |
| 754 | s222R04.2 | 2734 | de | S | AGREE | de |
| 755 | s222R04.3 | 3238 |  | none | GAP G1 | slot: ferme |
| 756 | s222R04.4 | 1440 | -te- | S | AGREE | té |
| 757 | s222R04.5 | 3020 | et | S | AGREE | et |
| 758 | s222R04.6 | 1022 | qui | S | AGREE | qui |
| 759 | s222R04.7 | 3221 | fait | S | AGREE | fait |
| 760 | s222R04.8 | 3123? | (espér-?) doubtful digit | S | GAP G3 | slot: esper |
| 761 | s222R04.9 | 3017 | -er | S | AGREE | er |
| 762 | s222R04.10 | 242 | le | S | AGREE | le |
| 763 | s222R04.11 | 403 | meilleur | P | AGREE | meilleur |
| 764 | s222R04.12 | 1382 | succès | S | AGREE | succès |
| 765 | s222R04.13 | 2734 | de | S | AGREE | de |
| 766 | s222R04.14 | 1337 | son | S | AGREE | son |
| 767 | s222R04.15 | 2245 | but | T | AGREE | bût |
| 768 | s222R04.16 | 3383 | " | stop |  |  |
| 769 | s222R05.1 | 2000 | ? | N | TAIL T2 |  |
| 770 | s222R05.2 | 550 | ? | N | TAIL T2 |  |
| 771 | s222R05.3 | 1820 | ? | N | TAIL T2 |  |
| 772 | s222R05.4 | 1781 | Za- | P | TAIL T1 |  |
| 773 | s222R05.5 | 2212 | -blo- | P | TAIL T1 |  |
| 774 | s222R05.6 | 2262 | -c | S | TAIL T1 |  |
| 775 | s222R05.7 | 177 | -k | P | TAIL T1 |  |
| 776 | s222R05.8 | 40 | -i- | S | TAIL T1 |  |
| 777 | s222R05.9 | 3078 | ? | N | TAIL T2 |  |
| 778 | s222R05.10 | 1350 | Her- | T | TAIL T3 |  |
| 779 | s222R05.11 | 557. | ? | N | TAIL T2 |  |

## 2. Reading: the French as decoded from the cipher alone

Fragments are joined where the key marks them as word parts. Spelling is the key's (modern), not the clerk's. Paragraphs break at the cipher's own paragraph mark 3371.

[?3078] [?220] [?237]

hier [?384] a·eu°s arriv·un Courier Anglois°; il a apport·la dernier (résolu?)ution pour sa Majesté l'Impératrice de Russe; la cour de Londres insist·sur le [?1374d?] -tus que le plus st°ric·t·et elle préten·loix° une réponse cat·(He?)gori·que de l'Impératrice au [?2236] de [?2851] jour et au cas que [?2038] Souveraine instrui·ces condition, une flo°t·te·Anglois° [?1343] -ira [?75] -ment pour la Bal°·ti·que: le Courier attend·ra ici les instruc·tion·du Roi de Prusse pour son ministre a Pétersbourg et·né parti·ra par conséquent que demain. Mr le Prince jablonowski cependant ayant demande une audience·du Roi a Potzdam° pour ou Mr de [?20] -r·(tz?)berg l'(accomm~)·pag·né·ra et·quelle est·fixe·é pour [?58] après demain, il·se pourroit bien que le départ de ce Courier·se différat·encore pour un° ou deux jour, car·il est bien a présumer, que le Roi de Prusse aim°ra mieux s'ab·ou cher·avec son ministre dans cette affaire si import- [?2100], que de prendre la résolu°ution et d'agir unique°ment dans aurul·ti·ma·tum sur des instruc·tion par écrit·t. Votre Majesté·daigne·ra donc regarde·er ce que j'ai mandé dans mon dernier·ra·port- [?3178] comme les Prince°·s de la résolu°ution de la cour de Londres, qui d'ailleurs·se confirm·jusqu'a la circonstances peu import- [?2100] [?3178] que le Courier, dont j'ai fait mention alors, n'a (Pais?) été expédi·par le Cabinet de Londres, mais par l'envoyé·du Roi de Prusse Mr le commence·de·re der·. que Mr Her·t·Zbe·rg dans cet ins°t·même [?1346], [?1081] la médiaion ou [?1087] -ation entre les cour médiari·ces et celle de Pétersbourg puisse avoir lieu, c'est ce qui est attenti·fonde: il craint·les suite et les [?2822b] [?2006] -tation et le fin ancier Prussienne [?2300] en même temps la [?752] tant en·ge°·qu'en homme°. si cependant cependant les affaire prenoient·tel·le tourn°ur, que la Pologne n'y·fut·du tout point im°·pli·que dans cette [?3362] et que la Russe·ie fut [?2473a] -nt·é d'accep·ter·le [?1374c] -tus que, son [?2421] sur la·mér·noire°, même en (dép~)it de la Prusse, pourroit beaucoup gagné·er, car·dans ce cas tout·ge·né cess°é·roit, a la·quelle elle seroit expos, si la Russe·ie (gar~)·de·roit [?664] et [?1817] -ie·r- [?373b?].

quoi qu'on ait dit (générale?)ment et Mr Her·tz- [?2227c] -rg en ait aussi fait part a ses amis avec (maint~)s circonstances, que·h·en·ri- [?2218] -hl·ait obtenu·un régiments garni·son·ant a Breslau°, la chose·né·se trouve cependant·tetel·le, mais on lui donn·maintenant cette tourn°·(très?)·re, comme si sa Majesté le Roi de Prusse s'étoit propos de lui donn·un° régiments mais sans le déterminer° encore; le vrai·(de?) cela est (sans?) doute, que le Roi le lui avoit·re elle·ment donn, mais qu'un mécontentement·z°·s'est manifeste de la part des (généra~)·aux aux qui cet avancment auroit fait [?1500?]. l'(faute?)·de la santdu Comte [?2371a?] les [?2218] -hl, -né s'est Pais encore [?2075] li·oré.

le dis·cour·s de Mr [?216], -tenu·le dernier mois Septembre°, étoit déjà une preuve de la force de son [?2075] et de la fidèle°·(ité?) sans [?38e] cri·si·é pour Votre Majesté: ma (persuad~)sion me·l'imp°ri·ma comme un [?437a?] le d'im° [?142] -tion et je tâché° ai de lui témoigner alors les (sans?) de mon [?3130]: c'est donc avec une [?1624] -ve [?132] que je·va°·au [?2822] -du [?2841], dont les ordre {clear in the cipher: du 26de Mars} ont fait mention, ou s'est de·ployé le même caractère° de cour·age et de [?3238] -te·et qui fait (espér?)er le meilleur succès de son but°" [?2000] [?550] [?1820] Zabloc·k·i- [?3078] Her°- [?557]

## 3. Check against the clear copy

Counted by script over the 733 word groups (stops left out, as scorer A does). AGREE = the scorer matched the group's key value (S, P or T) to the clear copy in order. DIFFER = the group has a key value (exact lookup, digits sure) but the scorer did not match it. GAP = no key value (code absent, row N, lettered code absent, or a doubtful digit, which scorer rule A13 counts as no value). CLOSING = the opening and closing groups around the signature (hand list in `zr_text.py`; for Nos 108 and 162 the same groups as the cut of scorer rule A11), which have no counterpart in the clear body.

| class | groups | share of 733 |
|---|---|---|
| agree | 615 | 83.9% |
| differ | 42 | 5.7% |
| gap | 62 | 8.5% |
| closing | 14 | 1.9% |
| total | 733 | check 615 + 42 + 62 + 14 = 733 |

Subclasses (rule in `build_reading.py`, function `fit`; hand overrides are listed in section 5 and in `zr_text.py`):

| class | subclass | groups |
|---|---|---|
| agree | A matched by scorer A (S+P+T line) | 615 |
| differ | D1 clear copy abbreviates the same word | 5 |
| differ | D2 same word, other spelling or ending | 15 |
| differ | D3 fits the clear text (scorer left it unmatched) | 4 |
| differ | D4 key value does not fit the clear text | 14 |
| differ | D5 no clear text at this place | 4 |
| gap | G1 code not in key | 27 |
| gap | G2 key row N (seen in training, no value) | 8 |
| gap | G3 doubtful digit; value as read does not fit the clear text | 4 |
| gap | G3 doubtful digit; value as read fits as a variant | 1 |
| gap | G3 doubtful digit; value as read fits the clear text | 7 |
| gap | G4 doubtful digit and no key value for the digits as read | 5 |
| gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | 3 |
| gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | 4 |
| gap | G6 lettered code not in key; bare code not valued either | 3 |
| tail | T1 closing: signature group | 5 |
| tail | T2 closing or opening: group with no usable value | 8 |
| tail | T3 closing or opening: valued group, no clear counterpart | 1 |

Differ, taken apart: 24 are the same word in the clear copy (abbreviated, spelt or inflected differently, or standing in a doubtful bracketed clear reading); 14 do not fit the clear text; 4 have no clear text at their place. Check: 24 + 14 + 4 = 42.
Gap: 11 of the 62 gap groups carry a doubtful-digit or rule-derived value that fits the clear text at its place (not counted as agree).
Agreement with the scorer's headline: S+P hits in this ledger 588 (scorer report R numerator, closing included: see SUMMARY).

Clear copy covered by matched groups: 2029 of 2492 characters (81.4%); 413 of 541 clear words fully covered, 78 partly, 50 not at all (check 413 + 78 + 50 = 541).
Clear-copy words the clear transcriber marked doubtful (left out of the scorer's stream): z373_s255L11 [Prusse?]; z373_s255L13 [Oczakow?]; z373_s255L13 [Akerman?]; z373_s255R07 [quels?]; z373_s255R09 [Kicinski?]. What the cipher says at each is in section 5.

## 4. English translation of the clear copy, with the decoded passages

The translation is mine (AI), from the clear copy, not from the decode. Under each paragraph: the clear French, the decode of the cipher groups that fall in that paragraph, and the count for the paragraph.

### Paragraph 1 (z373_s254R01 to z373_s255L13)

**English.** Yesterday morning at .. o'clock [hour left blank in the copy] an English courier arrived; he brought the final resolution for Her Majesty the Empress of Russia. The Court of London insists on the strictest status quo, and claims a categorical answer on it from the Empress within ten days; and in case that Sovereign refuses these conditions, an English fleet will sail at once for the Baltic. The courier will wait here for the King of Prussia's instructions for his Minister at Petersburg, and will consequently leave only tomorrow. Prince Jabłonowski, however, having asked an audience of the King at Potsdam, to which Mr de Hertzberg will accompany him, and which is fixed for Thursday, the day after tomorrow, it could well be that the departure of this courier is put off for another day or two, for it is much to be presumed that the King of Prussia will prefer to confer with his Minister in so important an affair, rather than take the resolution and act in this ultimatum solely on written instructions. Your Majesty will therefore deign to regard what I reported in my last report as the preliminaries of the resolution of the Court of London, which moreover is confirmed down to the unimportant circumstance that the courier I then mentioned was not sent by the Cabinet of London but by the King of Prussia's Envoy, Count de Reder. That Mr Hertzberg at this very moment wishes that the mediation or reconciliation between the mediating Courts and that of Petersburg may take place is well founded: he fears the consequences and the devastations, and the Prussian financier reckons at the same time the loss both in money and in men. If however affairs took such a turn that Poland were not at all involved in this war, and Russia were forced to accept the status quo, her trade on the Black Sea, even in spite of [Prussia?], could gain much, for in that case all the constraint would cease to which she would be exposed if Russia kept [Oczakow?] and [Akerman?].

**Clear copy.** Hier matin à .. heures arriva un Courier Anglois; il a apporté la derniere resolution pour Sa Mté l'Imperatrice de Russie; La Cour de Londres insiste sur le Status quò le plus stricte, et elle pretend là dessus une reponse cathegorique de l'Imperatrice au bout de dix jours, et au cas que cette Souveraine refuse ces conditions, une flotte Angloise sortira immediatement pour la Baltique. Le Courier attendra ici les instructions du Roi de Prusse pour son Ministre à Petersbourg, et ne partira par consequent que demain. Mr. le Pce. Jabłonowski cependant ayant demandé une audience du Roi à Potzdam pour où Mr. de Hertzberg l'accompagnera, et quelle est fixée pour jeudi après demain, il se pourroit bien que le depart de ce Courier se differat encor pour un ou deux jours, car il est bien à présumer, que le Roi de Prusse aimera mieux s'aboucher avec son Ministre dans cette affaire si importante, que de prendre la resolution et d'agir uniquement dans cet Ultimatum sur des instructions par ecrit. V.Mté daignera donc regarder ce que j'ai mandé dans mon dernier rapport, comme les preliminaires de la resolution de la Cour de Londres, qui d'ailleurs se confirme jusqu'à la circonstance peu importante, que le Courier, dont j'ai fait mention alors, n'a pas été expedié par le Cabinet de Londres, mais par l'Envoyé du Roi de Prusse Mr. le Cte. de Reder. Que Mr. Hertzberg dans cet instant même souhaite, que la mediation ou reconciliation entre les Cours mediatrices et celle de Petersbourg puisse avoir lieu, c'est ce qui est bien fondé; il craint les suites et les devastations, et le financier Prussien calcule en même tems la perte tant en argent qu'en hommes. Si cependant les affaires prenoient telle tournure, que la Pologne n'y fût du tout point impliquée dans cette guerre, et que la Russie fût contrainte d'accepter le status quò, son commerce sur la mer noire, même en depit de la [Prusse?], pourroit beaucoup gagner, car dans ce cas toute gêne cesseroit, à la quelle Elle seroit exposée, si la Russie garderoit [Oczakow?] et [Akerman?].

**Decoded from the cipher.** hier [?384] a·eu°s arriv·un Courier Anglois°; il a apport·la dernier (résolu?)ution pour sa Majesté l'Impératrice de Russe; la cour de Londres insist·sur le [?1374d?] -tus que le plus st°ric·t·et elle préten·loix° une réponse cat·(He?)gori·que de l'Impératrice au [?2236] de [?2851] jour et au cas que [?2038] Souveraine instrui·ces condition, une flo°t·te·Anglois° [?1343] -ira [?75] -ment pour la Bal°·ti·que: le Courier attend·ra ici les instruc·tion·du Roi de Prusse pour son ministre a Pétersbourg et·né parti·ra par conséquent que demain. Mr le Prince jablonowski cependant ayant demande une audience·du Roi a Potzdam° pour ou Mr de [?20] -r·(tz?)berg l'(accomm~)·pag·né·ra et·quelle est·fixe·é pour [?58] après demain, il·se pourroit bien que le départ de ce Courier·se différat·encore pour un° ou deux jour, car·il est bien a présumer, que le Roi de Prusse aim°ra mieux s'ab·ou cher·avec son ministre dans cette affaire si import- [?2100], que de prendre la résolu°ution et d'agir unique°ment dans aurul·ti·ma·tum sur des instruc·tion par écrit·t. Votre Majesté·daigne·ra donc regarde·er ce que j'ai mandé dans mon dernier·ra·port- [?3178] comme les Prince°·s de la résolu°ution de la cour de Londres, qui d'ailleurs·se confirm·jusqu'a la circonstances peu import- [?2100] [?3178] que le Courier, dont j'ai fait mention alors, n'a (Pais?) été expédi·par le Cabinet de Londres, mais par l'envoyé·du Roi de Prusse Mr le commence·de·re der·. que Mr Her·t·Zbe·rg dans cet ins°t·même [?1346], [?1081] la médiaion ou [?1087] -ation entre les cour médiari·ces et celle de Pétersbourg puisse avoir lieu, c'est ce qui est attenti·fonde: il craint·les suite et les [?2822b] [?2006] -tation et le fin ancier Prussienne [?2300] en même temps la [?752] tant en·ge°·qu'en homme°. si cependant cependant les affaire prenoient·tel·le tourn°ur, que la Pologne n'y·fut·du tout point im°·pli·que dans cette [?3362] et que la Russe·ie fut [?2473a] -nt·é d'accep·ter·le [?1374c] -tus que, son [?2421] sur la·mér·noire°, même en (dép~)it de la Prusse, pourroit beaucoup gagné·er, car·dans ce cas tout·ge·né cess°é·roit, a la·quelle elle seroit expos, si la Russe·ie (gar~)·de·roit [?664] et

Groups in this paragraph: 463 word groups: agree 406, differ 25, gap 32 (check 406 + 25 + 32 = 463).

### Paragraph 2 (z373_s255L14 to z373_s255R08)

**English.** Although it was generally said, and Mr Hertzberg also told his friends of it with many particulars, that Henri Brühl had obtained a regiment in garrison at Breslau, the thing nevertheless turns out not to be so. It is now given this turn, as if His Majesty the King of Prussia had intended to give him a regiment but without yet settling which. The truth of it is doubtless that the King had really given it to him, but that marked discontent showed itself on the part of the generals to [whom?] this promotion would have done wrong. The state of health of Count Charles Brühl has not yet improved.

**Clear copy.** Quoiqu'on ait dit generalement, et Mr. Hertzberg en ait aussi fait part à ses amis avec maintes circonstances, que Henri Brühl ait obtenû un Regiment Garnisonant à Breslau, la chose ne se trouve cependant pas telle; mais on lui donne maintenant cette tournure, comme si S.Mté Le Roi de Prusse s'etoit proposé de lui donner un Regiment mais sans le determiner encor; le vrai de cela est sans doute que le Roi le lui avoit reellement donné, mais qu'un mecontentement sensible s'est manifesté de la part des Generaux aux [quels?] cet avancement auroit fait tort. L'état de la santé du Cte. Charles Brühl ne s'est pas encor amelioré.

**Decoded from the cipher.** [?1817] -ie·r- [?373b?]. ¶ quoi qu'on ait dit (générale?)ment et Mr Her·tz- [?2227c] -rg en ait aussi fait part a ses amis avec (maint~)s circonstances, que·h·en·ri- [?2218] -hl·ait obtenu·un régiments garni·son·ant a Breslau°, la chose·né·se trouve cependant·tetel·le, mais on lui donn·maintenant cette tourn°·(très?)·re, comme si sa Majesté le Roi de Prusse s'étoit propos de lui donn·un° régiments mais sans le déterminer° encore; le vrai·(de?) cela est (sans?) doute, que le Roi le lui avoit·re elle·ment donn, mais qu'un mécontentement·z°·s'est manifeste de la part des (généra~)·aux aux qui cet avancment auroit fait [?1500?]. l'(faute?)·de la santdu Comte [?2371a?] les [?2218] -hl, -né s'est Pais encore [?2075] li·oré.

Groups in this paragraph: 147 word groups: agree 119, differ 13, gap 15 (check 119 + 13 + 15 = 147).

### Paragraph 3 (z373_s255R09 to z373_s256L01)

**English.** The speech of Mr [Kicinski?] delivered last September was already a proof of the strength of his soul and of his fidelity without hypocrisy to Your Majesty. My conviction impressed it on me as a model to imitate, and I tried at the time to show him the sentiments of my esteem. It is therefore with lively joy that I look forward to the speech mentioned in the orders of 26 March, in which the same character of courage and firmness was displayed, and which gives hope of the best success of its aim.

**Clear copy.** Le discour de Mr. [Kicinski?] tenu le dernier mois Septembre, étoit déjà une preuve de la force de son ame, et de la fidelité sans hypocrisie pour VMté, ma persuasion me l'imprima comme un modele d'imitation, et je tachai, de Lui temoigner alors les sentimens de Mon estime; c'est donc avec une vive joye, que je vais au devant du discours, dont les ordres du 26. de Mars ont fait mention, où s'est deployé le même caractere de courage et de fermeté, et qui fait esperer le meilleur succès de son bût.

**Decoded from the cipher.** le dis·cour·s de Mr [?216], -tenu·le dernier mois Septembre°, étoit déjà une preuve de la force de son [?2075] et de la fidèle°·(ité?) sans [?38e] cri·si·é pour Votre Majesté: ma (persuad~)sion me·l'imp°ri·ma comme un [?437a?] le d'im° [?142] -tion et je tâché° ai de lui témoigner alors les (sans?) de mon [?3130]: c'est donc avec une [?1624] -ve [?132] que je·va°·au [?2822] -du [?2841], dont les ordre {clear in the cipher: du 26de Mars} ont fait mention, ou s'est de·ployé le même caractère° de cour·age et de [?3238] -te·et qui fait (espér?)er le meilleur succès de son but°"

Groups in this paragraph: 109 word groups: agree 90, differ 4, gap 15 (check 90 + 4 + 15 = 109).

### Opening and closing groups (around the signature; not in the clear body)

**Decoded from the cipher.** [?3078] [?220] [?237] [?2000] [?550] [?1820] Zabloc·k·i- [?3078] Her°- [?557]

Opening: three groups 3078 220 237 stand before the first paragraph mark. Closing: after the last mark (3383) come 2000 550 1820, then 1781 2212 2262 177 40 = Za-blo-c-k-i, then 3078 1350 557. The clear copy ends with the signature "Zabłocki." so the five signature groups are confirmed. The others are rows N, absent, or 1350 (Her-, T, which the key itself has as N in most closings): not read. The scorer did not cut this closing (its rule looks for stop 3381; this despatch ends on 3383), so these 14 groups are in the scorer's denominator and are set aside here by a hand list (`CLOSING`, `PREAMBLE` in `zr_text.py`).

## 5. Remaining gaps, each with its reason

Every group that is not AGREE, in order (42 differ + 62 gap + 14 closing = 118). Reason = the subclass, plus a note where one was added by hand. "Slot" is the clear text between the matched groups on either side; a slot shared by several groups is repeated.

| # | line.pos | group | key gives | class | reason | clear copy at this place | note |
|---|---|---|---|---|---|---|---|
| 1 | s221R01.1 | 3078 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 2 | s221R01.2 | 220 | none | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 3 | s221R01.3 | 237 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 6 | s221R01.6 | 384 | none | gap | G1 code not in key | matin |  |
| 20 | s221R02.4 | 1156? | résolu-/T | gap | G3 doubtful digit; value as read fits as a variant | e resol |  |
| 25 | s221R02.9 | 327 | Majesté/S | differ | D1 clear copy abbreviates the same word | Mté |  |
| 29 | s221R02.13 | 1222 | Russe/S | differ | D2 same word, other spelling or ending | Russie |  |
| 38 | s221R03.5 | ^1374\_d? | none | gap | G4 doubtful digit and no key value for the digits as read | Sta |  |
| 41 | s221R03.8 | ^1023 | que/P | differ | D4 key value does not fit the clear text | quò |  |
| 51 | s221R04.1 | 277 | loix/T | differ | D4 key value does not fit the clear text | d là dessus |  |
| 57 | s221R04.7 | 3? | He-/S | gap | G3 doubtful digit; value as read fits the clear text | he |  |
| 64 | s221R04.14 | 2236 | none | gap | G1 code not in key | bout |  |
| 66 | s221R04.16 | 2851 | ?/N | gap | G2 key row N (seen in training, no value) | dix |  |
| 72 | s221R05.6 | 2038 | none | gap | G1 code not in key | cette |  |
| 74 | s221R05.8 | 114 | instrui-/S | differ | D4 key value does not fit the clear text | refuse |  |
| 83 | s221R06.3 | 1343 | none | gap | G1 code not in key | e sort |  |
| 86 | s221R06.6 | 75 | none | gap | G1 code not in key | immediate |  |
| 123 | s221R08.11 | 853 | Prince/S | differ | D1 clear copy abbreviates the same word | Pce |  |
| 141 | s221R09.14 | 20 | ?/N | gap | G2 key row N (seen in training, no value) | He |  |
| 143 | s221R10.1 | 15?50 | -tz-/P | gap | G3 doubtful digit; value as read fits the clear text | tz |  |
| 147 | s221R10.5 | 2024\_b | none (bare 2024=accommod-/T; rule: accomm-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | 'accom |  |
| 159 | s221R11.3 | 58 | ?/N | gap | G2 key row N (seen in training, no value) | jeudi |  |
| 177 | s221R12.6 | 3065 | encore/S | differ | D2 same word, other spelling or ending | encor |  |
| 211 | s221R14.12 | 2100 | none | gap | G1 code not in key | ante |  |
| 219 | s221R15.6 | 1551 | -u-/S | differ | D5 no clear text at this place | (none) |  |
| 228 | s221R16.1 | ^2137 | aur-/P | differ | D4 key value does not fit the clear text | cet |  |
| 244 | s221R17.2 | 1706 | Votre_Majesté/S | differ | D4 key value does not fit the clear text | é |  |
| 249 | s221R17.7 | 3017 | -er/S | differ | D4 key value does not fit the clear text | r |  |
| 259 | s221R18.3 | 3178 | ?/N | gap | G2 key row N (seen in training, no value) | (none) |  |
| 262 | s221R18.6 | 833 | Prince/T | differ | D4 key value does not fit the clear text | preliminaire |  |
| 266 | s221R18.10 | 1551 | -u-/S | differ | D5 no clear text at this place | (none) |  |
| 281 | s221R19.11 | 2405 | circonstances/S | differ | D2 same word, other spelling or ending | circonstance |  |
| 284 | s221R19.14 | 2100 | none | gap | G1 code not in key | ante [2 groups] |  |
| 285 | s221R20.1 | 3178 | ?/N | gap | G2 key row N (seen in training, no value) | ante [2 groups] |  |
| 298 | s221R20.14 | 711? | Pais/S | gap | G3 doubtful digit; value as read does not fit the clear text | s |  |
| 317 | s221R22.5 | 2420 | commence-/S | differ | D4 key value does not fit the clear text | Cte |  |
| 321 | s221R22.9 | 3181 | ./P | differ | D5 no clear text at this place | (none) | hand: a stop (key value ".", P). 3181 is not in the scorer's stop list, so it is counted as a word group |
| 336 | s222L01.11 | 1346 | ?/N | gap | G2 key row N (seen in training, no value) | souhaite, que [2 groups] |  |
| 338 | s222L01.13 | 1081 | none | gap | G1 code not in key | souhaite, que [2 groups] |  |
| 343 | s222L02.3 | 1087 | none | gap | G1 code not in key | reconcili |  |
| 363 | s222L03.7 | 2131 | attenti-/P | differ | D4 key value does not fit the clear text | bien |  |
| 373 | s222L04.1 | 2822\_b | none | gap | G6 lettered code not in key; bare code not valued either | devas [2 groups] |  |
| 374 | s222L04.2 | 2006 | none | gap | G1 code not in key | devas [2 groups] |  |
| 383 | s222L04.11 | 880 | Prussienne/P | differ | D2 same word, other spelling or ending | Prussien calcule [2 groups] |  |
| 384 | s222L04.12 | 2300 | ?/N | gap | G2 key row N (seen in training, no value) | Prussien calcule [2 groups] |  |
| 387 | s222L04.15 | 1466 | temps/S | differ | D2 same word, other spelling or ending | tems |  |
| 389 | s222L05.1 | 752 | none | gap | G1 code not in key | perte |  |
| 398 | s222L05.10 | 2327 | cependant/S | differ | D2 same word, other spelling or ending | (none) |  |
| 425 | s222L07.4 | 3362 | none | gap | G1 code not in key | guerre |  |
| 429 | s222L07.8 | 1222 | Russe/S | differ | D2 same word, other spelling or ending | Russ |  |
| 432 | s222L07.11 | 2473\_a | none | gap | G6 lettered code not in key; bare code not valued either | contrai |  |
| 440 | s222L08.3 | 1374\_c | ?/N | gap | G2 key row N (seen in training, no value) | sta |  |
| 443 | s222L08.6 | 1023 | que/P | differ | D4 key value does not fit the clear text | quò |  |
| 446 | s222L08.9 | 2421 | none | gap | G1 code not in key | commerce |  |
| 454 | s222L09.1 | 2783\_c | none (bare 2783=départ/S; rule: dép-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | dep |  |
| 457 | s222L09.4 | 878 | Prusse/S | differ | D3 fits the clear text (scorer left it unmatched) | [Prusse?] |  |
| 463 | s222L09.10 | 3017 | -er/S | differ | D4 key value does not fit the clear text | r |  |
| 486 | s222L11.3 | 1222 | Russe/S | differ | D2 same word, other spelling or ending | Russ |  |
| 488 | s222L11.5 | 3337\_b | none (bare 3337=garni-/P; rule: gar-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | gar |  |
| 491 | s222L11.8 | 664 | none | gap | G1 code not in key | [Oczakow?] |  |
| 493 | s222L11.10 | 1817 | none | gap | G1 code not in key | [Akerman?] [4 groups] |  |
| 494 | s222L11.11 | 45 | -ie/S | differ | D3 fits the clear text (scorer left it unmatched) | [Akerman?] [4 groups] | hand: the clear transcriber gives Akerman or Akierman; the cipher spells [?1817] + ie + r + [?373b?] |
| 495 | s222L11.12 | 1054 | -r-/P | differ | D3 fits the clear text (scorer left it unmatched) | [Akerman?] [4 groups] |  |
| 496 | s222L11.13 | 373?\_b | none | gap | G4 doubtful digit and no key value for the digits as read | [Akerman?] [4 groups] |  |
| 503 | s222L12.4 | 33?38 | générale-/P | gap | G3 doubtful digit; value as read fits the clear text | generale |  |
| 510 | s222L12.11 | 2227\_c | none | gap | G6 lettered code not in key; bare code not valued either | be |  |
| 523 | s222L13.9 | 360\_b | none (bare 360=mainten-/S; rule: maint-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule fits the clear text | mainte |  |
| 531 | s222L14.1 | 2218 | none | gap | G1 code not in key | Brü |  |
| 538 | s222L14.8 | 1118 | régiments/P | differ | D2 same word, other spelling or ending | Regiment |  |
| 551 | s222L15.5 | 1440 | -te-/S | differ | D4 key value does not fit the clear text | pas |  |
| 564 | s222L16.1 | 1351? | très/T | gap | G3 doubtful digit; value as read does not fit the clear text | u |  |
| 569 | s222L16.6 | 1233 | sa/S | differ | D4 key value does not fit the clear text | S.Mté [2 groups] |  |
| 570 | s222L16.7 | 327 | Majesté/S | differ | D1 clear copy abbreviates the same word | S.Mté [2 groups] |  |
| 582 | s222L17.3 | 1118 | régiments/P | differ | D2 same word, other spelling or ending | Regiment |  |
| 587 | s222L17.8 | 3065 | encore/S | differ | D2 same word, other spelling or ending | encor |  |
| 591 | s222L17.12 | 273?4 | de/S | gap | G3 doubtful digit; value as read fits the clear text | de |  |
| 594 | s222L17.15 | 1250? | sans/S | gap | G3 doubtful digit; value as read fits the clear text | sans |  |
| 613 | s222L19.4 | 1278 | -z-/T | differ | D4 key value does not fit the clear text | sensible |  |
| 619 | s222L19.10 | 3338\_b | none (bare 3338=générale-/P; rule: généra-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | Gener |  |
| 622 | s222L19.13 | 1022 | qui/S | differ | D3 fits the clear text (scorer left it unmatched) | [quels?] | hand: the clear copy first had "qui" and was corrected to "aux quels" (clear note on R07); the cipher carries the first wording |
| 629 | s222L20.6 | 1500? | none | gap | G4 doubtful digit and no key value for the digits as read | tort |  |
| 632 | s222L20.9 | 3233? | faute-/T | gap | G3 doubtful digit; value as read does not fit the clear text | 'état |  |
| 636 | s222L20.13 | 2428 | Comte/S | differ | D1 clear copy abbreviates the same word | Cte. Char [2 groups] |  |
| 637 | s222L20.14 | 2371\_a? | none | gap | G4 doubtful digit and no key value for the digits as read | Cte. Char [2 groups] |  |
| 639 | s222L21.1 | 2218 | none | gap | G1 code not in key | Brü |  |
| 645 | s222L21.7 | 711 | Pais/S | differ | D2 same word, other spelling or ending | pas encor ame [3 groups] |  |
| 646 | s222L21.8 | 3063 | encore/S | differ | D2 same word, other spelling or ending | pas encor ame [3 groups] |  |
| 647 | s222L21.9 | 2075 | none | gap | G1 code not in key | pas encor ame [3 groups] |  |
| 656 | s222L22.2 | 1230 | -s/S | differ | D5 no clear text at this place | (none) |  |
| 659 | s222L22.5 | 216 | none | gap | G1 code not in key | [Kicinski?] |  |
| 676 | s222L23.7 | 2075 | none | gap | G1 code not in key | ame |  |
| 679 | s222L23.10 | 3242 | fidèle/T | differ | D2 same word, other spelling or ending | fidelité [2 groups] |  |
| 680 | s222L23.11 | 143? | -ité/P | gap | G3 doubtful digit; value as read fits the clear text | fidelité [2 groups] |  |
| 682 | s222L23.13 | 38\_e | none (bare 38=jeudi/T; rule: n/a) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | hypo |  |
| 687 | s222L24.3 | 1706 | Votre_Majesté/S | differ | D1 clear copy abbreviates the same word | VMté |  |
| 690 | s222L24.6 | 760\_a | none (bare 760=persuadé/T; rule: persuad-) | gap | G5 lettered code not in key; bare code has a value; under-letter rule not confirmed | persua |  |
| 699 | s222L24.15 | 437\_a? | none | gap | G4 doubtful digit and no key value for the digits as read | mode |  |
| 703 | s222R01.4 | 142 | none | gap | G1 code not in key | ita |  |
| 707 | s222R01.8 | 1460 | tâché/T | differ | D2 same word, other spelling or ending | tach |  |
| 715 | s222R01.16 | 1250? | sans/S | gap | G3 doubtful digit; value as read does not fit the clear text | sentimens |  |
| 718 | s222R01.19 | 3130 | none | gap | G1 code not in key | estime |  |
| 724 | s222R02.6 | 1624 | none | gap | G1 code not in key | vi |  |
| 726 | s222R02.8 | 132 | none | gap | G1 code not in key | joye |  |
| 731 | s222R02.13 | 2822 | none | gap | G1 code not in key | devant |  |
| 733 | s222R02.15 | 2841 | none | gap | G1 code not in key | discours |  |
| 755 | s222R04.3 | 3238 | none | gap | G1 code not in key | ferme |  |
| 760 | s222R04.8 | 3123? | espér-/S | gap | G3 doubtful digit; value as read fits the clear text | esper |  |
| 769 | s222R05.1 | 2000 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 770 | s222R05.2 | 550 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 771 | s222R05.3 | 1820 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 772 | s222R05.4 | 1781 | Za-/P | tail | T1 closing: signature group | (closing) |  |
| 773 | s222R05.5 | 2212 | -blo-/P | tail | T1 closing: signature group | (closing) |  |
| 774 | s222R05.6 | 2262 | -c/S | tail | T1 closing: signature group | (closing) |  |
| 775 | s222R05.7 | 177 | -k/P | tail | T1 closing: signature group | (closing) |  |
| 776 | s222R05.8 | 40 | -i-/S | tail | T1 closing: signature group | (closing) |  |
| 777 | s222R05.9 | 3078 | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |
| 778 | s222R05.10 | 1350 | Her-/T | tail | T3 closing or opening: valued group, no clear counterpart | (closing) |  |
| 779 | s222R05.11 | 557. | ?/N | tail | T2 closing or opening: group with no usable value | (closing) |  |

### By reason

| reason | groups |
|---|---|
| code not in key | 30 |
| same word, clear copy abbreviates or spells or inflects differently | 24 |
| doubtful reading of a digit | 17 |
| opening and closing groups (signature and groups of no known value) | 14 |
| key value does not fit the clear copy (key, transcription or copyist: not decided) | 14 |
| code in key with no value (N) | 8 |
| lettered code not in key (bare code valued) | 7 |
| no clear text at this place (clear-copy omission or surplus group) | 4 |
| total | 118 (= 118 not-agree groups) |

- Largest unread words (code not in key, row N, or digit doubtful): matin (384), bout (2236), dix (2851, row N), cette (2038), sortira (1343), immédiatement (75), jeudi (58, row N), importante (2100, twice), souhaite (1346, row N), reconciliation (1087), devastations (2822b 2006), calcule (2300, row N), perte (752), guerre (3362), contrainte (2473a), commerce (2421), Brühl (2218, twice), tort (1500?), Charles (2371a?), amélioré (2075), ame (2075), Kiciński (216), hypocrisie (38e), modele (437a?), estime (3130), vive joye (1624 132), devant (2822), discours (2841), fermeté (3238).
- Clear-copy doubts settled or narrowed by the cipher: "en depit de la [Prusse?]" is 878 Prusse (S), so Prusse, not Russie; "[Oczakow?]" is one group, 664, not in the key (O block, proposed); "[Akerman?]" is [?1817]-ie-r-[?373b?], which supports the alternative Akierman; "aux [quels?]" is 1022 qui, the clear copy's first wording before its correction; "Mr. [Kicinski?]" is 216, the same group that stands for Kiciński in No 108.
- Underlining: the straight underline on the cipher groups at s221R03 (sur le Status quò le plus stricte) and s221R15-16 (dans cet Ultimatum) matches the underlining of the same words in the clear copy. Here the underline is emphasis, not a modifier of the group.
- Words written in clear on the cipher page: "du 26de Mars" (s222R03); the clear copy has "du 26. de Mars".
- Date check: 5 April 1791 was a Tuesday, so "jeudi après demain" is consistent with the date.

## What was not done

- No image was opened: the 17 doubtful groups were not re-read.
- The three opening and five closing groups without a value, and 1350 in the closing, were not read.

