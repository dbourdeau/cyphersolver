# Terlon to Queen Christina, Copenhagen, 24 January 1671 (despatch B, H 258 t. 4 ff. 375-376): reading of the cipher runs

Language: French. Source: Montpellier, BU historique de médecine (Université de Montpellier), H 258 t. 4, ff. 375-376
(Foli@ 3642, views 393-394), scan of the microfilm. Images linked, not reproduced (Calames asks for permission to
reproduce).

**State: decoded, not read.** The key is not validated (see NOTES.md): it was fitted on the two other despatches and
their clears, and its one held-out test failed. The reading below is what the key gives, read by sense; it is shown for
others to check and improve, not claimed as a reading.

Marks: **bold** = cipher (33 runs, 444 letters), decoded with `key/key.json` (v4) and read by sense; *italic* = clear in
the letter, as transcribed (`…` = clear text cut by the binding of the microfilmed volume, not supplied);
`{…}` probable, and also a letter chosen by sense between the two values the key gives one code (14 = s/y,
99 = f/z: *j'a{y}*, *vai{s}*, *{f}ait*; marked since the recount of 24 Dec 2026); `[…]` letter supplied where the cipher
has none; `‹…›` unresolved (`‹?›` inside a word = a group whose digits are lost in the fold). Spelling is the writer's
(*reucite*, *juqu'a*, *j'aure*, *j'avay*).

## The letter

*A Copenhaguen le 24e de ianvier 1671. Madame, ne voulant rien faire dans ce gree* **j'a{y} entrepris** *et dont i'ay eu
l'honneur d'escrire a V.re maiesté, sans luy Communiquer toutes choses comme a une princesse que je scay qui*
**les approuvera** *et* **appuira** *mesme en tout ce qui dependra d'elle, aiyant eu reponce de* **{Sa Sa}inteté et {de}
Monsieur son nonce** *qui est* **a {Paris}** *et mesme tres favorable pour le* **dessein** *dont j'avois escrit a*
**sa {M}[ajesté]** *et hier ses reponces,* **je vai{s} adroitement travailler a la reucite** *de cette affaire, et si*
**je l[o]btiens** *Comme je le desire, faisant pour cela tout ce que je jugerai apropos, mon dessein estant*
**apr[e]s {y} avoir reussi {d}'aller [a] Rome** *l'Estat ou* **j'ava{y} mis laffa[i]re, voulant** *qu'elle soit comme il
faut avan… d'estre* **nant{y}** *de la moindre* **chose**, *et j'ose … asseuré que* **V.M. approuvera ma** *Co… dans tout
ce que* **j'aure {f}ait** *en cette affa…* **et les c{h}oses agreant a ‹?› Rome, je reviendra{y} ic[y]** *pour les executter,*
**{gardaer}** *tousjours le* **[p]oste** *que j'y ay, me semblant que la prudence le v…* **juqu'a** *ce que* **tout soit**
*entierement et effectivement executté; et si ce que* **j'aura[y] fait** *n'agreoit pas,* **je ne plaind‹?›rois pas** *ce
que* **j'{y} auroi** *mis pour mettre la chose dans l'estat que* **je ‹pettass› ‹ejepsif›** *estant assez satisfait*
*d'avoir* **l'{h}onneur** *de rendre* **mes respec[t]s a V.M.** *et a sa* **ste** *et si* **j'obtins le prev{ile}i{g}e**
*comme* **je {desire}, je le portera{y} {a}[v]ec mo{y}**, *comme V.re Ma.té connois* **‹?cate› de ce pa{ye}**. *Je ne luy
diray pas qu'il fa…* **ten{i}r la {c}hose secre{t}e, V.M.** *le scachant* **mieux que {m}o{y}**.

*Comme j'escrivois cette lettre l'on m'a dit que V.re maiesté avoit esté malade, ce qui m'a donné beaucoup de deplaisir
et je seray en inquietude iusqu'a ce que i'aye reponce de Mons.r {Texaire} auquel i'ay escrit pour qu'il m'informast au
certain si cette facheuse nouvelle estoit veritable, et de l'Estat de sa santé que je luy souhaite tres parfaite estant
avec tout respect et soubmission, Madame, De Vostre Maiesté Le tres humble tres obbeissant serviteur, Le chevalier de
Terlon.*

## Count (cipher only)

| unit | total | sure | probable `{}` | supplied `[]` | unresolved `‹›` |
|---|---|---|---|---|---|
| letters | 444 | 360 (0.811) | 50 | 15 | 19 |
| words (strict: a word with any mark is a hole) | 98 | 58 (0.592) | | 40 holes | |

With the probable letters, 410 of 444 letters (0.923) and 92 of 98 words (0.939) give sense; this is not the read bar,
which counts sure words only. The strict word count is 58 of 98 = **0.592** (measured on this file: every word of the
bold runs carrying `{`, `}`, `[` or `‹` is a hole), under 60%, so the document is *decoded, not read*.

**Recount of 24 Dec 2026 (escalation pass).** The figure was 69 of 98 (0.704). Eleven words that the earlier count took
as sure are holes by the README rule ("a second value chosen for a sign" is marked): nine take one value of a
two-valued code by sense (14 = s/y in *j'ay*, *vais*, *y* (394\|g\|2), *j'avay*, *nanty*, *reviendray*, *j'y*, *porteray*,
*moy*), one takes 99 = f/z (*fait*), and *plaindrois* (394\|g\|14) had silently dropped the group `6?` at the line end,
whose second digit is lost in the fold (`plaind‹?›rois`). The earlier file had marked the same choice once (*pa{ye}*)
and not the other nine. If the maintainer rules that a choice between two values the key itself lists is not a
"second value", the figure is 69 of 98 (0.704): the ten polyphone words and *pa{ye}* sure, *plaind‹?›rois* still a hole.
Neither count reaches 80%.

## The holes

| where (line) | word | why it is not sure |
|---|---|---|
| 393\|d\|7-8 | `{Sa Sa}inteté` | 09 02 decodes "ou se"; the sense ("reponce de Sa Sainteté") wants "Sa Sa". 09 has two values in A (ou, z). Despatch A writes the same words "de sa sa inteté" with 04 04 (389\|d\|6, aligned on its clear), so 09 02 might have been 04 04 misread; the image (looked at on 28 Dec 2026, after the decode) shows 09 02 as transcribed, so the guess is refuted and the word stays probable. |
| 393\|d\|8 | `{de}` | 61 is in braces in the transcription (doubtful digits). |
| 393\|d\|9 | `{Paris}` | Nomenclator 177 is not in the key. Read from its alphabetical place between 176 Pape and 195 Prince, and from "nonce qui est a ...". |
| 393\|d\|10 | `sa {M}[ajesté]` | 04 {17}: 17 is not in the key; "sa M." (an abbreviation) fits. On the image (28 Dec 2026, after the decode) the second digit looks more like the 4 of the 04 before it than a 7, so the group may be 14 (s/y). |
| 393\|d\|12-13 | `l[o]btiens` | "je l btiens": no group for o. |
| 394\|g\|1-3 | `apr[e]s`, `{d}'aller`, `[a]` | 394\|g\|1 ends in a digit lost in the fold (?); `{39}` has no value in the key (A's only `{39}` is glossed c); read as a misread 54 = d by an independent model reading (see NOTES.md). The a before Rome is supplied. |
| 394\|g\|3 | `laffa[i]re` | The line ends with a digit lost in the fold. |
| 393\|d\|3, 10; 394\|g\|2, 3, 5, 9, 15, 21, 22 | `j'a{y}`, `vai{s}`, `{y}`, `j'ava{y}`, `nant{y}`, `reviendra{y}`, `j'{y}`, `portera{y}`, `mo{y}` | 14 = s/y: the letter is chosen by sense between the two values in the key (counted sure before the recount of 24 Dec 2026). |
| 394\|g\|7 | `{f}ait` | 99 = f/z, f chosen by sense. |
| 394\|g\|14 | `plaind‹?›rois` | p la i n d `6?` r o i s: the group `6?` (second digit in the fold) was dropped from the earlier reading; 62 = e (*plainderois*) is likely, not seen: on the image the second digit is under the dark band of the binding. |
| 394\|g\|8 | `c{h}oses` | `{69}` (de) where the sense wants h (65); doubtful digits. |
| 394\|g\|8 | `‹?›` | A digit lost in the fold before Rome. |
| 394\|g\|9 | `ic[y]` | Final `1?`, second digit in the fold. |
| 394\|g\|10 | `{gardaer}` | g a r {d} a e r: "garder" with one letter too many. |
| 394\|g\|11 | `[p]oste` | The p would be at the end of the line before, lost in the fold. |
| 394\|g\|13 | `j'aura[y]` | Final `?` in the fold. |
| 394\|g\|16-17 | `‹pettass›` | p {74} t a 9? 69 19 = "p et t a ? de s". A blind digit check confirmed the 9 and the 74; no reading fits. "je pretands" (model proposal) rejected: it needs a 5 for a confirmed 9, and 74 = et cannot give "re". |
| 394\|g\|17 | `‹ejepsif›` | 62 70 15 14 56 99 = "e je p s/y i f/z": all values are in the key, no sense. |
| 394\|g\|17-18 | `l'{h}onneur` | First group `6?` (second digit in the fold): read 65 = h by sense. |
| 394\|g\|18 | `respec[t]s` | Final `?` in the fold. |
| 394\|g\|19-20 | `prev{ile}i{g}e` | 96 90 (des du) where the sense wants "ile"; `{51}` doubtful. |
| 394\|g\|20-21 | `{desire}` | The decode gives "je s / e s r e i e": "je desire" by sense, with no group for d. |
| 394\|g\|21-22 | `{a}[v]ec` | `{29}` doubtful; no group for v. |
| 394\|g\|22 | `‹?cate›` | `{39}` 57 29 75 62 = "? c a t e": 39 has no value. Two model proposals rejected (NOTES.md). |
| 394\|g\|23 | `pa{ye}` | 14 = s/y, the y chosen by sense. |
| 394\|g\|24 | `ten{i}r` | t e n {96} r: the doubtful group {96} decodes "des" where the sense wants i (our working sheet had counted "tenir" sure; it is counted a hole here). |
| 394\|g\|24 | `{c}hose` | 97 (o) where the sense wants c (57); the digit check confirmed 97 as written. |
| 394\|g\|24 | `secre{t}e` | Final `7?`, second digit in the fold; t = 75. |
| 394\|g\|25 | `{m}o{y}` | 17 is not in the key; final `1?` in the fold. |
