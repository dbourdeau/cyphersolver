# R8496: f. 96v, Lord Cobham to Walsingham, Bourbourg, 9 June 1588 — cipher words re-read (Brice Dudout, with Claude; revised 3 Dec 2026)

**22 Dec 2026:** four of the five words unresolved below now have a probable reading (`reread_2212_en.md`): *servant*, *Wauce*,
*treters* (traitors), *Barney*. By sense 30 of 32 (10 sure, 20 probable, 1 restored, 1 unresolved); sure words unchanged, 10 of 32 = 31%. The class does
not change. The table and counts below are those of 3 Dec.

**Status (3 Dec): read in part. 26 of 32 cipher words read by sense = 81% (10 sure, 16 probable, 1 restored, 5 unresolved).**
This is below the 95% bar (the cipher of R8496 is 159 signs in all). The document stays "decoded, not read"; 81% is the
share of cipher words read by sense. Counted by the README rule of 19 Nov 2026 (only sure words are read): **10 of 32 =
31%** (7 of 30 = 23% before 3 Dec 2026). Maintainer review, 3 Dec 2026: the "300 characters" floor cited here earlier is not
a rule of the repository; the short-text floor (under 40 cipher words, at most 2 holes) does not apply with 22 holes. Text only: no DECODE image or crop is published here
(cite "DECODE R8496").

The first version (13 Nov 2026) gave 18 of 30 = 60% (7 sure, 11 probable, 1 restored, 11 unresolved). It is kept in git history
and, in French, in `frozen/LECTURE-R8496.md`. The changes are explained below; they rest on hashed addenda kept beside the
frozen files, which are not changed.

## Why the count went from 18/30 to 26/32

1. **Adjudication of PR #1140 (2 Dec)** (`adjudication_PR1140_en.md`; French reference `frozen/ADDENDUM-ARBITRAGE-PR1140.md`, SHA-256 `96c32900…c71c`):
   - Γ = e, glossed on f. 89r (*entend*, *Pretend*, *proceed*); the same Γ is a in *France*, so Γ = e/a.
   - L = p (glossed on f. 89r per Prabal; grade A on our side since R8495).
   - ρ = m by sense (Westmorland), grade B.
   - X = y, from our own calibration on f. 89 ("may" = ∝ U X).
   - The clear postscript of f. 96v, "yow : w^t hym comyth one roper", makes *Roper* sure.
   - Inside our own sets `{Q|7}`, `{7|T}`, `{8|P}`, Prabal's choices are counted as probable only (the shape does not decide).
2. **Blind shape plate of 2 Dec** (`plate_0212_en.md`; French reference `frozen/ADDENDUM-PLANCHE-0212.md`, SHA-256 `002787b9…c8ef`;
   3 of 3 controls passed):
   - C04b S = h, so *Ihon* becomes sure.
   - C06d = Q, so *Ladi* becomes sure.
   - C02b = R is confirmed, so ‹on› stays unresolved.
3. **Why 32 words and not 30.** The frozen line C06 (f. 96v l. 4) is `R F | L E A A E V A | F c V A h r L {Q|7} O I W {U|v} u 8 R`.
   On 13 Nov we cut its last run into two words: *forth* (`F c V A h`) and one unresolved group (`r L {Q|7} O I W {U|v} u 8 R`).
   With Γ = e (the sign we wrote r), the same signs divide into four words:
   - `F c V` = *for*;
   - `A h r` = *the*;
   - `L {Q|7} O I` = *Ladi*;
   - `W {U|v} u 8 R` = still unresolved.

   That gives 2 more words (30 -> 32). No sign is added, removed or changed: only the word division. It is the division
   Daniel had already proposed for this place ("for the …", l. 4). On the old division the count would be 24/30 = 80%.

## Cipher words (32)

Grades: sure = from the key with no change; probable {x} = one derived or set value, sense clear; restored [x] = two or more
signs changed (not counted as read); unresolved ‹…›.

