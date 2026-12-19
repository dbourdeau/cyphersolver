# medici1490: "Lettere in cifra", ASF Mediceo avanti il Principato LXXII docs. 213 and 214 (catalogue 2310)

Status: in progress. Attempted 18 Dec 2026: both slips transcribed twice (Sonnet) and resolved line by line (Opus),
1,547 signs (`transcription/resolved.txt`). Nothing read: no key sheet of MAP LXXII 178-189 bis or CXIX 115-127 fits,
Pandolfini's 1514-15 syllabary is excluded by structure, and homophonic anneals with Italian and other models find no
reading, also with the digits masked. Not finished; see Remaining gaps.

## The documents

Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), filza LXXII, docs. 213 and 214 (old cc. 256, 257).
MAP inventory vol. 3: "Lettere in cifra. n. 213; n. 214". Undated, unattributed, one hand. Two oblong slips, rectos
only (versos blank, show-through; checked on the images 79621, 79623). 213r: 12 lines (a block of 9 ending in a point,
then 3 lines), stain over the right end of lines 6-11. 214r: 12 lines, ending in a point. Continuous signs, no word
division, no clear word, no gloss, no date or address.

Sign set (legend `transcription/legend.md`): the digits 1-9, o, x, +, L, the double bar ‖, the slash /, π, Δ, φ, ρ,
∂, ʒ, a looped 4 (ꝗ, coded Q), b, k, a barred #-like sign, u, r and a few rare shapes; about 35 signs a slip.

Neighbours (all fetched): 212 is a clear letter in French (one page, verso endorsed); 215 is a cipher letter in
another system with its own interlinear gloss, dated in clear "6 d'aprile 1514" (a Pandolfini/1514 type, not this
sign set); 211 and 216 were seen on 6 Nov as other sign sets (216 is worked by another agent, `lorenzo1485`). No
decipherment of 213-214 on any of them. The filza mixes papers of the 1470s to 1515, so "c. 1490" is the catalogue's
guess, not evidence.

## Files

- `img/` (git-ignored working images, `img/fetch.log`: riproduzione id, file, ptif). Server size 1272 px is the
  native size (`info.json` width 1272), so no larger image exists online.
- `img/strips/`: line strips of 213r and 214r, 3 segments a line, 3x.
- `transcription/legend.md`: sign codes. `transcription/t213r_raw.txt`, `t214r_raw.txt`: first pass (Sonnet, from the
  strips; segment joins marked `|`). `transcription/t213r_check.txt`: independent second pass of 213r lines 1-6.
  `transcription/ct_v1.txt`: the two passes joined, overlaps at the joins removed by script (213r 700 signs, 214r 908,
  measured; 18 `?`).
- `anneal.py`: homophonic anneal (lang/ models, order 3-5, no spaces, KL penalty against the language's letter
  frequencies, optional fixed sign values).
- `controls/`: a synthetic control: 1,590 letters of `it-quattrocento-tuscan` enciphered with 37 homophones
  (`synth_it1590.txt`, plaintext beside it) and the same with 15% random sign errors (`synth_it1590_noise15.txt`).

## Work log (18 Dec 2026)

