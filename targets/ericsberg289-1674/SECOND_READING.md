# Second reading of the period glosses (22 Dec 2026)

Prepared by a model (Claude Opus 5.6), not reviewed by any person.

## What the second reader saw

The second reader **saw the cipher numbers**: they are on the images, next to the glosses. It did **not** see the number table or the corrected list (`glosses_corrected.tsv`) before its own list was frozen (SHA-256 in `glosses_second_reading.sha256`). It did read two glosses quoted in a project hand-off note used to locate the images ("Klara", "Reputation"), and its instructions mentioned an army in Brandenburg. For unclear glosses (for example recuperera, wenskapen, lefwa, skynda) repeated numbers and the sense of the sentence helped. It is therefore neither a reading of the pen strokes alone nor a validation of the number table. Both readers are Claude agents; images 1200 px wide.

## Agreement with `glosses_corrected.tsv`

Word by word over 389 positions (the 3 unexplained signs of the reference set aside): 302 identical (case ignored) and 40 identical up to period spelling conventions (doubled letters, a/å/ä, i/y, t/th and the like), so **342 of 389 = 87.9%**. This is agreement between two model readings, not accuracy.

The 47 other rows, sorted by hand: 12 rows of word division (catchwords, Chur|Brandeburg, Keyserlig|Hofwet, the single letters a, k), 20 of spelling of the same word, 9 of ending or form, 6 rows of really different words (5 places).

## The five places with different words, not settled

| Image, line | Second reading | Reference | Seen after the freeze, not applied |
|---|---|---|---|
| 112, l. 3 | måge (?) | måste ? | 222 also stands for "st" in hastige (image 132): favours måste |
| 129, l. 15 | någ (?) | nåt ? | 294 = t elsewhere: favours nåt |
| 130, l. 22 | warme (?) | wåår ? | the gloss looks like "warme", the numbers give wåår (spring) |
| 131, l. 2 | först (?) | absent | word squeezed beside a struck word |
| 131, l. 19 | fahrewägarna (?) | wåre ? wägnar ? | the numbers give "ware wegnar" (on our account) |

Forms: 109 Franckrijk/Franckrijke; 112 wilka/hwilke, oangenembt/oangenehm; 123 Franckrijch/Franckrijke; 126 Keysar/Keysaren, wåra/wår; 129 consilierna/consilier, mächtat/mächtas; 130 Franckerijket/Franckerijke.

## All 47 rows left open

| Image | Second reading | `glosses_corrected.tsv` | Kind |
|---|---|---|---|
| 109 | Chur | - | second-only |
| 109 | Brandeburg | Churbrandenburg | DIFFERENT |
| 109 | Franckrijk | Franckrijke? | DIFFERENT |
| 111 | farlige | fahrlige? | DIFFERENT |
| 111 | - | i | reference-only |
| 112 | i | - | second-only |
| 112 | måge | måste? | DIFFERENT |
| 112 | wilka | hwilke? | DIFFERENT |
| 112 | Keyserlig Hofwet | Keyserlige? | DIFFERENT |
| 112 | - | hoffwet | reference-only |
| 112 | oangenembt | oangenehm? | DIFFERENT |
| 123 | länger | längre | DIFFERENT |
| 123 | Franckrijch | Franckrijke? | DIFFERENT |
| 123 | förplichtad | förplichtat? | DIFFERENT |
| 123 | wända | wenda? | DIFFERENT |
| 123 | - | Konungen i Dannemarck | reference-only |
| 126 | Konungen i Dannemarck | - | second-only |
| 126 | Neutralitaten | Neutraliteten | DIFFERENT |
| 126 | Keysar | Keysaren | DIFFERENT |
| 126 | Brandeburg | Brandenburg | DIFFERENT |
| 126 | ligver | liguer | DIFFERENT |
| 126 | derefter | däreffter | DIFFERENT |
| 126 | a | - | second-only |
| 126 | k | - | second-only |
| 126 | wåra | wår? | DIFFERENT |
| 129 | - | [we]le | reference-only |
| 129 | consilierna | consilier? | DIFFERENT |
| 129 | någ | nåt? | DIFFERENT |
| 129 | reckning | räkning | DIFFERENT |
| 129 | lefwa | leffwa? | DIFFERENT |
| 129 | Rijkzstendernas | Rijksständernas | DIFFERENT |
| 129 | bekåstnat | bekostnat | DIFFERENT |
| 129 | mächtat | mächtas? | DIFFERENT |
| 130 | Franckerijket | Franckerijke? | DIFFERENT |
| 130 | warme | wåår? | DIFFERENT |
| 130 | Hollandernes | Hålländernes? | DIFFERENT |
| 131 | - | [dhe]res | reference-only |
| 131 | först | - | second-only |
| 131 | farlige | fahrlige? | DIFFERENT |
| 131 | avantager | auantager | DIFFERENT |
| 131 | allereeda | allreda? | DIFFERENT |
| 131 | resolvera | resoluera | DIFFERENT |
| 131 | Churbrandeb: | Churbrandenburg | DIFFERENT |
| 131 | - | wåre? | reference-only |
| 131 | fahrewägarna | wägnar? | DIFFERENT |
| 132 | säkierste | säkerste | DIFFERENT |
| 135 | Churbrandeburg | Churbrandenburg | DIFFERENT |

Columns of `glosses_second_reading.tsv`, kept byte for byte as frozen (French headers): id, image, ligne = line, rang = position, glose = gloss, etat = state (`lu` read, `douteux` doubtful).
