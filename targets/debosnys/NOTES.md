# The Debosnys cryptograms (1882–83) — the cipher poem is rhyming couplets; still unsolved

Henry Debosnys murdered his wife Elizabeth in Essex County, New York, and was hanged in April 1883.
He left four encrypted passages, written in jail. Number 3 on Schmeh's Top 50. Unsolved: nobody has
published a decryption of a single word (checked September 2026).

Status: attempted, open (nothing is read; transcription and exclusion work only; see Remaining gaps and Escalation).

## Prior work this project had missed

An earlier version of these notes (15 September 2026) presented the systematic composition of the
glyphs as a new observation. **It is not new.** Brian of the *Sektu* blog made a full transcription in
2017 and got further:

* **1,188 glyph tokens of 425 types**, with 277 types occurring once
  ([transcription revision](https://sektu.blogspot.com/2017/08/debosnys-cipher-transcription-revision.html)).
* A second, **sub-glyph** transcription that decomposes each glyph into ordered components, e.g. the
  signature line `C2B2 XP NU ZOO OM2N SHI` → `<C2 B2> <X DOT> <N U> <O Z O> <O2RNO> <CROSSB>`, with a
  small grammar for glyph construction. Sub-glyph frequencies follow Zipf's law.
* The **"N-glyphs"**: the tilde (N) never stands alone, only at the top of a glyph or under another N.
  He proposed it marks **nasalization**. The cipher poem averages 1.5 N-glyphs a line, against 2.05
  nasal syllables a line in Baudelaire's alexandrines.
* The working hypothesis that **glyphs are French syllables** and sub-glyphs are phonemes.

That transcription does not appear to have been released: the blog posts describe it without linking
a file, and none turns up in Nick Pelling's 2021 review of Sektu's work. So there is still no public
machine-readable text. Separately, Schmeh's page *Henry Debosnys was a
copyist* documents the plagiarism of his clear poems (Matthew Brown, 2021: Thomas Moore, *Peterson's
Magazine*).

## The "monographe verse" is twenty lines of rhyming couplets (Sektu reported it first, June 2017)

**Priority (added 10 Dec 2026).** These notes first presented the couplet pattern as new. It is not: Youngwoo Yoon
(issue #1753, 10 Dec 2026) points out that Brian of the *Sektu* blog reported it in June 2017, in
[A shiny thing](https://sektu.blogspot.com/2017/06/a-shiny-thing.html) (8 June 2017), with a follow-up on
[feminine and masculine rhymes](https://sektu.blogspot.com/2017/06/feminine-and-masculine-rhymes-in.html) (13 June 2017),
including the return of the couplet-1 rhyme at couplet 9. The pattern is credited to him. Not checked here: the blog
refuses this project's review environment, so what exactly the two posts say is taken from Youngwoo Yoon's report.
What follows is this project's own recount from the images (9 of 10 within couplets, 0 of 9 across), which Youngwoo
Yoon reproduced from `verse_transcription.py`, and the tests built on it.

The passage headed *monographe verse* (`c4a.png`, 15 lines, continued on `c4b.png`, 5 lines, signed
*Hênêcos Debosnostys*) is the 20-line cipher poem. Read line by line at three times scale
(`crops/verse_a01`–`a15`, `verse_b01`–`b05`), **the last glyph of each line repeats in pairs**:

| lines | final glyph | lines | final glyph |
|---|---|---|---|
| 1–2 | tilde-curl | 11–12 | delta |
| 3–4 | dotted X | 13–14 | o + cross (lower right / above) |
| 5–6 | Y with ring | 15–16 | dark note with arrow, two dots below |
| 7–8 | barred o | 17–18 | tilde-curl |
| 9–10 | venus sign | 19–20 | curly X |

* Within couplets the final glyphs are **identical in 9 of 10**. The tenth pair shares its base (an o
  with a cross) and differs only in where the cross sits, which under the composition model is a
  near-rhyme.
* Across couplet boundaries (lines 2–3, 4–5, …) they match in **0 of 9**.
* Even if any two glyphs matched 20% of the time, 9 of 10 would arise by chance with probability
  4 × 10⁻⁶; at a more realistic 5–10%, 10⁻⁸ to 10⁻¹¹.
* The couplet-1 rhyme returns at couplet 9, as a recurring rhyme sound would.

That is ***rimes plates***, AABBCC…, the standard French couplet form. Three consequences:

1. **The line-final glyph encodes sound.** Identical final glyphs on rhyming lines mean a glyph stands
   for a phonetic unit carrying the rhyme, not an arbitrary word code. That supports Sektu's
   syllable hypothesis over a word-level or letter-level reading.
2. **The count fits syllables and nothing else.** Glyphs per line, excluding punctuation, run 11–17
   (mean 13.7, ±1 segmentation uncertainty; lines 11–13 lie under a stain). Debosnys's own clear French
   verse, poem No. 10 on `c3.png`, runs **6–11 words** and **24–42 letters** a line, with roughly
   **9–15 syllables**. The glyphs sit at syllable scale, slightly high, as a few pictograms and
   compound marks would make them.
3. **It turns the known-plaintext hunt into a shape search.** Given Brown's plagiarism finding, the
   natural candidate is a *copied* French poem, or a 20-line excerpt: alexandrine-scale rhyming couplets
   whose first and ninth couplets share a rhyme and whose other eight rhymes are distinct. The
   line-final punctuation adds a fingerprint (`, · - - , . , , , . , . · · · · · . · ·`, where · is
   none). The search needs no glyph identity decisions beyond the line endings.

`python verse.py` reproduces the counts and the chance figures.

## Solve attempt, 15 September 2026 (later): not solved — what was built, tested and excluded

### The sources he copied are English, and there is a clean initials crib

Brown's plagiarism PDF (`brown_plagiarism.pdf`, from Schmeh's 2021 post) traces nearly every clear
"poem" in the papers to **English** sources: Thomas Moore above all (*Lalla Rookh*, *Irish Melodies*,
*Odes of Anacreon*, *Elegiac Stanzas*), plus Thomas Tod Stoddart, Thomas Holley Chivers and
D. C. Colesworthy. Several of the copies are stitched from lines of different poems, and several are in
rhyming couplets. Nick Pelling's 2015 post adds a crib: in No. 9 the clear initials **H. D. D. L. M. F.**
carry dots under each letter giving the number of letters left (H+4 Henry, D+8 Deletnack, D+7
Debosnys), so L, M and F stand for words or names of 7, 7 and 6 letters.

### Two passages transcribed

* `verse_transcription.py` holds the **monographe verse**, all 20 lines: 279 glyph tokens, 111 types,
  52 hapax. It uses a descriptive code (e.g. `N_OX` = tilde over o and x, `SL(o,d)` = slash with circle
  and dot). The 4× half-line crops it was read from are in `glyphs/`. Line 12 lies under a stain and is
  the least reliable. Dotted X is the commonest glyph at 9%.
* `n10_transcription.py` holds the **4 cipher lines on page No. 10**: 99 glyphs, 72 types, 6 pictograms.

Identity decisions are the weak point (tick versus dot over X, variants of the lying S-curl). The type
count is probably too low, not too high.

### What the unit is

`unitstats.py` compares the verse with 279-unit samples of real verse:

| unit | per line | types | top unit | adjacent doubles |
|---|---|---|---|---|
| **cipher glyphs** | **13.9** | **111** | **9.0%** | **7** |
| French syllables | 13.5 | 166 | 3.8% | 0.2 |
| English syllables | 10.2 | 172 | 4.5% | 0.3 |
| English letter pairs | 15.3 | 146 | 4.3% | 0.5 |
| French / English words | 8.6 / 7.3 | 174 / 180 | ~5% | 0.1–0.3 |
| French / English letters | 37.4 / 29.8 | 26 / 23 | 14.7% / 12.7% | 9 |

Only French syllables fit the line length. The rhymes decide between the languages. In real rhyming
pairs the *final syllable* is identical in **61%** of Boileau's couplets but only **31%** of Moore's.
The cipher shows 9 of 10, which has probability about 3 × 10⁻⁴ for English syllables and about 0.05 for
French (higher still for a phonetic rather than orthographic syllabary). So the best-supported reading
is a **French syllabary**, even though his copying habits point to English.

Two things still do not fit cleanly. The top glyph is too frequent for one syllable, and there are too
many adjacent doubles: dotted X is doubled five times, perhaps a single two-part sign. Repeated glyph
bigrams occur at twice the shuffle rate (15 types against 7.3, 95th percentile 11), so the sequence is
language-like and not decoration.

### Cribs and searches tried — all negative

| test | result |
|---|---|
| **No. 10 cipher = lines 1–8 of the clear poem below it** (~93 glyphs, ~91–95 syllables, both end in "?") | Isomorph alignment scores **58**, level with random French verse (median 59, max 66). A planted encoding of the same poem scores 86–88 against a control maximum of 74–80, so the test would have seen it. **Not an encoding of that poem**; most likely the tail of No. 9 |
| **Verse = any 20-line window of 28 French verse volumes** (Racine, Corneille, Molière, Hugo, Chénier, Musset, Gautier, Baudelaire, Verlaine, Boileau, Voltaire; 7,821 couplet windows) | No outlier. A planted encoding of a real window ranks **1st of 7,821** (158 against 127 next), so the search works; the verse's best alexandrine windows are a smooth tail (56, 55, 54…) |
| **Verse = Delille's verse *Aeneid* V**, prompted by the *Aeneid* 5.437 lines copied under the verse | 1,170 windows: max 46, 95th percentile 35, no outlier |
| **Verse = Moore / Stoddart / his own clear English poems**, by line-length profile and couplets | Best correlations 0.6–0.7, at the chance level for 7,000 windows; Moore's couplets also run 3–4 syllables short |
| **"Monograph" reading**: each glyph a stack of letter-marks | Constrained hill-climb over mark→letter keys: real order does not beat the same glyphs shuffled, in French or English |
| **Source of his French poem No. 10** | Not found; its grammar suggests his own composition |

### Passage No. 9 transcribed, and why ciphertext-only solving is out of reach

`n9_transcription.py` holds **passage No. 9**, 25 lines: 597 cipher glyphs, 239 types and 161 hapax,
plus 40 pictograms, the clear initials and the numeral 516. With the verse and No. 10 that makes
**969 glyphs, 333 types, 213 hapax**, most of the ~1,200 the corpus contains.

It is **one system**. 47 of the verse's 111 types recur in No. 9 and cover 58% of verse tokens. Dotted X
is the top glyph in both passages (9.0% and 8.2%). 19 glyph bigrams occur in both.

Two independent results then close off a key-only attack (`syllsolve.py`, `python syllsolve.py control N`):

1. **Positive control.** Held-out French verse was encoded as a clean one-to-one syllabary, with no
   transcription noise, and solved by annealing against a syllable-bigram model trained on 1.15 million
   syllables:

   | plaintext length | glyph types | tokens recovered | baseline |
   |---|---|---|---|
   | 1,000 | 364 | **0.0%** | 3.2% |
   | 5,000 | 944 | 5.4% | 3.3% |
   | 20,000 | 1,810 | 4.3% | 2.9% |

   The solver collapses onto filler (*que de la que de ce…*). A stronger solver would do better at
   20,000 glyphs, but at the Debosnys length it has almost nothing to work with.
2. **Unicity distance**, which does not depend on solver quality. French verse syllables have a bigram
   cross-entropy of 7.71 bits. With 333 cipher types the key carries 3,100–4,400 bits, depending on the
   syllable inventory assumed (600 to 8,968). That gives a unicity distance of **~800–2,000 glyphs**,
   the same order as the entire corpus. It is computed with an idealised model and no transcription
   errors, so the real requirement is higher.

**Conclusion:** if Debosnys wrote a syllabary, which is what the line lengths and rhymes indicate, the
surviving text is too short to determine its key without a crib. It will not be solved by statistics.
It needs a **known plaintext**: the copied source of the verse or of No. 9, or a key-bearing document
from his papers at the Essex County Historical Society. Every source that could be tested here failed.

### What remains open

* **A crib is the only route.** The papers at the Essex County Historical Society (Brewster Memorial
  Library) are the place to look for a clear copy of the verse or a key sheet. The self-portrait page (the
  last ~100 glyphs) adds too little to reach the unicity distance.
* **Wider French source search**, above all 19th-century popular verse and song (Béranger, romances,
  prison and death poems), the kind he would have copied. The machinery (`versesearch.py`) is ready and
  validated by its planted control.
* **Sektu's full transcription**, if he can be reached: it would settle the identity decisions that
  weaken every test above.

Reproduce: `python verse_transcription.py`, `python unitstats.py`, `python isomorph.py 40`,
`python versesearch.py`, `python shape.py en corpus/debosnys_clear.txt`, `python monogram.py fr 8`.

Images: `c1.png` (self-portrait page, 6 lines), `c2a`/`c2b` (No. 9, long prose passage with
pictograms), `c3.png` (No. 10: 4 cipher lines, then a clear French poem), `c4a`/`c4b` (the monographe
verse). Line crops: `c1_line*.png`, `crops/verse_*.png`.

## Update, 15 December 2026: four-page corpus, sheet codicology, Bab-el-Oued prison-cipher parallel, and 206-volume verse search

### Four-page transcription and cross-passage alias unification

All four surviving cipher passages are now transcribed and unified in one machine-readable corpus:

* **`c1_transcription.py`** adds the 6 cipher lines beside the self-portrait on `c1.png`: **114 pure cipher
  glyphs** of **81 types** (61 hapax), plus 6 inline pictograms, the Roman numeral heading `IX.` (`CLEAR_IX`)
  on line 3, double-underlined `66` (`NUM_66_EQ`) on line 4, and punctuation.
* **`n9_transcription.py`** fixes two zoomed-crop readings on `c2b.png` and appends line 26, bringing No. 9 to
  **602 pure cipher glyphs** of **240 types** (162 hapax): on line 24 (`N9[23]`), the duplicated `UPS_RING`
  after `E_BOX` is reduced to one centered-ring upsilon; on line 25 (`N9[24]`), `B3` inside the dark bleed-through
  of the verso goatee is the two-ring upsilon **`OM2N`**, identical to glyph 5 of the collar signature directly
  below it; and line 26 (`N9[25]`) adds the 6-glyph collar signature `CC_EQ XD N_EQ SL(o,o) OM2N PM` above
  `.L.M.F.` (matching Sektu's `C2B2 XP NU ZOO OM2N SHI`; the separate shoulder-line paraph `STAR2` / `# o >`
  four glyph-widths to the right is omitted).
* **`syllsolve.py`** adds cross-file alias unification (`N_EQ -> TCURL`, `BARS_II -> EQ_II`, `STAR2 -> HASH`,
  `DBLWAVE_XX -> N_EQ_XX`), merging the four passages (`272` verse + `93` No. 10 + `602` No. 9 + `114` `c1`) into
  **1,081 pure cipher glyphs of 350 unified types (220 hapax)**, plus 59 inline pictograms, numerals and clear
  initials. Top unified glyphs: `XD` (`88`, `8.14%`), `SL(o,o)` (`39`, `3.61%`), `ALPHA` (`28`, `2.59%`),
  `SL(t,d)` (`24`, `2.22%`), `N_OX` (`24`, `2.22%`), `N_O` (`22`, `2.04%`), and `TCURL` (`22`, `2.04%`).
* Two cross-passage structural checks reinforce the French syllabic reading: the 4 cipher lines at the top of
  No. 10 (`c3.png`) have the exact same nasal-glyph share (`12.9%`) as No. 9 prose, confirming No. 10 top is the
  cross-page tail of No. 9; and couplet 8 of the verse (lines 15–16) shares a two-glyph rich rhyme
  (`DSMALL MARS_II`).

Reproduce: `python c1_transcription.py`, `python n9_transcription.py`, `python syllsolve.py stats`.

### Sheet A / Sheet B bleed-through codicology and the 1804+ Moore edition

Horizontal mirror-flips and narrow-window greyscale stretches of the bleed-through across `c1.png`–`c4b.png`
reconstruct two physical leaves:

* **Sheet A (recto `c2a + c2b`, verso `c3 + c1`)**: `c2a`/`c2b` carries No. 9 (lines 1–26), the female bust
  labelled `OLUMP.` (from line 12 `ΣΟΦΙΗ ποτ' ἐξ Ὀλύμπου` of Thomas Moore's front-matter Greek ode), the
  top-right pitcher/cup and `516` (`May 16` [1836], Debosnys's stated birth date), and the `.L.M.F.` clasped-hands
  emblem. The self-portrait on `c1.png` (signed `. H. D. Debosnys .` with the same leading-and-trailing period
  framing as `.L.M.F.`) bleeds directly through `c2b.png` behind the 6-glyph collar signature and carries `IX.`
  at the start of line 3, indicating that `c1.png` is the severed lower third of the verso of Sheet A — directly below
  `c3.png` (No. 10), which explains why `c3.png` breaks off immediately after `. No 11. (nex page la suite)`.
* **Sheet B (recto `c4a + c4b`, verso Greek + Latin bleed-through)**: the 20-line `( Greek translation. )` on
  the verso of the cipher verse is stitched from Thomas Moore's own 36-line introductory Greek ode
  (*Ὠιδὴ εἰς Ἀνακρέοντα*, *Odes of Anacreon*): lines 1–6, skipping line 7, lines 8–19, skipping lines 20–34,
  and closing on line 35 (`Ὧδε βιότου γαλήνην ?`, resolving the previously unattributed 20th line). Above the
  signature `Hênêcos Debosnostys` on `c4b.png`, mirror-flipped bleed-through previously read as `"The Lesbian..."`
  reads as Latin **Catullus 58.1–4** — `Illa Lesbia, quam Catullus unam / Plus quam se atque suos
  amavit omnes, / Nunc, &c.` — truncated at Moore's bowdlerised footnote to Ode LVIII. Because that footnote
  and revised front matter occur together in **post-1804 unabridged editions** of Moore's *Odes of Anacreon*
  (or *Poetical Works*), a single printed book accounts for his Anacreon English copies, the 20-line Greek
  splice, `OLUMP.`, and the Catullus verso note.

### Bab-el-Oued military-penitentiary script and `.L.M.F.` (7, 7, 6) parallel

Debosnys inscribed `noüméa` (New Caledonia *bagne*) on `c3.png` and claimed in his jail narrative that he, his
brother and his father served in the French Foreign Legion (based in Algeria). Two primary French forensic
studies supply a direct institutional parallel for the mixed stenography-and-rebus format of No. 9:

* **Alexandre Lacassagne, *Les tatouages : étude anthropologique et médico-légale* (Paris, 1881, p. 90,
  obs. 540)** records among *Bataillons d'Afrique* / Algerian military prisoners an arm tattoo in *"une sorte
  d'alphabet mystérieux composé de caractères rappelant ceux dont se servent les sténographes"* and notes that
  in French military penitentiaries — specifically **Bab-el-Oued at Algiers**, which received court-martialed
  soldiers from the Foreign Legion and *Bataillons d'Afrique* — convicts kept secret prison journals in a
  special stenography-like alphabet (cf. Cesare Lombroso, *Les palimpsestes des prisons*, 1894, pp. 42–51).
* The inline pictograms and dotted acronyms of No. 9 match Lacassagne's documented convict rebus grammar:
  bottle and drinking glasses paired with dotted motto initials (`V. L. E. B. V.`, p. 90), inline star rebuses
  (*"Enfant du malheur, né sous une mauvaise [étoile]"*, pp. 60, 89), mason's trowel (*Truelle*, fig. 23),
  messenger dove (p. 62), and clasped right hands (*mains entrelacées*, pp. 62, 96). Under the verified
  dot-count rule on `N9_09` (`H[4].D[8].D[7].L[6].M[6].F[5] , #` = `Henry(5) Deletnack(9) Debosnys(8)` +
  `L(7) M(7) F(6)`), Republican `Liberté, Égalité, Fraternité` (`7-7-10`) and Odd Fellows `Amitié, Amour,
  Vérité` (`6-5-6`) are excluded; exact `(7, 7, 6)` matches among attested convict, fraternal and Masonic
  triads include `Loyauté–Malheur–Fidèle`, `Liberté–Malheur–Frères`, `Liberté–Martyre–Forçat`, and Latin
  Masonic `Latomus–Memento–Frater` (or a sworn comrade's three-part name). Émile Laurent (*Les habitués des
  prisons de Paris*, 1890, pp. 451–457) also documents La Roquette prisoners bound for Nouméa (`l'île Nou`)
  whose poems show the same spoken `-é/-er` ending conflation seen in Debosnys's clear French poem on `c3.png`.

### Resolution of the `XD` frequency and doubling anomaly

The September 2026 notes flagged two apparent mismatches against a French syllabary: the top glyph (`XD`) was
too frequent (~9%) and doubled too often. In the unified 1,081-glyph corpus, `XD` occurs **88 times (8.14%)**,
accounts for **8 of 12** adjacent doubles (`XD XD`), rhymes couplet 2 (`V03–V04`), follows a comma (`V11`
`, XD`), and appears **`0 / 56` times line-initially** across all four sheets. In 19th-century French verse,
merging spoken non-initial `/e/–/ɛ/` (lowercase mid-line `et`, `est` plus final `-é, -er, -ez, -ée`, while
capitalised line-initial `Et`/`É-` takes a separate sign) gives a **7.39%** syllable share and predicts
**13.2** total adjacent syllable doubles per 1,081 syllables — **6.0** of them `/e/ + /e/` (e.g. *aimé et*,
*chanté et*), matching both the observed total (12) and the `XD XD` count (8).

### Rhyme-fixed compositional falsification (`SHUF_RHYME`) and 206-volume (`899,658`-line) search

| test | scope / control | result |
|---|---|---|
| **Separable featural grids & 19th-c. shorthands** (`onset base × rhyme diacritic`; Duployé, Aimé Paris, Prévost-Delaunay; octosyllabic `onset + rime` demisyllables) | Rhyme-preserving shuffle (`SHUF_RHYME`: verse line-finals fixed, interior shuffled) + rhyme-homomorphism check (9/10 identical final composites and couplet-8 rich rhyme `DSMALL MARS_II` vs ~40% French onset divergence) | **Ruled out**: all compositional models score `-0.64σ` to `+1.87σ` against `SHUF_RHYME`; a noiseless 1,083-syllable planted control with a pinned 6-glyph signature crib reaches only `22.5%` token accuracy |
| **Contiguous 20-line spoken-syllable EM** | **206 volumes, 899,658 clean verse lines** (9 French *Anacreon* translations, French Moore & *Aeneid* V, Béranger, 36 French/English Masonic songbooks [*La Lire maçonne*, Bazot, Naudot], 48 French *bagne* / guillotine / Nouméa / *complainte* volumes [Lacenaire, Richepin 1881, Vidocq, Lombroso, Laurent, Louise Michel, Gilbert, Millevoye], 37 Quebec / Franco-American volumes [*Le Répertoire national* 4 vols., 1881 *Complainte de Cléophas Lachance* `cihm_28177`, *Courrier des États-Unis* anthologies]) | **Failed**: every real maximum sits inside the 20-trial `SHUF_RHYME` extreme-value envelope |
| **Skipped-couplet DP subsequence search** | `9,060` French couplet sequences (allowing Debosnys-style line skipping) | **Failed**: no outlier above `SHUF_RHYME` |
| **Free cross-poem cento coordinate-ascent EM** | $6,931^{10}$ couplet-combination space; planted 10%-noise cento control recovers `8/10` couplets at score `193` | **Failed**: real maximum inside `SHUF_RHYME` null |
| **No. 10 question-final paragraph search** | `38,739` French question-final passages | **Failed**: no outlier |

Authentic 19th-century French and Quebec sung street *complaintes* and *chansons de bagnards* (`cihm_28177`,
Alhoy, Laurent) are overwhelmingly short `6–8`-syllable `ABAB` or `AABCCB` stanzas (matching Debosnys's clear
French poem on `c3.png`), whereas `monographe . verse .` is continuous 12-syllable `AABB` alexandrines. With
all four photographed sheets transcribed and mainstream literary, Masonic, prison and Canadian print corpora
exhausted, breaking the cipher now requires an external source: either the unphotographed continuation leaf
**`No. 11`** (announced on `c3.png`) in the Essex County Historical Society papers, or an unindexed 1880–1882
local Franco-American newspaper feuilleton (such as Benjamin Lenthier's *Le Drapeau national* in Glens Falls /
Plattsburgh, NY, or *Le Courrier des États-Unis*).

## Remaining gaps

- The four passages (No. 9 prose, No. 10, the 20-line verse, the self-portrait slip) are transcribed but unread: no key, no crib and no clear copy - blocker: needs-physical-access; the continuation leaf `No. 11` and any key sheet or clear copy would be in the Essex County Historical Society papers (Brewster Memorial Library).
- A wider search of 19th-century French popular verse and song as the copied source - blocker: workable; `versesearch.py` is ready and was run on 206 volumes with no outlier above `SHUF_RHYME`.
- Sektu's 2017 full transcription, which would settle the sign-identity decisions that weaken every test here - blocker: no-key-material; not in the repository, no contact recorded.

## Escalation

- [x] siblings: the four passages share one script; cross-passage alias unification done (15 December 2026 update); no sibling cipher by the same writer is known.
- [ ] clear-pages: no clear copy of the verse located; `No. 11` and the Essex County papers not yet checked.
- [x] known-keys: 19th-century shorthand and featural-grid hypotheses (Duployé, Aimé Paris, Prévost-Delaunay) tested and excluded (table in the 15 December 2026 update).
- [x] print: literary, Masonic, prison and Canadian print corpora searched (206 volumes, 899,658 verse lines); no match.
- [ ] key-rebuild: nothing reads, so there is no key to extend yet.
- [ ] retry: to be run when a crib or clear copy turns up.

## Transcription doubts

- UPS_RING (No. 9 line 24 / c2b.png line 7, after E_BOX) - read: single UPS_RING; checked: image, decode, transcription; 4x crop without overlay shows one centered-ring upsilon, removing the accidental duplicate in the September 2026 pass (cipher not yet decoded).
- OM2N (No. 9 line 25 / c2b.png line 8, third sign from end) - read: OM2N; checked: image, decode, transcription; 4x crop through the verso goatee bleed-through shows an upsilon bowl with two tip rings identical to glyph 5 of the collar signature directly below, correcting B3 (cipher not yet decoded).
- XD (No. 9 line 26 / c2b.png collar signature, second sign) - read: XD; checked: image, decode, transcription; 3x crop without overlay shows the overhead dot above X, matching Sektu's 2017 independent reading XP / `<X DOT>` (cipher not yet decoded).
- O_CHEV_R_DOT (c1.png line 5, third sign from end) - read: O_CHEV_R_DOT; checked: image, decode, transcription; 3x crop c1_line5.png shows a mid-height ring, right chevron and centered dot spaced as one composite sign rather than baseline punctuation (cipher not yet decoded).
- ? (verse line 12 / c4a.png line 12, twelfth token under water stain) - read: ? (unresolved); checked: image, decode, transcription; 4x crop glyphs/L12b.png leaves the ink wash too heavy to separate strokes without guessing, so the unresolved `?` and trailing `?` flags on adjacent stained tokens are retained.
