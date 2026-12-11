# 0916_f174: Monterrey to Villahermosa, folio 174r-v (images 178R, 179L), probably Brussels 16 September 1674: re-read with key v3

Reader W3a (Claude, AI agent), 3 Dec 2026. Input: `decryption/0916_f174.txt` (key v3 decode of blind readers bare_R1 and bare_R4 on `0916_178R.tsv`), read against the v2 reading (`reading/0916_f174_reading.md` as it stood before this commit; it is in the git history) (W1, 2 Dec 2026). Codes matched by aligning the v2 and v3 decodes group for group. No image opened. Key v3 was tested once after this reading was written: it passed held-out test H3 on the second letter of 2 Apr 1674 (0.9041 against a best control of 0.3342); nothing here was checked against a period decipherment. Date as in v2 (no date line; the clear text fits mid-September 1674). Many groups at the right edge of 179L are lost in the gutter.

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 403 | 326 | 12 | 8 | 48 | 9 | 100 | 54 | 17 |

Group counts from the v3 decode header; word counts by `reading/W3/count_words.py` (94 / 60 / 17 for the v2 reading).

changes from the v2 reading: departure to plain: general (178R l20; ~69), acudir (178R l20; 95 = cu), que (178R l21; 97 = que, no emendation needed), hazer (179L l15; 195 = hazer), iuzgo (179L l19; 73 = z), principe (179L l21; 153), billneue (179L l9; sign d = e in key v3 gives "billneue", = Villeneuve, where v2 had supplied f for «Bilneuf»); plain to departure: «referida» (179L l22; 97 = que in key v3 gives "requerida", see the note there). Departures with a changed note: «thesorero» (~6 is now mprehe, does not fit), «ofrecer», «cifra», «francisco» (sign d is now e in key v3, does not fit; f by sense), «Artois» (~z is now os, "artoos" does not fit), «tiene» (reader a's ~72 now pe), «demuestran» (~k now mu; only the missing t is supplied), and every `{que|que}`, `{no|no}`, `{ci|ci}`, which stay `disp` with the same value under two codes. The unread stretch at 179L l19 now decodes "n o so" (~82 n, 5 o) and stays unread.

Conventions as in `0509_reading.md`: plain words = agreed groups with key v3 values unchanged; «word»[...] = word with a departure (`disp` a = bare_R1, b = bare_R4; `emend`; `supplied`); `[?: ...]` = unread.

## Text

{clear, 178R l1-18: Veo por la Carta de V.E. de ayer Como havia llegado por la tarde sobre Audenarda ... y assimismo que llevo dinero para que D[o]n Fran[cis]co de Zamora lo distribuya en lo que hay? (se necessitare}

**178R l19** tambien ha «pasado»[emend: to→pa; t read where #tl (pa) is meant] a gante el «thesorero»[disp: chose a (~6); emend: mprehe→he, key v3 gives ~6 = mprehe (one agreeing case in the key), only "he" fits; b ~d ho]

**178R l20** general desmotes con orden de acudir

**178R l21** a [?: "ll quatro": ~10 (ll) and 4 (quatro); sense unclear] para «facilitar»[supplied: ~381, a struck group, dropped as cancelled] «lo»[emend: li→lo; ~38 read where ~39 (lo) fits, the 8/9 slip] que se pudiere

**179L l1** «ofrecer»[emend: e→f; sign d is e in key v3 ("oerecer"), which does not fit, f by sense (also francisco l8); disp: chose a (92 ce)] y «remitir»[emend: ma→ti, f read "ti" 11 times in key] [?: group lost at the gutter, reader a]

**179L l2** los auisos «que»[disp: 97/47, same value que] «tubiere»[disp: chose a (~11 tu)] y los «que»[disp: 97/47, same value que] [?: group lost at the gutter]

**179L l3** boy «sugiriendo»[supplied: ~27 not in key = gi; low] con «que»[disp: 97/47, same value que] puede [?: group lost at the gutter]

**179L l4** corresponderse «con»[disp: chose b (94 co; a 29 on)] el para «que»[disp: chose b (47); a has 97 and a lost group]

**179L l5** la misma uia «me»[disp: chose b ~g; emend: ta→me] halle yo «imformado»[emend: co→fo, 99 read "fo" twice in key; supplied: "do" for the group lost at the gutter]

**179L l6** de todo pues [?: 112 not in key; perhaps "como"] «no»[disp: ~74/~34, same value no] «tiene»[emend: ma→ti (f); disp: chose b (~32 ne; a ~72 pe)] «cifra»[emend: e→f, sign d is e in key v3 ("ciera"), which does not fit] de [?: group lost at the gutter; reader b ~70, perhaps "gouernador"]

**179L l7** podran suplir esta falta «las»[disp: chose b (x s)]

**179L l8** don «francisco»[emend: e→f, sign d is e in key v3 ("erancisco"), which does not fit] «pardo»[disp: chose a (#tl pa)] y el «cabaero»[disp: chose b (81 ba); disp: chose b (14 ro); perhaps "caballero" with ll left out]

**179L l9** billneue

**179L l10** «ya»[emend: la→ya, 36 read "ya" 4 times in key] «considero»[disp: chose b (14 ro)] en ese campo «los»[disp: chose b (x s; a lost)]

**179L l11** «comboyes»[supplied: "co"; decoded "m bo ye s"] «artilleria»[supplied: 198 not in key; "artille" by sense, low] «gastadores»[supplied: "s" for the group lost at the gutter]

**179L l12** todas las demas «preuenciones»[disp: chose a (k o; b h muda); disp: chose b (~32 ne; a lost); supplied: s]

**179L l13** «que»[disp: 97/47, same value que] dependian de mi y los [?: group lost at the gutter]

**179L l14** «racticos»[emend: ma→ti (f); disp: 99/94 same value; perhaps "(p)racticos"] de [?: 111 not in key] «que»[disp: 97/47, same value que] se han podido [?: group lost at the gutter (reader b ~8, now n); then r]

**179L l15** «con»[disp: 99/94] que no «me»[emend: a→me, g read "me" 6 times in key] «queda»[disp: 97/47, same value que] «que»[disp: 97/47, same value que] hazer mas de

**179L l16** «atender»[supplied: "a" for the group lost at the gutter (reader a)] si los enemigos se «empenan»[emend: en→em (27)]

**179L l17** «encaminarse»[the "en" is the last group of l16] al «Artois»[emend: os→is; key v3 gives ~z = os ("artoos"), which does not fit; other values seen for ~z include is, ys] «como»[disp: 99/94; disp: chose b (t^ mo; a ~i not in key)] «demuestran»[supplied: t, missing]

**179L l18** esas cartas («que»[disp: 97/47, same value que] remito a V.E. [?: 112 not in key]

**179L l19** iuzgo [?: ~82 (n) and 5 (o), "no", sense unclear]so de su «contenido»[disp: 99/94]) [?: group lost at the gutter; reader b 17 se]

**179L l20** [?: "mo sa r", sense unclear] yo «hacia»[disp: 93/43, same value ci] gante y si en [?: group lost at the gutter]

**179L l21** [?: "lo {te|ma}s {a}mo re n te"; sense unclear] «que»[disp: 97/47, same value que] el principe de conde se [?: group lost at the gutter]

**179L l22** «arrimare»[supplied: "a(r)" for the lost group; disp: chose a (12 re)] a la «parte»[disp: chose a] «referida»[emend: que→fe; key v3 gives 97 = que, "requerida", a word but weak here ("the required side"); "referida" ("the side referred to") is the v2 reading and fe is 97's other value in the key] de [?: a 29 on / b 24 uo, then a lost group; perhaps "de nueuo"]

**179L l23** «cargara»[perhaps "(en)cargara"] V.E. «que»[disp: 97/47, same value que] apriete quanto «pudiere»[supplied: "diere" for the lost group]

**179L l24** al de orange para «que»[disp: 97/47, same value que] acaue de «resoluer»[supplied: "l" for the group lost at the gutter; the "ue" is the lone 22 on l25, reader a only]

## Where the cipher breaks down
As in v2: not in the cipher itself, but at the gutter of 179L, plus three short unread stretches: 178R l21 "a ll quatro" and 179L l19-21 "[112] iuzgo no so ... mo sa r yo ... lo te s a mo re n te". Key v3 sign d = e fits "billneue" but not "ofrecer", "cifra" or "francisco" in this letter, so sign d may stand for two letters or two signs were transcribed alike.

## English summary
Unchanged in sense from v2. The treasurer-general Desmotes has also gone to Ghent with orders to help; Villahermosa should send the reports he receives, so that Monterrey is informed of everything by the same route; since someone ([112]) has no cipher, Don Francisco Pardo and the "cabaero" Billneue (Villeneuve) can make up for it. Monterrey takes the convoys, artillery (supplied), pioneers and other preparations to be in that camp already, and has only to watch whether the enemy heads for Artois, as the enclosed letters show. If the Prince of Condé draws near the side referred to, Villahermosa is to press the Prince of Orange to make up his mind. "General" and "iuzgo" now rest on key v3 values.
