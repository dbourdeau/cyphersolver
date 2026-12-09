# 0916_f176: Monterrey to Villahermosa, Brussels 16 September 1674 (folio 176r faded and 177r fresh-ink copy; images 180R and 181R): re-read with key v3

Reader W3a (Claude, AI agent), 3 Dec 2026. Input: `decryption/0916_f176.txt`, read against the v2 reading (`reading/0916_f176_reading.md` as it stood before this commit; it is in the git history) (W1, 2 Dec 2026). First reader = bare_R4 on the fresh-ink copy (177r), second reader = bare_R1 on the faded 176r, so some disagreements may be real differences between the copies. Codes matched by aligning the v2 and v3 decodes group for group. No image opened. Key v3 was tested once after this reading was written: it passed held-out test H3 on the second letter of 2 Apr 1674 (0.9041 against a best control of 0.3342).

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 116 | 85 | 2 | 0 | 29 | 0 | 26 | 23 | 0 |

Group counts from the v3 decode header; word counts by `reading/W3/count_words.py` (25 / 22 / 2 for the v2 reading).

changes from the v2 reading: departure to plain: nuestras (l2; 69 = t); unread to departure: «plazas» (l2; 163 = aplaza in key v3, emended to plaza), «sumagestad» (l7; ~95 = sumagestad in key v3, reader a only). Departures with a changed note: «detachemant», «cubrir», «procurando», «tropas», «nuestras» (l4) no longer rest on supplied values (~12, 69, 95 now in key), only on disputes; «mandare» (reader b's 66 is now u); «lo» and every `{que|que}`, which stay `disp` with the same value under two codes.

Conventions as in `0509_reading.md`: plain words = agreed groups with key v3 values unchanged; «word»[...] = word with a departure (`disp` a = 177r reader bare_R4, b = 176r reader bare_R1; `emend`; `supplied`); `[?: ...]` = unread.

## Text

**181R l1** hazer el «detachemant»[disp: chose b (87 de; a 83 bi)] «que»[disp: chose a (47; b 17 se)] ha de «cubrir»[first copy only: 95 b ri r (95 = cu in key v3); the faded copy shows two illegible groups]

**181R l2** nuestras «plazas»[emend: aplaza→plaza; key v3 gives 163 = aplaza (3 of 3 in the key), "nuestras aplazas" does not read; s follows] «procurando»[disp: chose a (14 ro)] asimismo

**181R l3** «V.E.»[disp: chose a (179; b 170 not in key)] «que»[disp: 47/97, same value que] este se componga de

**181R l4** «tropas»[disp: chose b (#tl pa)] «nuestras»[disp: chose a (s)] y «que»[disp: 47/97, same value que] «lo»[disp: ~79/~39, same value lo] sea el «cabo»[disp: chose a (84 bo)]

**181R l5** «que»[disp: 47/97, same value que] las «mandare»[disp: chose a (86 da; b 66 = u in key v3)] asi para el «meior»[disp: chose a (~g; b y es); emend: ta→me, ~g read "me" 8 times in key; disp: chose a (~19 io; b ~10 ll)]

**181R l6** «acierto»[the a is the last group of l5; disp: chose a (t to; b ~x te)] como para «que»[disp: 47/97, same value que] no hagan el dano

**181R l7** «que»[disp: 47/97, same value que] causarian «en»[disp: chose a] «tierras»[disp: chose a (f; b ~x te); emend: ma→ti, f read "ti" 11 times in key] de «sumagestad»[disp: chose a (~95 sumagestad; b illegible); = su Magestad] «alemanes»[disp: chose a (y es; b has no group)]

**181R l8** y «holandeses»[disp: a ~20 iu, b ~24 go; emend: → holand, probably ~90 (holand) misread by both; disp: chose a (3 e; b 7 null)]

{clear: g[uard]e Dios a V.E. m[ucho]s a[ño]s Como deseo Bruselas 16 de S[eptiembr]e 1674; signature, address to Villa Hermosa}

## Where the cipher breaks down
It does not. With key v3 no stretch stays unread; "plazas" rests on an emendation of 163 and "sumagestad" on the fresh copy alone.

## English summary
Villahermosa is to make the detachment that is to cover "our plazas" (strongholds), seeing to it that it is made up of our own troops and that the officer commanding it is also ours, both for the best outcome and so that they do not do the damage that Germans and Dutch would cause in His Majesty's lands. The date and signature are in clear (Brussels 16 September 1674). The v2 note still holds: the clear text of 175r reportedly ends "...en tierras Alem.s y Holandeses", which this cipher may copy.
