# ÖNB Cod. 1134: full texts, index

Eleven pages: the first page of the lectionary (fol. 1r) and the charm, recipe and prayer section at the end of the book
(ff. 85r-89v). Each page has four files: `fNNx_transcription.txt` (sign-level transliteration, unchanged from its source),
`fNNx_decryption.txt` (the letters the sign table gives, word-divided, nothing corrected), `fNNx_reading.md` (the best
reading line by line, with its sources, crib, marks and a "Disagreements between passes" table) and `fNNx_en.md` (English
translation with the same holes). Canvas to folio: 7 = 1r, 179 = 85r (lower block), 180 = 85v, 181 = 86r, 182 = 86v,
183 = 87r, 184 = 87v, 185 = 88r, 186 = 88v, 187 = 89r, 188 = 89v.

## Pages

| page | canvas | language | crib | read share (tokens) | v2 (clean sentences; hole rate; words kept) | state | summary |
|---|---|---|---|---|---|---|---|
| [1r](f01r_reading.md) | 7 | Latin | Vulgate, Mark 16:1-7 and Luke 24:13-16 | 96.3% (158/164) | 29/30; 0.023; 257 | read | The first two Gospel lections of the lectionary (Easter Sunday, Easter Monday), every word aligned with the Vulgate. |
| [85r](f85r_reading.md) (lower block) | 179 | Old French (Picard), Latin formula | none (Denis 1795's gapped incipit used as a check only) | 69.4% (100/144) | 5/11; 0.187; 91 | read in part | A fever charm, "Totes fevres garir": invocations of Our Lady and the saints, counted Paters and Aves, the Trinity formula, "par le vertu de ...". |
| [85v](f85v_reading.md) | 180 | Old French (Picard), Latin formula | none | 47.9% (105/219) | 8/18; 0.248; 121 | decoded, not read | The charm continues: "en l'anor del Pere et del Fil", counted Paternosters and Aves, the Trinity formula by its initials; most lines are broken by holes. |
| [86r](f86r_reading.md) | 181 | Latin | none (electuary compared with the Antidotarium Nicolai and other collections, no match) | 19.6% (58/296) | 0/10; 0.466; 88 | decoded, not read | Latin medical recipes in a cursive form of the lectionary hand: recipe prose, a list of simples, and a large compound electuary opened by "Recipe". |
| [86v](f86v_reading.md) | 182 | Latin | none | 20.1% (81/403) | 0/7; 0.5; 94 | decoded, not read | The end of the electuary with its quantities, recipes "cum uino", a herb list boiled in wine, dosage lines with numerals. |
| [87r](f87r_reading.md) | 183 | Latin | none | 5.5% (18/330) | 0/0; none; 0 (every line dropped as hole-heavy) | decoded, not read | Short recipe items with quantity rows on a leaf cut away diagonally; most lines lose their right end. |
| [87v](f87v_reading.md) | 184 | Latin | none | 26.3% (80/304) | 0/12; 0.535; 86 | decoded, not read | Latin recipes: a gargle with diamoron, pellitory and pepper in vinegar, remedies for the stone and the bladder, drinks taken for set days. Read only from the other session's passes. |
| [88r](f88r_reading.md) | 185 | Old French (Picard) | none | 47.7% (295/618) | 2/15; 0.342; 114 | decoded, not read | Recipes and charms opened by "Por"/"Contra" and closed by "si garra": for the face, gout, the stone, burning urine (almonds), erysipelas (May butter, egg), a fever charm repeating "acces". |
| [88v](f88v_reading.md) | 186 | vernacular charms (ll. 1-9), Latin | Adam of St Victor, "Salve mater salvatoris" (AH 54 no. 245) for ll. 9-32; antiphon "Ramus florens" for l. 40 | 72.0% (322/447) | 44/51; 0.065; 475 | read in part | The last charm lines (almost unread), then Adam of St Victor's sequence complete (ll. 9-32, read against the crib), a Marian Ave/Salve salutation read in part, and the antiphon "Ramus florens". |
| [89r](f89r_reading.md) | 187 | Latin | Isidore, Etym. VII.1-5 for ll. 5-22; "Ramus florens" for l. 1 | 36.6% (156/426) | 1/15; 0.343; 105 | decoded, not read (ll. 5-22 read in part) | The end of "Ramus florens", then the names of God, the Son, the Holy Spirit, the Trinity and the angels as a list in Isidore's order (Agla for Aquila); ll. 22-40 unidentified prose, mostly unread. |
| [89v](f89v_reading.md) | 188 | Latin (prayer); recipes, language open | none | 10.3% (39/380) | 0/9; 0.442; 52 | decoded, not read | A Marian prayer read in spots ("Gaude mater pietatis ... Gaude virgo castitatis", "Per merita tue pietatis me commendo"), then recipe items with only "et" read. |

## How the share was measured

- **Read share (tokens)** is the figure the state is decided on: `research/reading_audit/v2_score.py`'s hole expansion
  (`[...]` = 1 hole, `[... n]` = n, lower-case `[word]`, `[?word]` and part-words such as `p[...]` or `crue[n]tati` =
  holes), then one whitespace token = one word, `{LM}` tags dropped, line markers stripped. Script:
  `C:\Users\dbour\AppData\Local\Temp\claude\s\435121747134\scratchpad\tokscore.py` (run from the worktree root:
  `PYTHONUTF8=1 python ../tokscore.py . targets/vienna1134/texts/f*_reading.md`).
- **v2** is `v2_score.py <file> la|fr` as it stands (Latin for 1r, 86r-87v, 88v-89v; Old French for 85r, 85v, 88r). It
  reports the share of sentences with no hole ("explicit holes" clean/sentences), the hole rate and the words it kept.
  Its figures are distorted for these pages and are recorded, not used for the state: it splits expansions such as
  v(er)tu or u(ir)go into several words, turns `{LM}` into an extra known word, and drops every line of six or more
  tokens that is more than 70% short or non-word tokens, so hole-heavy lines vanish (87r loses every line).
- **States.** "read" only at 95% or more (README read bar); "read in part" where the page builds coherent sentences with
  holes; "decoded, not read" where most sentences have holes. Only 1r is read. 88v is read in part because its 24-line
  sequence and the antiphon are read against the crib (pass C: about 93% of their letters glyph-confirmed) while the
  charm lines are not. 89r's Isidore block (ll. 5-22, about 85% of its words in the read file's count) is read in part;
  the page as a whole is not.
- On lines with no transliteration (89r ll. 25, 27-30, 32-38; 89v ll. 8-20, 22, 36, 38, 40) the holes are the read file's
  estimate of about 8 words a line; 88r l. 33 uses read4's estimate of 14.

## Sources

This session: `readings/lectionary_c007.txt` (1r), `readings/read4_french.txt` (85r, 85v, 88r),
`readings/read4_latin.txt` with `readings/read2_c181.txt` (86r-87r, 89v ll. 27-41), `readings/read_c187_c188.txt`
(89r, 89v ll. 1-26). The other session: `readings/sweep_session/transcription_A.md` to `_J.md` (87v from G, J and F;
88r from D, E, H and I; 88v from B, C and D; 89r and 89v from B, C and F). No reading here comes from a language model
except the words tagged `{LM}`, each accepted only after a crop check.
