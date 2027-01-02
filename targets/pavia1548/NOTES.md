# The cipher of the bishop of Pavia’s correspondence with Cosimo I

**Readings of eight documents (seven read, one read in part).** The Florentine chancery deciphered six at the time. Pairing its text on MdP 424 c. 135r with the figures on c. 136r–v yields a table that also fits the two May enclosures, the Vitelli report, the Gonzaga report and the short Ferrara slip. Together with the signed letters, these matches link the reports to the correspondence of Giovanni Girolamo de’ Rossi, bishop of Pavia, with Cosimo I de’ Medici.

30 December 2026: the six pieces with a chancery slip (263, 643, 136, 160, 502, 505) set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 1,545 of 1,579 cipher words; by the key alone 1,218. The two bare rows of MdP 391 c. 287r (16 of 23) stay read in part, and so does the target.

The new partial reading concerns the two bare rows on [MdP 391 c. 287r](texts/287/reading_it.txt), dated 26 December 1548. No legible decipherment accompanies them. The second row ends “vole per [non] mancare a la tregua”. The bracketed word uses a secondary value of 17. Across the seven documents, 1,238 of 1,602 cipher words count as sure by the key alone (77.28%; 239 partial and 125 unread words count as holes, no piece reaching 95%). Under the clear-copy rule (PR #4889 / #4993), recounting with the six contemporary Florentine chancery decipherment slips filed beside the cipher sheets brings the total to 1,559 of 1,602 cipher words (97.32%, 43 holes; six of the seven letters above 95%, unslipped 287 unchanged at 16 of 23). With MdP 426 c. 122 added on 1 January 2027 (281 of 338 by the key alone, below), the eight counted documents total 1,840 of 1,940 cipher words (94.85%, 100 holes). Both counts stay side by side below and in `profile.json`. No priority is claimed.

The contemporary key very probably survives as ASF SIVol3 no. 58 ([DECODE R6053](https://de-crypt.org/decrypt-web/RecordsView/6053), 1548–1550). The pencil note “Cifra n. 58” on 399 c. 643r matches its number. No. 59 ([R6054](https://de-crypt.org/decrypt-web/RecordsView/6054), 1548–1554) may be related. An alphabet above figures and a nomenclator in the preview of no. 58 are consistent with the reconstruction. Full resolution is restricted. No values could be compared or taken from either key.

## What the witnesses establish

De’ Rossi signs as bishop of Pavia on 391 c. 287r, within the letter containing the two rows. His signed cover, 426 c. 500r, is dated Rome, 17 May 1554. The inventory assigns cc. 501–505 to this correspondence and supplies Rome and May, without a day. Both 500r and 504r mention the ambassador’s secretary. The signed letter on 424 c. 134 mentions Civitavecchia and the Prior’s galleys, as does the neighbouring report. The May report recalls the hundred horse in the unsigned Vitelli piece. The weakest link is the pencilled attribution on 399.

The attribution is to a correspondence. A secretary, another holder of the table or a forwarded report could account for an unsigned text. The biographical dates of restoration to the see do not override the wording of a subscription. The date on the larger sheet behind 393 c. 263 cannot date the smaller slip. [Clear letters](CONTEXT.md), [image references](sources.tsv), [earlier work](PRIOR_ART.md) and [proposed lead corrections](LEADS.md) give the evidence and its limits.

## Method

The table was recovered based on adjacent plaintext. On the build pair the decipherment on 135r guided the alignment of 136r–v. The local snapshot A predates the main tests. Its SHA-256 is a3c179c88dcc56379a050c700abf4714a0249b2efeedc08148d1b5cb68106e8c. It was never publicly preregistered. Familiarity with the correspondence and an early inspection of a few signs preclude a claim of isolation. A first join of overlapping strips on 160 produced a spurious repetition. The revised transcription keeps the row structure and the new complete image pass.

First values of A are tested with 1–5 opening a pair and all other figures standing alone. The long crossbar is part of 4. The prefix rule restarts on each row. Unvalued units interrupt the validation stream. The [control table](controls.tsv) uses the same rule against each edited slip, with headings, deleted words, punctuation and accents removed, u/v and i/j folded. S is one minus letter edit distance divided by the longer length. R shuffles pair values within their first digit and output length, leaving singletons fixed. U shuffles intact units in each line, keeping a trailing incomplete prefix last. R and U start at seed 393 for each document. A second stream starting at seed 1 deals all values (K1), separates letters from longer values (K2) and shuffles digits within each row before recutting (F). Columns ending in ge count draws equalling or exceeding S. Do not pool the trials. The build row is circular. The other rows are retrospective tests on recollated images. They support the core mapping, without establishing every later code.

The keyed reading uses A, later additions B and local readings C in [the table](key.tsv). The spaces between units in figures.txt are editorial, chosen with the slips in view. Rejoining them must reproduce the row. The first value of each chosen unit goes into decode.txt without repairs. The dotted alternatives of 14, 15, 17, 18 and 19 can yield Francia, Franzesi, non, con and a title. Inconsistent dot visibility precludes automatic restoration. These contextual expansions cost a hole whenever the first value would not give them. The two-line application on 287r has no readable parallel decipherment.

[Validation input](validation.tsv) uses the whole of 505r–v, including the last row on the back. It uses A alone and the ordinary prefix rule, independent of the selected word cuts. The Italian model is the upstream it-cinquecento model at order four without spaces. It uses the Gutenberg Renaissance texts and the Internet Archive Nuntiaturberichte through the standard remote recipes. A pass concerns the language of the whole stream.

## MdP 426, c. 122r-v: a way into Siena (Yassin En Naimi, issue #5840, 1 January 2027)

A leaf of 44 lines of figures, 1,370 signs, with no clear word, no date and no name: [recto](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/426/0250_C_0122_R.ptif/full/2000,/0/default.jpg), [verso](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/426/0251_C_0122_V.ptif/full/2000,/0/default.jpg). Read: **281 of 338 cipher words (83.1%)**. An agent from Siena tells of an iron grating near the monastery at la Giustizia, a single sentry, and Porta Romana. Files: `mdp426_122/`. Contributed with Claude, [issue #5840](https://github.com/dbourdeau/cyphersolver/issues/5840), CC BY 4.0.

**Same key.** The contributor used DECODE record R6073 ("Cifra Anonimo, 1551-1554") and says that R6054, headed for the bishop of Pavia, has the same letters. Every letter value is that of `key.tsv`. Three word codes differ. Ours come from decipherments of the time and read better here, so they are used:

| Code | R6073, as the contributor gives it | `key.tsv` | Where |
|---|---|---|---|
| 37 | benche | perche | r02, r22 |
| 52 | lui | qui | v05 "qui ci sono molti arrabbiati", v09 |
| 53 | sua | qua | r02-r03 "nocere assai di qua" |

**Where it belongs.** It very probably goes with c. 121, a clear letter of the bishop from Rome of 7 May 1554: the inventory says that the cipher text seems to refer to the leaf before it, and c. 121 speaks of the soldiers of il Stabbia and of Porta Romana (contributor). That is not proved.

**The count.** The contributor counts 289 of 339. The review also marks the places where his reading changes the signs without saying so, among them r03 *l'altr di*, r11 a second *si*, which is not in the signs and is left out here, r13 *dice che*, which the signs do give, r17 *ebbe* (the signs give *ehebbe*), r18 *miser*, r19 *eccellentissimo*, r20 *auanti* and v06 *stupisce*.

Not checked: the leaf, the DECODE records, the note of the inventory. From line 7 of the verso the text breaks up. "ueduto drieto Tornaboni per fedele" (r27-r28) can be divided in two ways.

## Reading conventions

The figures files have three tab-separated fields for the line, continuous figures and cut. A question mark represents an uncertain or missing position. Under a blot or at a fold it need not be the only lost mark. In decode.txt a braced unit has no assigned value. Each positions.txt separates the individual figures for measurement.

The Italian and English enclose cipher passages in ⟦ ⟧. The chancery’s lineated text is separate. The Italian reading combines that evidence with the decode. It retains cipher spellings where possible, adding capitals, accents, punctuation and word division. A square bracket marks a change or supply, a leading question mark a conjecture, and […] an unresolved word. In the English a bracket may span a phrase for the corresponding supply. Clear text remains in position on 287r. A dagger there represents illegible writing of unknown extent. Neither cancelled words nor the clear prose enter the count.

Count each space-delimited cipher word once, including every supply. A title such as S.M.tà counts once, as does the single uncertain name code on 287r. The two bare holes are the minimum of one word each. The words.tsv ledgers distinguish exact, partial and unread. A partial word has at least half its letters aligned to the first values but has a doubt, interruption or mismatch. The rest of the marked words count as unread. Both categories cost a full hole. The alignment charges a surplus cipher run to a neighbouring word. An unvalued sign interrupting a word costs a hole even if its other letters fit, as in g{?}/ia on 505r rows 8–9. Tentative readings of 13, 55, 63 and 69 are discounted even if they fit. Alignment is not unique. The upstream replay also counts some bracketed matches as exact and separates added and unvalued words. Its denominator does not decide read share.

## Transcription doubts

The row-by-row apparatus is in each witnesses.tsv. The primary is Carbon, except for the May sheets, where it is the earlier May transcription. The new pass was recorded from the images before opening the earlier figure files. The brief and the reviews had disclosed particular traps and some proposed readings. The other column gives Sol where available, plus the earlier 287r variant, the earlier Codex reading on 263r or the selected May amendments. The latter are derivative. There was no outside reviewer. The two edit columns use one-based primary positions followed by old and new characters, with a dash for absence. An insertion follows the indicated position, including zero. The complete 3/5/8 index and the primary’s reported dots refer to that same unaltered row. Dots are reports, not mechanically accepted signs. Agreements were retained, with exceptions after image inspection. The default tie reading is the primary. A retained reading can still be wrong. Brackets preserve departures from the decode.

- Open S, 3 and 8 (all rows) - read: see each figure row and variant ledger. checked: image, decode, transcription. A hook or open S can be 5. On 136r row 1 the loop favours 48 in “ha … un”. On 505r row 25 the open form gives 58 in “al papa et”. On 160r row 5 a hooked 5 against two earlier 1s favours Pauolo. The name remains doubtful.
- Narrow 1, 7 and joined 10 (especially 505r rows 7 and 28) - read: three upright strokes at Vitello, two 7s in the nocere sequence and a final 7. checked: image, decode, transcription. The last word continues as impri / sa.
- Cancellation (287r rows 1–2) - read: 23 25 and 18 in nostra, then 66 ? 7. checked: image, decode, transcription. The obscured S after 66 allows 8 or 5, hence ei or poi. The first row gives conra. A t in contra would be supplied. No transaction or place is identified.
- Gutter starts (263r rows 1, 2, 6 and 7) - read: uncertain initial traces. checked: image, decode, transcription. The longer letter behind is excluded. The cipher has patritianis. The reading of the idiom on 262r is tentative.
- Leaf edge (643r rows 1–3 and 643v) - read: row 2 ends at 20. checked: image, decode, transcription. The apparent 66 crosses onto the protruding leaf. The dark 5/8 in casi and some verso endings are doubtful. The first digit of the pencil number is overwritten. The preferred reading is 58, with 38 still possible on the image alone.
- Fold, bars and blots (136r–v and 160r–v) - read: uncertain positions as question marks. checked: image, decode, transcription. In particular the dark run at the left of 160r row 11 could belong to the margin. The streak across rows 15–17 and the inner ends of 136v and 160v obscure individual strokes. The extent of the lost writing is unknown.
- Three 3s (160r row 6) - read: 83 33 600 82 33. checked: image, decode, transcription. The dash after 8333 is visible. The first 3 closes 83 and the next two make et. No deletion is required. Row 16 has 83 33 82 34.
- Starts and overwritten figures (502r rows 1–5, 9) - read: 24 and 20 at the first two starts. checked: image, decode, transcription. A stroke above the correction on row 3 is uncertain. The blot before 4 on row 9 cannot establish munitioni. Row 8 supports intendo and sull’Orvetano. The earlier mentirne in the slip instead reads intendere against row 2.
- End blots and overwriting (505r rows 5, 8, 17, 22 and 505v) - read: question marks in the transcription. checked: image, decode, transcription. The edge blots have no reliable length. The overwritten penultimate section of 505v does not give avviso unambiguously.
- Draft changes (504r lines 10, 14 and 15) - read: Piti-gliano, potria(?) above cacciarli(?), then a doubtful e si vi andassi. checked: image, decode, transcription. The figures favour chi ve andasse. The preceding line can be divided “come l’ho così la vendo”. The ending of 159r line 21 is particularly unclear. The cipher suggests la cosa secreta. These decisions do not overwrite the filed versions.

## Remaining gaps

- 391 c. 287r - blocker: no-key-material. No secure deciphered parallel for 80 or 94.
- 391, 426 cc. 160, 502 and 505 - blocker: illegible. Cancellation, blots, overwritten figures and folded starts remain as marked.
- 393, 399, 424 and 426 - blocker: illegible. The innermost strokes are not recoverable with confidence on the available images.
- 399 c. 643r - blocker: illegible. The overwritten digit in the pencil reference leaves a residual doubt between 58 and 38.
- Historical key - blocker: needs-physical-access. Only 200 × 266 pixel previews were available for nos. 58 and 59, even after sign-in. The figures and names cannot be checked at that scale.
- Nomenclator - blocker: open-codes. The unresolved 31 and 49 and tentative 39 and 60 lack decisive parallel uses. The proposed 78 needs confirmation.
- MdP 426 c. 122: 57 words - blocker: illegible; wrong or unclear signs and a fold at the edge; the verso breaks up from line 7.

## Escalation

- [x] siblings - compared the named May pair, the signed covers, 391, 393, 399, 424 and 426. The reverse of 392 c. 49 timed out. The recto is excluded pending proof of extent. Earlier attempts at 393 c. 261r and 426 c. 503v timed out. MdP 391 A beyond c. 517 was unavailable.
- [x] clear-pages - checked filed slips on 393 c. 262, 399 c. 642, 424 c. 135 and 426 cc. 159, 501 and 504. Compared 392 c. 48 with the visible recto only. No legible parallel on 391.
- [x] known-keys - compared the reconstruction against the Cortona, Nucci, Babbi and Griffoli pairs without a match. Compared the pencil reference with the dates, numbering and preview evidence in [the DECODE records](PRIOR_ART.md). A legible copy of no. 58 would test the identification.
- [x] print - checked Canestrini and Desjardins, Serristori, the inventory, Lasry and Tomokiyo. See PRIOR_ART.md for queries and limits.
- [x] key-rebuild - compared the prefix table with the additional titles, names, dotted readings and local 82 and 83 cuts. A global replacement breaks ordinary words.
- [x] retry - reapplied the keys to all included rows and marked each unsupported word. An exact match on the build text alone cannot validate a proposed value.

## Credits and AI disclosure

The original work of decipherment belongs to the Florentine chancery. Credit the Archivio di Stato di Firenze, the editors of the Carteggio universale, the Cyphersolver Florence sweeps and November vetters, Jason Alan Merchant for the distinct Babbi work, and Canestrini’s Serristori text for the earlier language scoring. Claude Fable reconstructed the table. Gemini Carbon and GPT Sol read images. Claude Opus checked selected passages. OpenAI Codex read and collated the May pieces, made a further complete figure pass, edited and translated the texts and ran the tests. Craig Vander Galien directed the work and reported what the DECODE previews show on 12 December 2026. The transcriptions use the public ASF viewer images linked in sources.tsv. No reproduction was ordered. No archive or DECODE image is included. No outside human sign check or reading grade is claimed.

## Clear-copy recount (30 December 2026)

Under the clear-copy rule (PR #4889 / #4993), 321 additional words stand inline at the matching places in the six contemporary Florentine chancery decipherment slips (`texts/{263,643,136,160,502,505}/slip.txt`), moving the folder from 1,238 of 1,602 (77.28%, 364 holes) by the key alone to **1,559 of 1,602 (97.32%, 43 holes)** while leaving `key.tsv`, `decode.txt`, `state`, and `reading_review` unchanged. Every counted and kept-open hole is listed in [clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv) and checked by [recount.py](recount.py).

| Document | Cipher words | By the key alone | With the chancery slip | +Counted | Kept open |
|---|---:|---:|---:|---:|---:|
| `287` (MdP 391 c. 287r) | 23 | 16 (69.6%) | 16 (69.6%) | 0 | 7 (no legible slip) |
| `263` (MdP 393 c. 263r) | 59 | 46 (78.0%) | **57 (96.6%)** | +11 | 2 |
| `643` (MdP 399 cc. 643r–644r) | 362 | 291 (80.4%) | **356 (98.3%)** | +65 | 6 |
| `136` (MdP 424 c. 136r–v) | 407 | 315 (77.4%) | **399 (98.0%)** | +84 | 8 |
| `160` (MdP 426 c. 160r–v) | 447 | 337 (75.4%) | **436 (97.5%)** | +99 | 11 |
| `502` (MdP 426 c. 502r) | 76 | 55 (72.4%) | **74 (97.4%)** | +19 | 2 |
| `505` (MdP 426 c. 505r–v) | 228 | 178 (78.1%) | **221 (96.9%)** | +43 | 7 |
| **Total** | **1,602** | **1,238 (77.28%)** | **1,559 (97.32%)** | **+321** | **43** |

- **Kept open (43):** all 7 holes on unslipped `287`, plus 36 places on the six slipped letters — all clerk interlinear insertions (`<...>` on `263:2`, `643:1`, `160:123`, `160:297`, `160:401`, `502:28`, `502:70`, `505:121`, `505:172`, `505:185`, `505:186` and unmarked carets `<di>` at `160:293` and `<si>` at `136:163`), `136:378` (the slip has *se(?)* or *si(?)*, not *di*), all uncertain `(?)` words on the slips, all wording/preposition/number variants (`643:74`, `643:181`, `643:352`, `136:21`, `136:151`, `136:255`, `160:167`, `160:346`), absent words (`160:74`, `160:199`, `160:273`), `643:78` (`il`, byproduct of misreading `37` *perché* as *Piacenza(?)*), and `160:159` (`V.E.`, where the strike-out bar through *la* crosses *V.* on the scan).
- **Denominator note:** `1,602` counts every space-delimited word of `reading_it.txt`, so single cipher codes that the clerk writes out as multiple words enter the denominator as multiple words (`{78}` -> `[?Piero] [?Strozzi]` in `160`, `{6?}`/`{60}` -> `[?Re] [?di] [?Francia]` in `160` and `505`, and valued `66` -> `Don Ferrando` in `643`).
- **Scan check:** 40 randomly sampled counted places (`seed 1229`) plus 6 interlinear/caret places were checked against the public ASF scans listed in `sources.tsv`: sample `#26` (`160:159`) and the adjacent unmarked caret insertion (`160:293`) were withheld; sample `#13` (`643:102`) was passed wrongly. On 2 January 2027 an AI model read every counted slip word again on the scans, before looking at our transcriptions.
- **Corrected on 2 January 2027:** four slips had been transcribed towards our own reading. On the scans, `136` line r16 has *perchi fa delle cosette perché si bee grosso*, and the cipher spells exactly that, so the reading is now *per chi fa* and *si bee* (it had *perché si fa* and *si beve*); `643` r09 has *Talch(e)*, which the cipher also spells (the reading had *Dal che*); `502` r06 has *molte*, not *molti*; `136` r26 has *se(?) lì*, not *di lì*, so that word is open again; `136` r11 has *qua* with *si* added above a caret; `160` r08 has *habbi*. Two open places (`136:21`, `136:93`) are now transcribed as the scan shows them, *de* and *tutti*, and stay open until a second reading.

## Reproduction

Run `python docs/_replay.py pavia1548 --check`, `python docs/_validate.py pavia1548`, and `python3 targets/pavia1548/recount.py --check` from the upstream root. For the key-alone line decodes, hashes and deterministic control rerun use `python targets/pavia1548/replay.py --controls` (it checks the seven-document key-alone count 1,238/1,602, invokes `recount.py` for the 1,559/1,602 clear-copy recount, checks MdP 426 c. 122 at 281/338, and checks the eight-document total 1,840/1,940 in `profile.json`).
