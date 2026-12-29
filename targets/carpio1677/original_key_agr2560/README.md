# Carpio 1677: the original key sheet, compared with the reconstructed key

Source: AGR Brussels, Secrétairerie d'État et de Guerre n° 2560, original key sheet.

The ten letters of this target (DECODE R1002-R1011) are in inventory number 2559 of the same series. The key in
`texts/key_decode.json` was rebuilt from the letters and their margins. Here we compare it, sign by sign, with a key
sheet kept in number 2560. The sheet bears out most of the reconstructed key, corrects a few entries and adds others.

Files:

- `original_key.tsv`: the sheet as we read it, one line per sign. Values only.
- `comparison_with_reconstructed_key.tsv`: the sheet against `texts/key_decode.json`, with the number of uses in the letters.

## The sheet

It is a Spanish nomenclator with a homophonic syllabary: an alphabet with a letter and a number for each plain letter
(and a third sign for five of them), a syllable table, a few short words, marks for doubling, nulls, and a vocabulary of
names and titles written as three-letter groups or as numbers from 100 to 135.

There are two partial copies, both damaged. We label them A and B, our working labels; the end of the second
vocabulary (122-135) is on a separate view that we count with B. Wherever both copies can be read they give the same
values. Copy B carries older numbers that were struck out and replaced (for instance for Londres, Liga, Libertad
and Madrid, now 100 to 103); copy A has only the new ones. The cell with lla, xa, za, por and the struck
1 to 4 is only in copy A.

## Method

- Two AI readers (Claude agents), A and B, transcribed the sheet independently.
- The agreement criterion was written and hashed before the comparison: at least 90 % of the signs read by both.
- Reader B's transcription was frozen by hash before A's transcription or the reconstructed key was opened, and was not
  changed afterwards. SHA-256 of the criterion: `b4b04b9cbeb2ec6860826ede735fe07f1b068bcf15e545c4e006ce9ec421220a`;
  of the transcription: `e7a0fc4449496db5a30d21925173b9d49d2323986b33067f0f8f911111731e62` (working files in French, not
  included).
- **The arbitration of disagreements was not blind.** The criterion asked for it to be, but both cases were settled
  after A's values had been seen.

Result: **265 of 267 signs read by both agree (99.3 %)**. Five of the 265 differ only in spelling or abbreviation. The
two disagreements concern the shape of a sign, not its value: the sign for lla (a barred loop, not a struck t) and one of
the nulls (a double-struck g, not a struck f). Both were settled for reader B. Reader B read 280 signs in all, 273
sure and 7 probable; 13 of them were read by B alone. Two further marks are illegible.

## Agreement with the reconstructed key

128 of the 153 entries of `texts/key_decode.json` have a counterpart on the sheet under the same sign.

| class | signs |
|---|---|
| agreement | 105 |
| spelling (u/v, b/v, abbreviation, modern form) | 13 |
| disagreement | 10 |
| key only | 25 |
| sheet only | 152 |

That is 105/128 (82.0 %) strictly and 118/128 (92.2 %) once mere spellings are set aside.

## The ten disagreements

"Struck" is DECODE's "+". The remarks on the letters rest on the transcriptions in `decode/` and the margins in `read/`.

| sign | reconstructed | sheet | what the letters and margins say |
|---|---|---|---|
| 45 struck | ar | de | One use (R1002, "con toda p-45-re-ci-si-"). Neither value fits. Open. |
| 46 struck | er | de | Not used. Open. |
| 47 struck | ir | de | One use (R1011, ju-s-47-ci-a, margin "justicia"). The word wants ti, which is 17 struck. Neither value fits. |
| 48 struck | or | que | Two uses (R1002, "precision" and "resolucion"). Both want on, which is 43 struck; probably an 8 transcribed for a 3. |
| 49 struck | ur | que | **Five uses, que every time**: R1003 "en que queda"; R1009 "assi que esta provada"; R1011 "logrado que", "porque apedreen", "con que quedo". The margins of R1003, R1009 and R1011 write these words. We propose que. |
| sen | el Rey | Brabante | All four uses are "el Rey" in the margins (R1002, R1009, R1011 twice). The sheet has Jen = Rey: a long J was probably transcribed as s. The meaning in the key is right; the sign should be Jen. |
| men | Reino | Conde | Not used as such. "Reyno" in R1010 is transcribed den.no, that is Jen + no = Rey-no. |
| e | lle | X | On the sheet the bare e is X, and the ll sign is a barred loop, lla. DECODE writes it e+ (12 uses): R1002 "ha-lla-re", R1004 "ha-lla-n". Of the four bare e, at least three are the same sign without its bar (R1003 "hallandome" and "llegado", R1011 "en ellas"). |
| pon | armada | Arma | One use, R1010 pon.da = Arma-da. The margin has "La Armada". |
| 4 struck | null | llu | In the letters (27 uses) it stands mostly at the edges of cipher blocks, beside the nulls, and llu does not fit. The sheet's value is itself restored from a torn edge. The sign in the letters may be the sheet's struck t, a null. We would keep "null". |

So the sheet does not overrule the key everywhere: for 45, 47 and 48 struck the letters support neither value, and for
4 struck they support the key.

## What the sheet adds

152 signs of the sheet are not in the key, most of them never used in these ten letters. Those that matter here:

