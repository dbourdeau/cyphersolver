# 0901: Monterrey's memorandum in French for the Prince of Orange, probably accompanying his letter of 1 September 1674 (f. 291r-v, images 294 R, 295 L): reading with key v3

Reader: the lead agent of the follow-up (Claude Opus 5.5, AI agent), 6 Dec 2026. Input: `decryption/0901.txt` (key v3 = `key.tsv`, applied unchanged by `scripts/decode.py` to the settled transcription `transcription/0901_cipher_settled.tsv`) and the per-line code view made by `scripts/decode_lines_0901.py`. The reader had seen the clear letter of 1 Sep on f. 289r (image 292 R, `transcription/raw/0901_clear_f289_RC.tsv`) before writing this reading; where it guided a reading, the bracket says so. Key v3 was built from Spanish letters and was not changed for this text.

The cipher is in French. Monterrey enciphered a memorandum in French with the Spanish nomenclator, so many key v3 values are Spanish words or Spanish spellings used inside French: `principe`, `senor`, `regimiento`, `tercio`, `relacion`, `enemigo`, `conde`, `marques`, `sumagestad`, `bruselas`, `aplaza`, `hazer`, `executa`. They are kept as decoded and count as plain words where they fit the sense (the French equivalent is given in the translation). Spelling is as decoded: `x` for French j (`xalousie`), `y` for i, `u` for v.

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 1214 | 1155 | 12 | 43 | 0 | 4 | 309 | 125 | 29 |

Counted by `reading/W3/count_words.py` (rule of the other readings: a word with an attached bracket is a departure; each `[?: ...]` is one unread stretch). There are no reader disputes in the decode because the decode runs on one settled transcription (three blind readers, settled on the image; see `transcription/settling/0901_decisions_H.tsv`).

Conventions as in `0509_reading.md`: plain words = groups with key v3 values unchanged that fit; «word»[...] = word with a departure (`emend` a key value that does not fit replaced; `supplied` a value for a code not in key v3 or a missing letter); `[?: ...]` = unread.

Values supplied repeatedly for codes not in key v3 (each use is a departure): `~43` = il (6 places; fits every one), `40` = lu (3; `~40` is lu in key v3), `~f` = ma (2; `f` is ma), `38` = li (3), `109` = artillerie (2), `75` = et (9; inferred from the sense only), `~48` = a person's name or title, the bearer of the memorandum (6; unread). Key v3 values emended repeatedly: `76` tr → et (16 places; key v3 has `76` from a single training instance), `g` a → me or i (key v3's own training alternatives for g include me and i), `99` co → fo (a training alternative of 99), `~x` te → as (a training alternative), `f` ma → pa or ti (ti is a training alternative), `~11` tu → cha.

## Text

**294R l1** «Memoire»[emend: g a→me, g a→i] de ce que «monsieur»[emend: ~t to→mo] le [?: ~48, not in key] «informera»[emend: 99 co→fo; "me" supplied] «monsieur»[supplied: "mo"; "n" here, "sieur" on l2]