1. Image fetch, 13:59-14:18: ASF server unreachable (curl and Chrome timed out on every cultura.gov.it host); resumed
   15:20 when it answered again (over an Italian VPN, on the coordinator's side). Fetched LXXII 212-215 r/v
   (A0000509-516), the key sheets LXXII 178, 179 r/v, 180-185, 186 c. 218, 187 r/v, 188 c. 222, 189 bis, and CXIX
   115, 116, 116 bis, 117-121, 122 r/v, 123-125, 126 r/v, 127 (filza CXIX found by probing riproduzione ids: 118000 is
   in filza 119; docs. 115-127 are ids 118016-118045).
2. Transcription: legend built from 3x crops of 213r line 1 and 214r lines 1 and 3; strips cut along the measured
   line centres (horizontal ink profile, three segments a line to follow the slope). Two Sonnet subagents transcribed
   213r and 214r (one each, appending a line at a time). Spot-check by me against the crops 213r L01 s1 and 214r L01 s2,
   L03 s2: the codes agree with my own reading except for ∂ coded as φ or 6 in places and a 3/ʒ choice, about 1 sign in
   10. A second independent Sonnet pass of 213r lines 1-6 agrees with the first on 82% of signs (first segments,
   sequence alignment); the disagreements are mostly between look-alike classes (Q/4/k, r/2, 3/ʒ, H/#, b/6, d/ρ).
3. Statistics (ct_v1): IC 0.047 (1/35 = 0.027); doubled signs 7% of positions, mostly 77 (17 times), oo, ‖‖, QQ;
   digits 26% of the signs, scattered singly among the other signs (no consonant+digit alternation, so not the
   superscript-vowel syllabary of pandolfini1514/acciaiuoli1513). Flat enough for a homophonic letter cipher.
4. Key sheets compared by sign set (from the images; first rows read at 1-2x):
   - LXXII 179 (Siena, ser Andrea da Bologna): a-g = digits 1-9, h-z = Greek letters, doubles by signs. Has none of
     ‖, Δ, φ, ꝗ, π as letters. Fixing its digit values (1/2/3 = a, 4 = b ... 9 = g) and annealing the rest: -3.09/char,
     no text. Not this key.
   - LXXII 187 (trial sheet "Vidimus flavum Tiberim"): a running hand in Latin-letter-like signs, no digits. Not it.
   - CXIX 122: a single-sign alphabet (a = ω, b = 7, c = 3, d = σ, e = φ, f = λ ...); no ‖, Δ, ꝗ; 7 = b cannot carry
     our 7 (60 times, often doubled). Not it.
   - CXIX 126: not a key; a page of continuous cipher in a different hand and set (φ, ħ, ‡, L, π, but no digits).
   - LXXII 184 (Lyon, Lionetto and Agostino [Biliotti]): shares ꝗ, ‖, ρ, ∂, φ, Δ, π, H, ≡ but has no digits 1-9 in the
     alphabet; our text is 26% digits. Not it.
   - LXXII 185 (Cambini, War of Ferrara): digits, σ, m, n, θ, δ, λ, μ; no Δ, π, ꝗ. Not it.
   - LXXII 183 (Soderini/Milan, key transcribed in `targets/milan1494/aaymeloglu/key.json`) and 188 c. 222 (Rome,
     "Diverse cifre"): the "+ ‖ c" family, whose inventory is close to ours (+, ‖, 3, 7, 8, 6, x, π, 9, 4, L, ∂, b,
     φ, Δ). Applied directly, 183 gives no Italian on 213r line 1; with 183's or 188's values fixed for + ‖ 3 7 8 6 x
     o 9 and the rest annealed: -3.0/char, no text. With only + and ‖ = a, or with 189 bis's values (o = r, π = o,
     7/8 = i): -2.86 to -3.05, no text. Not these keys as written; another sheet of this family remains possible.
   - LXXII 178 (Alamanni: Latin letters and digits, doubles as numbers 12-22), 180, 181 (nomenclator only), 182, 186
     c. 218 ("Cifra indiavolata", 4-9 homophones a letter, no Δ, φ, π) and CXIX 115-121, 123-125, 127 (contact sheets
     `img/crops/sheetA-C.png`): sign sets visibly different. Not compared value by value.
   - Gabbrielli key 21 (Capponi 1486, `targets/capponi1486/key.tsv`): its glossed values (8 = a, ‖ = a, 5 = c, 9 = e,
     3 = i, 7 = p, b = n, x = u, 6 = s, π = o) fixed and the rest annealed: -3.0/char. Not it.
5. Ciphertext-only anneal (`anneal.py`, it-cinquecento, order 4, KL weight 1): best -2.83 to -2.90/char over many
   restarts, the restarts disagree, no Italian words. Order 3: -2.78; order 5: -2.66 with "iiii" runs (model artefact).
   Variants: "/" and/or ‖ and # and the point dropped as nulls; look-alike classes merged (20 signs): all -2.82 to
   -2.90, no text. Latin (la-letters), French (fr-1530-despatches) and Spanish (es-golden-age) models: -3.0 to -3.3.
6. Controls: the same anneal recovers the synthetic Italian homophonic text exactly (-2.16/char for Latin-heavy
   plaintext under the Italian model), still reads it with 10% random sign errors, reads it in part with 15% errors at
   order 3 (-2.58), and fails with 15% errors plus 4% dropped and 3% inserted signs (-2.78). The real text behaves like
   the last case: either the transcription is too noisy (the two passes disagree on 18%), or the system is not a plain
   homophonic substitution (nomenclator numbers, nulls, polyphonic signs), or both.

## Second round (18 Dec 2026, after the coordinator's review)

7. Second Sonnet pass of all lines (`t213r_check.txt`, `t214r_check.txt`); the two passes joined and aligned per line
   (`transcription/compare.txt`): 82.1% agreement. Every line then read by me on two-line resolution images
   (`img/resolve/`, 2.6x with a page-x ruler) against both passes: `transcription/resolved.txt` = `ct_v2.txt`
   (213r 685 signs, 214r 862, measured; 35 and 36 distinct; IC 0.045 and 0.048). Conventions fixed there: plain 4
   merged into the looped 4 (Q); upright ‖ and slanted // both H; new codes c (ς, open-topped hook, which the passes
   split between 9 and 5) and f (long slanted cross, coded + or F by the passes). Found while resolving: the right
   third of 214r lines 5-12 had been cut from the wrong line centre (the line slope), so both Sonnet passes there were
   partly of the neighbouring line; those segments were re-cut from the measured right-hand line centres and read by
   me. The resolved text agrees with each pass on 84%.
   **The 5% target is not met, and cannot be shown met**: there is no third reading to measure my own error against,
   and my resolution is not more reliable than the passes on the look-alike classes (Q vs k, d vs 6 vs b, H vs E vs the
   barred н, 3 vs ʒ, r vs 2). The coordinator's sign chart with 2-3 crops per sign was not built: connected-component
   segmentation of a line gives 64 components for about 95 signs (the hand joins signs), so exemplars would need hand
   coordinates per sign; the resolution images with their ruler are the working substitute.
