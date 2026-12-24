# Georges de Selve (Venice) to Francis I, 1535–1536 — catalogue 178

Status: read in part (strict word count, 20 Dec 2026: R4232 313 of 323 cipher words read, 96.9%, read; R3697 192 of 249, 77.1%, read in part; both 505 of 572, 88.3%; every open gap blocked from outside: illegible on the only film scan, or too short; escalation pass 24 Dec 2026 moved nothing)

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): **read in part**. R4232
reads as continuous French; R3697's unstruck cipher (f. 25r r03-r16, f. 25v L1-L5) reads with scattered holes.
**R3697's struck runs (304 signs) are decoded, not read**: fragments only, their sense known from the contemporary
glosses. Reading figure 87.7% (signs in text that reads, 2,177 of 2,481); the 89.9% is withdrawn as a reading figure.

22 Oct 2026, re-read (REREAD_BRIEF, batch mix1, Claude Opus 5.5): the decipherer's glosses on the struck runs are a
contemporary decipherment, so where they are legible the struck runs now read from them, checked against the signs
where these separate from the strike (`READING_R3697_struck.md`, `R3697_struck_en.md`, `R3697_struck_reread_log.md`).
Read: A "au marchant", B "ung sansacque cy prochain", C1 + C2 head "Il a consumé ses facultez et la plus part de ses
amys [...] et grand du T[urc]", T2 "amiablement pour la charge qu'il a de Vesprim de la guerre en luy" (169 signs).
Still decoded, not read: C2 tail, C3, T1, T3 (135 signs; no legible gloss, the strike over every sign). Reading figure
0.877 -> 0.946 (2,346 of 2,481 non-null signs in documents that read).

- DECODE R3697 = BnF fr. **3091** f. 25r–v (Gallica btv1b9060253s views 27R, 28L), Selve to the King, Venice,
  14 Sept 1535 (catalogue card wrongly puts both records in fr. 3045).
- DECODE R4232 = BnF fr. 3045 ff. 42–49 (Gallica btv1b9060156p views 82–95), Selve to the King, Venice, 5 July 1536.
- Key: Tomokiyo, cryptiana `francis.htm` "Selve's Cipher" (image `prior/francisSelve.png`): simple substitution,
  homophones for a (2), e (3), l (3), one null. Key only; no plaintext published. It names fr. 3091 f. 25 as the
  same cipher, and fr. 3019 f. 97 (Rodez and Selve, 16 Nov 1536) with a few words in it.

## Prior art (checked 22 Sept 2026)

- DECODE R3697, R4232: "Non-decrypted", no transcription, no key on the records.
- Tomokiyo, cryptiana `francis.htm` (BnF fr. 3045 f.42-49 section): key table only ("The cipher can be reconstructed
  as follows"), no plaintext; `GL.htm` lists fr. 3091 f.25 as "Selve's Cipher".
- BnF archives et manuscrits (cc49504m, cc49554n): no edition cited for fr. 3045 no. 31 or fr. 3091 no. 14.
- Charrière, *Négociations de la France dans le Levant* I (1848), Gallica bpt6k1145214, pp. 265-320 read page by page
  (no OCR on Gallica): prints Selve letters of 18 June 1535 (to the King), 22 Aug 1535, 24 Jan and 8 Feb 1536 (to
  cardinal du Bellay), and Rodez letters of July-Oct 1536; **neither of these two letters**.
- Web search (Selve Venice 1535-36 edition): nothing beyond Charrière. No reading of the cipher found anywhere.

## Result (22 Sept 2026)

- **R4232 (5 July 1536), read**: 1,448 signs, 99.1% of non-null signs read (`R4232_signs.txt`, `READING_R4232.md`).
  The Emperor's plan against Marseille (a key to the kingdom; battle or capture; master of Provence, a land road
  Italy-Spain, the Mediterranean, Genoa-Naples-Sicily; the French galleys trapped in the port under guns on the
  hill of La Garde); de Vaulx's advice to send the fleet towards Naples; news from La Forest (the envoy at the
  Porte) of [N] May on an open breach with the Emperor; the Pope will grant Charles no tenths this year whatever
  Barbarossa does. The King's decipherer glossed four of the runs; every gloss agrees with the reading.
