# 04xx: Monterrey to Villahermosa, Brussels, April 1674 (folio 336v-337, images 340R, 341L), probably 27 April: reading with key v3

Reader W3b (Claude, AI agent), 3 Dec 2026. Input: `decryption/04xx.txt` (key v3 decode of blind readers bare_R2 `0427_340R.tsv` and bare_R5 `04xx_340R.tsv`), read starting from the key v2 reading (`reading/04xx_reading.md` as it stood before this commit; it is in the git history) (W1, 2 Dec 2026). Aligned codes with both keys: `reading/W3/04xx.tsv` (same alignment as `scripts/decode.py`). No image opened. Key v3 was tested once after this reading was written: it passed held-out test H3 on the second letter of 2 Apr 1674 (0.9041 against a best control of 0.3342); nothing here was checked against a period decipherment. Dating as in the v2 reading (late April).

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 319 | 270 | 11 | 7 | 28 | 3 | 103 | 20 | 9 |

Note of 21 Dec 2026 (sixth Villahermosa round, lead agent Claude Opus 5.5): reader disputes re-settled by a fresh third blind call (reader T, a helper AI agent, fifth round, `calls_old.tsv`; rule stamped 21 Dec 2026 21:01:12 UTC: a call settles a place when it equals one of the two readings). Where the call settled a place to the reading a word was built from, and the dispute was that word's only departure, the word is now plain (list: `reading/third_calls_2026-12-21.tsv`). The last three columns of the table above are recounted after that change (was 99/24/9).


Changes from the v2 reading: became plain (key v3 now gives the value the v2 reading supplied, or a value that fits): anoche, duque (was unread code 90 plus plain "que", now one word), principe (twice), sumagestad (was unread code ~95), hecho, general (four times), exercito, chelard (was unread "[~12] la r d"). Became a departure: diferentes and defensa (code 97 is now "que" in key v3; "fe" is needed). Stayed a departure with a changed bracket: despache, Rhin (now "hi" from reader a's ~c; was "Rin" with i supplied), Souches, manana. Stayed unread: the code after "principe" at 340R l15 (~82, now "n", gives no word) and the last line 341L l10 (one more group decoded, still no sense).

Conventions as in `0509_reading.md`: plain words = agreed groups with key values unchanged (key v3); «word»[...] = word with a departure (`disp` a = bare_R2, b = bare_R5; `emend` = key value changed, with the reason; `supplied` = value for a code not in key v3, from context); `[?: ...]` = unread. In this pair the readers' last lines include notes (signature, postscript, address) that the decode counted as groups; they are not cipher.

## Text

{clear, 340R l1-12: Muy gustoso me dexa haver visto por sus cartas de V.E. de 24 y 26 del corriente ... El Rey xptmo con la noticia de la marcha del Duque de Lorena marchó el dia 19 al Condado de Borgoña ... pues ya corre por asentado estar sitiado Besanzon:}

**340R l13** anoche

**340R l14** «despache»[disp: chose a (~x^, not in key, read as x^ = s; b ~x te)] por quatro partes «diferentes»[emend: 97 que→fe; key v3 gives 97 "que", but "fe" is its value in key v2 and the only one that makes the word]

**340R l15** al duque dandole priesa y al principe [?: ~82, "n" in key v3; no word; perhaps a name] de la

**340R l16** «merced»[emend: ta→me, ~g read "me" 8 times in key v2] que sumagestad le ha hecho de general de la caualleria

**340R l17** a aluelda de maestre de campo general es

**340R l18** «bourgomane»[disp: chose b (f ma; a #tl^ not in key); disp: chose a (9 null; b g a); a name, cf. "bourgomayne" in 0509] de general de «batalla»[supplied: final a] para animarlos a

**340R l19** una uigorosa «defensa»[emend: 97 que→fe, as in diferentes] el exercito imperial se

**340R l20** «hallara»[supplied: a missing; decoded "ha ll ra"] el «primer»[emend: ta→me (~g)] dia de mayo de esta parte

**341L l1** de el «Rhin»[disp: chose a (~c hi; b #ebar not in key)] mandado «por»[supplied: 6 not in key = r] el general «Souches»[supplied: the final group is illegible to both readers, s supplied]

**341L l2** [?: 158 not in key] se ira a descansar a uiena «Grana»[code a = g; supplied: "na" for the group lost at the gutter (reader a); the Marquis of Grana, by sense]

**341L l3** «estara»[disp: chose b (11 ra; a u t); supplied: "es"] «manana»[disp: a #sbar (null in key v3), b ~h mi; supplied: na] en esta uilla a concertar las

**341L l4** raciones de esta [?: 123 not in key] y el principe de orange

**341L l5** «dra»[perhaps "(uen)dra"; a group seems missing] en breue a malinas y sus «tropas»[supplied: s; reader a has 6 and a lost group, reader b f]

**341L l6** llegando todos los «dias»[emend: te→as, ~x read "as" twice in key v2] y son de [?: a ~h mi and a lost group; b ~41 al]

**341L l7** [?: "e na ca [38] da d"; 38 not in key] a la uista el regimiento que [?: 101 not in key, then a lost group (reader a)]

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
