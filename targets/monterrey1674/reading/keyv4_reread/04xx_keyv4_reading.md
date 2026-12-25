# 04xx: Monterrey to Villahermosa, Brussels, April 1674 (folio 336v-337, images 340R, 341L), probably 27 April: reading with key v4

Reader W4 (Claude Opus 5.5, AI agent), 20 Dec 2026. Input: `helper/w4/04xx_keyv4_decode.txt`, made by `scripts/decode.py` with `verification/key_v4.tsv` (frozen 20 Dec 2026; passed held-out test H5, 0.8464) applied unchanged to the same blind transcriptions as `decryption/04xx.txt` (bare_R2 + bare_R5: `transcription/raw/0427_340R_R2.tsv`, `04xx_340R_R5.tsv`). Started from the key v3 reading `reading/04xx_reading.md` (W3b, 3 Dec 2026) and changed only what key v4 changes; every other word, bracket and note is the key v3 reader's. The codes whose value differs between key v3 and key v4 were found by aligning the two decodes group for group (`helper/w4/diffdec.py`). No image opened for this re-reading; no period decipherment used.

These key v4 values fit nowhere in this letter and are not used: 4 "i" and 153 "ince"; ~96 "so" occurs only in a disputed group, where reader b's "la" is chosen. Each such word is marked `emend`, with the key v3 value kept.

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 319 | 271 | 11 | 6 | 28 | 3 | 97 | 27 | 9 |

Group counts are from the key v4 decode header. Word counts are from `reading/W3/count_words.py` run on this file; on the key v3 reading the same script gives 99 / 24 / 9.

