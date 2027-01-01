# Marburg 1635: cipher passage in a Thirty Years' War letter (DECODE R4500)

Status: read in part (78 of 91 cipher words, 85.7%, strict count of 24 Dec 2026, with Landtstand counted a hole by
maintainer decision the same day; see the last section).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

24 Dec 2026, escalation pass of this project (period alphabet applied to both copies; strict recount).
- **Strict recount first.** Lines 8-14 had been counted 46 of 46 from the normalised reading of the rebuilt key,
  which supplied letters at five places. With the period alphabet (`texts/key.md`) applied sign by sign
  (`decode_period.py`, `texts/R4500_R4536_period_decryption.txt`) the signs of both copies give "nichan" (nicht),
  "allerhocstg'" (allerhöchstg.), "maiesten" (Maiestet), "uaiern" (Baiern) and "afl" (fal): five holes. They also give
  "auf" (2 = f) and "und es an" where the old reading had "aus" and "dessen". Word table `texts/R4500_l08-14_strict.txt`:
  47 words, 42 read. The starting figure was therefore 70 of 92 (76.1%), not 75 of 92.
- **Lines 1-7 re-read from the signs of both copies**, with the period decipherment as a guide only
  (`r4536/reading_l01-07_strict.txt`): 44 words, 37 read, 7 holes (was 46/29/17; 36 read and 8 holes after the maintainer decision, last section). What moved:
  - "zur": R4536's 0 carries two marks (z in the alphabet), seen on image 0248 under the decipherer's z, which he wrote
    over an n. R4500 has a plain 0.
  - "Landtstand" (the estates): R4500 gives W = t where R4536's W carries two dots (no value; the decipherer wrote H),
    and R4536 gives a clear 0 where R4500's sign looks like a 0 crossed by a stroke of the gloss above.
  - "fast begriffen": 2 = f (the alphabet's small 2) for three of the 2s; with r the run gives "rast begrirren", no
    German (lexicon check). Replaces "[?das] [?begehren]".
  - "dagegen": R4500's signs (plain 5) and R4500's own gloss; it replaces "[?Stände] gegen", whose "ren" belongs to
    begriffen.
  - "was an [?dessen]": R4536's M 5 S 5 0 1 8 E 6 0 = "was an doßen"; replaces "[?was] [?und] [?ob] [?en]".
  - "Keiser.": marked 9 = k (as in unbekandt) and a hook for the abbreviation.
  - "conjuncturn gelegen": R4500's signs; the old "[?ungelegen]" rested on a blot over the decipherer's letter.
    "was an dessen ... gelegen" = how much depends on it.
- **Gaps of the 12 Dec list closed by the second copy:** the end of cipher line 1 (~9 signs) now reads "Landtstand
  inhaeriren" from both copies (Landtstand a hole by the maintainer decision, last section); the two theta / d-shaped-s places of line 2 are settled by R4536, which has a clear theta
  in "noch" and theta then d-shaped s in "dcs..." (the run itself stays a hole).
- **Total: 79 of 91 cipher words (86.8%)** (78 of 91 after the maintainer decision of the same day, last section). Not the read bar. Every hole that remains is a word whose letters the signs
  of both copies do not give: clerk's slips on clear signs (seit, zuhahl, dossen, nichan, allerhocstg', maiesten,
  uaiern, afl), the run "dcshall ue(d)r ru(d)r" before brachten, and "kan", where the copies differ (R4536 [k]rn, R4500
  lgu). Under the strict rule an emendation stays a hole whatever its likelihood, so only a third witness (the clear
  draft, a further copy) can turn them; none is among the online records R4452-R4577 of the volume.
- **Not run:** the `de-1640s` n-gram model (its corpus host www.deutschestextarchiv.de is refused by this session's
  network allowlist); the lexicon `lang/lexicons/de.json.gz` was used instead. DECODE was not re-opened (no login
  needed: both images were already at hand).