- **R3697 (14 Sept 1535), read in part**: 1,076 signs; unstruck cipher 94.9% (709/747), struck runs 40% (122/304),
  whole 79.1% (`R3697_signs.txt`, `READING_R3697.md`). A merchant must go to France by the Swiss road because the
  Imperial ambassador at Venice suspects him and has asked someone (Anthon[e] de Le[yve]?, not secured) to watch
  the other road; the same ambassador had urged him to go to the French court under colour of trade and learn
  how the King stood with the Emperor. Verso: a Hungarian matter (Hieronymus, Veszprém) and informants who report
  to the Turk through the merchant.
- Both documents together: 2,524 signs, 90.6% read; 97.7% of the cipher not under the decipherer's strike.

## Key (as used; Tomokiyo's table plus what the letters show)

Tomokiyo's table holds. Additions: a curled d-shaped sign = a (and u in "luy/pour" on v94); tall looped
∂-like = f; the slash serves c as well as l; the ℓ hook and the L/C hook both serve c and d; z is also t;
X plain = m and u, hatted X / looped = u/v; Ƶ = x; ʒ tailed = a/y, closed = i; q-shape = i; Latin R = o (1535
letter); β = v; hooked-top ‡ = o and h; ∽ = g and (1535) r; large lying S = short f. Nulls: small upright S,
dots, and **a null between doubled letters** (Suis·ses, ambas·sadeur, ar·rivé, af·faires, oc·casion, ac·cord,
al·ler, mar·chant, Empe·reur). One name code (6 signs, "/ X ʒ X / X") glossed "Rang…" (Guido Rangone); a crossed
sign before "de la Forest" read as an abbreviation for sieur (probable).

## Measure (5 Oct 2026)

`stats.py` counts every sign that has a key value, whether or not it makes a word (struck-run letters like
"sesamisetgran" count, and so would a misread). `sense.py` counts only signs inside French words: best-coverage
segmentation of each letter run against the fr-1520s-diplomatic vocabulary (words seen twice or more, `early`
norm) plus a short name list; `?` breaks runs; runs under 4 letters are not counted; nulls are left out.
Result: R4232 1408/1430 = **98.5%**, R3697 822/1051 = **78.2%**, both 2230/2481 = **89.9%** (stats.py: 90.6%).
95% overall needs about 127 more signs; the unstruck R3697 gaps hold about 50, so it cannot be reached without the
struck runs.

## Verification v8, 23 Oct 2026

The sweep's 0.57 for R3697 scored `READING_R3697.md` whole, where the clear text, the decipherer's glosses and the
struck runs sit in lower-case brackets and count as holes. The unstruck cipher written out as running text
(**`R3697_reading.md`**, holes and doubtful words marked) scores **0.733** on explicit holes (11/15), 0.667 plain, hole rate
0.089; with the clear-text leads kept, 0.688 / 0.562. The sentences hold (the Swiss road; the Imperial ambassador's watch
and his urging the merchant to go to the French court; the informants reporting to the Turk). **Keeps read**; `reading`
points at the new file.

## Strict count, 20 Dec 2026

The earlier figures were sign shares (`sense.py`, `stats.py`) or `v2_score` on single files, and R3697's struck runs
sat in separate profile entries outside the count. Recounted by today's rules (cipher words only; holes by words;
probable, supplied and doubtful words are holes): each reading aligned word by word with its per-sign file
(difflib on letters; a word is a hole when it is marked, or when one of its letters is not given by a sign).

| document | cipher words | holes | read | share |
|---|---|---|---|---|
| R4232, 5 July 1536 (`READING_R4232.md`, outside the [clear] brackets) | 323 | 10 | 313 | 0.969 (read) |
| R3697 unstruck (`R3697_reading.md`; "qu'il" before r03 is clear) | 177 | 17 | 160 | 0.904 |
| R3697 glossed struck runs (A 2/2, B 3/5, C1 + C2 head 14/16, T2 13/17) | 40 | 8 | 32 | 0.80 |
| R3697 struck runs with no legible gloss (C2 tail, C3, T1, T3; 135 signs) | 32 (estimate) | 32 | 0 | 0 |
| **R3697 whole letter** | **249** | **57** | **192** | **0.771 (read in part)** |
| **both letters** | **572** | **67** | **505** | **0.883** |

