# Cobham 1588: four of the five unresolved words of R8496 (Brice Dudout, with Claude, 22 Dec 2026)

**Result: a probable value for four of the five words of R8496 (f. 96v) that were unresolved on 3 Dec. No word becomes sure:
sure words stay 10 of 32 = 31%. By sense: 30 of 32 (10 sure, 20 probable, 1 restored, 1 unresolved). The class does not change: decoded, not read.**
Text only: no DECODE image or crop is published here (cite "DECODE R8496", "DECODE R8490").

## Order of work, and what is not blind
1. `frozen/reread-2212/PROTOCOLE.md` (French) was hashed before any calculation and before any image was opened in this session. It
   holds *Barney*, *servant* and *on*. These came from reading our frozen rows by eye, with the published readings known.
2. Measure 1 was run once (`mesure.py`, `mesure_out.txt`).
3. The images were opened. They gave two new hypotheses (*treters*, *Wauce*) and one for R8490 (*handes*). These are **post hoc**.
   They were written in `ADDENDUM-2.md` and hashed before measure 2 (`mesure2.py`, `mesure2_out.txt`).
4. *on* had been taken without a control of its own. `ADDENDUM-3.md` was hashed, then measure 3 was run once (`mesure3.py`,
   `mesure3_out.txt`). *on* failed, so it was withdrawn.

There is no outside time stamp. The sign values are those already published; none was added. The frozen files are unchanged.

Controls: 200 keys with the value sets permuted between signs, and 200 lexicon words of the same length (list `wordfreq.tsv`). The limit,
fixed in advance, was 2/200 for each. The four words below that are graded probable passed both at 0/200. This says that the spelling is not a chance fit. It does **not** say that the word is right: for a
word spelled from the signs, distance 0 is built in. The sense in the clear text carries the choice.

## The words

| id | signs (as seen on 22 Dec) | gives | reading | grade | evidence and doubt |
|---|---|---|---|---|---|
| C11b | `B Q V V I N Γ X` | b-a-r-r-i-n-e-y | {Barney} | probable | "what order yow have gyven for *captan* …". *barney* is glossed three times on f. 78r (R8489), and Captain Edward de Barney is in the letters of March 1588 (`../../harley287/NOTES.md`). Doubt: one i too many and r doubled (distance 2) |
| C02d | `A Q V u c A` | s-a-r-v-a-t | {servant} | probable | same first four signs as C04a `A Q V u Q N A` *sarvant*, one line below. Doubt: n is missing; with Q read as 7 the signs also fit *serves* |
| C02b | `R N` | o-n | ‹on› | unresolved | *on* = one would fit ("with *on* … *sarvat*"), but it failed its control: 3/200 permuted keys also give it (limit 2/200; 0/145 two-letter words). Two signs are too few to test. Not counted |
| C08b | `A V Γ A 7 V A` | t-r-e-t-e-r-s | {treters} = traitors | probable | "and rather *crafti treters*". The last sign is a word-final Λ with a hook, touching a loop of the clear line below; our frozen row had `{P\|Y}`. *treter[?]* was already in Prabal Gupta's addendum. Post hoc |
| C06d' | `W v u 8 Γ` | w-a-u-c-e | {Wauce} | probable | the last sign has the foot and right-hand bar of Γ (= e), not of ꞇ (= o), which our frozen row had. *Wauc[e]* was already in Prabal Gupta's addendum. "letters for the Ladi Wauce" may be a Lady Vaux: a guess on the name, not checked. Post hoc |

C10a `F L Q 8 E` stays restored: *flace* for *false*. The clear before it, "can sett a good face", supports the sense.

Cipher in context: "… *with ‹on› {France} {sarvat}* …", "a carier *of letters for {the} Ladi {Wauce}*", "and rather *{crafti} {treters}*,
their *{witte}* …, how *[false] so {ever}* yt ys", "what order yow have gyven for *{captan} {Barney}*".

## R8490, f. 80r l. 10: a proposal, not counted
`L U N 8 7 A` after the code of the States may be *handes*: "leyvyng theym *{in} the [States] [handes]*, for what chargyes so ever
yow bestow … yt will *not be {kept}*". On the image the first sign has the bar of ϸ (h) and looks like the ϸ of *the* on the same line.
The fifth sign is an 8 (= c) where d is needed. Two changes: restored at best, and not counted. The key as it stands gives *lances*.
C01, C03g, C13a, C13c and C15 stay unresolved: the lexicon search gave no word that fits.

## Six signs checked by the contributor (22 Dec, after the grades above)

Brice Dudout, who declares not having seen the expected reading, was shown six signs from the images, each with two example forms
in shuffled order (and "neither" or "cannot tell"). The effect of each answer was written before the answers. This is one
reading by the contributor, with a forced choice: a hint only. It changes no grade and no count.

| question | sign | form chosen | the reading needs |
|---|---|---|---|
| Q1 | C08b, last (*treters*) | Λ | Λ: agrees |
| Q2 | C06d', last (*Wauce*) | Γ | Γ: agrees |
| Q3 | C11b (*Barney*) | I | I: agrees |
| Q4 | R8490 l. 10, first (*handes*) | ϸ | ϸ: agrees |
| Q5 | R8490 l. 10, fifth (*handes*) | 8 (= c) | ∞ (= d): **does not agree** |
| Q6 | C02d, second (*servant*) | Q (= a) | Q: agrees |

*handes* therefore stays a proposal, not counted.