12 Dec 2026, a second copy with a period decipherment; lines 1-7 recounted from it (Andrew Beling, with AI agents; files in `r4536/`). HStAM 4 d Nr. 1218, image 0248 (Arcinsys hstam_4_d_nr_1218_0248.jpg; DECODE R4536, "Decrypted", listed under "Series" below but not compared before) carries the same cipher text in 17 lines, with German letters written by a decipherer over every sign, the alphabet at the foot, and a French note in the left margin. Two blind AI readers (Claude Opus 5.5) transcribed it one after the other (`r4536/blind/`). A comparison frozen and time-stamped by DigiCert (RFC 3161, 04:52:01 GMT, `r4536/freeze/`) before it was run: the two readers' signs align with `cipher_tokens.txt` at 0.960 and 0.944 identity, against at most 0.450 for 1,000 shuffled sequences (pass mark 0.70 and above every shuffle).
- **Lines 1-7 are read in part from the period decipherment.** 29 of 46 cipher words read, 17 holes (63.0%). The [strict German reading](r4536/l01-07_de.md), [English translation](r4536/l01-07_en.md) and [word table](r4536/reading_l01-07_strict.txt) mark the gaps. The decipherer wrote the corrected forms `zur`, `zeit`, `der` and `kan` above or over his letters. Their changed letters lack support from the corresponding signs, so all four words count as holes. R4500’s own gloss gives `kann`. The parallel decipherment writes `über` over signs that R4500 does not share, and the two glosses disagree at `observiren`. The marked 9 in `unbekandt` has an attested value of k in the period alphabet and margin note.
- **The margin note** (both readers): "En dechiffrant il faut bien prendre garde que la lettre d est souventesfois inutile et entresemé seulement pour troubler et tromper le Lecteur comme aussy à mesme fin les mots sont deschirez. Le 9̃ signifie la pluspart un 6' [b] mais quelques fois k ..." (the last letter is a k on the image, read in the cold check of 12 Dec 2026; the blind readers left it as k or &). The decipherer strikes most of the d's he writes.
- **Key values revised from the historical key** (alphabet read identically by both readers, `r4536/key_comparison.tsv`):
  1. A (crossed triangle) = **l**, not a. Evidence: alphabet "l A"; the copy's first word group 1 7 6 A 5 0 1 W F is written "die Landts". This confirms the reading "A = l here" of line 1 under Measurement (22 Sept 2026) and takes A out of the a/o homophones of the key. Effect: the L of "die [?L]andts" (l. 1) is carried; l. 3 "A 3 9 1 7" ("agudi") is not settled by the copy, which has other signs there.
  2. 2 = **r**, not s, with a smaller form for **f**. Evidence: alphabet "r 2" and "f 2" (a smaller form); the decipherer writes r for 2 throughout ("racht", "gehorrigen") and writes f above r in "ich auf" and "allen fal" (l. 12). Effect: the joined "1 2" (= r above) is the null 1 plus 2 = r, so every word with "12" keeps its letter; in R4536 gives "damit ich auf allen fall" where the historical R4500 reading has "aus". The same values give, without normalising, three words the reading above already has where the key's 2 = s does not: "notturft" (l. 8, 9 1 2 2 W), "Churf." (l. 10, 9 1 2 2) and "gehörigen" (l. 13, 4 8 2 2 7, the copy's "gehorrigen").
  3. 1 = d is **often a null** (margin note; the decipherer strikes his d's). Effect: explains "1 2" without a separate value; no read word changes.
  4. The marked 9 (9 with a bow or bar) is **mostly b and sometimes k**: alphabet "k 9 with a bar"; margin note; the copy's "unbekandt" has it first as b, then as k. Effect: l. 5 "unbewandt" becomes "unbekandt"; the K of "[K]eiser" (Transcription doubts) is carried.
  5. The t-shaped sign = **p** and a xi-like sign = b (alphabet). Effect: spelling only ("gepuhrender" for "gebührender"); in l. 8 the copy has a d-shaped s where R4500's transcription has the crossed t ("underlaßen", read above as "unterlassen").
  All other values (5 a, T c, 1 d, 6 e, 3 g, 4 h, 7 i, q m, 0 n, 8 o, F s, W t, 9 u, M w, 0 with marks z) agree.
- Count: lines 8-14 retain the earlier tally of 46 words read. Lines 1-7 add 29 of 46, giving 75 of 92 cipher words (81.5%) overall.

20 Nov 2026, CTTS re-transcription (gold-standard pipeline, `research/ctts/README.md`; full record
`texts/R4500_ctts_test.md`, tokens `texts/R4500_ctts_tokens.txt`). The page was cut into 14 line bands, a blind Fable
5.2 first pass labelled the candidate boxes from the image alone, and Claude Opus 5.5 corrected it in CTTS by computer
use, with every doubt checked on 3x overlay-free crops before `cipher_tokens.txt` was compared. **582 signs.** First
pass: 17.7% sign error raw, 5.7% with its own notes applied, against the final CTTS project; final CTTS against
`cipher_tokens.txt`: 3.0% (565 of 576 match; S11 I6, marks not counted). The old transcription dropped every mark;
CTTS records them, and they belong to the key: **9 with a bow = b/w** (bei, bericht, unbewandt), **0 with two dots or a
bow = z** (zu-, anzudeuten), **triangle with a bar = ll** (allen, aller-, sollen), **long s with two cross strokes = ss**
(unterlassen). No base value changes (an LM test keeps 9 = u, T = c, F = s, q = m as the best fit). Transcription
errors fixed: l. 4 a missing 1 ("werden", as the gloss), l. 7 `X 8 0 7` is theta ("bei diesen conjuncturn gelegen";
the three "blotted" signs are clear), l. 12 X is F ("sein"), l. 2 the "?" is four signs `7 4 1 2` ("ihr"), l. 6 the
second q is a hook (abbreviation mark), l. 10 the burn hole keeps the tops of 7 6 ("Baiern"), l. 1 the first sign is a
dotted 1 ("die"). Lines 4-7 now build a clause; lines 1-3 still do not, and two CTTS readings in l. 2 (theta/s) make
that decode slightly worse, so they stay doubtful. The CTTS project is model-made until a person checks it.

23 Oct 2026, re-reading (REREAD_BRIEF, batch b30): lines 1-7 re-examined. Record and image re-opened (no attachment);
gloss of ll. 1-4 re-read on native crops and aligned with the decode; no label or key value changed. Partial reading
`texts/R4500_l01-07_reading.md` ("... dagegen denselben etwas tentiert weren solte, zumahl nicht unbewandt, was und ob
en gebührender manutenirung der [?Keiserm.] Mait. und [?des] Reich[s] ..."); ll. 1-3 do not build. Score 0.00 (0/5),
explicit holes 0.20: stays decoded, not read; blocker illegible. Log `texts/R4500_l01-07_reread_log.md`.

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): **read**: cipher lines 8-14,
the closing sentence (280 of 538 signs). **Decoded, not read**: lines 1-7 (258 signs): the decode of ll. 2-4 is
garbled and the normalised reading fills it with bracketed conjecture; ll. 5-7 give a clause with slips. Split into
two `outcome.texts` entries; class read -> read in part; 97.4% (signs with a value) withdrawn as a reading figure, 52%
of the signs read.

- **Record.** DECODE R4500, Hessisches Staatsarchiv Marburg, HStAM 4 d Nr. 1218 no. 49 (arcinsys v1923393). One page,
  image `IMG_R4500_I26572_P.jpg` (git-ignored in `img/`). DECODE: "Partially decrypted", date span 1635–1652 (the
  volume's span, not the letter's date), sender/recipient not given.
- **What it is.** A German letter in clear text reporting troop movements (Rostock, companies marching, "Marche").
  From "noch nicht zu vernehmen," the rest (14 lines) is in cipher; the letter closes in clear with "... beygefügter
  Extract". A contemporary hand wrote a decipherment between cipher lines 1–4. That is why DECODE has it as partly
  decrypted. Lines 5–14 have no gloss.
- **Series.** R4452–R4577 are the same volume: about 120 key sheets (claves of Hesse-Kassel with officers and civil
  servants, 1635–52) and four ciphertexts (R4452–R4454, R4536 decrypted, R4546). Four single-row alphabets checked earlier (R4467, R4491, R4520, R4525) use other keys. R4536 preserves this cipher’s alphabet.

## Method

The steps below describe the original reconstruction that yielded lines 8-14. Lines 1-7 are now read in part with the period alphabet on R4536, applied sign by sign to both copies.

1. Token transcription `cipher_tokens.txt` (577 signs, word gaps kept).
2. Homophonic annealing against `lang` `de-1500s` (spaces, order 5). A free run gave near-German; seeding a few
   letters from "und"/"under" repeats (`9 0 1`, `6 1 2`) produced readable words: "entschuldigt", "damit ich",
   "underthenigst", "ermangelen möchte". These fixed the rest by hand.
3. The interlinear gloss is the control: "(zu)mahl nicht", "etwas tentiret werden", "dieses orths halber", "dagegen"
   come out of lines 3–5 with the rebuilt key unchanged, except that it fixes M = w and 8 = o.

## Key (signs → letters)

The period alphabet at the foot of Hessisches Staatsarchiv Marburg, HStAM 4 d Nr. 1218, image 0248 (DECODE R4536),
with the decipherer's use of 1 and marked 9 from his French margin note. See `r4536/key_comparison.tsv` for the
shape comparisons with R4500. Unmapped sign variants remain in the historical table and transcription notes.

| Sign | Value |
|---|---|
| 5 | a |
| xi-like sign | b |
| T (theta) | c |
| 1 | d, often null |
| 6 | e |
| small 2 | f |
| 3 | g |
| 4 | h |
| 7 | i |
| marked 9 | b or k |
| A (crossed triangle) | l |
| q (4 with cross) | m |
| 0 | n |
| 8 | o |
| X (crossed t in the R4500 notation) | p |
| rhombus | q |
| 2 | r |
| F (d-shaped) | s |
| W (w-shaped) | t |
| plain 9 | u |
| M (marked m) | w |
| thin 2 on a separate row | x |
| marked 0 | z |

The R4500 notation uses `X` for the crossed-t form. The blind transcriptions of the second copy use `X` for the
xi-like form and `t` for the t-shaped form. Their correspondence to R4500 rests on the shapes. The period
decipherer strikes out many d’s and uses plain 2 for r, so `1 2` can give r after the null is removed.

## Historical R4500 key (before comparison with R4536)

| sign | letter | sign | letter | sign | letter |
|---|---|---|---|---|---|
| 5, 8(o), A | a / o | 6 | e | 0 | n |
| 1 | d | 1 2 (joined, "iz") | r | 2 | s |
| 3 | g | 4 | h | 7 | i |
| 9 | u (also b once in "halber") | F (d-shaped) | s | W (w-sign) | t |
| T (theta) | c (`T4` = ch) | D (triangle) | l | q (4 with cross) | m |
| X (crossed t) | b | M (superscript w/m) | w | j | d |

So the table is a letter-for-letter substitution with a few homophones (a: 5, 8, A; s: 2, F), written mostly in digits.

Marked signs (CTTS re-transcription, 20 Nov 2026; the earlier transcription dropped the marks): 9 with a bow = b or w
(6x; plain 9 = b once more, in "Baiern"); 0 with two dots or with a bow = z (2x); triangle with a bar = ll (3x); long s
with two cross strokes = ss (2x; in l. 5 "o?en" it is unsettled). A hook after `1 2` (3x) is an abbreviation mark.

## Historical R4500 reading (normalised; [..] = conjectural)

> ... noch nicht zu vernehmen, [die Landtschaft ...] ... [unleserlich] ..., das kann dieses orths halber observiren,
> dagegen den selben etwas tentiret werden solte, zumahl nicht unbewandt [was und ob] gebührend zur manutenirung dero
> Kays. Maj(estät) und des Reichs wie auch [bey diesen] ... [ungelegen]; dahero ich nicht unterlassen sollen, die
> notturft dieser Vestung so wol allerhöchst ihrer Kays. Maiestet als auch ihrer Churf. Durchl. in Bayern ohnlängst
> nochmals allerunderthenigst und underthenigst anzudeuten, damit ich aus allen fall entschuldigt sein und dessen,
> meinem gebührenden bericht an gehörigen ort, nicht ermangeln möchte.

The writer reports to Kassel that he has set out the needs of "this fortress" (dieser Vestung) to the Emperor and the
Elector of Bavaria, and asks to be held excused ("damit ich aus allen fall entschuldigt sein"), so he writes as an officer
or agent on the imperial side, from a fortress.

## Measurement

Second pass on lines 1–2 (22 Sept): line 2 `12 7 12 / 6 0 0 8 T 4 / 0 9 / 12 F / 6 7 W / 7 4 12 / 6 0 1 F F / 4 5 D 9 6 12`
= "(w)ir (d)ennoch nur seit ihr endes halber ... ursach" (an initial sign dropped in transcription on two words);
line 1 `1 7 6 / A 5 0 1 W F` = "die landts..." (first sign is 1 = d, not 7; A = l here). Unread: the last ~9 signs of
line 1 and ~6 blotted signs in lines 7 and 9, about 15 of 590 signs. 96.8% measured in `reading_tokens.txt` (538 signs, 17 unread). Class:
read; key recovered. After the line 9 correction of 30 Sept (below): 97.4% (538 signs, 14 unread: nine in line 1, one in
line 2, three in line 7, one in line 10).

## Transcription doubts

From the CTTS re-transcription of 20 Nov 2026 (`texts/R4500_ctts_tokens.txt`, `?x` there); each checked on a 3x
overlay-free crop of the line band, against the decode, and against `cipher_tokens.txt` afterwards.

- ?1 (l. 1, first sign) - read: 1; checked: image, decode, transcription; dotted short stroke (old: 7); gives "die" as the gloss
- ?9 (l. 1, seventh sign from the end) - read: 9; checked: image, decode, transcription; rho-shaped loop with a long left descender (old: ?); "ta?d inhae-" does not build either way
- ?F (l. 2, after 6 0 0 8) - read: F, alternative T; checked: image, decode, transcription; oval with a loop rising left (old: T); LM and "ennoch" favour T
- T (l. 2, after 6 0 1) - read: T; checked: image, decode, transcription; clear theta (old: F); LM favours F ("endss"), neither builds
- ?F (l. 2 blot, l. 3 blot, l. 11 stain) - read: F; checked: image, decode, transcription; tall cross-stroked long s under ink (old: X, F, F)
- ?A (l. 3, before 3 9 1 7) - read: A; checked: image, decode, transcription; pointed sign overrun by the gloss (old: A)
- ?7 ?6 (l. 10, burn hole) - read: 7 6; checked: image, decode, transcription; top of a 7 and a looped ascender survive (old: one ?); gives "Baiern"
- 4 (l. 5 "zu?ahl", l. 6 "de? Reich") - read: 4; checked: image, decode, transcription; angular 4 with a long bar, the form that is h in l. 11; the sense wants m
- 9~ (l. 6 and l. 9, "?eiser") - read: 9 with bow; checked: image, decode, transcription; the bow is b/w elsewhere, the sense wants K

## Remaining gaps

Strict count of 24 Dec 2026: 13 holes in 91 cipher words (Landtstand counted a hole by maintainer decision) (`r4536/reading_l01-07_strict.txt`,
`texts/R4500_l08-14_strict.txt`).

- Lines 1-7, [?Landtstand] - blocker: needs-physical-access; put together from both copies, neither gives it alone: R4536's W carries two dots with no value (the decipherer wrote H, "Landts Hand"), and R4500's sign after the a was transcribed 9 after a 3x crop check (CTTS), giving "landtstaud". The reading of that sign as a 0 crossed by a gloss stroke is a new image judgement by an AI agent, not checked by a person.
- Lines 1-7, [?zeit], [?zumahl], [?dessen] - blocker: needs-physical-access; the signs are clear and agree in both copies (seit, zuhahl, dossen: s for z, a plain 4 for m, o for e). Only the writer's clear draft or a third copy could settle them; none is among the online records R4452-R4577.
- Lines 1-7, [?deschall] [?der] [?über]brachten - blocker: needs-physical-access; R4536 gives dcshall ue(d)r ru(d)r brachten, R4500 dcshal ue(d)r ih(d)r u(d)racsten. No division gives German without changing letters (deshalber would need two). The period decipherer wrote schall, der and uber above.
- Lines 1-7, [?kan] - blocker: needs-physical-access; the copies differ (R4536 [k]rn, a blotted marked 9; R4500 lgu), neither gives a word. Both period glosses have kan(n).
- Lines 8-14, [?nicht], [?allerhöchstg.], [?Maiestet], [?Baiern], [?fal] - blocker: needs-physical-access; the same clear signs in both copies give nichan, allerhocstg', maiesten, uaiern, afl (a letter missing, changed or out of order).

The hand and date of R4536 and its note are undetermined.

## Escalation

- [x] siblings — identified R4536 as a second copy, with a period decipherment and its alphabet (12 Dec 2026); the period alphabet applied sign by sign to its signs and R4500's (24 Dec 2026).
- [x] clear-pages — compared R4500's gloss on lines 1-4 with the parallel decipherment. The witnesses disagree at `observiren`; R4500's gloss supports "dagegen" (24 Dec 2026).
- [x] known-keys — compared four nearby alphabets (R4467, R4491, R4520, R4525) and the period alphabet on R4536.
- [x] print — no printed edition of this letter found in the earlier search.
- [x] key-rebuild — original annealing on de-1500s with hand fixes; 24 Dec 2026: the period alphabet applied to both copies (`decode_period.py`), 2 = r/f and the marked-sign variants stated in `texts/key.md`.
- [x] retry — every hole retried 24 Dec 2026 on both images and both decryptions, with a lexicon check of the alternatives; holes in lines 1-7 down from 17 of 46 words to 8 of 44 (the word count fell by two merges; eight words newly read: zur, fast, begriffen, dagegen, was, an, Keiser., gelegen; Landtstand counted a hole by maintainer decision), lines 8-14 recounted strictly (5 holes). The de-1640s n-gram model could not be built here (corpus host refused).
- [ ] Independent maintainer reading review of lines 1-7 against R4536.

## Corrections

- **20 Nov 2026 (CTTS re-transcription, `texts/R4500_ctts_test.md`).** Line 7 "ueidiesen boni", listed under Remaining
  gaps since September: the signs are clear on the CTTS crops, and `X 8 0 7` was a misread theta, so the line reads "bei
  diesen conjuncturn gelegen". Line 4 lacked a 1 ("werden"), line 12 X is F ("sein"), line 2 "?" is `7 4 1 2` ("ihr").

- **30 Sept 2026 (reported while quotations were pulled for Lasry's list; checked on the scan).** Line 9: its first
  three signs `F 6 12`, marked unread as blotted, are clear on `IMG_R4500_I26572_P.jpg` (main checkout
  `marburg1635/img/R4500.jpg`, zoomed 3x) and give `s e r` with the key unchanged. With the end of line 8 (`1 7 6` die)
  and the rest of the run (`9 6 / F W / 9 0 3`) the text is "die|ser ue st ung" = "dieser Vestung" (9 = u/v), so the
  conjecture "dieser [sachen]" is withdrawn: "die notturft dieser Vestung", the needs of this fortress. Line 11: the
  "..." after "nochmals" hid `F 5 / D 6 12` = "s a / l er", and on the scan the triangle carries a doubling bar (ll), so
  the text is "nochmals allerunderthenigst und underthenigst" (allerunterthänigst for the Emperor, unterthänigst for
  the Elector); nothing is supplied. `reading_tokens.txt` updated (L09 signs read, L11 D = ll): 14 of 538 signs unread,
  97.4%. Changed: `docs/marburg1635.html` (reading, English, summary, uncertainty list), `docs/reveal/marburg1635.json`
  (caption, D = ll), this file, `profile.json`. Not changed (outside this folder): `papers/lasry/excerpts.json` still
  quotes both places with "...". Not re-checked: line 7, where the scan shows a clear-text insertion after "auch"
  (abbreviated "K. Chur...", then a struck-through group) that `cipher_tokens.txt` does not record.

## Maintainer decisions, 24 Dec 2026

Decisions were delegated to the session by Daniel Bourdeau on 20 Dec 2026, with the request that no one be contacted.

- **"Landtstand" is counted as a hole.** Neither copy gives the word alone. R4536 has a W with two dots, which have no
  value in the alphabet (the decipherer wrote H over it: "Landts Hand"). R4500's sign after the a was transcribed 9
  after a 3x crop check (CTTS) and decodes "landtstaud"; the reading "0 crossed by a gloss stroke" is a new image
  judgement by an AI agent, not checked by a person. The word is put together from both copies and stays a hole.
  Lines 1-7: 36 of 44 cipher words (81.8%); whole cipher 78 of 91 (85.7%). The 24 Dec escalation entry above (37 of
  44, 79 of 91) is superseded on this point.
- **Claims-review fixes applied to the page and profile:** "word by word" -> "sign by sign" for how the period alphabet
  was applied; "zur" rests on two marks on one copy (R4536), seen under the decipherer's z written over an n, while
  R4500 has a plain 0; the before total stated (75 of 92 claimed, 70 of 92 by the strict recount, now 78 of 91); the
  contemporary credit note made current; lines 8-14 method changed to key recovered from adjacent plaintext (the gloss
  over lines 1-4 fixed M = w and 8 = o), with the present count of lines 8-14 made with the period alphabet; the glance
  box no longer calls the writer a Hesse-Kassel officer (DECODE gives no sender); the hero cipher strip now shows the L12
  signs of "domit ich ... entschuldigt sein" (it showed L06 "er manuten..."); the lines 1-7 summary no longer asserts
  the construction; "dcshall uer rur" attributed to R4536's signs (R4500 differs); the lines 8-14 transcription files
  listed in full; the Escalation count of closed holes in lines 1-7 corrected.

## Count with the period decipherment, 30 Dec 2026 (dudout, with Claude agents)

Under the answer of 29 Dec 2026 in #4889 (a word written over the cipher at the time counts as read), five of the 13 holes are
given by the decipherment over R4536 or by the gloss of R4500: *zeit*, *kan*, *zumahl*, *Maiestet*, *fal*. That makes 83 of 91
cipher words (91.2%): lines 1-7 39 of 44, lines 8-14 44 of 47. The count by the key alone stays 78 of 91 (85.7%). No part
reaches the bar. *Schall*, *der* and *uberbrachten* are also written above by the decipherer but are kept apart as a question;
with them lines 1-7 would be 42 of 44. Landtstand stays a hole, as decided on 24 Dec. Rule, word table and control:
`dudout/count-3012/`. No scan was opened, and no person has checked this. `profile.json` is unchanged.