**294R l2** le principe «dorange»[200 "doscient" dropped as not fitting] de la «part»[emend: f ma→pa, 65 k→r] de [?: ~96, not in key; probably Monterrey's title]

**294R l3** a monsieur le [?: ~48] «informera»[emend: 99 co→fo, g a→me; a stray u = t follows] le senor principe dorange

**294R l4** que le monde [?: 37 68 "ye s"] les prouisions de bouche

**294R l5** les «chariots»[emend: ~11 tu→cha] «et»[supplied: 75] pionniers dont xay «fait»[emend: g a→i]

**294R l6** «de liurer»[supplied: 38 = li] les relacions seront prestes pour le temps

**294R l7** prefige auquel «effect»[emend: 97 que→fe; "le" read "e"] xay «fait»[emend: g a→i]

**294R l8** venir un regimiento [?: c 198 13 55 "d ... rie", perhaps "d'infanterie"] du «pays»[emend: f ma→pa, ~z os→ys (a training alternative)] de gueldres

**294R l9** en «Brabant»[supplied: "ba"] «comme»[emend: g a→me] aussi un «bataillon»[emend: g a→o] de [?: ~31 ~x 67 "na te r"]

**294R l10** «et»[supplied: 75] un autre «dartoys»[emend: ~z os→ys] «a»[supplied: 75] ypre pour «emmener»[emend: f ma→me]

**294R l11** le regimiento du marques de bournonuilla «par dessus»[emend: f ma→pa] le tercio

**294R l12** duque de haure qui est de deux «bataillons»[supplied: ~43 = il] qui en

**294R l13** est desxa [?: 19 67 f "so r ma", perhaps "formé"] allant de plus «fait»[emend: g a→i] leuer

**294R l14** des pionniers tant «en»[emend: 77 y→en] «Artois»[spelled "ar t ha os"] que en [?: 36 70 y u ~61 "la u es t" + code not in key]

**294R l15** afin de donner autant plus de

**294R l16** xalousie aux enemigos «et»[supplied: 75] «comme»[emend: g a→me] le conde de «monterrey»[400 not in key, dropped]

**294R l17** «a»[a stray u = t follows] «remarque»[870 not in key, dropped] par les relacions des [?: x ~37 x 75 59 70 f 56 "les ... ou mals"]

**294R l18** [?: 87 ~72 48 19 58 u "de pe qui so n t"] sur les batteux

**294R l19** de monsieur le principe dorange «il»[supplied: ~43] y a «faute»[emend: 96 fa, 58 n, f ma, ~x te read "faute"; uncertain] de

**294R l20** [?: 24 67 13 51 70 71 ~a 67 31 ~15 12 x "uorriaux har... res", not in key in part] «et»[supplied: 75] [?: u 11 ~g x "t ra ta s"] tant pour

**294R l21** des cheuaux «limoniers»[supplied: 38 = li] quatres pour

**294R l22** «mener»[emend: f ma→me] «et»[emend: 76 tr→et] «conduire»[emend: g a→i] «lartillerie»[supplied: 109 = artillerie] «il»[supplied: ~43] sera «a propos»[emend: 19 so→ro]

**294R l23** que «le»[emend: 37 ye→le, a training alternative] [?: ~48] «sinformera»[emend: 99 co→fo, g a→me] du dit senor principe dorange quel «nombre»[supplied: "l" of quel and the line break]

**294R l24** de cheuaux on pourra «avoir»[emend: u t, ~g ta dropped] de ceux

**294R l25** qui ont conduit ses pontons «et»[supplied: 75] qui ont [?: 460, not in key] «perdu»[emend: ~m pe + 67 r on l26]

**294R l26** leur bagage pour quil importe de conduire

**294R l27** de la grosse «artillerie»[supplied: 109] le «plus»[emend: 90 du→lu] que hazer se peut

**294R l28** «dautant»[emend: g a→au] plus que le dit senor principe en a «quantite»[emend: f ma→ti]

**294R l29** sur ses «bateaux»[emend: ~71 na→x; the readers disagreed on the strike, see Transcription doubts] «et»[emend: 76 tr→et] pour que lon «sache»[emend: 91 ca, ~12 che read "sache"]

**294R l30** precisement si les esclusses «et»[emend: 76 tr→et] la riuiere

**295L l1** «de Dendre»[emend: ~x te→de; "de te n re" = "Dendre"] peuuent porter batteaux «auxquels»[supplied: "au"; the second x read as part of the word]

**295L l2** le conde de monterrey «a envoye»[stray u = t after a] don francis

**295L l3** co de Zauelda a «Terremonde»[emend: ~t to→mo] pour «le scauoir»[emend: g a→i]

**295L l4** precisement car «asseurement»[emend: ~x te→as] on «pourroit»[emend: g a→oi] y ce

**295L l5** cas transporter «en»[c^ not in key; supplied] un temps «beaucoup»[supplied: last group illegible]

**295L l6** de prouisions «et»[emend: 76 tr→et] «comme»[emend: g a→me] le conde de «monterrey»[emend: 11 ra→rey]

**295L l7** «a»[stray u = t] «fait»[emend: g a→i] «faire»[emend: g a→i] toutes «les»[emend: 37 ye→le] «preuentions»[emend: f ma→ti] [?: lost group at the gutter]

**295L l8** «Gand»[emend: ~21 ga] Terremonde «et»[emend: 76 tr→et] bruselas «il»[supplied: ~43] conuiendra que le

**295L l9** dit senor principe dispose a «ladvenant»[emend: 51 a, c d read "a l'ad"] la marcha des

**295L l10** conuoys «et»[emend: 76 tr→et] fasse dire au conde de monterrey «comme»[emend: g a→me]

**295L l11** «il»[supplied: ~43] pretend en user «et»[emend: 76 tr→et] «luy»[supplied: 40 = lu] «faire»[emend: g a→i] souuenir

**295L l12** denuoyer «celuy»[supplied: 40 = lu] qui a soing de son «hospital»[emend: ~a ha→ho, g a→ta]

**295L l13** pour «concerter»[emend: 97 que→ce] auec «celuy»[supplied: 40 = lu] de

**295L l14** sumagestad «et»[emend: 76 tr→et] «le»[emend: 37 ye→le] [?: ~48] peut «asseurer»[emend: ~x te→as] le dit senor principe que le

**295L l15** conde de monterrey a «fait»[emend: g a→i] rendre «tous»[emend: ~86 la read "us"] les deuoirs

**295L l16** possibles pour que rien ne «manque»[supplied: ~f = ma] de «tout»[emend: ~x te→to]

**295L l17** ce quil a promis «et»[emend: 76 tr→et] [?: 49, not in key] y quils «sasseure»[emend: ~x te→as]

**295L l18** que le edearschot fasse rendre des deuoirs pour [?: lost group]

**295L l19** «connoistre»[emend: a = g read n] «le cours»[emend: 37 ye→le; "co r t" read "cours"] «et»[supplied: 75] le [?: 99 g 52 "co a b"] le de la aplaza

**295L l20** dont «il»[supplied: 260] est «question»[emend: f ma→ti] «et»[emend: 76 tr→et] pour «scauoir»[supplied: ~g^ not in key] «presentement»[supplied: "nt"]

**295L l21** le monde [?: 98 56 r 51 u "fi l y a t"] «et»[emend: 76 tr→et] «estre encore»[emend: ~g ta read "e"; "y es t re im co r ta" read "estre encore"] «tousiours»[emend: ~11 tu→tou]

**295L l22** [?: ~x "te"] «il»[supplied: ~43] «ny a»[emend: ~33 ni] [?: f x 87 ~11 58 ~22 "mas de tunge"] «et»[emend: 76 tr→et] le [?: ~48] ne «cessera»[emend: ~46 qua→ce]

**295L l23** «pas»[emend: f ma→pa] pourtant de luy «mander»[supplied: ~f = ma] quil [?: lost group]

**295L l24** se rendre «actuellement»[emend: ~g ta→ac] toutes les deuoirs

**295L l25** «pour»[emend: 70 u 67 r after an x read "pour" with the line end] en «informer»[emend: 99 co→fo, g a→me] le [?: ~48] «et»[emend: 76 tr→et] en donner [?: 94 57 64 "co m ai"]

**295L l26** au conde de monterrey «et»[emend: 76 tr→et] au dit senor principe [?: 860 "lige"] «et»[emend: 76 tr→et] pour

**295L l27** que rien ne manque a «lexecution»[executa + null 9 + on] [?: ~96] a «fait»[emend: g a→i] [?: 87 ~11 x ~12 67 "de tus cher", perhaps "despescher"]

**295L l28** «les»[emend: 37 ye→le] «liurances»[supplied: 38 = li] «et»[emend: 76 tr→et] «ioindre»[emend: ~19 io + im + c d + re] de largent pour

**295L l29** payer toute «larmee»[supplied: 103 not in key = "ar"; "e e" read "mée"]

## Where the cipher breaks down
It does not break down: the decode runs as French from the first line to the last. What stays unread is a name (`~48`, six times, the person who carries the memorandum to the Prince of Orange), Monterrey's title or name (`~96`, twice), a stretch on 294R l17-20 (the intelligence about the French and the boats) and short groups at the gutter of 295L.

## Check against the clear letter of the same day (f. 289r)
Monterrey's clear Spanish letter of "primero de Septiembre 674" (f. 289r, image 292 R; one reader, RC, 3 Dec 2026) asks Villahermosa to have the Prince of Orange told the same things, in the same order: flour has been made at Ghent, Dendermonde ("Tenramunda") and Brussels; the carts and pioneers ("carros y gastadores") are arriving; the Prince should send the man who looks after his hospital to confer with the King's; all will be ready "para el tiempo señalado"; Don Francisco "Al..da" has sent a memorandum showing the barges can go up the Dendre; Monterrey asks how the Prince means to arrange the march of the convoys, so as to govern himself "al avenante". The cipher has each of these (prefige / temps; Gand, Terremonde et Bruselas; hospital, concerter avec celuy de Sa Majesté; Zauelda, Dendre; la marcha des conuoys; a ladvenant). The clear letter also carries, on its verso (image 293 L), the French memorandum about the Dendre's depth that it cites. This is a check of sense, made after the decode with the reader knowing the clear letter; it is not an alignment and not a test.

## English summary
See `translation/0901.md`.
