# Rennes 1563 — Catherine de Médicis / Court → Bernardin Bochetel, bishop of Rennes

Catalogue item 11 (class B). Goal: read the undeciphered letters
- BnF fr. 3181 f. 55 (Catherine, 31 July 1563) — ark btv1b9059845t, view 36 (folio = view + 19)
- 500 Colbert 390 p. 139 (ark btv1b10033942k, view 70; "Deschiffrez vous mesmes" note) and p. 357 (view 180)
- 500 Colbert 392 p. 231 (ark btv1b100339594, view 112; Bourdin, ~30 lines all cipher)

## Prior art
Tomokiyo, "French Ciphers during the Reigns of Charles IX and Henry III"
(https://cryptiana.web.fc2.com/code/henryiii.htm): reconstructed the Bishop of Rennes'
cipher 1561-1564 (`images/CharlesIX_Rennes.png`) from the deciphered letters in Colbert 390
and fr. 3158 f. 1 (Francis II, 3 Sept 1560, read with the key). fr. 3181 f. 52 (28 Feb 1563)
and f. 57 (10 Aug 1563) use the same cipher and carry marginal decipher glosses (views 33, 38);
f. 55 (31 July 1563) undeciphered. A second cipher (Cardinal de Lorraine → Rennes 1563,
Colbert 392 p. 27) = `images/CharlesIX_Rennes2.png`.
Short function words (est, plus, pour, que) double as NULLS in this key.

## Key (Tomokiyo reconstruction, images/CharlesIX_Rennes.png)
Letters (homophones separated by spaces; descriptions of glyphs):
- a: z / eta / long-s / ff-lig
- b: h / y-loop (8-like with tail)
- c: 3 / m-like / * / E
- d: La-lig / gamma-loop / x / script-v-dot
- e: d / xy / xi / backslash
- f: 4 / phi
- g: a / a-tilde / beta (circled)
- h: pi / pi-macron / c-hook
- i/j: 10 / 10-macron / m-hook / k / lz
- l: 6 / sigma / beta2
- m: 9-left / J-hook / N / d3
- n: 9 (circled) / u-hook / u-flourish / ff-tall / tt (circled)
- o: curl-C / 3-like / u-4 / lf
- p: b / Z / N-cap / my
- q: ss-double
- r: 2-like / s-swash / ee / U-cup
- s: 3-swash / phi-cross / V
- t: G-spiral(circled x2) / e-curl / c-tilde / T-bar / 6 / f-cross
- u/v: lambda / mu / w-flourish / w-3 / uv / gl-lig
- x: star4 / star6
- y: 7-hook / T / r-small
- z: theta / theta-slash
Nulls: // , double-dagger, =, r-hook, do, fo, eps3, g3, G-swash(circled), L-swash(circled); plus, pour, que, est, xix, vre (word-lookalikes as nulls)
Word signs: bien=pl, com=delta, con=croc, dit=delta-circ, ent=G-circ, est=#, et=g-tail/tp, faict=tu, faire=ca, la=mn-bar, le=vp, lettre=sc, luy=8
mais=A, nous=>, ont=delta2, par=at, plus=quote2, puis=tz, quant=Omega, que=qq-bar, qui=V-bar, si=z-swash, vous=<, vostre=+
l'Empereur=e-grave-like, Roy de Boheme=V-dot

## State

Status: not read (verify v8, 23 Oct 2026: all four letters decoded, not read; Tomokiyo's key applied).

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): **read in part**. f. 55,
Colbert 390 pp. 357-358 and Colbert 392 p. 231 build French sentences with scattered holes (`aligned/*.txt`; reviewed
B in `profile.json`). **Colbert 390 p. 139 is decoded, not read**: its first seven lines read, lines 8-14 are mostly
unread runs and code words. Reading figure 65.8% (sense tokens in the three letters that read, 1,520 of 2,311); the
79% below (sense over all four) is withdrawn as a reading figure.

23 Oct 2026, re-reading (REREAD_BRIEF, batch b33), p. 139: still **decoded, not read** (partial reading
`c390_p139_reading.md`, 0.25 clean sentences, b17 fr; log `c390_p139_reread_log.md`). All 184 views of Colbert 390
contact-sheeted: no clear copy or decipherment of the note. Found an unused key source in the same volume: Catherine's
**15 Dec 1562** letter (pp. 115-127), whose ciphered paragraphs (p. 118 lower, pp. 119-121, 125, 127) La Ferrière I
449-451 prints from the decipherment joined to it; p. 118 top is already written out in clear. Not aligned yet: it is
the next step for p. 139's open signs.

23 Oct 2026, second re-read (batch r2j), p. 139 against the 15 Dec 1562 letter: still **decoded, not read** (0.25,
hole rate 0.265). The 15 Dec letter's cipher is on pp. 117 (5 lines), 118 (22), 125 (about 35) and 126 (8); pp. 119-121
are the cursive decipherment La Ferriere printed. pp. 117-118 transcribed sign by sign (`c390_1562-12-15_cipher.txt`,
949 signs) and aligned with La Ferriere I 449-450 (`c390_1562-12-15_plain.txt`; hard EM,
`research/reading_audit/r2j_rennes_em.py`, table `c390_1562-12-15_em.txt`): ∂ = m 26/31, ẟ = r 12/13, ā = g 7/7,
♯ = y/et/est, + = f/s/x, ꞓ = o/h, ℒ = *dict*, ꝩ = *(le) roy des Romains*, ∂a = *Allemaigne*. pp. 125-126 inspected:
same inventory. **None of p. 139's open signs (ẟao, aʓ, ℛ, ℞, ẟ + superscript) occurs in the letter**, so the blocker
is now no-key-material. p. 139 retried (`research/reading_audit/r2j_p139_lattice.py`): *fils* carried (+ = s), l. 8
*passeront en ce [?voyaige] de mon cousin* proposed (the Cardinal of Lorraine's journey; ß = g needed); nothing else
closes. Log: `c390_p139_reread_log.md` "r2j".

Four letters in the same cipher, each read from its own image with values calibrated on
contemporary glossed letters in the same hand (21 Sept 2026). Share of cipher signs in
secure + probable French:

| Item | Date | Reading file | Read |
|---|---|---|---|
| fr. 3181 f. 55, Catherine | 31 July 1563 | `f55_v2_reading.md` | ~91% (80 secure, 11 probable) |
| 500 Colbert 390 pp. 357-358 | late summer 1564 | `c390_p357_reading.md` | ~99% (88 secure, 11 probable) |
| 500 Colbert 392 p. 231, Bourdin | Dec 1562 | `c392_p231_reading.md` | ~85% |
| 500 Colbert 390 p. 139, "Deschiffrez vous mesmes" | 1562-63 | `c390_p139_v3_reading.md` | ~65% (37 secure, 28 probable) |

Token-weighted, about 87% of the 2,310 transcribed signs (estimate, secure + probable). **Measured strictly on 5 Oct 2026 (`measure.py`, see "Push to 95%" below): 79% of 2,308 tokens read as sense, 15% probable, 6% unread.**

- **f. 55**: Council of Trent and the Habsburg marriage; "avancer le concile", "pour le bien
  de la Chrestienté", "ce qui se promect des sessions de Decembre, desquelz vous avez oy
  parler, vous estant dernierement à … Trante".
- **p. 357**: the precedence dispute at the imperial court (1564, after Ferdinand I's
  death): "il fauldra prandre autre pretexte que celuy porté par la depesche du s[ieu]r
  Charon… laisser là quelque secretaire ou aucun des vostres, advisés soubz couleur d'aucuns
  voz affaires particuliers".
- **Colbert 392 p. 231**: Bourdin encloses Catherine's letter of 15 Dec 1562 (La Ferrière I
  448-451) on the secret marriage overture; its leak to Spain ("sçavoit incontinant en
  Espaigne"), "[s]a femme … triumphe de la premiere ouverture que vous luy feistes de ce
  mariage", closing "d'amitié et alliance… à l'honneur de Dieu et au repos de la
  chrestienté". Clear end with date on p. 232.
- **p. 139**: a secret note, "decipher it yourself, trust no clerk, burn it": "que je vous
  tienne pour trop advisé et affectionné et loyal serviteur du roy mon fils… les yeux ouverts
  pour observer… mon cousin… ses actions… beau frère".

Method: `lattice.py` (beam decoder, fr-1530-despatches model) over per-glyph candidate sets;
per-hand values from the glossed siblings in `fr3181_glossed.md` (f. 57-58) and
`colbert390_glossed.md` (p. 138, pp. 189/199, 221-231). Crib material from La Ferrière in
`cribs.md`. Crops are git-ignored and rebuilt from Gallica.

## Setup (earlier session)
This is setup and key calibration, not a completed decipherment. No continuous reading of any of the four target letters has been established.

- Images fetched locally (img/): fr3181 v33-v42 (ff. 52-61), c390 v70-73 + v179-181, c392 v112-115.
- c390 v70 = pp. 138-139 spread: p.139 is the "Deschiffrez vous mesmes" note, ~20 lines cipher,
  plus a cipher paragraph on p. 138 with interlinear gloss visible (left page, partly deciphered).
- c390 v180 = p. 357: Catherine (?) letter, lower two thirds in cipher, ~25 lines, no gloss.
- c392 v112 = p. 231: Bourdin letter, ~30 lines cipher, no gloss.
- f. 55 = fr3181 v36: 17 lines of cipher then clear text (Havre de Grace / Queen of England passage in clear).

## Verification v8, 23 Oct 2026

The translation wave could not translate f. 55, Colbert 390 pp. 357-358 and Colbert 392 p. 231 because they do not read.
Its partial readings (`f55_reading.md`, `c390_p357_p358_reading.md`, `c392_p231_bourdin_reading.md`: the `aligned/`
files put into sentences, `~` probable words and `{n}` runs as holes) score **0.50, 0.27 and 0.17** clean sentences on
explicit holes (`research/reading_audit/v2_score.py`; plain 0.375, 0.133, 0.167; hole rates 0.17-0.23). Holes in most
sentences, and every key source is already tried (Escalation). **All three back to decoded, not read**; with p. 139 no
letter reads: class **not read**, method not solved (Tomokiyo's key applied, kept as an `outcome.parts` item),
`fraction_read` 0.658 -> 0. The partial readings are kept.

## Remaining gaps
- 500 Colbert 390 p. 139 as a whole decoded, not read (ll. 8-14 mostly unread runs and code words; reading audit 22 Oct 2026; re-read 23 Oct, 0.25) - blocker: no-key-material; the 15 Dec 1562 cipher (pp. 117-118, 949 signs) aligned with La Ferriere I 449-450 on 23 Oct (r2j) and pp. 125-126 inspected: the open signs ẟao, aʓ, ℛ, ℞ and the ẟ + superscript code words do not occur in it, and the common-sign values it measures do not close the runs (`c390_p139_reread_log.md`)
Measured 5 Oct 2026 with `measure.py` (strict: only words the signs give at attested values count; 2308 tokens): sense 0.79, probable 0.15, unread 0.06. Re-measured 10 Dec 2026 (round 37, f. 55 re-tokenised): 2307 tokens, sense 0.803, probable 0.142, unread 0.055.
- fr. 3181 f. 55 decoded, not read (round 37, 10 Dec 2026: sense 0.873 by `measure.py`, 94 read of 112 cipher words with each unread run counted as one word; 4 of 8 clean sentences on explicit holes): l.2 ꝥ, ɼ ᑲ; l.4 "10 ᑲ ɗ xy ee z r"; l.8 ß before *dessain*; l.9 "‡ G̃" before *yssue*; l.11 ɾ in *mes{…}e*; l.12 "h Ə" before *Trante*; slips (ayt tenu, monstrrer) - blocker: no-key-material; these signs occur in no glossed passage in this hand (f.57-58 aligned in full; the last three rows of the f.57 cipher, glossed in the f.58 margin, were read in round 37 and hold none of them). The doubled hook = ss (glossed in *passer*, *asseurance*, *dress*) and εʃ = quoy (f.58 *Surquoy*, probable) are applied: *deliberay*, *dessain*, *yssue*, *sessions* now read from the glosses (round 37)
- 500 Colbert 390 pp. 357-358 decoded, not read (v8 23 Oct 2026: 0.27 clean sentences; 0.82 / 0.76 sense): p.357 l.3-4 "6 d 9 ∿ io ꭓ | d λ ʒ ‡ ϑ d Z ℒ d ¢ ⊤̸ d", l.5 head, l.8 avoir / l'effect, l.13 afairres; p.358 s'offrira, esperer, [ajour/gouver]nement, lumiere, remects - blocker: no-key-material; each needs a value no gloss gives (∿ = n, sh = r)
- 500 Colbert 392 p. 231 decoded, not read (v8 23 Oct 2026: 0.17 clean sentences; 0.83 sense): maue, ſ λ ², ‡‡ ~, πꝫ (twice), "ꞁꞁ ℌ z 9 ‡‡", "La ƀ ſſ z", fc 7, conseil, comme en, leurs - blocker: no-key-material; these shapes occur once or twice and in no glossed passage of Colbert 390 pp.189-231
- 500 Colbert 390 p. 139 (0.70 sense): l.2 ā; l.4 "ſ mJ z ʓ G k ẓ ƀ"; l.5 "io ƀ η"; l.8 "ſ λ ſſ ♯ z k ß" and end; l.10-11 "de me donner" (ℊ, ‡‡ unsupported); l.12 ẟao + "ſ σ aʓ 9 ẓ La ſ ƀ"; l.13-14 ẟao + "ʓ k 9 ẓ m io ʓ η ſ ß x1"; code words ẟ, ẟao - blocker: no-key-material; ẟ+superscript are code words and ẟao, aʓ occur in no gloss, key or the 15 Dec 1562 letter (aligned 23 Oct 2026, r2j: there ā = g, ẟ = r)

## Escalation
- [x] siblings: sister volumes Colbert 391, 394, 395 surveyed (sister_volumes.md): no deciphered passage in this cipher; fr. 3181 f. 52, f. 57, f. 58 and Colbert 390 pp. 138, 189/199, 221-231, 241 opened; f. 57-58 and p. 138 give the hands' values; Colbert 392 p. 232 is the clear end of the Bourdin letter
- [x] clear-pages: clear parts of all four letters used for context; Colbert 392 p. 232 dates the Bourdin letter
- [x] known-keys: Tomokiyo's Bishop of Rennes key; the Rennes2 (Lorraine) key checked, not this cipher
- [x] print: La Ferrière I-II (cribs.md): none of the four passages printed; Bourdin's enclosure is Catherine 15 Dec 1562; Tomokiyo lists all four as undeciphered
- [x] key-rebuild: per-hand values from glossed siblings, LM lattice decoding
- [x] retry: every letter re-run after each new value set; p. 139 control re-run withdrew four readings
- [x] retry (5 Oct 2026): every letter re-transcribed against fresh native IIIF crops (hi2/) and re-measured strictly with measure.py; corrections in the token files' headers (c390_p139_v4.txt, c390_p357.txt, c392_p231n.txt). Strict sense 0.72 -> 0.79. 95% not reached.
- [x] siblings (5 Oct 2026, second survey): every view of Colbert 393, 396 and fr. 3180, 3182 contact-sheeted: no cipher, gloss, decipherment or key sheet (sister_volumes.md). With 391/394/395 the whole Bochetel series is negative; re-measured, unchanged at 0.79. Remaining outside leads: Tomokiyo's source for the key table, other Bochetel/Rennes correspondence outside Colbert 390-396 (e.g. Vienna HHStA), Lasry.
- [x] clear-pages (23 Oct 2026): all 184 views of Colbert 390 contact-sheeted (research/reading_audit/b33_rn_sheet.py): no clear copy or decipherment of p. 139; the 15 Dec 1562 letter (pp. 115-127) has printed decipherment (La Ferrière I 449-451) and is the next key source, not yet aligned
- [x] known-keys / key-rebuild (23 Oct 2026, r2j): the 15 Dec 1562 cipher (pp. 117-118, 949 signs) aligned with La Ferriere I 449-450 by hard EM; values confirmed (∂ = m, ẟ = r, ā = g, ♯ = y/et/est) and widened (+ = s, ꞓ = h, ʒ = c); pp. 125-126 inspected, same inventory; p. 139 retried: one word carried (fils), one proposed ([?voyaige]); p. 139's code signs are not in the letter
- [x] retry (23 Oct 2026, v8): the three letters' partial readings scored on explicit holes (0.50, 0.27, 0.17); no new value or source; all decoded, not read

## Push to 95% (5 Oct 2026)
**The old 0.87 did not measure sense.** It was a hand estimate of secure + probable per letter, and "probable"
included words that need a sign value nothing attests, or that were filled from context. `measure.py` now
counts: each letter has a word-by-word reading in `aligned/` (`{n}` unread, `~{n}word` probable); every cipher
token must align to the reading through its own candidate values (glyphs.G, the token's `=a|b`, the per-letter
EXTRA table with the evidence for each value), so a reading the signs do not give fails. Sense words are
checked against a 16th-c. French vocabulary. Run `PYTHONUTF8=1 python measure.py`.

| letter | tokens | before (strict) | after | probable | unread |
|---|---|---|---|---|---|
| fr. 3181 f. 55 | 401 | 0.80 | 0.80 | 0.13 | 0.07 |
| Colbert 390 p. 357 | 475 | 0.79 | 0.82 | 0.16 | 0.02 |
| Colbert 390 p. 358 | 275 | 0.76 | 0.76 | 0.22 | 0.03 |
| Colbert 392 p. 231 | 719 | 0.73 | 0.83 | 0.12 | 0.05 |
| Colbert 390 p. 139 | 438 | 0.53 | 0.70 | 0.16 | 0.14 |
| **all** | 2308 | **0.72** | **0.79** | 0.15 | 0.06 |

What moved it (all from re-looking at the signs, not from context):
- **p.139**: "ẟar" in l.9 is a struck-out word; ÿ = d (Tomokiyo's script-v-dot) gives *pour vous en dormir bien*
  (l.3) and *de me* (l.10, still probable); ᵐ C Ꝫ x1 = *come* (ᵐ = the m-like c, Ꝫ = d3 = m) and *totes … passeront
  en ce* (ƀ = p, the key value); the "€" before *cousin* is ℒ (null) + the m-like c, so *mon cousin* is secure;
  *encores que je n'en visse aucunement a doubter*; *beau frère … de vostre [ẟao]*.
- **p.357**: l.14 and l.15 had signs doubled where two half-line crops overlapped; with the doubles removed
  *de deniers … envoyé querir* aligns (ɥ = gamma-loop d).
- **Colbert 392**: *Je vous envoye* (l.1 opens with two nulls); *ne l'asseurer qu'elle la toute tel[l]e* (l.5);
  *propre* (6-shaped b = p); *difficulté* (ẽ = ff); *je vous advis* (ıō, not w); raised small z = a in *s[a]ns*,
  *y [a]voit*, *[a]u repos*; dʒ = mm in *femme* and *commun*; ff-ligature a in *aliance*.
Tried and failed: the p.139 runs listed above, "choses" (needs € = h against the € of afin), f.55 l.1-2 openings.

## Contribution by WAINUT (27 Oct 2026)

Contributed by WAINUT (https://github.com/WAINUTAI), a Dutch AI company. The work was done with AI language-model
agents. The changed signs were read on the Gallica image (fr. 3181, btv1b9059845t view 36); those of lines 2, 4, 8, 9
and 11 were checked a second time, independently, on the image and on Tomokiyo's key. The l. 7 change was not
re-checked on the image. This section covers **fr. 3181 f. 55 only**; Colbert 390 pp. 139 and 357-358 and Colbert 392
p. 231 were not re-opened. The text above is unchanged. The new files are in `wainut/`,
and `profile.json` gains one `outcome.texts` entry, a credit and dated solution steps (existing entries untouched).

**Outcome: f. 55 stays decoded, not read.** The third pass proposes values for several of the open runs and removes
slips. It is not a measured gain: on `docs/_check_reading.py` the new reading has 0.545 clean sentences (6 of 11) and a
hole rate of 0.132, below the existing `aligned/f55.txt` (0.6) and `f55_v2_reading.md` (0.562); the French-word share
rises only a little (0.764 to 0.793, below), and the ss value for the doubled e-sign is proposed from context in three
places with no gloss. The `outcome.texts` entry has its own doc id, `fr3181-f55-v3`, so it does not shadow the main
`fr3181-f55` entry (review of PR #106). That is still under the bar for "read in part", and several
values rest on context, so we do not claim a reading. The French reading and an English translation are given for
checking.

### Files

- `wainut/f55_v3.txt`: the token list, `../f55_v2.txt` with this pass's edits (written by `python wainut/f55_v3.py --write`).
- `wainut/f55_v3_decryption.md`: line-by-line decryption, and a table of every change with how sure it is.
- `wainut/f55_v3_reading.md`, `wainut/f55_v3_translation.md`: the cipher as French sentences with holes, and English.
- `wainut/f55_v3.py` (standard library), `wainut/f55_v3_output.txt`: decode of v2, the first v3 proposal and v3 as
  checked, with controls.

### The reading (holes marked)

> [clear: c'est pour] Par où j'ay sceu ce que vous avez descouvert {…} par delà[?] du mariage[s], et vostre advis sur
> la conduicte d'iceulx, en mon intention se trouve toute conforme; et ay tenu ce chemin, dont je ver[r]ay ce qui
> pourra sortir. J'ay auss[i] entendu ce que l{…} vous mist en avant, qui l'avoit deeliberay[?] faire pour le[?] bien
> de la Chrestienté[?] et avancer le concile. A ce que je veoy, chacun faict {…} dessain[?] à part; et monstr{…}er
> b[?]one [et?] fructueuse {…} yssue[?] de ce concile. Mais nous sommes [à] voir l'utilité qui en sortira,
> mesmes{…}e ce qui se promect des sessions[?] [de] Decembre, desquelz vous avez oy parler[?], vous estant
> dernierement à {…} Trante. [clear: Au demeurant ...]

> By which I learned what you discovered {…} over there[?] about the marriage[s], and your advice on how to conduct
> them, with which my intention agrees in full; and I have held to this course, and I shall see what may come of
> it. I have also heard what {…} put forward to you, which he had resolved[?] to do for the good of Christendom[?]
> and to advance the Council. As far as I can see, each one pursues {…} design[?] apart; and to show a good[?]
> [and?] fruitful {…} outcome[?] of this Council. But we have yet to see what benefit will come of it, in
> particular{…} what is promised from the December sessions[?], which you heard talk[?] of when you were lately at
> {…} Trent.

### What changed, and how sure it is

- **l. 2.** The first sign (looped L) is a null, as in Tomokiyo's null column: confirmed. The heavy sign after *par*
  is read d, giving *par delà*: probable only. The sign is blotted, and Tomokiyo's b column has a similar sign.
- **l. 4.** *ay tenu*, not *ayt tenu*: there is one circled G, and it belongs to *tenu* (confirmed). ee = r,
  Tomokiyo's r homophone (confirmed), so the run after *dont* reads *je ver[r]ay*. The last small sign is either
  Tomokiyo's y sign ⊤ or his r-like null; *je ver[r]ay* or *je vera* is French either way. (The first proposal said
  Tomokiyo's y column has an "r-small" sign. It does not; that was corrected on the second look.)
- **l. 7.** ɸ b read as χ-p, the *xpienté* abbreviation of *Chrestienté*. Plausible, not re-checked on the image.
- **Doubled e-sign = ss [?].** The pair stands where French needs *ss* in all three places: *dessain* (l. 8),
  *yssue* (l. 9), *sessions* (l. 11). The second look showed that l. 8 has the ligatured pair (the first proposal
  counted one sign and read *desain*), and confirmed the sign counts in l. 9 (one e-sign fewer than v2) and l. 11.
  No gloss in this hand confirms the value. Tomokiyo's s column has an "ll"-like homophone (row 5) that may be this
  pair, but his small key image cannot settle it.
- **l. 8-9.** The first proposal read the opening of l. 9 as *b o*. That contradicts its own values in l. 8
  *monstrer*, where the same two signs are o and n. The v2 reading is restored: *b|one [et?] fructueuse*, with [?] on
  the b, because the last sign of l. 8 may be struck through by the writer (or be Tomokiyo's e sign).
- **Not re-checked:** *pour le bien* (l. 6) and *oy parler* (l. 12) both need the sign `sc` (v2 value *lettre*) to
  stand for *le*. Marked [?].

### Controls

`python wainut/f55_v3.py`: the share of letters covered by French words of 3 or more letters is 0.764 for v2 and
0.793 for this pass. With the letter values shuffled among the signs (200 runs) the median is 0.342 and the best
0.444; with the token order shuffled within each line (200 runs) the median is 0.436 and the best 0.502. This shows
that the key gives French as a whole; it does not test each disputed sign.

### Still open in f. 55

l. 2 the sign before *par* (a null, *et*, or *vous*); ll. 5-6 the subject of *vous mist en avant* (no signs for
*l'on* or *le roy des Romains*); l. 6 *l'avoit deeliberay* (*délibéré* written with -ay, or a new clause *[je]
délibéray*); l. 8 the sign before *dessain* (*son* expected) and the extra sign inside *monstr{…}er*; l. 9 the sign
after *fructueuse*; l. 11 *mesmes{…}e*; l. 12 the two signs before *Trante* (h = b by a gloss, ϑ = m; no word fits).
A glossed passage in this hand with *ss* written as the doubled e-sign would settle the ss value.

### Prior art

La Ferrière, *Lettres de Catherine de Médicis* II (1885), pp. 79-80 (archive.org OCR, re-checked): "1563. - 31
juillet. Orig. Bibl. nat., fonds français, n° 3181, f° 55 r° et v°", *A monsieur de Rennes*. The cipher passage is
blank, with the footnote "Partie chiffrée", between "c'est pour" and "Au demeurant". We found no contemporary or
printed decipherment. Tomokiyo's "undeciphered" listing was not re-checked.

## Issue #1708 (Mathieu Rannou, 10 Dec 2026)

From issue #1708 by Math680, Mathieu Rannou (engineering student at IMT Atlantique, France). He proposed, for fr. 3181
f. 55: the joined pair of e-hooks = ss (a single hook = e), giving *dessain* (l. 8), *yssue* (l. 9) and *sessions*
(l. 11); *deliberay*, not *deeliberay* (l. 6, one hook between d and l); the ε sign with a long descender of l. 3 =
*quoy* (*d'iceulx, en quoy mon intention se trouve toute conforme*); and that the f. 57 text continues after "point
ouy" in two lines at the foot. His PDF of crops and his ZIP of sign boxes are GitHub attachments, which this session
cannot open (403); the review below was made on the Gallica images (btv1b9059845t views 36, 38, 39) through the IIIF
route.

- **Doubled hook = s(s): accepted, one glossed witness.** The *passer* of f. 57 (`fr3181_glossed.md`, written there
  as ƀƀ) is two hooks of the single ᑲ = e shape, with tall stems, joined by a stroke: the same pair as f. 55 ll. 8, 9
  and 11 (seen side by side). WAINUT's third pass (27 Oct) closed with "a glossed passage in this hand with *ss*
  written as the doubled e-sign would settle the ss value": this is that passage, though one witness only, and the
  division of *ca z z̶* before it leaves open whether the pair is s or ss there. *dessain*, *yssue* and *sessions*
  move from context-only to probable with a gloss.
- **εʃ (l. 3) = quoy: probable.** f. 58 cipher l. 10 has the sign between *s u r* and *je desire*, where the margin
  reads "Surquoy je desire avoir responce" (seen on view 39). One glossed instance; the sentence works.
- **l. 6 *deliberay*: plausible**, not re-counted sign by sign here.
- **f. 58 "asseurance" with the pair: confirmed in round 34** (below). **"dresser"**: not checked in round 33.
- **f. 57 foot lines: they are clear letter text**, in the secretary's hand, not decipherment. The cipher stops at
  "point ouy" and resumes on f. 58 with *instance* ("Instance envers eulx ..." in the f. 58 margin); the foot lines
  ("Tost apres laquelle j'ay advisé vous faire ceste depesche ... faire toute") are the clear text between. Recorded
  in `fr3181_glossed.md` as context.

**Effect on the outcome: none on the class.** f. 55 stays decoded, not read, and the target stays not read: the
words gained are three or four, the ss value has one witness, and the other open runs (l. 2 ꝥ, ɼ ᑲ; l. 4; the sign
before *dessain*; l. 9 after *fructueuse*; l. 11 *mes{…}e*; l. 12 before *Trante*) are untouched. Not re-measured;
`wainut/` files and `aligned/f55.txt` left as they were.

### Round 34 (10 Dec 2026): his files, and the "asseurance" alignment

He then put his files in a public repository, github.com/Math680/rennes1563-evidence (commit 57a25fe, 10 Dec 2026):
`f58_asseurance_sign_by_sign.png`, the PDF of crops (`Rannou_f55_evidence.pdf`, 4 pages) and the ZIP of hand-drawn sign
boxes (`f55_sign_boxes.csv`, 404 boxes; `f57_signs_with_values.csv`, 457 boxes). The ZIP's README says the f. 57 values
were assigned by Claude (AI) reading each row against the contemporary decipherment, and the PDF says its alignments
and comparisons were made with Claude; the sign boxes are his. The files were read here, not copied into the repository.

- **"asseurance" on the f. 58 page (BnF view 39, the verso carrying the f. 58 margin), cipher l. 1: confirmed.** Checked
  on the full-size view (openapi.bnf.fr IIIF, 4358 px). Line 1 reads `z aß ᑲ m i | ſ ᑲ ᑲ xη μ h̲ z η m ct | r̄ ß θ 7 ...`.
  His ten signs are ſ = a, the two hooks = s s, xη = e, μ = u, h̲ = r, z = a, η = n, m = c, ct = e. Each value is already
  in Tomokiyo's key or the f. 57 glosses (ſ and z = a, xη = e, μ = u, h̲ = r, m = c). The ten signs give the ten letters
  of the margin's *asseurance*, in order. The four signs before them give *avec* (z = a, aß = v, a single ᑲ = e, m = c;
  i is a stroke) and match the margin's "ce royaulme avec / asseurance qu'ils y ...". So in one line a single hook is e
  and the pair is s + s. This is the second glossed witness for the pair. It also settles the question that *passer*
  left open: the pair stands for two letters, ss, and not for a single s. On this page the two hooks are written
  separately, not joined. *dessain*, *yssue* and *sessions* in f. 55 (ll. 8, 9, 11) now rest on two glossed witnesses
  for the pair. The pair's value is now attested by the glosses, not only by context.
- **Where the cipher of this page starts.** The cipher opens with *avec asseurance*. The margin above "asseurance"
  ("Instance envers celle a ce qu'ils soient passez de dressé le voyage des enfans par ce royaulme avec") is therefore
  not the decipherment of this page's first line. His point 3 puts "dresser" in the last cipher rows of f. 57, so this
  part of the margin glosses the end of the f. 57 cipher. That does not fit our round-33 note, which has the f. 57
  cipher stopping at "point ouy", followed by the two clear foot lines that end "faire toute". **Open:** where the
  cipher for "instance ... royaulme" stands on f. 57 was not located in this review.
- **"dresser" (his PDF, point 1C): seen in his crop only** (`La h̲ ᑲ ᑲ ᑲ` = d r e s s, with the final e missing). It was
  not found on the page here. It stays a weaker witness, as he says.
- **f. 55 l. 7, the looped sign before *-piente* = x, giving *Xpienté* (Chrestienté) (his PDF, point 4, offered as a
  suggestion from the shape).** His two crops (f. 55 l. 7 and the x of *euix* on f. 57) look alike. Not checked on the
  page. It would support the probable *chrestiente* already in the reading.

**Effect.** The ss words of f. 55 now have key material from the glosses, so the no-key-material blocker no longer
covers them. They are a workable item: `f55_v2.txt` transcribes the hooks as plain `e` tokens. The pairs need a token
of their own (= s each), and then `aligned/f55.txt` and `measure.py` need a re-run. That has not been done in this
review, and the f. 55 figures (0.80 sense, 0.50 clean sentences) are unchanged. The class is unchanged as well: f. 55 is
decoded, not read, because its other runs (l. 2, l. 4, the sign before *dessain*, l. 9 before *yssue*, l. 11 *mes{…}e*,
l. 12) still have no glossed value. The target stays not read.

### Round 37 (10 Dec 2026): f. 55 re-tokenised; the end of the f. 57 cipher; "dresser" and the looped x

Checked on the full-size images through the openapi.bnf.fr IIIF route (view 36 for f. 55, view 38 for f. 57; crops
at native resolution, not kept).

- **The hooks of f. 55 on the page.** l. 6: *La ᑲ 6 10 x̶ ᑲ ...*: one hook between d and l, so *deliberay*, as Rannou
  said; `f55_v2.txt` had two `e` tokens there. l. 8: *ß La ᑲ ᑲᑲ z 10 9 z*: a single hook, then a joined pair: *d e ss a
  i n*, **dessain** with no letter supplied; `f55_v2.txt` had only two hooks there. l. 9: *‡ G̃ ꜧ ᑲᑲ ɗ ᑲ La*: **yssue**,
  then *de ce concile*; `f55_v2.txt` had four hooks there, the page has three. l. 11: *¢ ᑲ ᑲ ᑲ 10 ꞓ 9 ¢*: *s e ss i o n
  s*, **sessions**. So the transcription is corrected at these four places, and the pairs get a token of their own:
  `hs=s` for each hook of a pair (glossed in *passer* on f. 57 and *asseurance* on f. 58). l. 3: the εʃ sign takes the
  candidate *quoy* (`e2=quoy|-|n`; one glossed witness, f. 58 *Surquoy*), read as probable.
- **Re-measured** (`aligned/f55.txt` and `f55_reading.md` updated, `measure.py`): f. 55 sense **0.873** (was 0.798),
  probable 0.090 (0.132), unread 0.037 (0.070), 400 tokens (401; one hook fewer). All four letters: sense 0.803 (0.790)
  over 2,307 tokens. By words in `aligned/f55.txt`: **94 read of 112 cipher words**. That counts the six unread runs
  `{n}` as one word each, so the holes, 18 at least, are a lower bound (was 89 of 108). *deliberay*, *dessain*,
  *yssue* and *sessions* now read from the key and the glosses; *quoy* is probable. The partial reading's sentences
  are unchanged on the explicit-hole measure: 4 of 8 clean (`research/reading_audit/v2_score.py`), hole rate 0.154
  (0.168). The plain measure drops from 3 of 8 to 2 of 8, because *dessain* and *yssue* are not in the word list.
  f. 55 stays **decoded, not read**: the runs of l. 2, l. 4, the sign before *dessain* (ß), l. 9 before *yssue*
  (‡ G̃), l. 11 (ɾ) and l. 12 still have no glossed value.
- **The end of the f. 57 cipher (the round-33 / round-34 contradiction): resolved.** The cipher of f. 57 does not stop
  at "point ouy". Its last two and a half rows carry the opening of the f. 58 margin. The end of the third row from the
  bottom reads *... ſ 9 m d | ᑲ ɳ µ xɳ*, i.e. *[inst]ance enve[rs]*. The next row ends *... z m d V ß ⊏ ¢ ... La h̲ ᑲ ᑲᑲ*,
  i.e. *a ce qu'ils ... dress*. The last row reads *ʒ ɕʃ µ ſſ # z ā ᑲ La d ¢ ✗ ꝥ ᑲ ɳ ε z 9 ¢ ā ‡ at m ᑲ h̲ ſſ # z uß ß
  g d*: *[r] le voyage des [..] enfans [..] par ce royaulme*. Only values already glossed are used (ɕʃ = le, µ = v,
  ſſ = o, # = y, ā = g, La = d, at = par, m = c, uß = u, ß = l, small g = m), plus ε = f in *enfans*, which is read from
  the gloss here. So the f. 57 margin glosses its cipher only as far as "point ouy". The rest of the f. 57 cipher,
  "instance envers celle a ce qu'ils soient passez de dressé le voyage des enfans par ce royaulme", is glossed at
  the head of the f. 58 margin, and the f. 58 cipher opens with *avec asseurance*. The two clear foot lines of f. 57
  stand below this cipher. The round-33 note ("the cipher stops at point ouy") is corrected. Signs between *des* and
  *enfans*, and after *enfans* (✗ ꝥ, ā ‡), were not given values.
- **"dresser" (Rannou's point 1C): seen on the page.** The end of the second-last cipher row of f. 57 is *La h̲ ᑲ ᑲᑲ*
  (d r e ss), and the last row opens with ʒ. That fits the margin's *dressé* or Rannou's *dresser*, with one e not
  written. So the pair is ss here as well, a third glossed place, though the word lacks a letter.
- **The looped sign of f. 55 l. 7 (Rannou's x of *Xpienté*): seen, not settled.** On the page the sign after *la*
  (`phi` in `f55_v2.txt`) is a closed loop with a tail, followed by *ƅ 10 ᑲ 9 G ᑲ̃* (p i e n t e). The x signs seen in
  the last rows of f. 57 (*ʃʃ ʒ ✗ı x ɳ*) are plain crosses. Rannou compares it with the x of *euix* on f. 57, which was
  not looked at here. *chrestiente* stays probable.

