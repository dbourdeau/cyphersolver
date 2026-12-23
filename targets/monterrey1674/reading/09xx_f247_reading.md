# 09xx_f247: Monterrey to Villahermosa, Brussels, September 1674 (folio 247r-v, images 251R-252L): reading with key v3

Reader: W3b (AI agent, Claude), 3 Dec 2026. Input: `decryption/09xx_f247.txt` (key v3 decode of two blind transcriptions, R2 = first reader, R5 = second reader, `bare_R2/0918_251R.tsv` and `bare_R5/0918_251R.tsv`), read starting from the key v2 reading (`reading/09xx_f247_reading.md` as it stood before this commit; it is in the git history) (W2, 2 Dec 2026). Aligned codes with both keys: `reading/W3/09xx_f247.tsv` (same alignment as `scripts/decode.py`). No images opened; no period decipherment of this letter was used. Key v3 was tested once after this reading was written: it passed held-out test H3 on the second letter of 2 Apr 1674 (0.9041 against a best control of 0.3342). Day of the month is not in the clear dating line ("de 7bre 1674").

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 636 | 568 | 11 | 12 | 40 | 5 | 224 | 49 | 20 |

Note of 21 Dec 2026 (sixth Villahermosa round, lead agent Claude Opus 5.5): reader disputes re-settled by a fresh third blind call (reader T, a helper AI agent, fifth round, `calls_old.tsv`; rule stamped 21 Dec 2026 21:01:12 UTC: a call settles a place when it equals one of the two readings). Where the call settled a place to the reading a word was built from, and the dispute was that word's only departure, the word is now plain (list: `reading/third_calls_2026-12-21.tsv`). The last three columns of the table above are recounted after that change (was 211/62/20).


Counted by the v2 reading's rule (a word with an attached bracket is a departure, including the two "ell[?: ...]"); the script `reading/W3/count2.py` gives W2's 197 / 74 / 22 on the v2 text.

