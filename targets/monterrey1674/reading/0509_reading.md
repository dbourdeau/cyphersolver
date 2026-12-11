# 0509: Monterrey to Villahermosa, Brussels 9 May 1674 (folio 156r-157r, images 160R, 161L, 161R): re-read with key v3

Reader W3a (Claude, AI agent), 3 Dec 2026. Input: `decryption/0509.txt` (key v3 decode of blind readers bare_R1 and bare_R4), read against the v2 reading (`reading/0509_reading.md` as it stood before this commit; it is in the git history) (W1, 2 Dec 2026), which it follows line by line. Codes were matched by aligning the v2 and v3 decodes group for group (the v2 decode shows the codes not in key v2). No image opened. Key v3 was tested once after this reading was written: it passed held-out test H3 on the second letter of 2 Apr 1674 (0.9041 against a best control of 0.3342); nothing here was checked against a period decipherment.

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 573 | 495 | 14 | 8 | 53 | 3 | 156 | 76 | 8 |

Group counts are those of the v3 decode header. Word counts are made by `reading/W3/count_words.py`; the same script gives 156 / 79 / 9 for the v2 reading (its table says 153 strict words), so compare like with like: +4 strict, -4 departures, -1 unread.

changes from the v2 reading: departure to plain: principe (160R l2), nuestra (160R l7), biuan (160R l12), cubierto (161L l16), anoche (161R l1), esperando (161R l7), entrar (161R l12); plain to departure: defensa (161R l3; 97 is now que), duque twice (161R l5, l11; ~47 is now que); unread to departure: «estos» (161L l23; ~y is now es; replaces the unread group plus «tos»). Departures whose note changed but which stay departures: considerable (78 now "in", does not fit), piedra (~72 now "pe", does not fit), a (160R l8), de (160R l11), uizconde, uaudemont, abrir (the struck 8 is now n in key v3 and fits nowhere), buena (~85 now "nou", does not fit), Besanzon (now reader b, 44 zo), queda (reader a now que), and every `{que|que}` / `{ci|ci}` / `{le|le}`, which stay `disp` with the same value under two codes, as `{co|co}` did in v2. Unread stretch [~46] now decodes "qua" and stays unread.

Conventions as in the v2 reading: plain words are made only from key v3 values of groups both readers agree on, unchanged (b/u for v, no accents, `V.E.` for `ue`). «word»[...] = a word with a departure: `disp` (a = bare_R1, b = bare_R4), `emend` (key value changed, with the reason), `supplied` (code not in key, filled by sense). `[?: ...]` = unread. The recurring reader split 97 / 47 now gives "que" for both codes in key v3; it is still a disputed group.

## Text

**160R l1** {clear: Ex[celentisi]mo S[eño]r}

**160R l2** La llegada del principe de conde a «Tournay»[emend: mo→to; t^ (mo) differs from t (to) only by the caret; sense: Tournai] y

**160R l3** con «numero»[disp: chose b ~g; emend: ta→me, ~g read "me" 8 times in key] «considerable»[disp: 99/94, same value co; emend: in→si, key v3 gives 78 = in ("coninderable"), which does not fit] de gente «que»[disp: 97/47, same value que] se ba