| sign | sheet | in the letters |
|---|---|---|
| 55, 56, 57 struck | repeat the preceding syllable | 55: "pa-pa" (R1006, R1011 twice), "he-he-cho" (R1009), "pa-ra-ra-n" (R1011). One use in R1004 is not settled. |
| is | por | R1004 "por que si bien", R1007 "por quedar", R1011 "por que", "por cargarme" |
| r, s, u, x, f | a, b, d, e, o | single letters: R1002 "a-qui", "Santida-d"; R1009 "su-b-sisten-"; R1011 "nu-e-stra"; R1009 "remedi-o" |
| sa, se, so | ya, ye, yo | R1003 "yo", R1011 "aya" |
| ra, re, ro | xa, xe, xo | R1002 "dexavan", R1008 "executar", R1009 "semexantes", R1003 "dexo" |
| ta, to | za, zo | R1011 "estrañeza", "forzada", "razon" |
| ne, no | pre, pro | R1011 "preciso", "provado", "procurar" |
| ig, og | hi, ho | R1011 "yvan" (hi-van), "hombres" |
| 10, 13 struck | Ja, Jo | R1011 "ultrajado", "travajar", "mejor". One 10 struck in R1009 does not fit. |
| 25, 28 struck | cha, cho | R1011 "Charleroy"; R1002 "despacho", R1009 "hecho", R1011 "mucho". The 25 struck at the end of R1006 does not fit. |
| ane, 104, 108 | Notizia, Marques, Quenta | R1003 and R1011 "noticia"; R1011 "Señor Marques"; R1009 "dar quenta" |

## Entries of the key that are not on the sheet

25 entries have no counterpart under the same sign.

- **Twelve are absent**: 56-60 = ta te ti to tu and da de di do du = ma me mi mo mu, which the letters do not use
  with these values; 8 = o; and N struck = null. The value 8 = o does fit 22 of its 24 uses. On the sheet o is f or 21, so
  the transcribed 8 may be that f; the seven capital S of the transcriptions (R1006, R1007, R1010, R1011) also all stand for o.
  This is a hypothesis: we have not seen the images of the letters.
- **Thirteen are code words that the sheet writes otherwise.** Nine are forms produced by `dec.py`, which applies its
  consonant exchange to whole words: cen, cun, cun iles, gen, lun, gus, gon, gin and quol stand for the transcribed ben (Duque),
  bun (España, for cun and cun iles), len (Enemigo), mun (Carta), lus (Principe), lon (= Jon, Señor), lin or din (= Jin, Su Magd) and quom
  (sheet: quan, Inglaterra). ran and ren are the sheet's xan (Governador) and xen (Govierno), with x transcribed as r.
  den is Jen (Rey). mus is not used. The meanings given in the key are right, except den = Francia; the signs
  differ.

## Proposals for the readings

We changed no reading file. These are suggestions to be checked on the images.

**End of R1006.** The current reading is "bolvio [?la] buelta de [?Tolon] y [?Vieres]". The transcription runs
`co . 18 . cí . S? . 8?+ 0+ . 18 . 15+ . ge . rin . N+ . 29 . ci . ce . 47 . 25`. With the sheet we get bo-l-vi-o, fa-l-ta, de, Gente, y,
vi-ve-re-s: "**bolvio falta de gente y viveres**", the fleet came back short of men and provisions, instead of heading
for Toulon and Hyères. This needs two corrections to the DECODE transcription, and **both remain to be checked on the image**:

- 80+ read as 20+ (= fa). DECODE itself marks the 8 as doubtful, and 80 is not on the sheet.
- rin read as xin (= Gente). There is no rin on the sheet, and the same x/r confusion occurs in ran, ren and ron for xan,
  xen and xon.

The o of "bolvio" is written S? in the transcription, like the other six capital S that stand for o. The rest (l, ta, de, vi, ve, re, s)
needs no correction. Against the proposal: the notes to the reading see a
capital T in the margin, and the margin transcription has "[buelta?]" and "[Vieres?]", all uncertain on a very faint margin.
We offer it as a proposal, not as a reading.

**Smaller points.**

- R1003: the reading supplies "[dejo]" because neither key nor margin gave a verb. The cipher has ge.ro, which the
  sheet reads de-xo: "dexo a la consideracion de V.S.".
- R1004: "sino que, si bien" would be "por que si bien" (is = por); the margin has "porque si bien aguardava".
- R1011: "logrado [con] [ella] que se aya irritado" would be "logrado que se aya irritado" (49 struck = que), as in the margin.

## Limits

- The two transcriptions, the comparison and this note are the work of AI agents. No human has reviewed them.
- The two readers are agents of the same kind, so they may share the same mistakes; the arbitration was not blind.
- The images of the sheet are private and are not supplied, so the values cannot be checked from this folder.
- We did not read the letters again and did not see their images. Every remark on a letter rests on the
  DECODE transcriptions and on the margins as transcribed in `read/`.
- Use counts come from `decode/` through the rules of `parse.py`, with accents and, for groups of two letters or more,
  capitals ignored. The same written shape can cover two signs of the sheet, so a count is the number of times DECODE wrote the
  sign, not a proof of its value. Where we could not match a sheet sign to a transcribed one, the count is empty.
- Illegible or uncertain on the sheet: a mark above O, a small cross after N, the value of 4 struck (torn), and the exact role of
  48, 49, 50 under the heading "Numeros". The sign es (sheet: za) fits none of its six uses as transcribed.
