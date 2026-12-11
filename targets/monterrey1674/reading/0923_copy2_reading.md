# 0923_copy2: Monterrey to Villahermosa, Brussels, 23 September 1674, copy 2 (folio 262r-v, images 266R-267L, marked "Dupp.do"): reading with key v3

Reader: W3b (AI agent, Claude), 3 Dec 2026. Input: `decryption/0923_copy2.txt` (key v3 decode of one blind transcription, R3, `bare_R3/0923_266R.tsv`), read starting from the key v2 reading (`reading/0923_copy2_reading.md` as it stood before this commit; it is in the git history) (W2, 2 Dec 2026), which used copy 1 (`reading/0923_copy1_reading.md`) as a second witness; the brackets that cite copy 1 are kept from it. Aligned codes with both keys: `reading/W3/0923_copy2.tsv`. No images opened. Key v3 was tested once after this reading was written: it passed held-out test H3 on the second letter of 2 Apr 1674 (0.9041 against a best control of 0.3342). Only one reader, so there are no reader disputes in this decode.

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 735 | 680 | 27 | 21 | 0 | 7 | 249 | 50 | 18 |

Counted by the v2 reading's rule (a word with an attached bracket is a departure, including the four words with an attached unread bracket: representacion, die, esso, entende); the script `reading/W3/count2.py` gives W2's 232 / 66 / 19 on the v2 text.

Changes from the v2 reading: became plain (key v3 gives the value the v2 reading supplied or emended): extraordinarios (71 x, ~z os), ua (21), imtento, buscar, exercito (twice), resoluziones (v2 "resoluciones"), tomaren, hiciere, ello (5 o), Montalto, expresadas, todo (266R24), hombre, harto, todos (267L7), senores (267L17; v2 "señores"), cuyo (267L10); code 119 is "bruselas" in key v3 and fits all three places, so the v2 reading's supplied "Brabante" becomes plain "bruselas" (266R8, 266R19, 267L3: "estando en Bruselas que no es menos amenazada"). Unread became plain: "[82] l ue de r" is now "belueder" (82 = be), a name. Plain became a departure: al (266R6, 41 now za), duque (266R17, ~47 now que), Gante (266R18, 21 now ua), crehencia (267L6, ~6 now mprehe). Departures that stay departures with a changed bracket: yrregularidad, distribuyre, cuyde (64 now ai, emended back to y), plaza (163 now aplaza), amenazada (41 now za: only the g emendation is left), efecto (97 now que), Artoys (~z now os), cuidado (142 now zer), ulteriores (44 now zo), fundamento (100 now fu: only the ~g emendation is left), mucha (~k now mu: only the ~11 emendation is left); distribuyre also has 85 now plain bu. Still unread, with a value now shown: 266R20 (~72 pe), 266R24 (~z os), 267L5 (31 null), 267L12 (~y es), 267L17 (~82 n; code 2 a).

## Text, line by line

Each manuscript line: the decode as it stands (`·` between groups, `{a|b}` reader dispute, `[c?]` code not in key, nulls dropped), then my reading. Plain words are strict; every departure is in square brackets attached to the word it changes; a free-standing `[?: ...]` is an unread stretch.

**266R1**  
decode: `re·s·po·n·do·a·ue·co·n·el·si·ye·n·ci·o·a·lo·s`  
reading: Respondo a V.E. con el «silencio»[emend: code 37 ye to le; copy 1 has ~37 le here] a los

**266R2**  
decode: `e·x·t·ra·o·r·di·na·ri·os·a·c·ci·de·n·te·s·que·ua·ha·ci·en`  
reading: extraordinarios accidentes que ua haciendo

**266R3**  
decode: `do·p·ra·c·ma·ca·b·le·s·la·ai·r·re·gu·la·ri·da·d·de`  
reading: «practicables»[emend: f ma to ti] la «yrregularidad»[emend: code 64 "ai" in key v3 (3 of 3 alignments) to y; "la airregularidad" is no word; copy 1 has the same code] de

