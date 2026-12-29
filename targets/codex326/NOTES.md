# Catalogue 13097 — Penn, Ms. Codex 326, ff. 398v–399v

Status: read in part (f. 399r: 149 of 175 cipher words, 85.1%; f. 399v is not read)

Two people read f. 399r on 29 December 2026, on their own: Bryce Adams (issue #4956, posted 07:31 UTC)
and Mikael Hammarlind (PR #4996, first commit 11:41 UTC). This folder is built on the second and joins the first.
The section "Two transcriptions compared" says where they differ and what the image shows.

Philadelphia, University of Pennsylvania, Oversize Ms. Codex 326,
ff. 398v–399v. OPenn images 2446_0705 (398v), 2446_0706 (399r),
2446_0707 (399v), public domain:
https://openn.library.upenn.edu/Data/0002/mscodex326/

Two cipher documents on one opening, in two different systems:

- **f. 399r: an Italian love letter in cipher — read in part (85.1%).**
- **f. 399v, lower half: a second cipher — decoded, not read.**

The library record says only "a cipher (f. 398v-399v)" and places the
manuscript in Venice[?] in the second half of the 16th century. No
earlier decipherment was found (project issues, Zenodo, web — checked
29 Dec 2026; DECODE not independently queried).

## f. 399r — the letter

### Key

Written under the text on f. 399r itself (verified letter-for-letter
against the OPenn master image, 4442×5874):

    A b c d e f g h i L m n o p q r s t u z
    5 3 8 2 a R o 9 t p 7 6 i u m 4 g f c Z

Three points not on the key row, all from the text itself:

- A sign like r is a second form of `2` (d): *da, de, del, dalla,
  intendo, mandaste*.
- The sign `2` also stands for e, in 11 words read whole: `892` four times
  (lines 5, 8, 14, 15, all *che*), `ga6f24` (line 3, *senter*), `5c24` (line 3, *aver*),
  `72ZZ'` (line 4, *mezz'*), `fi4f2f5` (line 9, *torteta*), `g54a32` (line 12, *sarebe*),
  `ut58245` (line 16, *piacera*) and `Rt62` (line 17, *fine*).
  Bryce Adams takes it as an angular form of `a`. The classification is by sense:
  other tokens read `2` as d and count as exact.
- `9` (h) stands three times where `g` (s) is wanted: *se* (line 8), *se* and *baso* (line 17).
  It looks like a g without its loop. The three words are counted as holes.

How the key was obtained: it stands on the same page as the text.

### Transcription

Signs as they look, slips kept. 6 = b-like sign; 9 = q-like sign
without a loop; g = with a loop; r = r-like form of 2; Z = the tall
sign of the key row (value z); c is often written like e; `?` =
blotted sign; `[ ]` = struck out; `~` = a small wave with no value; `y` = a sign like y or x. Not blind: the key row stands on the same
page and the sense was followed while transcribing; the transcription
was afterwards spot-checked against the image (lines 1, 8, 14, 18) and
the 25 unresolved words re-read at master resolution.

    01 56t75 7t5 854tggt75 . ti 6i6 i 75625fi p' i85 , 6i6 ua48y2 6i6
    02 cipaggt R54 ragut58a4 5 82gfat , 89agi 89a 5' 5ca4t5 5cf ,
    03 5 75pa , 75 ua4 6i6 ga6f24 gf4autft , 89a ti 6i6 uiggi 5c24
    04 uaoti fiff5ot5 6a 7562i 72ZZ' c65 gaZa6a r5pp5 cigf45 2t mcagf5
    05 [75ff] 75fft65 t6fa6ri 89a 6i6 6a 75o65fa , a 892 ga p5 5cagft .
    06 5cf5 7a p' 5ca4agfa 75625f5 5 7a [fcff5ct5] fcff5ct5 ua4 R54
    07 raguaffi 5 89t 2a3i , ua p5 7562i ga3 uit Rigga gt5c4i
    08 892 7a p5 756r5gfa t63af4i . 8i4 7ti . 9? 9a uifaggt
    09 5ca4 c65 fi4f2f5 ra mc5p89a [8] 8cg5 ua4 mcagf5
    10 ga45 , 89a i 5 5piot54 8i6 7t c6 ou6ftpi7i r5 34aga5
    11 r5p mt5pa t6 34agg5 a3t 46Rt6tfa 8i4fag5a 7t ,
    12 g54a32 g545 , ga 568i 6i , 5ca4i ) u5fta6ft5 rap
    13 a5gg54 6i6 u5gg5t ga 6i6 mc56ri ca66t 5 ctgtf54ct
    14 892 a45 gf5fi r5p u4t7i844ti a mc56ri ci4afa
    15 u5gg54i , gf54i , ct R54i fcffi mcappi 892 5 cit
    16 ut58245 . ua489a cit gip5 gapa io6t 3ti 3a6a ,
    17 gacipafa , ~ 92 6i6 cipafa a 8i6 f5p Rt62 ct 359i
    18 7tppa a 7tppa cipfa a ct 52i4i ua47i [4] 4ripi )

Counting rule: whitespace tokens, without lone punctuation, the wave of
line 17 and the 4 struck-out tokens. Total: 175 cipher words. Every word is a row of
`word_ledger_399r.tsv`.

### Decipherment (unedited output of the key; u = u or v)

    01 anima mia carissima io non o mandato l' oca non perc?e non
    02 uolessi far despiacer a cestei cheso che a' aueria aut
    03 a male ma per non senter strepiti che io non posso auer
    04 pegio tottagia ne mando mezz' una sezene dalla uostra di questa
    05 mattina intendo che non ne magnate e che se la auesti
    06 auta me l' auereste mandata a me tuttauia per far
    07 despetto a chi debo pe la mando seb poi fosse siauro
    08 che me la mandaste inbetro cor mio h? he potessi
    09 auer una torteta de qualche cusa per questa
    10 sera che o a alogiar con mi un gpntilomo da bresea
    11 dal qiale in bressa ebi rnfinite cortesae mi
    12 sarebe sara se anco no auero patientia del
    13 eassar non passai se non quando uenni a uisitarui
    14 che era stato dal primocrrio e quando uorete
    15 passaro staro ui faro tutto quello che a uoi
    16 piacera perche uoi sola sele ogni bio bene
    17 seuolete he non uolete e con tal fine ui baho
    18 mille e mille uolte e ui adoro permo rdolo

Counts (from `word_ledger_399r.tsv`): 138 words exact under the key row (78.9%); 11 more with `2`
read as e: **149/175 = 85.1%**; 26 holes (table below).

Lexicon check (made on the first version of the transcription, before the review): words of ≥4 signs decoding into words of
`lang/lexicons/it.json.gz`: 55/86 = 64.0% for the true key; 2,000
shuffled keys: mean ~0.9%, max ~8–9%.

### Words corrected from the sense (all counted as holes)

| line | cipher | key gives | read as | what the image shows |
|---|---|---|---|---|
| 01 | `ua48y2` | perc?e | perche | fourth letter is a y-like sign, not 9 |
| 02 | `82gfat` | cestei | costei | 2 (e) for i (o) |
| 02 | `5'` | a' | l' | 5 (a) for p (l) |
| 04 | `fiff5ot5` | tottagia | tuttavia | i for c, o for c; written rightly in line 6 |
| 04 | `gaZa6a` | sezene | se bene | z-like sign for 3 (b) |
| 07 | `ua` | pe | ve | u (p) for c (u); a plain u |
| 07 | `ga3` | seb | se ben | cut short |
| 07 | `gt5c4i` | siauro | sicuro | 5 (a) for 8 (c) |
| 08 | `t63af4i` | inbetro | indetro | 3 (b) for 2 (d) |
| 08 | `9?` | h? | che | first sign missing, last one blotted |
| 08 | `9a` | he | se | 9 (h) for g (s) |
| 09 | `8cg5` | cusa | cosa | c (u) for i (o) |
| 10 | `ou6ftpi7i` | gpntilomo | gentilomo | u (p) for a (e) |
| 10 | `34aga5` | bresea | Bressa | a (e) for g (s) |
| 11 | `mt5pa` | qiale | quale | t (i) for c (u) |
| 11 | `46Rt6tfa` | rnfinite | infinite | 4 (r) for t (i) |
| 11 | `8i4fag5a` | cortesae | cortesie | 5 (a) for t (i) |
| 12 | `g545` | sara | cara | g (s) for 8 (c) |
| 13 | `a5gg54` | eassar | passar | a (e) for u (p) |
| 14 | `u4t7i844ti` | primocrrio | primocerio | 4 (r), blotted, for a (e) |
| 16 | `gapa` | sele | sete | p (l) for f (t) |
| 16 | `3ti` | bio | mio | 3 (b) for 7 (m) |
| 17 | `92` | he | se | 9 (h) for g (s) |
| 17 | `359i` | baho | baso | 9 (h) for g (s) |
| 18 | `ua47i` | permo | per mo | sense open: "per mio" is meant, or a form of the writer |
| 18 | `4ripi` | rdolo | idolo | 4 (r) for t (i) |

The holes are the writer's slips and short forms, not reader errors: the image shows the sign transcribed,
and it is not the sign the key requires. This was checked on the OPenn master image by the contributor and
again in the review of PR #4996 (AI agent, all 26 places).

### Two transcriptions compared

Bryce Adams's transcription is kept as posted in `transcription_399r_adams.txt`. The two were set side by
side sign by sign (about 700 signs, 25 places differ) and each place was looked at on the master image:

- The same sign under two names (`a*`/`a` or `2` for e): 6 places. No change in the text.
- **Image agrees with Mikael Hammarlind:** line 1 `y` in *perche*; line 4 *tottagia* (`i` and `o` for two `c`), `Z` in *sebene*, `r5pp5`
  *dalla* and `2t` *di* (Adams: *all'a*, *ei*); line 8 `3` in *inbetro* and the blotted `9?`, `9a`; line 9 *cusa*; line 10
  *gpntilomo*, *bresea*; line 11 *qiale*, *rnfinite*, *cortesae*; line 14 the blotted `4`; line 16 *sele*. In most of these
  Adams wrote the sign that the word needs, so the count of 164 of 177 words in the issue is too high.
- **Image agrees with Bryce Adams:** line 1 `p' i85`, *l'oca* (not a clear abbreviation *per*); line 3 *senter* (not
  *sentir*); line 4 *mezz'una* is whole; line 7 *seb* is a cut form, so a hole; line 17 *se volete, se non volete*, and the
  wave before the second *se* has no value.
- Line 17 `359i`: both have `g` (*baso*); the image shows the sign without a loop, as in *se*. Counted as a hole.

### Reading

Punctuation, accents, v and word division are ours. `{ }` = corrected
from the sense (a hole in the count).

> Anima mia carissima. Io non ò mandato l'oca, non {perché} non
> volessi far despiacer a {costei}, che so che {l'}averia aut' a male,
> ma per non senter strepiti, che io non posso aver pegio. {Tuttavia}
> ne mando mezz'una, {se bene} dalla vostra di questa mattina
> intendo che non ne magnate, e che se la avesti auta me l'avereste
> mandata a me. Tuttavia, per far despetto a chi debo, {ve} la mando,
> {se ben} poi fosse {sicuro} che me la mandaste {indetro}. Cor mio,
> {che} {se} potessi aver una torteta de qualche {cosa} per questa sera,
> che ò a alogiar con mi un {gentilomo} da {Bressa}, dal {quale} in
> Bressa ebi {infinite} {cortesie}, mi sarebe {cara}; se anco no,
> averò patientia. Del {passar}, non passai se non quando venni a
> visitarvi, che era stato dal {primocerio}; e quando vorete,
> passarò, starò, vi farò tutto quello che a voi piacerà. Perché voi
> sola {sete} ogni {mio} bene, se volete, {se} non volete. E con
> tal fine vi {baso} mille e mille volte, e vi adoro {per mo} {idolo}.

### English translation

> My dearest soul. I have not sent the goose; not that I was
> unwilling to displease that woman, who I know would have taken it
> badly, but so as not to hear the uproar, than which I can have
> nothing worse. Still, I send half of one, although from yours of
> this morning I gather that you do not eat it, and that if you had
> had it you would have sent it to me. Still, to spite the one I ought
> to, I send it to you, even were I sure that you would send it back.
> My heart, if I could have a little cake of something for this
> evening, as I am to lodge a gentleman from Brescia, from whom I had
> endless courtesies in Brescia, I would be glad of it; if not, I
> shall be patient. As for passing by, I passed only when I came to
> visit you, having been at the primicerius's; and when you wish I
> shall pass, I shall stay, I shall do for you all that pleases you.
> For you alone are all my good, whether you will or not. And with
> that I kiss you a thousand and a thousand times, and adore you as
> my idol.

In short: a love letter. The writer has not sent the goose, explains
why at length, sends half of one anyway, asks for a cake for the
evening because a gentleman from Brescia — who showed him endless
courtesies in Brescia — is lodging with him, reports his movements
past the beloved's house and a visit to the primicerius, and closes
with devotion.

## f. 399v — the second cipher (not read)

The lower half of f. 399v holds a different cipher: base signs with
small raised numbers (1–82). A struck two-line draft stands above a
four-line fair copy (`transcription_399v.txt`): 49 groups, 47 numbered, one `o` without a number and one blot.

    F1: c13 c1 c73 r36 f33 c8 f29 o32 L43 r36 2:49 L1 o68 r36
    F2: o38 o3 r68 c79 o51 e28 blot +36 L77 c73 r36 +6 L82
    F3: c73 L4 e2 2:33 +1 c19 c73 o3 {L59 c32} o59 o32 t53 L68
    F4: o n8 n3 L33 L43 n77 +53 L68 o8 L48

(Sign labels are shape labels. `n` is the `2` shape with a long tail.) Five places were corrected in the review
after comparison with Bryce Adams's transcription and the master image: `o38` (was o34), `r68` (was r64),
`L68` (was I68), `o8` (was n8), and in F3 `L59` and `c32` are both struck by one line and written again as `o59 o32`.
Adams has `z29` for `2:49`, `t36` for `+36`, and `L46` for `L48`; there the image agrees with Hammarlind.

The draft agrees with the fair copy on all shared material except one
position (draft L48 → fair L43) and one dropped final group (o37).

### The tables on ff. 398v–399v

- **Table A (399v, top): unfinished** — the 21-letter alphabet laid out
  over two rows, no signs ever entered.
- **Table B (399v, middle; a second copy on 398v): complete** — 21
  letters over sign shapes (a tall S-curve, b small open bowl, c
  r-form, d g-form, e crossed vertical, f stacked double-cross form,
  g bar with two ticks, h 8-form, i cursive-e loop, L open curve,
  m u-form, n 3-form, o 6-form, p d-form, q b-form, r hook form,
  s small wedge, t plain vertical stroke, u m-form, z tau-form). The
  398v copy differs in written form at a, e, g, h, m, q, r, t and adds
  one sign after z with no letter.
- **Word-sign table (both pages): 11 words** — per, accio, che, si,
  come, et, quel, se, **is**, al, non, each with its sign. (The ninth
  word is "is": on 399v the cell is written twice, [in?] over "is";
  the cleaner 398v copy reads "is" only.)

Neither table is the 399r key, and neither is used by the 399r text.

### Tests

- **Table B as this cipher's letter key: excluded** (tested on the first version of the transcription). Five shape-bridge
  variants scored against a period Italian tetragram model with 2,000
  shuffled controls each: all below their control mean and far below
  the control maximum (best −6.60 against a maximum of −5.66), vowel
  share 5–14% against Italian's ~40%.
- **Structure:** 37 distinct (sign, number) pairs in 47 numbered
  groups; only c73 (×4) and r36 (×4) repeat more than twice; no sign
  takes a fixed number; the two word-table signs that occur (+ "is",
  2 "non") do not keep a fixed number either (+ takes 1, 6, 36, 53;
  2 takes 33, 49). The working unit is the pair — plausibly sign =
  category, number = the specific entry in a numbered list of at
  least 82 entries. In the struck draft the writer memoed a
  continuation as bare numbers (77, 73, 3) before supplying the signs,
  which fits composition from a numbered list.

## Remaining gaps

- 26 words of f. 399r are the writer's slips, blots or cut forms, listed above - blocker: illegible; the image shows the wrong sign clearly, so no better image or key can close them
- f. 399v: the numbered list is missing. It is not on ff. 398v–399v, and both contributors went through all 717 OPenn images of the codex and found no such list and no second text in this system. No value is assigned to any pair - blocker: no-key-material
- The blot in F2 (position 7) of f. 399v - blocker: illegible

## Escalation

- [x] siblings: all 717 OPenn images of Ms. Codex 326 were gone through by both contributors; no second text in either system
- [x] clear-pages: the pages around the letter (f. 397v, the wine recipe) say nothing about it
- [x] known-keys: the key row of f. 399r reads f. 399r; the second alphabet and the word signs of ff. 398v and 399v were tried on f. 399v and do not read it
- [x] print: searches for the shelfmark and phrases of the letter found no edition; Zacour and Hirsch 1965 not seen
- [x] key-rebuild: f. 399v is too short (47 numbered groups, 37 different) to rebuild a list
- [x] retry: all 26 holes looked at again on the master image; f. 399v tried as positions, coordinates and letters by Bryce Adams, without result

## Transcription doubts

- `~` (f. 399r, line 17) - read: no value; checked: image, decode; a small wave mark. The first version read it as `2`, *e*.
- `?` in `9?` (f. 399r, line 8) - read: ? (blotted sign, unread); checked: image, decode; a smudge, undecidable at master resolution; the word is a hole either way.
- `4` in `u4t7i844ti` (f. 399r, line 14) - read: 4; checked: image, decode; the heavily inked sign has the full anatomy of the adjacent secure 4 (diagonal, crossbar, descender); the sense reading *primocerio* wants an e-sign, so that reading rests on sense alone and the visible sign counts against it.
- `t` (f. 399v, fair copy F3, group 12, `t53`) - read: t, stem-with-bowl shape; checked: image, decode (no key, so the decode decides nothing); resembles the word sign for *per* in the word-sign table; single occurrence, kept distinct; more material in the same system would settle it.

## Credit and tools

- Bryce Adams (issue #4956, CC BY 4.0): first posted reading of f. 399r with the key on the page; transcription of f. 399v. With Amp (Anthropic Claude).
- Mikael Hammarlind (PR #4996): this folder, the transcription used here, the tables of ff. 398v–399v, the tests on f. 399v. With Claude (Anthropic).
- The two agree on the text except for the places listed above. Their mistakes are different, which fits two separate readings.
- No person has checked the joined text.
