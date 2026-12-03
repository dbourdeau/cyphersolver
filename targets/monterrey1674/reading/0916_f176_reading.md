# 0916_f176: Monterrey to Villahermosa, Brussels 16 September 1674 (folio 176r faded and 177r fresh-ink copy; images 180R and 181R)

Reader W1 (Claude, AI agent), 2 Dec 2026. Input: `reading/0916_f176.txt`. First reader = bare_R4 on the fresh-ink copy (177r, file `bare_R4/0916_181R.tsv`); second reader = bare_R1 on the faded 176r (`bare_R1/0916_180R.tsv`). So the two "readers" here are two readers of two copies, and some disagreements may be real differences between the copies. Aligned codes in `reading/W1/0916_f176_aligned.tsv`. No image opened. Key v2 was untested when this was written (it passed held-out test H2 on the 27 Sep letter, 3 Dec 2026 UTC; note added at the integration of PR #1199).

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 116 | 78 | 2 | 7 | 29 | 0 | 25 | 22 | 2 |

Conventions as in `0509_reading.md`: plain words = agreed groups with key values unchanged; «word»[...] = word with a departure (`disp` a = 177r reader bare_R4, b = 176r reader bare_R1; `emend`; `supplied`); `[?: ...]` = unread. The second copy is faded and its reader marked 29 groups as doubtful, so most `disp` choices go to a.

## Text

**181R l1** hazer el «detachemant»[disp: chose b (87 de; a 83 bi); supplied: ~12 not in key = che; 69 not in key = t] «que»[disp: chose a (47; b 17 se)] ha de «cubrir»[first copy only: 95 b ri r; the faded copy shows two illegible groups; supplied: 95 = cu]

**181R l2** «nuestras»[supplied: 69 = t] [?: 163 not in key, then s; perhaps "plazas"] «procurando»[disp: chose a (14 ro); supplied: 95 = cu] asimismo

**181R l3** «V.E.»[disp: chose a (179; b 170 not in key)] «que»[disp: chose a] este se componga de

**181R l4** «tropas»[supplied: 69 = t; disp: chose b (#tl pa)] «nuestras»[supplied: 69 = t; disp: chose a (s)] y «que»[disp: chose a] «lo»[disp: chose b (~39 lo; a ~79 not in key)] sea el «cabo»[disp: chose a (84 bo)]

**181R l5** «que»[disp: chose a] las «mandare»[disp: chose a (86 da; b 66 not in key)] asi para el «meior»[disp: chose a (~g; b y es); emend: ta→me, ~g read "me" 8 times in key; disp: chose a (~19 io; b ~10 ll)]

**181R l6** «acierto»[the a is the last group of l5; disp: chose a (t to; b ~x te)] como para «que»[disp: chose a] no hagan el dano

**181R l7** «que»[disp: chose a] causarian «en»[disp: chose a] «tierras»[disp: chose a (f; b ~x te); emend: ma→ti, f read "ti" 11 times in key] de [?: ~95 not in key (b illegible)] «alemanes»[disp: chose a (y es; b has no group)]

**181R l8** y «holandeses»[disp: a ~20 iu, b ~24 go; emend: → holand, probably ~90 (holand) misread by both; disp: chose a (3 e; b 7 null)]

{clear: g[uard]e Dios a V.E. m[ucho]s a[ño]s Como deseo Bruselas 16 de S[eptiembr]e 1674; signature, address to Villa Hermosa}

## Where the cipher breaks down
It does not. The two copies agree well in sense; only "[163]s" and "de [~95]" are unread.

## English summary
The letter is the enciphered close of an order: Villahermosa is to make the detachment that is to cover "our [163]s" (perhaps "plazas"), seeing to it that it is made up of our own troops and that the officer commanding it is also ours, both for the best outcome and so that they do not do the damage that [~95] Germans and Dutch would do in the country. The date and signature are in clear (Brussels 16 September 1674). Words resting on proposed values: "detachemant", "cubrir", "procurando", "nuestras", "tropas". Note for the orchestrator: bare_R1's notes say the clear text on folio 175r (image 179R, not transcribed) ends "...en tierras Alem.s y Holandeses", the same words as the end of this cipher; this cipher may be an enciphered copy of the end of 175r, which would give a ready check of key v2 and of the proposed values here.