**266R4**  
decode: `es·sa·s·co·sa·s·y·ma·so·[\~x/?]·lo·a·de·ci·r·a·ue·que·si`  
reading: essas cosas y [?: ma so, interlinear ~x, lo] a decir a V.E. que si

**266R5**  
decode: `no·ma·e·ne·n·im·te·n·to·de·si·ma·a·r·al·gu·na·aplaza·o·de`  
reading: no «tienen»[emend: f ma to ti] imtento de «sitiar»[emend: f ma to ti] alguna «plaza»[emend: code 163 "aplaza" in key v3 to plaza; the a belongs to the preceding word in the paired letters ("a plaza"); here "alguna" precedes] o de

**266R6**  
decode: `bu·s·ca·r·za·enemigo·es·a·ne·s·te·r·de·s·p·re·n·de·r`  
reading: buscar «al»[emend: code 41 za (key v3) to al, its key v2 value; key v3 has za 2, al 2 of 4] enemigo es «menester»[emend: g a to me, value me seen 6 times in key v2] desprender

**266R7**  
decode: `de·l·exercito·lo·s·ci·n·co·tercio·s·de·[198?]·ri·a·po·r`  
reading: del exercito los cinco tercios de «infanteria»[supplied: code 198 = infante, probably the same as copy 1's 148] porque

**266R8**  
decode: `que·ha·ce·n·[340?]·mu·tu·fa·l·ta·para·la·s·de·[~61?]·y·bruselas`  
reading: hacen [?: code 340, perhaps 34 and a small o] «mucha»[emend: ~11 tu to cha] falta para las de «Flandes»[supplied: code ~61] y bruselas

**266R9**  
decode: `y·so·lo·[\~x/?]·s·di·para·[111?]·y·no·para·an·da·r·a·tu·co·re·a`  
reading: y solo [?: interlinear ~x, s, di] para [?: code 111] y no para andar a [?: ~11 co re a, perhaps cha co re a; copy 1 differs]

**266R10**  
decode: `co·mo·es·o·y·po·s·si·b·le·su·ce·da·a·o·ra·de`  
reading: como es oy possible suceda aora de

**266R11**  
decode: `que·ue·se·ra·ma·s·bi·en·im·co·r·ma·do·y·po·d·ra`  
reading: que V.E. sera mas bien «imformado»[emend: code 99 co to fo] y podra

**266R12**  
decode: `go·ue·r·na·r·se·se·gu·n·la·s·resoluzion·es·que·se·to·ma·re·n`  
reading: gouernarse segun las resoluziones que se tomaren

**266R13**  
decode: `p·re·ui·ni·en·do·a·ue·que·en·ca·so·de·no·e·m·p`  
reading: preuiniendo a V.E. que en caso de no emprenderse

**266R14**  
decode: `re·n·de·r·se·u·na·de·la·s·do·s·o·pe·ra·ci·on·es`  
reading: una de las dos operaciones

**266R15**  
decode: `y·de·[38?]·ce·n·ci·a·r·se·nu·es·t·ra·[198?]·ri·a·po·r`  
reading: y de «licenciarse»[supplied: code 38 = li; copy 1 has ~38 li] nuestra «infanteria»[supplied: code 198] por

**266R16**  
decode: `la·re·pu·[\~o/?]·ta·[931?]·[290?]·p·re·se·n·ta·ci·on·que·ue·hi·ci·e`  
reading: la representacion[?: between re and presentacion copy 2 has pu, interlinear ~o, ta, interlinear 7 (a null in key v3), codes 931 and 290; apparently a cancelled false start (reputa...), absent from copy 1] que V.E. hiciere

**266R17**  
decode: `re·para·e·ll·o·de·xa·ra·lo·te·tercio·s·de·l·que·de`  
reading: para ello dexara «los»[emend: ~x te to s, value s seen 6 times in key v2; copy 1 has s] tercios del «duque»[emend: code ~47 que (key v3) to duque, its key v2 value; "del que de Montalto" is no sense; key v3 has que 4, duque 1 of 5] de

**266R18**  
decode: `mo·n·ta·l·to·y·be·l·ue·de·r·en·ua·n·te·el·de`  
reading: Montalto y belueder en «Gante»[emend: code 21 ua (key v3) to ga, its key v2 value; "uante" is no word] el de

**266R19**  
decode: `es·pi·no·sa·en·bi·a·ra·ue·a·bruselas·y·lo·s·de·al·da·o`  
reading: Espinosa enbiara V.E. a bruselas y los de Aldao

**266R20**  
decode: `pe·que·de·ha·u·re·a·bruxas·de·do·n·de·yo·yo·s·di·s`  
reading: [?: ~72, "pe" in key v3; copy 1 has y duque here]que de Haure a Bruxas de donde yo «los»[emend: code 39 yo to lo; copy 1 has ~39 lo] «distribuyre»[emend: code 64 ai to y, as at 266R3]

**266R21**  
decode: `t·ri·bu·ai·re·en·te·ni·en·do·auiso·de·marcha·r·a·[\~x/?]·que·ll·ma`  
reading: en teniendo auiso de marchar a «aquella»[supplied: interlinear ~x read a, copy 1 has a second a; final a supplied] «parte»[emend: f ma to pa, f and #tl are similar signs]

**266R22**  
decode: `r·te·y·si·su·ce·di·e·re·po·r·la·s·[gir?]·an·x·p`  
reading: y si sucediere por las [?: gir an; copy 1 has razones] «expresadas»[supplied: e before x; the decode gives "xpresadas" (cold check, 3 Dec)] el

**266R23**  
decode: `re·sa·da·s·el·ha·ue·r·de·que·da·r·es·ta·gente·en·el·exercito·es`  
reading: hauer de quedar esta gente en el exercito es

**266R24**  
decode: `a·ne·s·te·r·que·ue·cu·ai·de·de·to·do·el·ma·[270?]·os`  
reading: «menester»[emend: g a to me] que V.E. «cuyde»[emend: code 64 ai to y, as at 266R3] de todo el [?: ma, code 270, ~z (os in key v3); copy 1 has ma and ~z]

**267L1**  
decode: `se·gu·n·lo·s·mobimiento·s·de·l·enemigo·po·r·que·yo·a·ha·ll·[?]`  
reading: segun los mobimientos del enemigo porque yo «me»[emend: g a to me] «hallo»[supplied: o from copy 1, where copy 2 has an illegible group]

**267L2**  
decode: `ca·ma·z·de·po·de·r·lo·hazer·no·te·ni·en·do·un·hombre`  
reading: «incapaz»[supplied: in from copy 1; emend: f ma to pa] de poder lo hazer no teniendo un hombre

**267L3**  
decode: `que·di·s·po·ne·r·y·es·ta·n·do·en·bruselas·que·no·es`  
reading: que disponer y estando en bruselas que no es

**267L4**  
decode: `a·no·s·a·a·na·za·da·en·la·co·r·ma·que·ue·sa·ue`  
reading: «menos»[emend: g a to me] «amenazada»[emend: g a to me] en la «forma»[emend: code 99 co to fo] que V.E. saue

**267L5**  
decode: `para·es·te·e·que·c·to·en·bi·a·re·a·ue·ma·[\~x/?]·carta·s·[?]`  
reading: para este «efecto»[emend: code 97 que (key v3) to fe, its key v2 value] enbiare a V.E. [?: ma, interlinear ~x, code 31 (a null in key v3; na if barred)] cartas [?: illegible group; copy 1 has de]

**267L6**  
decode: `c·re·mprehe·n·ci·a·y·executa·quatro·on·a·la·s·orden·es·que·ue·di·e`  
reading: «crehencia»[emend: code ~6 "mprehe" (key v3, 1 of 3 alignments) to he, its key v2 value] y [?: ~59 4 29, decoded executa quatro on; perhaps execucion] a las ordenes que V.E. die[?: copy 1 has diere]

**267L7**  
decode: `a·to·do·s·lo·s·[~70?]·es·y·uilla·s·de·la·s·p·ro·ui·n`  
reading: a todos los [?: code ~70, then es; perhaps lugares or gouernadores] y uillas de las «prouincias»[emend: ~x te to as, value as seen twice in key v2; supplied: ci from copy 1]

**267L8**  
decode: `te·de·[~61?]·y·a·r·to·os·co·n·que·te·n·d·ra·ue·[?]`  
reading: de «Flandes»[supplied: code ~61] y «Artoys»[emend: ~z os (key v3) to ys] con que tendra V.E. «todos»[supplied: to do for the illegible group, from copy 1]

**267L9**  
decode: `s·yo·s·ma·te·ri·a·le·s·para·es·ta·di·s·po·si·ci·on`  
reading: «los»[emend: code 39 yo to lo] materiales para esta disposicion

**267L10**  
decode: `cu·yo·zer·ha·ce·p·re·ci·[~190?]·so·en·ue·el·es·ta·[?]`  
reading: cuyo «cuidado»[emend: code 142 zer (key v3; ze in key v2) to cuidado] hace «preciso»[supplied: code ~190 inside the word taken as a null] en V.E. el «estado»[supplied: do for the illegible group, from copy 1 code ~58 estado; copy 1 also has de]

**267L11**  
decode: `la·ma·te·ri·a·y·la·im·u·ma·[38?]·da·d·en·que·es·so·[?]`  
reading: la materia y la [?: im u ma, code 38, da d; copy 1 has y nu ma ye] en que esso[?: illegible group; copy 1 has s and the code ~100 (señor) es]

**267L12**  
decode: `es·ta·ha·n·pu·es·to·a·{Dios a V[uestra] E[xcelencia] m[ucho]s a[ño]s Br[..]}`  
reading: [?: ~y ta ha n; ~y is "es" in key v3; copy 1 has the code 300 here] puesto a {Dios a «V»[uestra] «E»[xcelencia] «m»[ucho]s «a»[ño]s «Br»[..]}

**267L13**  
decode: `{23 de Settiembre 1674.}`  
reading: {23 de Settiembre 1674.}

**267L14**  
decode: `{Despues de escrita esta recivo la carta de V[uestra] E[xcelencia] de}`  
reading: {Despues de escrita esta recivo la carta de «V»[uestra] «E»[xcelencia] de}

**267L15**  
decode: `y·[112?]·ue·di·ce·ha·r·to·so·b·re·el·en·te·n·de·[?]`  
reading: y [?: code 112] V.E. dice harto sobre el entende[?: illegible group]

**267L16**  
decode: `de·que·es·a·de·lo·po·co·que·a·y·que·es·pe·ra·r·de·es`  
reading: de que es a de lo poco que ay que esperar de «essos»[supplied: so s, from copy 1] senores

**267L17**  
decode: `senor·es·a·gu·a·r·do·zo·te·ri·o·re·s·n·s·ru`  
reading: aguardo «ulteriores»[emend: code 44 "zo" (key v3, 2 of 2, from razones) to ul; copy 1 has ~44 here] [?: code ~82 ("n" in key v3) and s; perhaps noticias] [?: ru, and a r (code 2, now a; tra in key v2) at the start of 267L18; a verb ending in -trar]

**267L18**  
decode: `a·r·a·ue·uo·n·ma·s·fu·n·da·ta·n·to·la·que·ma·[?]`  
reading: a V.E. [?: uo n] mas «fundamento»[emend: ~g ta to me] «lo»[emend: ~36 la to lo; copy 1 has ~39 lo] que «pareciere»[emend: f ma to pa; supplied: reci for the illegible group, from copy 1]

**267L19**  
decode: `{Dupp[lica]do}·e·re·ma·s·[135?]·te`  
reading: {«Dupp»[lica]do} mas «conueniente»[supplied: code 135 read conuenien; copy 1 has ma, an illegible group, n ue ni en te]

## English summary

Monterrey answers Villahermosa's letter about the extraordinary accidents that are making the irregular state of affairs (the word "practicables" may hide "impracticables"). Unless the allies mean to besiege a place or seek out the enemy, the five Spanish infantry regiments (tercios) must be taken from the army, because they are badly needed in Flanders and at Brussels; a clause on what they are fit for ("y solo ... para [111], y no para andar a ...") is unread. If neither operation is undertaken and the infantry is released at Villahermosa's request, he is to leave the regiments of the Duke of Montalto and of Belueder (Belveder?) at Ghent, send Espinosa's to Brussels, and those of Aldao and the Duke of Havré to Bruges, from where Monterrey will distribute them once he hears of a march that way. If for the reasons given the men must stay with the army, Villahermosa must manage everything according to the enemy's movements, since Monterrey has not one man at his disposal, being at Brussels, which is no less threatened. He will send letters of credence so that all the towns (one code unread) and cities of the provinces of Flanders and Artois carry out Villahermosa's orders. The closing phrase about "the matter and the ... in which those gentlemen have put [it]" is only partly read. Postscript: having just received Villahermosa's letter, he notes how little there is to expect from "those gentlemen" (the allies) and awaits further news so as to advise more soundly. With key v3, "Brussels" (code 119) replaces the v2 reading's supplied "Brabant" in three places, and the second commander left at Ghent now reads "Belueder". Most uncertain: 266R4, 266R9, 267L5-6, 267L11-12, 267L15-18.

## Notes on the reading

- The cipher does not break down; the unread parts are short stretches next to unknown codes or illegible groups.
- Key confirmations by sense in this copy (and copy 1): `~t` is `to`, not a null (intento, tomaren, Montalto, todo, efecto, todos, Artoys, harto); code 5 is `o` in "ello" (copy 1 also "hallo"); `~z` is `ys`/`os` (Artoys; extraordinarios); `g` is `me` in menester, menos, amenazada, yo me hallo; `f` is `ti` (practicables, tienen, sitiar) and `pa` (parte, incapaz, pareciere) besides `ma`.
- `f` read `pa`: the sign chart's `#tl` (pa) and `f` are both a tall stroke with a crossbar; the 7 September letter has the same confusion with `t`. Not checked on the image.
- Interlinear signs: `\~x/` above a group appears where copy 1 has a plain syllable (se in "segun" in copy 1; a second a in "a aquella" in copy 2), so it may be a small inserted group or an insertion mark; it stays unread elsewhere (266R4, 266R9, 267L5).
- The stretch at 266R16 between "re" and "presentacion" (pu, \~o/, ta, \7/, 931, 290) is absent from copy 1 and looks like an abandoned "reputa..." left in the text.
- Spelling kept as decoded: imtento, imformado, crehencia, enbiara, saue, possible, mobimientos, yrregularidad.
- Key v3 against this copy: its new values fit for 71, ~z (extraordinarios), 21 (ua), ~t, 85, ~60, 174, ~c, 5, 82, 119, 73, 146, 95, ~100 and 100; they do not fit for 64 (ai; yrregularidad, distribuyre, cuyde all need y), 163 (aplaza), 41 (za; "al enemigo"), ~47 (que; "del duque de"), 21 in Gante, ~6 (mprehe; crehencia), 97 (que; efecto), ~z in Artoys, 142 (zer) and 44 (zo; ulteriores). Codes 21, 41 and 97 carry two values each in these letters; key v3 keeps one.
- "belueder" (266R18): a name decoded strictly; perhaps Belveder, a commander of a tercio; not identified here. Copy 1 has the same code 82 in this name.