Changes from the key v3 reading: plain to departure: quatro (340R l14; code 4 is "i" in key v4), principe twice (340R l15, 341L l4; 153 = "ince"). Unread to plain: calidad (341L l7; code 38 is now "li": "ca li da d"; the unread stretch keeps "e na"). Spelling as decoded: inperial for imperial (340R l19; code 28 is now "in"; the spelling "inperial" is of the period and the same writer has "enplearse" in 0505). Departure with a changed note: la (340R l16; reader a's ~96 is now "so", still no word). Decode: 271 decoded (+1, code 38), 6 not in key (-1).

## Text

{clear, 340R l1-12: Muy gustoso me dexa haver visto por sus cartas de V.E. de 24 y 26 del corriente ... El Rey xptmo con la noticia de la marcha del Duque de Lorena marchó el dia 19 al Condado de Borgoña ... pues ya corre por asentado estar sitiado Besanzon:}

**340R l13** anoche

**340R l14** «despache»[disp: chose a (~x^, not in key, read as x^ = s; b ~x te)] por «quatro»[emend: key v4 gives 4 = "i" (key v3 quatro); "por i partes" does not read; key v3 value kept] partes «diferentes»[emend: 97 que→fe; key v3 gives 97 "que", but "fe" is its value in key v2 and the only one that makes the word]

**340R l15** al duque dandole priesa «y»[disp: chose a (r y; b y es)] al «principe»[emend: key v4 gives 153 = "ince" (from French "prince"); "ince" makes no Spanish word here; key v3 value principe kept] [?: ~82, "n" in key v3; no word; perhaps a name] de la

**340R l16** «merced»[emend: ta→me, ~g read "me" 8 times in key v2] que sumagestad «le»[disp: chose a (~37 le; b ~33 ni)] ha hecho de general de «la»[disp: chose b (~36 la; a ~96, "so" in key v4, gives no word)] caualleria

**340R l17** a aluelda de maestre de campo general es

**340R l18** «bourgomane»[disp: chose b (f ma; a #tl^ not in key); disp: chose a (9 null; b g a); a name, cf. "bourgomayne" in 0509] «de»[disp: chose a (87 de; b 81 ba)] general de «batalla»[supplied: final a] para animarlos a

**340R l19** una uigorosa «defensa»[emend: 97 que→fe, as in diferentes] el exercito inperial se

**340R l20** «hallara»[supplied: a missing; decoded "ha ll ra"] el «primer»[emend: ta→me (~g)] dia de mayo de esta parte

**341L l1** de el «Rhin»[disp: chose a (~c hi; b #ebar not in key)] mandado «por»[supplied: 6 not in key = r] el general «Souches»[supplied: the final group is illegible to both readers, s supplied]

**341L l2** [?: 158 not in key] se ira a descansar a uiena «Grana»[code a = g; supplied: "na" for the group lost at the gutter (reader a); the Marquis of Grana, by sense]

**341L l3** «estara»[disp: chose b (11 ra; a u t); supplied: "es"] «manana»[disp: a #sbar (null in key v3), b ~h mi; supplied: na] en esta uilla a concertar las

**341L l4** raciones de esta [?: 123 not in key] y el «principe»[emend: key v4 gives 153 = "ince" (from French "prince"); "ince" makes no Spanish word here; key v3 value principe kept] de orange

**341L l5** «dra»[perhaps "(uen)dra"; a group seems missing] en breue a malinas y sus «tropas»[supplied: s; reader a has 6 and a lost group, reader b f]

**341L l6** llegando todos los «dias»[emend: te→as, ~x read "as" twice in key v2] y son de [?: a ~h mi and a lost group; b ~41 al]

**341L l7** [?: "e na"; with the groups lost at the end of l6 perhaps "(bu)ena"] calidad a la uista el regimiento que [?: 101 not in key, then a lost group (reader a)]

**341L l8** chelard ha marchado «esta»[disp: chose b (~g ta)] [?: "ma na te", perhaps "mañana"] a mons

**341L l9** «donde»[supplied: "don" for the group lost at the gutter] quedara y el de «Uargnies»[a name; reader b has an extra group \~7/ (null in key v3) before it] pasara [?: group lost at the gutter]

**341L l10** [?: "{sg_l|r} ci an te y [\~8/] u es elc r lo a {cambray|129}"; breaks down]

{clear: Las dos adjuntas hara V.E. pasar a Ypre por dos personas diferentes ... Bruselas [..] de Abril 1674. El Conde de Monterey; postscript in clear}

## Notes on the changes
- Code 97: key v3 gives "que" (69 of 79 alignments in the paired letters, "fe" 6). In this letter both places where 97 stands inside a word need "fe" (di-fe-rentes, de-fe-nsa), so both are emended back. This is the writer's round-headed 4 problem noted in `0509_reading.md`: 97 and 47 look alike, and key v3 may have merged them.
- "chelard" (341L l8) now decodes strictly with ~12 = che; the subject of "ha marchado" before "a mons", so probably a name (an officer or the regiment's colonel); not identified.
- 340R l15: with 90 = du the words "al duque dandole priesa" read; the duke is not named here (the clear text above names the Duke of Lorraine). The next code after "al principe", ~82, has only one alignment in the key ("n"), which gives no word.
- 341L l10: reader a's 124 is "cambray" in key v3 and reader b's 1 is "r", but the line still makes no sense; "a cambray" at its end is possible but rests on one reader.

## English summary
Last night Monterrey sent off, by four different routes, to the duke, hurrying him, and [told] the Prince [code unread] of the favour His Majesty has done him by making him General of the Cavalry, Alveyda ("Aluelda") Maestre de Campo General, and "Bourgomane" General of Battle, to encourage them to a vigorous defence [of Besançon]. The imperial army, commanded by General Souches, will be on this side of the Rhine on the first of May, and [someone, code 158] will go to rest at Vienna; Grana (supplied) will be in Brussels tomorrow to arrange the rations of this [123], and the Prince of Orange will come shortly to Mechelen with his troops, which are arriving every day. Chelard (not identified) has marched this [morning?] to Mons, where [the regiment] will stay, and that of "Uargnies" will move somewhere; the last line is unread. Key v3 supplies "duque", "Principe", "su magestad", "hecho", "general", "exercito" and "che" that key v2 lacked; "diferentes" and "defensa" now stand against key v3's value of code 97.