8. Anneal on ct_v2: order 4 -2.82 to -2.85/char, order 3 -2.74 to -2.79, Q and k merged -2.79 to -2.85: restarts
   disagree, no words. Marginally better than ct_v1 (-2.85), nowhere near the control (-2.16).
9. Digits as code groups: all digit tokens masked (1,171 letters left, 27 signs): -2.78 to -2.84 on ct_v2 (-2.82 to
   -2.90 on ct_v1), no words. Digits 1-5 fixed as u, o, i, e, a (inline form of the Pandolfini vowel figures): -2.84
   to -2.90, no words.
10. Pandolfini 1514-15 (`targets/pandolfini1514/key_v6.json`, `targets/pandolfini1515/key.tsv`): a syllabary whose
    vowels are superscript figures 1-5 on a consonant sign, with codes between points. 213-214 have no superscripts,
    the figures 6-9 are as frequent as 1-5, and the figures stand inline among the signs with no consonant-figure
    alternation (step 3): excluded by structure, beside the failed test of step 9.
11. CXIX 116 (Duca di Calabria, 1485), CXIX 120 (Tornabuoni) and LXXII 189 bis, value by value from the sheet images
    (`img/crops/keys_116_120_189bis.png`): the "+ ‖ c" family. Its common values (a = + ‖ c, e = 3 or o, i = 7 8 6,
    o = π) give plausible letter shares here (a 12%, e 11%, i 10%), so this family was tested: those values fixed and
    the rest annealed: -2.86 to -2.93/char, no words. CXIX 120 has a single sign a letter and e = m (our m-sign occurs
    9 times); CXIX 116 has e = m/t/ɔ; 189 bis is a partial strip (a, f-i, n-q, x). None fits as written.

## Remaining gaps

- Both slips unread (1,547 signs). Blocker 1: **transcription quality** at the native 1272 px (signs about 10 px
  high, joined; passes disagree on 16-18% after resolution). Better images would settle it (outside blocker: none
  online above 1272 px); short of that, a hand-cut glyph catalogue (exemplar coordinates per sign) and a third
  independent reading to measure the error.
- Blocker 2: **system unknown**. Plain homophonic Italian is not supported even allowing for the noise level the
  controls tolerate; digit-as-code and inline-vowel variants fail too. Workable: a nomenclator with nulls (test by
  masking the commonest bigrams), a polyphonic family key, or a non-Italian plaintext.
- No key found. Still unchecked: Gabbrielli's Dieci di Balìa key volume (DECODE R5807; Ilardi reel 58, Yale
  Dataverse) for 1490-1515 keys with Δ, φ, π, ꝗ and digits; the "+ ‖ c" sheets other than 116/120/183/188/189 bis.
- Date and writer unknown; the neighbour 215 (1514) and the French letter 212 do not fix them.

## Escalation

- [x] siblings: 212-215 fetched and read for content (212 French clear letter, 215 another system of 1514 with its
  own gloss); 211, 216 seen 6 Nov; no decipherment of 213-214
- [x] known-keys: LXXII 179, 183, 184, 185, 187, 188 c. 222, 189 bis and CXIX 122, Gabbrielli 21 tested or
  compared; the other LXXII 178-189 bis and CXIX 115-127 sheets compared by sign set only
- [x] known-keys: CXIX 116, 120 and 189 bis value by value; Pandolfini 1514-15 (excluded by structure)
- [ ] known-keys: Gabbrielli vol. 1 for 1490-1515
- [x] ciphertext-only: homophonic anneal, Italian/Latin/French/Spanish, nulls and merges tried; controls run
- [x] transcription: second full pass, every line resolved on the images, anneal rerun (ct_v2)
- [ ] transcription: glyph catalogue and a third reading to measure the error; better images
- [x] ciphertext-only: digits masked as code groups; digits 1-5 as inline vowels
- [ ] ciphertext-only: nomenclator/null masks, polyphonic model
- [ ] print: Lorenzo, *Lettere*; Marco Vito's MAP 1486-91 project (overlap unchecked)