R4232's ten holes: "est" twice (elle[e]st, one e for two; es[?]tousiours, the t unread), "luy" twice (lequel[l]uy;
lu[y] peult), saulve[r] (r unread), arme[e], est[é] ("n'a est[é] cause"), the crossed sign taken as s(ieu)r
(probable), the day numeral [N], the name code read only from the truncated gloss "Rang..". Unread extra signs
inside words the key spells in full (vos?tre, p?eusse, linvit?ent, si?importante) are not holes. The unglossed
struck runs are sized at 4.4 signs a word (R4232's ratio): an estimate. R3697 r09 "pa[r]" has no r sign and is now a
hole. R3697 is one letter and is counted as one document (77.1%, over the 60% floor), not split into a read
unstruck part and decoded struck parts.

## Remaining gaps

- R3697 struck runs C2 tail, C3, T1, T3 (135 signs) decoded, not read - blocker: illegible; no legible gloss and the strike over every sign (re-read 22 Oct 2026; the glossed runs A, B, C1, T2 are read from the glosses, READING_R3697_struck.md); needs a colour image or the original
- R3697 struck runs on f. 25r (A, B, C1-C3) and f. 25v (T1-T3), 182 signs - blocker: illegible; the decipherer's
  ruling runs through the x-height of every sign and the only images (Gallica film scan; DECODE's are screenshots of
  the same film) cannot separate stroke from sign; glosses give most of the plaintext; a colour image or the
  original would (the strike ink is lighter), so also needs-physical-access.
- R3697 f. 25r r16 end, 5 signs - blocker: illegible; erased by the writer.
- R3697 f. 25r r9 line-start, 1 sign - blocker: illegible; solid blot.
- R3697 f. 25r r8-r9 "a pr[...] Anthon[e] de Le[...]", 17 signs - blocker: illegible; a blot and two cancellation
  diagonals cross four of the signs, so the name cannot be secured; three passes and every candidate (promis,
  promesse, prié, de le faire, Antoine de Leyve) tried against the legible shapes.
- R3697 f. 25r r11 four signs before "ambassa[deur]", r5 two signs after "est", r7 first sign - blocker: too-short;
  isolated groups of 1-4 legible signs that fit no word; no sibling text in this cipher to test them on.
- R3697 f. 25v L5 last group (7 signs) and the lone a before "quand" - blocker: illegible; a cancellation diagonal
  and a blot, then the cipher breaks off into struck clear text.
- R4232 10 hole words (see Strict count) - blocker: illegible; blots and corrections under the ruling, two single
  letters for doubled ones, the probable s(ieu)r, the day numeral (copied unresolved by the glossator), the name code
  (its gloss breaks off at "Rang..").
- R3697 glossed struck runs, 8 hole words - blocker: illegible; ung, the 4 signs after "prochain", the blurred
  gloss group after "amys", guerre and the 12 signs closing T2: gloss blurred or absent and the strike over the signs.
- R3697 r09 "pa[r]" - blocker: too-short; the r is not written (or lost at the line end).

## Escalation

- [x] siblings: both records of the catalogue card opened (R3697 is fr. 3091, not fr. 3045); Tomokiyo's third
  witness fr. 3019 f. 97r (Rodez and Selve, 16 Nov 1536; Gallica btv1b9059994n view 151) opened: three short
  runs in the same cipher, each glossed between the lines by the decipherer ("seigneurie", "leur ambassadeur", …);
  none spells the r8 name, so it cannot settle it; DECODE images for R3697 fetched (same
  film, lower resolution).
- [x] clear-pages: the interlinear and marginal glosses on both letters checked and used as decipherments and cribs
  (f. 25r runs A, B, C; f. 25v margin; fr. 3045 ff. 44v, 45r, 48r).
- [x] known-keys: Tomokiyo's Selve key applied; it is the only key for this correspondent.
- [x] print: Charrière, Négociations dans le Levant I, pp. 265-320 page by page (Selve letters of 1535-36 printed,
  not these two); BnF catalogue records; Tomokiyo francis.htm and GL.htm; web search.
- [x] key-rebuild: key extended from what reads (homophones, doubling nulls, c/l slash, R = o, β = v); name code
  valued from its gloss.
- [x] retry: three passes on R3697 (first, second with the extended table, third gap-by-gap with the glosses as
  cribs); every open group retried and regraded; R4232 open spots re-read on native crops ("ceste annee",
  "guerre").
- [x] retry (5 Oct 2026, push to 95%): Gallica re-checked for a colour digitisation of fr. 3091 (none: only the film
  scan, 105 views); native views 27/28 re-fetched into `img/`; f. 25v T1 and f. 25r C2 re-transcribed on native
  crops at 1.6-2x: only the shapes already read separate from the strike; strike removal by a fitted line plus
  vertical interpolation (`img/destrike.py`) erases the sign bodies with the stroke; C2 middle sign string tested
  against gloss-led candidates ("de ses maistres", "grand credit", "du Turc") and r8 "a pr[...]" against a paie /
  a prevenu / a prié with ∂ = a and ∂ɜ = r: no fit. Nothing moved; the 95% bar is not reachable on these images.
- [x] retry (22 Oct 2026): the struck-run glosses taken as the contemporary decipherment; C1 gloss re-read at 2.2x; glossed runs split off and read (169 signs), the rest left with the image blocker (R3697_struck_reread_log.md).
- [x] retry (23 Oct 2026, v8): R3697 unstruck cipher written out as running text and rescored (0.733 explicit holes); keeps read
- [x] retry (20 Dec 2026, swarm push to 95%): strict word recount (above); native views 27/28 of fr. 3091 re-fetched
  at full resolution (openapi.bnf.fr IIIF, 1500-px tiles; the `max` size returns only half resolution); r05 after
  "est" re-read: e s t, then ∽o / 3, the ∽o not the key's e anywhere on the page, so "de ça" stays unsecured; the C1
  gloss group after "amys" looks like "& ung" but is not secured. No sign moved.
- [x] print (20 Dec 2026): Ribier, *Lettres et mémoires d'estat*, begins in 1537 (after both letters); the
  Lefèvre-Pontalis edition of 1888 is Odet de Selve's London correspondence (1546-49), not Georges's; Nicole
  Lemaitre's CTHS chapter studies Georges de Selve's Rome letters of 1537-38 to Georges d'Armagnac, outside these
  dates; web search finds no edition of the Venice letters of 1535-36. Scheurer's *Correspondance du cardinal Jean
  du Bellay* II (1535-36) is not online and was not seen.
- [x] retry (24 Dec 2026, escalation pass by this project, push to 95%): recount first: no change to the word
  rule's figures (R4232 313/323, R3697 192/249, both 505/572 = 0.883); 95% needs 544 words, 39 more, and the whole
  unglossed struck block (about 32 words) would give only 537 (93.9%), so the bar cannot be reached without also
  closing nearly every short gap. Imaging: the Gallica IIIF manifest of fr. 3091 (openapi.bnf.fr, 105 views) says
  "Numérisation effectuée à partir d'un document de substitution", i.e. the microfilm: no colour image exists online.
  The image server gives native pixels only for an explicit region size (`.../x,y,w,h/w,h/0/default.jpg`); `max`
  and `pct:100` return half resolution. Re-read at native size: the C1 gloss after "amys" ("[..] [..] est grand du
  Turq": "est" is visible, the group before it is not secured); the f. 25v margin lines 6-7 ("en luy on fait s[u?]
  fond[..]", "contre ses ad[..]rs[..]", adversaires? cut by the next paragraph's flourish); f. 25r r05, r07, r11 and
  f. 25v L5 end. Key rebuild by language model: every value set the key allows for the transcribed struck signs
  enumerated and scored with `lang` fr-1530-despatches (no spaces): C2 tail (`W ɦ ‡ ot ω ot x z q ꝏ ot ‡ / ꝏ ʒ 7 ‡
  ot ꝏ L 4 p / / ω ot`, about 62,000 combinations, between "ses amis et gran" and "avoit") and T3 after "la" (12
  signs, between "on fait sus fond.. la" and "contre ses"): the best strings score about -2.6 a letter (French reads
  -1.1 to -1.8) and make no words ("ddesesuairsecritesrcolles", "halecloelala"); the sign strings read under the
  strike are not reliable enough to carry a reading. Print: web search again finds no edition of the Venice letters
  of 1535; Hervey, *Holbein's Ambassadors* (1900), has a Selve chapter but its Heidelberg OCR host
  (digi.ub.uni-heidelberg.de) is refused by this session's network allowlist (not seen; a biography, unlikely to
  print these letters). No sign moved; figures unchanged. Blocker unchanged: the struck runs need a colour or
  multispectral image of fr. 3091 f. 25 or the original (needs-physical-access).
- [x] known-keys (20 Dec 2026): no other target in the repository uses Selve's cipher or has Selve as a
  correspondent (grep of targets/*/NOTES.md for Selve, Lavaur; rome1536, rangone1530 and the du Bellay targets use
  other ciphers).

## Transcription doubts

- R3697 f. 25r r05, `∽o` after "est" (and the sign before / 3) - read: unread ([?] [?ça]); checked: image, decode; native view 27 at 2x, 20 Dec 2026; "de ça" needs d e and the signs give ∽o, which is r or g elsewhere; open.
- R3697 f. 25r r07, first sign (long-topped hook with a looped bar) - read: unread ("[?]e fus"); checked: image, decode; no key value; open.
- R3697 f. 25r r08-r09, the name group `ʃ ∂ ɜ ω x° 7 q ot 7 3 ▽ 7 ‡ 4 ▽ W ... ʃ £ ‡` - read: a [?pr] [?] [?Anthone] de [?Le]; checked: image, decode; three passes at 3-4x; diagonals and a blot cross four signs; open.
- R3697 f. 25r r10, blot and small curl after "in" - read: [a]insi [?]; checked: image, decode; open.
- R3697 f. 25r r11, `ω ꝏ z ‡` before "ambassa" - read: unread; checked: image, decode; at 2.5x; legible, fits no word.
- R3697 f. 25v L5, "deus sçaurés" and the 7 closing signs - read: [?deux] [?sçaurés] [?]; checked: image, decode; the key spells "deus" and "scaures" but the clause breaks off into struck clear text; open.
- R4232 f. 45r, crossed sign before "de la Forest" - read: s(ieu)r (probable, a hole); checked: image, decode; open.
- R4232 f. 44r, name code `/ X ʒ X / X` - read: from the gloss "mons^r de Rang.." (a hole); checked: image, decode; the gloss "mons^r de Rang..".
- R3697 struck runs (C1-C3, T1-T3) - read: from the glosses where legible; checked: image, decode; native resolution 20 Dec 2026 and the glosses; the strike runs through the x-height of every sign on the film scan.

## Maintainer decisions, 20 Dec 2026

- R3697 is one letter and is counted as one document over all its cipher words, struck runs included (249 words,
  0.771); the earlier profile split (unstruck "read in part", struck runs "decoded, not read") left 72 struck words
  out of the count. The two struck entries stay in `outcome.texts` for their files, marked as counted in the first.
- Words read from the decipherer's legible glosses count as read (the plain text beside the cipher gives them);
  a gloss word marked partly carried ([?ung], [?guerre]) or blurred is a hole.
- The 135 unglossed struck signs are sized as 32 hole words (4.4 signs a word, R4232's ratio): an estimate,
  stated as one.
- A word the writer spelt with one letter for two (elle[e]st, lequel[l]uy) or with a letter missing (arme[e],
  est[é], lu[y]) is a hole, the conservative reading; i for y (lui, n'i) and z/s endings (vouldres) are spellings.
- The name code glossed "Rang.." is a hole (the gloss is truncated; "Rangone" is supplied).
- Class stays **read in part**: R4232 is read (0.969), R3697 is read in part (0.771), both 0.883; every open gap
  has an outside blocker (illegible on the only scan, or too short), so this is not the open-avenues tier.