Changes from the v2 reading: became plain (key v3 gives the value the v2 reading supplied): principe (5 times: 251R4, 251R9, 251R19, 252L4, 252L14), cuyo, senor (251R9; v2 "señor"), Hoensbroeck, hombres, reduciendose, procure, resoluzion (v2 "resolucion"), ocasion, entre, cauallero (code 21 now ua), expresa, quiere, conducien (now plain, with its last group still unread as a separate stretch). Unread became plain: "de [82] ser" now reads "debe ser" (82 = be). Unread became a departure: the code ~49 at 251R2 and 252L10, "duque de Arschot" (see the bracket). Plain became a departure: efecto (252L1, code 97 now que), otra (252L10, code 2 now a), al (252L14, code 41 now za). Departures that stay departures with a changed bracket: halla (21 now ua, still emended), plazas and plaza (163 now "aplaza", emended), cuidado (142 now zer), ofrecio (b now he), seys (~z now os), mil, remito, misma (R5's ~k now mu, still a dispute), lo and que at 251R21 and que at 252L8 (both readers' codes now give the same value, still a dispute of codes), hazer at 252L15 (same), hir (~c now hi, still a dispute), amenazare (41 now za: only the ~g emendation is left), otra at 252L16 (now also emended for code 2), particularmente, sintiendo, ultimos (R5's #sbar is now a null). Still unread: 251R1 (190 is now a null; the opening sign stays unread), 251R11 (code 5 is now o, still no sense), 251R16 (now "es ta n n principe a l", still no sense), 252L2 (~72 now pe), 252L7 (b now he).

## Text, line by line

Each manuscript line: the decode as it stands (`·` between groups, `{a|b}` reader dispute, `[c?]` code not in key, nulls dropped), then my reading. Plain words are strict; every departure is in square brackets attached to the word it changes; a free-standing `[?: ...]` is an unread stretch.

**251R1**  
decode: `{[sg_E?]|∅}·{Ex.mo S.r}·{∅|[sg_Cbar?]}·en·es·te·im·s·ta·n·te·a·ca·uo·de·re·ci·ui`  
reading: {Ex.mo S.r} [?: opening sign (R2 #E, R5 #Cbar, probably an ornamental initial); code 190, a null in key v3, dropped] en este imstante acauo de reciuir

**251R2**  
decode: `r·la·s·do·s·capitan·s·a·d·iu·n·ta·s·de·l·edearschot·que`  
reading: las dos «cartas»[emend: code 122 capitan to 127 carta; both readers give 127 as their alternative, and 252L10 has "la otra carta del" the same person] adiuntas del «duque de Arschot»[emend: code ~49 "edearschot" in key v3 read "duque de arschot": in the paired letters ~49 always follows ~41, and the model split "al duque de arschot" as ~41 "alduqu" + ~49 "edearschot"; ~41 is "al" in both keys, so ~49 carries "duque de arschot"; the same code again at 252L10] que

**251R3**  
decode: `re·{mi|mu}·to·a·ue·co·n·la·{mi|mu}·s·ma·di·li·ge·n·ci·a·y·po`  
reading: remito a V.E. con la misma diligencia y por

**251R4**  
decode: `r·la·de·auiso·s·ue·ra·ue·co·mo·se·ha·ll·ua·el·principe·de`  
reading: la de auisos uera V.E. como se «halla»[emend: code 21 ua to a; key v3 gives ua (17 of 29), key v2 ga; neither makes the word] el principe de

**251R5**  
decode: `conde·en·to·u·r·na·y·cu·yo·a·el·le·ra·do·mobimiento·ta·ha`  
reading: Conde en Tournay «y»[supplied: one y group serves both "Tournay" and "y" (cold check, 3 Dec)] cuyo «acelerado»[emend: code 42 el to ce, value ce seen twice in key v2] mobimiento «me»[emend: ~g ta to me, value me seen 8 times in key v2] «hace»[emend: code 42 el to ce, as in acelerado]

**251R6**  
decode: `el·re·ce·la·r·que·te·n·ga·al·gu·n·di·si·g·ni·o·so`  
reading: recelar que tenga algun disignio sobre

**251R7**  
decode: `b·re·u·na·de·la·s·aplaza·s·de·[~61?]·y·to·r·{ma|}·cu·la·r`  
reading: una de las «plazas»[emend: code 163 "aplaza" in key v3 to plaza; the a belongs to the preceding word in the paired letters ("a plaza"), here "las" precedes] de «Flandes»[supplied: code ~61 = Flandes] y «particularmente»[emend: t to to pa, R5 notes this t is the tall form like #tl (pa); f ma to ti, value ti 11 times in key v2; disp: chose R2 f over R5 #sbar (null in key v3); disp: chose R2 ~76 mente over R5 ~36 la]

**251R8**  
decode: `{mente|la}·ta·la·de·ypre·si·n·{ma|}·en·do·al·to·so·que·de·be·se·r`  
reading: [?: ~g (ta, me or pu), no sense found] la de Ypre «sintiendo»[emend: f ma to ti; disp: chose R2 f over R5 #sbar (null in key v3)] al «paso»[emend: t to to pa, tall t per R5] que debe ser

**251R9**  
decode: `es·te·zer·el·que·{el|ce}·senor·principe·de·o·ra·n·ge·[(?]·co·mo·lo·o`  
reading: este «cuidado»[emend: code 142 zer (key v3; ze in key v2) to cuidado; the key table shows cuydado and cuidadode among its other alignments] el que «el»[disp: R2 42 (el, but ce elsewhere here), R5 92 (ce); read el by sense] senor principe de Orange (como lo «ofrecio»[emend: letter sign b, "he" in key v3, read f; "o he recio" gives no word]

**251R10**  
decode: `he·re·ci·o·al·baron·de·ho·e·n·s·b·ro·e·c·k·[)?]`  
reading: al baron de Hoensbroeck)

**251R11**  
decode: `no·ha·la·de·s·ta·ca·do·lo·s·o·{y|[sg_lambda?]}·{mi|mu}·l·hombre·s`  
reading: no «haya»[emend: code 36 la to ya, value ya in 4 of its 8 occurrences in key v2] destacado los [?: code 5 ("o" in key v3) and R2 r (y) or R5 lambda sign; perhaps a number of thousands] «mil»[disp: chose R2 ~h mi over R5 ~k mu] hombres

**251R12**  
decode: `que·di·io·para·co·r·ma·r·un·ca·m·po·uo·la·n·te`  
reading: que diio para «formar»[emend: code 99 co to fo, value fo in 2 of its 6 occurrences] un campo uolante

**251R13**  
decode: `en·a·que·ll·uilla·co·n·que·po·de·r·[~102?]·e·r·la·aplaza`  
reading: en «aquella»[supplied: final a] uilla con que poder «socorrer»[supplied: code ~102 = socorr] la «plaza»[emend: code 163 aplaza to plaza, as at 251R7]

**251R14**  
decode: `que·a·ta·na·za·re·en·{[~364?]|[~361?]}·e·sa·p·ro·ui·n·ci·a·el`  
reading: que «amenazare»[emend: ~g ta to me] en [?: code ~364 (R2) or ~361 (R5)] esa prouincia el

**251R15**  
decode: `mobimiento·de·lo·s·enemigo·s·re·du·ci·en·do·se·a·o·ra·es`  
reading: mobimiento de los enemigos reduciendose aora

**251R16**  
decode: `ta·n·n·principe·a·l·p·[234?]·ro·ui·de·n·ci·a·a·so·lo`  
reading: [?: es ta ~8 n 153 2, decoded "es ta n n principe a l" with key v3 (starting at the end of 251R15); unread] «prouidencia»[code 234 inside the word taken as a null] a a solo

**251R17**  
decode: `se·os·es·{qua|fa}·d·ro·ne·s·de·cauall·e·ri·a·de·que·ta·ha`  
reading: «seys»[emend: ~z os (key v3; null in key v2) to ys, values is and ys among its other alignments] esquadrones de caualleria de que «me»[emend: ~g ta to me] ha

**251R18**  
decode: `to·re·ci·do·im·co·r·ma·r·a·ue·para·que·p·ro·cu`  
reading: «parecido»[emend: t to to pa, tall t per R5] «imformar»[emend: code 99 co to fo] a V.E. para que procure

**251R19**  
decode: `re·{co|uo}·n·el·principe·el·que·su·b·si·s·ta·{la|la}·p·ri·ta`  
reading: con el principe el que subsista la «primera»[emend: ~g ta to me]

**251R20**  
decode: `ra·resoluzion·que·la·[~80?]·ha·ce·im·di·s·pe·n·sa·b·{le|ni}·en`  
reading: resoluzion que la «necesidad»[supplied: code ~80 = necesidad] hace imdispensable en

**251R21**  
decode: `la·ocasion·p·re·se·n·te·y·se·gu·n·{lo|lo}·{que|que}·executa·re`  
reading: la ocasion presente y segun «lo»[disp: R2 ~79, R5 ~39, both lo in key v3] «que»[disp: R2 47, R5 97, both que in key v3] executare

**251R22**  
decode: `da·ra·ue·to·da·{[sg_yun?]|[yuz?]}·p·ri·e·sa·a·la·gente·que·se·de`  
reading: dara V.E. toda [?: one joined group, R2 #yun, R5 yuz] priesa a la gente que se dedicare

**252L1**  
decode: `di·ca·re·para·es·te·e·que·c·to·a·que·en·t·re·[?]`  
reading: para este «efecto»[emend: code 97 que (key v3) to fe, its key v2 value] a que entre [?: illegible group, perhaps n or en]

**252L2**  
decode: `ga·n·te·a·[581?]·do·n·de·yo·to·sa·re·si·lo·pe·[?]`  
reading: Gante a [?: code 581] donde yo «pasare»[emend: t to to pa, tall t per R5] si lo [?: code ~72 ("pe" in key v3), then an illegible group, then re n at the start of 252L3; perhaps "pi(die)ren"]

**252L3**  
decode: `re·n·a·si·lo·s·[~45?]·{ma|}·mo·s·auiso·{s|u}·que·se·a·d·{[?]|∅}`  
reading: asi los «ultimos»[supplied: code ~45 = ul; emend: f ma to ti; disp: chose R2 f over R5 #sbar (null in key v3)] auisos que se «adquirieren»[supplied: qui for the illegible group R2 has and R5 lacks]

**252L4**  
decode: `ri·e·re·n·de·lo·s·to·so·s·de·l·principe·de·conde·[?]`  
reading: de los «pasos»[emend: t to to pa, tall t per R5] del principe de Conde [?: illegible group]

**252L5**  
decode: `da·r·ca·lo·r·de·ma·s·el·r·ca·a·lo·que·co·m·{[?]|∅}`  
reading: dar calor de mas «cerca»[emend: code 42 el to ce] a lo que [?: co m, then a group R2 found illegible and R5 lacks, then e re; perhaps conuiniere]

**252L6**  
decode: `e·re·hazer·[144?]·la·p·re·ue·ni·do·al·ca·ua·ll·e·ro·{[?]|∅}`  
reading: hazer [?: code 144, perhaps he] «ya»[emend: code 36 la to ya, as at 251R11] preuenido al cauallero [?: illegible group in R2]

**252L7**  
decode: `ll·ne·u·he·te·ue·[(?]·que·ha·de·{hi|[sg_ebar?]}·r·co·n·du·ci·en·{[?]|ra}`  
reading: [?: ll ne u b te ue (b is "he" in key v3), probably a surname] (que ha de «hir»[disp: R2 ~c hi, R5 #ebar not in key] conducien [?: last group illegible in R2, ra in R5]

**252L8**  
decode: `la·s·t·ro·to·s·[)?]·para·{que|que}·es·te·p·ro·m·p·{te|to}·[?]`  
reading: las «tropas»[emend: t to to pa]) para que este prompto [?: illegible group, perhaps a]

**252L9**  
decode: `marcha·r·co·n·e·ll·s`  
reading: marchar con ell[?: ell s, ellos or ellas]

**252L10**  
decode: `la·o·a·carta·de·l·edearschot·es·so·b·re·lo·[74?]·nu·{to|∅}·[?]`  
reading: la «otra»[emend: code 2 a (key v3) to tra, its key v2 value; key v3 has a in 2 of 6 alignments, tra 1] carta del «duque de Arschot»[emend: code ~49 edearschot to duque de arschot, as at 251R2] es sobre lo [?: code 74, nu, to (R2 only), an illegible group]

**252L11**  
decode: `que·so·n·en·a·que·ll·uilla·lo·s·so·l·da·do·s·que·{[?]|∅}`  
reading: que son en «aquella»[supplied: final a] uilla los soldados que [?: illegible group in R2, none in R5]

**252L12**  
decode: `da·ro·n·po·ri·do·s·en·e·ll·po·r·{la|la}·s·r·ra`  
reading: [?: daron po ri dos, perhaps quedaron with a lost syllable] en ell[?: ell, ella expected] por las

**252L13**  
decode: `ne·s·que·e·x·p·re·sa·y·se·ra·bi·en·se·lo`  
reading: «razones»[emend: groups 67 11 (r ra) read ra zo by sense; cf. razones expresadas in the 23 Sep letter] que expresa y sera bien se lo

**252L14**  
decode: `{ma|}·ci·ta·ue·za·principe·de·o·ra·n·ge·para·que·ue·a`  
reading: [?: R2 f (ma), R5 #sbar (null in key v3)] cita V.E. «al»[emend: code 41 za (key v3) to al, its key v2 value; key v3 has za 2, al 2 of 4] principe de Orange para que uea

**252L15**  
decode: `que·qui·e·re·{hazer|hazer}·co·n·es·ta·gente·de·su·e·r·te`  
reading: que quiere hazer con esta gente de suerte

**252L16**  
decode: `a·{bi|de}·ma·s·{se|ri}·r·ui·ci·o·en·{co|o}·a·to·r·te`  
reading: a de mas seruicio en «otra»[disp: chose R5 ~94 o over R2 94 co; emend: code 2 a to tra, as at 252L10] «parte»[emend: t to to pa]

**252L17**  
decode: `{g[uar]de Dios a V[uestra] E[xcelencia] m[ucho]s a[ño]s como deseo Bru[selas]}`  
reading: {«g»[uar]de Dios a «V»[uestra] «E»[xcelencia] «m»[ucho]s «a»[ño]s como deseo «Bru»[selas]}

**252L18**  
decode: `{de 7[bre] 1674}`  
reading: {de 7[bre] 1674}

**252L19**  
decode: `{El Conde de Monterey}·{[(signature)?]|∅}`  
reading: {El Conde de Monterey}

**252L20**  
decode: `{S[eño]r Duque de Villahermosa}·{[(address,?]|∅}·{[foot?]|∅}·{[of?]|∅}·{[page)?]|∅}·{G.de Dios a V.E. m.s a.s como deseo Brus[lost]}·{de 7.bre 1674}·{El Conde de M[onterre]y (signature with rubric)}·{S.r Duque de Villahermosa}`  
reading: {«S»[eño]r Duque de Villahermosa}

## English summary

Monterrey has just received two letters from the Duke of Arschot (code ~49, read by the emendation explained at 251R2) and forwards them at once. A newsletter shows the Prince of Condé at Tournai; his quick movement makes Monterrey fear a design on one of the strongholds of Flanders, Ypres above all; regretting, as [this care] must be, that the Prince of Orange, as he had offered to Baron Hoensbroeck, has not detached the several thousand men (the number is unread) he spoke of to form a flying camp in that town, ready to relieve whichever place the enemy threatens. A stretch on the enemy now being reduced to only six squadrons of cavalry is partly unread (251R15-16). He asks Villahermosa to press the Prince of Orange to keep the first resolution, which necessity makes indispensable, and to hurry the troops assigned to enter [...]; he himself will go to a place in an unread code (581) if needed and will pass on the latest news of Condé's moves. He has warned a cavalier (name unread) who is to bring the troops to be ready to march. The other letter of the Duke of Arschot concerns soldiers left in that town (unclear); Villahermosa should get the Prince of Orange to say what he means to do with these troops, so that they may serve better elsewhere. Uncertain: the opening sign, the number of thousands, the places 581 and ~364, and the stretches marked `[?]`. "Duque de Arschot" rests on an emendation of key v3's value for ~49.

## Notes on the reading

- The cipher does not break down. There is no long run of nonsense; the unread parts are short stretches of one to seven groups (251R15-16, 252L2-3, 252L5-7, 252L10-12), each beside an unknown code or an illegible group.
- Recurring departures, all of the same few kinds:
  - plain `t` read `pa` (7 places: particularmente, paso, parecido, pasare, pasos, tropas, parte). R5's notes say that on 251R lines 4, 8, 9, 19 and 252L lines 2, 4, 8 (R5's line numbers) this `t` is a tall form with a long ascender, which matches the sign chart's `#tl` (pa) rather than the short `t` (to). Where the short `t` is meant (remito, efecto, toda) it reads `to` correctly.
  - `~g` read `me` (me ha ce, me ha parecido, primera, amenazare); the key already gives `me` as a second value 8 times.
  - code 42 read `ce` (acelerado, hace, cerca); the key gives `ce` twice. At 251R19 code 42 is plain `el`.
  - `f` read `ti` where `ma` makes no word (particularmente, sintiendo, ultimos); the key splits f between ma (12) and ti (11).
- Parentheses: both readers have `(`...`)` around "como lo ofrecio al baron de Hoensbroeck" and around "que ha de hir conducien... las tropas". They are real parentheses in the cipher, not the digit 7.
- Word "uea" (252L14): the groups `ue a` are read as "vea" (subjunctive of ver), not "V.E. a"; key values unchanged.
- Spelling kept as decoded: imstante, acauo, reciuir, mobimiento, disignio, diio, imformar, imdispensable, uolante, uilla.
- Key v3 against this letter: it gives values that fit for 153, 95, ~100, 65, 146, 90, 174, ~89, 69, 71, 48, 21 (cauallero), 82 and ~c, but its new values for 97 (que), 2 (a), 41 (za), 163 (aplaza), 142 (zer), b (he) and ~z (os) do not make words here where the key v2 value or another value does (efecto, otra twice, al, plazas, plaza, cuidado, ofrecio, seys). Codes 97/47, 2, 41 and 21 each carry two values in the paired letters; the single value of key v3 fits one use and not the other.