**160R l4** «acampando»[emend: to→pa; t read where #tl (pa) is meant] «hacia»[disp: 93/43, same value ci] el «puente»[disp: chose b (~p pu)] de «piedra»[emend: pe→pi; key v3 gives ~72 = pe, "peedra" is no word; place not identified]

**160R l5** de donde «amenaza»[disp: chose b ~g; emend: ta→me] a todas «partes»[disp: chose a (#tl pa)] «me»[disp: chose b ~g; emend: ta→me]

**160R l6** a dado «motibo»[emend: te→mo, ~x has no value mo in the key, t^ = mo; emend: ma→ti, f read "ti" 11 times in key; medium] de enbiar un regimiento holandes a

**160R l7** gante y «hecho»[emend: ho→he; ~d (ho) and ~6 are close signs; sense] marchar toda nuestra caualleria

**160R l8** «a»[supplied; the struck 8 (~8) after it, key v3 n, does not fit and is dropped as a null] esta uilla y siendo preciso «que»[disp: 97/47, same value que] V.E. uenga

**160R l9** a mandarla le «despacho»[disp: chose a] este espreso

**160R l10** para «decirle»[disp: ~37/~77, same value le in key v3] disponga luego con el «uizconde»[disp: a ~74 (key v3 no, "uinoconde" does not fit), b n4 not in key; supplied: z]

**160R l11** «de»[supplied: "de" is missing; the struck 8 stands here, key v3 n, which does not fit] «Cibourg»[disp: 93/43, same value ci] y marques de conflans

**160R l12** «que»[disp: 97/47, same value que] biuan de «buena»[emend: nou→bu; key v3 gives ~85 = nou ("nouena"), which does not fit] «correspondencia»[emend: the decode gives "correspondiencia"; an i dropped (cold check, 3 Dec)]

**160R l13** preuiniendo lo mismo V.E. a todos

**160R l14** los «gouernadores»[supplied: ~70 not in key = gouernador; cf. the clear text of the April letter] de esa «prouincia»[disp: chose b (14 ro)] y «que»[disp: 97/47, same value que] en caso

**160R l15** de «necesidad»[emend: orden→ne, reader 1 noted ~92 (orden) could be ~32 (ne)] se socorran unos a «otros»[emend: o→otro, key value of ~94 probably "otro" (also 0629 l14)]

**160R l16** «conforme»[disp: 99/94 same value; emend: co→fo, 99 read "fo" twice in key; emend: ta→me (~g)] la [?: ~80 not in key; perhaps "ocasion"] lo «pidiere»[disp: chose b (~n pi; a ~72 pe)]

{clear: a Don Miguel Suaú ordenara V.E. se quede en Brusas ... dexando los Restantes en Or[..]}

**161L l15** V.E. tomara su camino por anueres [?: one illegible group (both readers)]

**161L l16** [?: ~37/~33 (le/ni) + r; sense unclear] mas cubierto

{clear: y a d'hophem dira[..] ... muestra.}

**161L l22** el «mariscal»[emend: marcha→mariscal; "mer" is marcha 4 times in the key; sense: Marshal Bellefonds] de «Bellefond»[emend: co→fo (99)] (segun lo [?: group lost at the gutter]

**161L l23** «estos»[disp: chose a (~y es; b ~9 not in key)] auisos «que»[disp: 97/47, same value que] tengo de gueldres)

**161L l24** [?: "sando"; perhaps (pa)sando, though no group is missing on either reading] a «Mastrique»[supplied: ~13 not in key = ri; disp: 97/47, same value que] «con»[disp: 99/94] «que»[disp: 97/47, same value que] «aquella»[disp: 97/47, same value que; supplied: final a] «prouincia»[supplied: "pro" for one illegible group; one syllable stays missing]

**161L l25** «queda»[disp: chose a (97 que; b 92 ce)] libre por aora [?: one group seen by reader b only (190 is a null in key v3)]

**161R l1** anoche «tuue»[disp: chose a (~11 tu)] cartas de aluelda de «27»[emend: en→27; the code 27 is here the number, marked by the small λ sign after it] del

**161R l2** «pasado»[disp: chose a] en «que»[disp: 97/47, same value que] «me»[emend: a→me, g read "me" 6 times in key] «dice»[emend: el→ce, 42 read "ce" twice in key] «que»[disp: 97/47, same value que] «uaudemont»[emend: struck 8 (~8, key v3 n, "unaudemont" does not fit) dropped as null] se

**161R l3** auia encargado de la «defensa»[emend: que→fe; key v3 gives 97 = que ("dequensa"), which does not fit; both readers 97] de «Besanzon»[disp: chose b (44 zo; a 99 co)]

**161R l4** y «bourgomayne»[disp: chose b (84 bo); a name, not identified] de dola y «que»[disp: 97/47, same value que] el

**161R l5** «tenia»[disp: chose b (~33 ni)] la «campana»[disp: chose a] «que»[disp: 97/47, same value que] el «duque»[emend: que→duque; key v3 gives ~47 = que, "que el que de enguien" does not read; sense: the Duke of Enghien] de «Enguien»[disp: a 69 (t), b 64 (ai), neither fits; supplied: i] auia

**161R l6** tomado los puestos a la [?: reader b has an extra f (ma); then p ri {a|ta} ra; "primera" if ~g = me; sense doubtful] y «que»[disp: 97/47, same value que]

**161R l7** los auisos «que»[disp: 97/47, same value que] «tenia»[disp: chose b] ahora «an»[supplied: lone n read as "(h)an"] de estar esperando

**161R l8** al rey en «Dison»[disp: chose a (79 s; b 74 not in key); = Dijon] y por las cartas de

**161R l9** «Paris»[disp: chose a] se saue «que»[disp: 97/47, same value que] no «empezarian»[emend: en→em, 27 read "em" 12 times in key] «abrir»[emend: struck 8 (~8, key v3 n, "anbrir" does not fit) dropped as null]

**161R l10** la «trinchera»[supplied: ~111 after it not in key, dropped] hasta los «quatro»[supplied: λ after it dropped, a number mark] de este «con»[disp: 99/94]

**161R l11** «que»[disp: 97/47, same value que] «espero»[disp: chose b] «que»[disp: 97/47, same value que] el «duque»[emend: que→duque; key v3 gives ~47 = que; sense: the Duke of Lorraine] de lorena tendra «tiempo»[emend: ma→ti (f); emend: en→em (27)]

**161R l12** de entrar en la «prouincia»[disp: chose b] [?: ~46, key v3 qua; "qua lo haga" does not read] «lo»[disp: chose b (~39 lo; a 39 yo)] haga

**161R l13** como puede

{clear: Si el Baron de Roca fuere embiando los Cavallos limoneros ... Brus[el]as 9 de mayo 1674; signature Conde de Monterey}

## Where the cipher breaks down
As in v2, only in short stretches: 161L l15-16 (the four-line insert: "V.E. tomara su camino por anueres [?] [le/ni]r mas cubierto") and 161R l6 ("a la (ma) pri{a|ta}ra"). Key v3 makes two words worse that v2 read plainly: 97 = que breaks "defensa", and ~47 = que breaks "el duque de enguien" and "el duque de lorena". In this letter 97 is fe (defensa) and ~47 is duque (twice); key v3's values do not fit them.

## English summary
Unchanged in sense from the v2 reading. Condé has reached Tournai with a considerable force and is camping towards a "Puente de Piedra" (not identified), threatening every side; Monterrey has sent a Dutch regiment to Ghent and the cavalry to this town, and asks Villahermosa to come and command it, to make the Viscount of Sibourg and the Marquis of Conflans keep good correspondence, and to warn all the governors of the province to help one another. The second cipher block, now with "estos" read: Marshal Bellefonds, according to these reports from Guelders, is going to Maastricht, so that province is free for now; Alveyda's letter of the 27th says Vaudémont took charge of the defence of Besançon and "Bourgomayne" of Dole, Enghien has taken posts, and the King is expected at Dijon; letters from Paris say the trenches would not be opened before the 4th, so the Duke of Lorraine should have time to enter the province. The closing words ("[~46] lo haga como puede") stay unread.