| id | signs (frozen) | reading | grade | reason |
|---|---|---|---|---|
| C01a | A h 7 | the | sure | |
| C01b | r V L L E | {Erlle = Earle} | probable | Γ = e (gloss f. 89r), but the same Γ = a in *France* |
| C01c | R F | of | sure | |
| C01d | W 7 A A Y u V L {Q\|7} I O | {Westmurland} | probable | ρ = m; one sign differs (I for n) |
| C01e | L U A A T D | {passed} | probable | |
| C01f | B X | {by} | probable | B = b (A), X = y (f. 89 calibration); *passed by* |
| C02a | W I A h | with | sure | |
| C02b | R N | ‹on› | unresolved | *within* would need R = i; the plate confirmed R |
| C02c | F V r N 8 E | {France} | probable | Γ = a (B) |
| C02d | A {Q\|7} V u c A | ‹…› | unresolved | |
| C03 | V c L 7 V | Roper | **sure** | c = o (frozen key), L = p (A); the clear postscript says "one roper" |
| C04a | A {Q\|7} V u {Q\|7} N A | {servant} | probable | |
| C04b | I S R N | Ihon | **sure** | plate: S has the h shape (ϸ, frozen key) |
| C04c | L V 7 X A A | {preist} | probable | |
| C05 | A V 7 A A {Q\|7} Y | {treater} | probable | |
| C06a | R F | of | sure | |
| C06b | L E A A E V A | letters | sure | |
| C06c | F c V | for | sure | new division (see 3 above) |
| C06c' | A h r | {the} | probable | Γ = e |
| C06d | L {Q\|7} O I | Ladi | **sure** | plate: Q (= a, A); O = d (A) |
| C06d' | W {U\|v} u 8 R | ‹Wauco› | unresolved | |
| C07a | W V I A A T N | {written} | probable | |
| C07b | N A R | {into} | probable | |
| C07c | {7\|T} N G L {Q\|7} N O | {England} | probable | |
| C08a | {8\|P} V {Q\|7} F A I | {crafti} | probable | all values frozen or grade A; `{8\|P}`, `{Q\|7}` by sense |
| C08b | A V r A {7\|T} V {P\|Y} | ‹treter + 1 sign› | unresolved | last sign not explained |
| C09 | W I A A E | {witte} | probable | decodes with no change; *wit* (sense to be checked against the clear) |
| C10a | F L {Q\|7} 8 E | [false] | restored | metathesis + c = s (2 changes); not counted |
| C10b | A R | so | sure | Λ = s/t (set); *so ever* |
| C10c | {7\|T} u V | {ever} | probable | one letter missing |
| C11a | {8\|P} {Q\|7} L A c N | {captan} | probable | |
| C11b | B {Q\|7} V V {I\|W} N r X | ‹B…› | unresolved | |

**Counts: 32 words; 10 sure, 16 probable, 1 restored, 5 unresolved -> 26/32 = 81% read by sense.**

## Running text (cipher in bold, clear from our quick transcription, uncertain)

*… the Bastill, and the Arsenal, in their hands.* **the {Erlle} of {Westmurland} {passed} {by}** *ys himself … arryved(?)*
**with ‹on› {France} ‹…›** *o^r they … hath informed yow, of* **Roper** *and of his* **{servant} Ihon {preist}** *a doller(?) …*
**{treater}** *, and a tarrie(?)* **of letters for {the} Ladi ‹Wauco›** *and that sondely(?) …* … *that he hath*
**{written} {into} {England}** *the … : P and he … and rather* **{crafti} ‹treter…›** *thys* **{witte}** *, ther may sent a good
fare(?) … how* **[false] so {ever}** *y^t ys / I pray let me knowe by yow … what order you take for* **{captan} ‹B…›** *I pray let
me here from yow.* Postscript in clear: "… yow : w^t hym comyth one roper".

## Summary

After the news from Paris (the Bastille and the Arsenal in the Leaguers' hands), Cobham reports in cipher that the Earl of
Westmorland has passed by, with something about France; he names Roper and his servant, a priest called Ihon (John), a "treater"
(negotiator), letters for "the Ladi …", and someone who has written into England; he asks what order Walsingham takes for a
captain ("captan B…"). The clear postscript confirms that "one Roper" comes with the bearer. Read in part (81% of cipher words).
