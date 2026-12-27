# The f with a bar is a sign of its own: i, not *que*

26 Dec 2026. AI agents for Andrew Beling; no person has checked it.

**What was wrong.** The readers wrote two signs as `f`. One is a tall stroke with a tick at the left of its top and a long swept
tail, without a bar: *que* (388 of the f in the key v9 training, and the sign that `naming/NAMING_RULE_jf.md` settled as f).
The other has a bar right across the stem, a top bent to the right and a short hooked foot, like a printed long f. It is rarer,
and the key gave it *que* too. An independent checker of the 1672 letter noticed it in *Reyna* (195R line 15).

**What the second sign means.** Ten places where a translation of the time gives the word (image, side, line):

| place | cipher | translation of the time | value |
|---|---|---|---|
| Mss/2411 143 L l20 (30 Jan 1676) | p 19 m **f** 36 5 76 y | los accidentes | i |
| Mss/2411 143 L l21 | [43 lost at the end of l20] 5 ed h 28 **f** 9 | conseguir | i |
| Mss/2411 143 R l8 | 43 5 ed h 28 **f** 9 | conseguir | i |
| Mss/2411 145 L l3 | ed h 12 **f** 9 | a seguir | i |
| Mss/2411 145 L l12 | 6 en 40 **f** 45 | recayga | y |
| Mss/2411 10 R l22 (26 Feb 1676) | p **f** ap 43 al in p | idea imaginaria | i |
| Mss/2411 11 R l3 | ap 13 **f** ap | buena maxima | i |
| Mss/2411 11 R l9 | ap 5 **f** ap (5 = n; 13 = x is expected) | esta maxima | i |
| Mss/2414 139 L l13 (27 Mar 1675) | et [lost] 13 **f** ap | esta maxima | i |
| Mss/2414 140 L, postscript | ap 13 **f** ap y | maximas | i |

Two more were found afterwards by an independent checker, who saw the bar on both; they were not in the blind test: Mss/2410 218 L l18
(9 Oct 1675, `43 5 ed h 28 f 9`, "podido conseguir") and Mss/2411 221 R l1 (11 Mar 1676, `48 un f 76 9`, *Ruyter*, y).

**Blind test.** Tiles of these ten places, of the sign in *Reyna*, and of fourteen places on the same pages where the f is *que*
were given to two new AI readers, shuffled differently, with no word of what was asked but "is it one kind of sign or more than
one?". Both made two kinds, and the same two: the ten and the *Reyna* sign with a bar, the fourteen without. No tile was put
in the wrong kind by either.

**The other letters.** Every hole of the thirteen counted letters whose groups include an f was then cut from the images (27 places,
and 12 more f on the same lines) by an AI agent that knew the transcription, and sorted by two further blind readers. The
three agree on 15 barred signs, listed with the sign of *Reyna* in `transcription/fbar_2026-12-26.tsv`. With i they give *juicio* (twice),
*conseguir*, *Monterei*, *caiga* (in both copies), *oi*, *proxima*, *cuidado*, *mui*, *imaginables*, *Coimans*, *paises*, and the ends
of two words that begin in a lost group (*...uiendo*, *...iendo*). None of the plain signs is needed as i.
Not changed: Mss/2410 124 L l6 (`f ap 5 y`, the end of a second *Coimans*), barred to the first agent, a different sign to both blind
readers (changed later the same day, see the next section); Mss/2409 245 L l20 and 276 L l23, in the gutter; Mss/2409 247 L l21 (`t? f 6`, *consiguio* by sense), barred but not
in the blind set.

**Every f of the thirteen letters** (26 Dec 2026, asked for by the maintainers, PR #4301). An AI reader who saw neither the key nor our names looked at every f of the thirteen
letters and of the letter of 11 Sep 1675 (386 places), under a rule written beforehand (`verification/f_check/PREDICTION.md`). It named all 17 barred signs of the counted text barred, and 353 of the plain
ones plain. Seven were left: six looked otherwise to it, one is cut in the gutter. A second blind reader got these seven shuffled among the 17 barred, 17 of the plain, 7 `y` and 7 `p`: it named all 48 known
signs as we had them, and gave the same other name as the first reader for the six. By the rule those six are changed (`transcription/f_check_2026-12-26.tsv`): three are `y`, two are `p`, one is barred.
The sense was looked at afterwards, and fits at all six: *no obstante*, *los mas que se pueda*, *a V.E.*, *desde*, *añadiendo*, *Coimans*. Most of the six names carry a question mark. For the *Coimans* place two
earlier blind readers had seen a different sign. No plain f is *i*. The nine places of 11 Sep 1675 were given to the reader with the wrong page (our mistake); the agent that led the work looked at
them on the right one: all plain. That letter is not in the count.

**What was not done.** The training of key v9 still has the two signs as one code; the value of `f` is
*que* either way. In the key the sign is `sg_fbar`, in the transcriptions `#fbar`.
