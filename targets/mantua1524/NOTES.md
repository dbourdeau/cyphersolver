# mantua1524: three cipher leaves sent to Federico II Gonzaga in 1524, one homophonic key (BAV Vat. lat. 8214, ff. 298r-v, 68r, 198r)

Status: in progress. Read in part with a key recovered from the text alone, contributed by Andrew Aymeloglu (work of 15 Nov 2026, issue #697 of 16 Nov 2026; repository `aaymeloglu/unsolved-ciphers`, folder `mantua-1524`, CC0, commit f0ffa76). By the project's count (only strict segments are read), with Brice Dudout's six transcription corrections adopted on 1 Dec 2026: 54% of 282 cipher words (151); 298r-v 42%, 68r 58%, 198r 79% (before: 52% of 281).

Catalogue 2368 is f. 298r-v. Ff. 68r and 198r are new finds (the contributor paged all 816 images of the volume); they enter as leads through `research/sweep_2026-11-16_vat_lat_8214/`, not as catalogue entries. One key, one folder.

## The documents

Biblioteca Apostolica Vaticana, Vat. lat. 8214, a volume of letters and extracts sent to Federico II Gonzaga, marquis of Mantua, in 1523-24. It belongs with Castiglione's papers in the BAV: catalogue 2368's vetting gives them as Vat. lat. 8204-8214; the contributor counts Vat. lat. 8199-8213 as the same bequest as 8214. Images on DigiVatLib (IIIF, 1962 px full size); `aaymeloglu/images.tsv` lists the IIIF URL and SHA-256 of each leaf used. None is copied here.

- f. 298r-v: "Ex litteris Suardini datis Victorie 26 Februarii" (Victorie strict from the signs since the corrections of 1 Dec 2026), an extract of a letter of Giovan Battista Suardino at the Imperial court; heading and 23 lines on the recto, 8 on the verso; clear Italian with cipher runs in nearly every line. Catalogue 2368.
- f. 68r: a letter almost all in cipher, no heading, among the Milan items of January 1524; 23 lines, first person plural. Its covering letter is in Vat. lat. 8211 (letters to Castiglione, 1523-24), frame 36 (old f. 33; endorsement on 36L): Gian Giacomo Calandra, Federico's secretary, to Castiglione, endorsed 29 January 1524, says Castiglione will see "what the S. Ill.mo writes in the letter sent to him" and that the Viceroy presses the Marquis by every means to go to Milan. That fits 68r ("che non se sapesse a Milano", the feigned illness), makes Castiglione its likely addressee, and dates it by 29 January 1524. The clear text of the covering letter says nothing of orine, sangue or gagliardo.
- f. 198r: "Ex litteris D. Cappini dat. in Robio 8 Aprilis 1524" (Capino de Capo); 26 lines of clear Italian with two cipher lines (17-18).

No other page of the volume has cipher, a gloss, a clear copy or a key (the contributor's page-by-page pass).

## The cipher and the key

A homophonic substitution over Latin letters, digits and signs, in which some letter pairs are single units: `m i`, `o o`, `c c`, `d d`, `b b`, `l o`, `n o`, `p a`, `l a`, `b o`, `m o`, `g r`, `g 1`, `b u`. The single o never stands alone, which is what showed the pairs; without joining them the anneal did not converge. For example 9 = a, 2 = e, crossed 9 = o, `m i` = i, 8 = r, doubly crossed p = u/v, crossed double s = l, x = n, 7 = c, `o o` and `l o` = t, s = d, 4 = h. 54 units, 38 with a value. No key sheet, gloss or contemporary decipherment is known, so every value is grade S. `aaymeloglu/key.json` gives each value with its supporting words and a confidence class: A (several independent words), B (two independently secure words), W (two words, one resting on an uncertain sign or unit), C (one word). Only A and B values can make a segment strict.

Exceptions to a single substitution remain and are shown as such in the reading: `l o` gives t securely but five readings want l; `p+` and `p#` must read per in *per lui* and *per la morte*; x must stay x in *exercito*; i must read e in *denari*; H would need incompatible values. DECODE R7860 (a Mantuan key of 1524-25, ASMn AG b. 423 f. 8) and R7865 (d'Atri, c. 1510) were compared by the contributor and do not fit.

## Method

1. Transcription sign by sign from the full-size BAV images, with alternatives `x{y}?` for doubtful signs; 68r second-checked on 5 of 23 lines plus targeted image checks of disputed signs.
2. Pair-unit merges: letter pairs that behave as one sign joined into units (the list above), each tested by re-annealing with and without it (below).
3. Annealing: a homophonic simulated annealing with a 4-gram character model (the contributor's `cipherkit`, `it` corpus: Venetian dispatches of 1589, Albèri's Relazioni, Machiavelli; j/v/k/y folded) on the three leaves pooled, which gave a first key with the frequent letters and several sinks.
4. Hand refinement: values fixed by hand only where several independent words agree (Prospero, Carpi, heredi, investitura, Cremona, fatto, fiume, Februarii); further units joined where repeated words required them. Every decision and its supporting words is in `aaymeloglu/audit/decisions.md`.

Each segment (one run of cipher between clear words, as transcribed) is graded strict (every unit A or B, no code sign, no transcriber alternative, the reading spells the key output), forced (one weak unit, code sign or alternative, but only one reading gives a word), lenient (the reading departs from the key output or was chosen by sense), doubt or unread. `aaymeloglu/verify.py` recomputes every key output from the transcriptions and `key.json`, enforces these rules and prints the counts; it runs unchanged from this folder (`python3 targets/mantua1524/aaymeloglu/verify.py`; only its usage line was edited).

## Controls

As the contributor states them (`aaymeloglu/README_aaymeloglu.md`, Controls; outputs in `aaymeloglu/audit/`):

- Key shuffle on the text used for fitting (200 shuffles, lines 68r 20-23 excluded): 4-gram z = 14.5; lexicon-string segments 81 of 191 against 19.0 ± 5.9. Circular for a hand-tuned key: it shows the key is far from a relabelling of the same values, not that each word is right.
- Reserved lines 68r 20-23, set aside before the hand refinement and scored by rules written before the count (`aaymeloglu/audit/reserved-lines.md`): 19 of 31 segments are lexicon strings against 4.8 ± 1.6 for 200 shuffled keys; 10 of the 20 fully keyed segments of 4+ letters against 0.06. This is a **fit-consistency check with leakage, not a held-out test**: the annealed key the refinement started from was fitted on all lines including these, its decode of them had been printed once, and a shuffled-key null does not model the trying of many keys and merges. With the later `b u` unit and two image corrections on line 23 the counts are 22 of 31 and 13 of 20, reported apart. A passage transcribed and frozen before decoding is the missing predictive test.
- Leave-one-out: freeing one unit and choosing its value by the 4-gram model returns the key value for most units but not for I, i, 6, b, pa, bu, bb, g1, o, S; those values rest on words and names, not on the model.
- Merges tested both ways (A values fixed, re-annealed): splitting `l o` or `n o` loses hits (79 to 68 and 74); splitting `p a` or `b u` is inconclusive.
- Matched synthetic control: an unaided anneal of f. 298 alone (406 units) recovered 35-60% of synthetic homophonic Italian of the same shape; on about 1,200 units and 38 symbols it recovered 94% in one run of three and 45% in two (on an earlier unit scheme). Pooling the three leaves is what made the solve possible, and an unaided anneal is unreliable at this length, which is why the frequent values were checked against words.

## The Codex review

A second model (Codex) reviewed the work independently (`aaymeloglu/audit/codex-review.md`): it checked 174 signs in 19 key groups on the images, reproduced every key output and the control arithmetic, and checked the historical claims, finding Benzoni's account of the urine deception (below). Its transcription corrections at 298v 04/6 and 68r 23/4, 23/5, its reading "ve parirà" and its historical corrections are applied. It could not locate the segment 68r 19/2; two loop-and-descender signs are visible there on the image and the segment is kept, unread.

## Manuscript corrections, 17 Nov 2026

Codex rechecked the box signs and both occurrences of *inteso* in the Carpi letter. The second occurrence gives *hora s’era inteso la morte*, explaining that news of Prospero’s death had reached the court. In f. 68r, line 8, three minims give *mo* and the surname *Borromei* under the published key. F. 324r names Achille Borromeo in clear. Two Codex readers checked the proposed readings against the images with the earlier solution in hand. The box identities, *inteso* and *Borromei* were all found by readers who already had the earlier solution, so they are not blind readings. Line 20 of 298r was re-transcribed from BOX to IZ after the reading suggested the Marquis there. F. 324r (26 August 1524) names the person, spelt Borromeo, but does not date this letter's messenger. [Folio details, readings and archival references](aaymeloglu/audit/recheck-2026-11-17.md)

## Check by the project (comment on issue #697, 16 Nov 2026)

`verify.py` reproduces every count; a decoder written by the project from `key.json` gives the key output for all 227 segments (1,197 units); the 298r and 198r image hashes match the BAV copies; the two cipher lines of 198r agree with the scan sign for sign (the first sign of *Barbon* could be 6 or b; both give b). The key is fitted on all three leaves together, the pair merges were chosen after the fact, and nothing was held out (the later held-out test on Vat. lat. 8211 is below).

## Held-out test on Vat. lat. 8211 (16 Nov 2026)

Calandra's letters to Castiglione of February-April 1524 in Vat. lat. 8211 use the same cipher (742, `m i`, `o o`, crossed p and f, the boxed person sign) with no decipherment. Neither the key nor its scoring had seen them, so they gave the predictive test the reserved lines could not. Everything is in `aaymeloglu/audit/heldout-8211/`:

- **Set before transcription:** the frozen key (sha256 f78de9d1..., the `key.json` of this PR, unchanged); the passages (`PASSAGES.md`); the scoring rule and the bar, "passes if the hit share over all segments is at least 0.40 and z is at least 5" (`HELDOUT-8211.md`); and the scorer `score8211.py`, written before any sign was transcribed.
- **Transcription:** made from the images by the same blind transcriber, with a second blind reading. 7 pages (fr. 72R, 73L, 74R, 76R, 78L, 77 both halves), 194 cipher segments, about 1,250 signs (`transcription-8211.tsv`). It was frozen by hash before decoding. The scans are 915 px bitonal microfilm with signs about 10 px tall, and the two readings agree exactly on only 61 of 194 segments. Every disagreement is kept, and at freeze it was fixed that the headline takes reading 1 and counts any doubtful sign as a miss.
- **Result, run once: FAIL.** 59 of 194 segments decode to lexicon words, a share of 0.304 against the bar of 0.40. z is 5.96 against 200 shuffled keys (null 21.8 ± 6.2), which meets the z bar. Segments of 4+ letters: 10 of 57, against a null of 0.09. Two secondary figures were declared at freeze. Taking reading 2 everywhere gives 0.33 at z 5.3. The 61 segments both readings agree on give 41 hits, 0.67 at z 4.98.
- **What it means:** the key decodes new text well above chance, and among the segments that read cleanly two thirds are words. Examples: *satisfatta*, *scriveti*, *scritte*, *mettevano*, *fusse*, *campagnia*, *pagata*, *Cesarea*, *dimandar*, *Venetia*. The bar was not met, though, so this test does not confirm the key as a whole. Most misses fall on segments with a disputed or unreadable sign. A better image of Vat. lat. 8211 (the BAV has only this microfilm online) would be the way to rerun it. No new reading of these passages is claimed here.

## What the letters say

**f. 298r-v.** Suardino at Charles V's court (at Vitoria from 5 January to 6 March 1524, which fits the heading) on Carpi, confiscated from Alberto Pio and granted to Prospero Colonna, who died at Milan in late December 1523: he was told that [?Imperatore] had given Carpi to Prospero for him and his heirs but had not made the investiture, and might draw a sum of money from it in this need of Italy and compensate the heirs otherwise. On the verso the Chancellor answers that the grant stands for the heirs despite the death, though the investiture was not made, and that it was not yet determined whether Carpi had been taken away by right. The grant without investiture is already in Petrucci's life of Colonna (DBI 27, 1982); the letter gives the state of the question at court in February 1524. The top-stem box (BOX) identifies the probable Emperor. The right-stem box (IZ) identifies the probable Marquis who should receive preference.

**f. 68r.** A "we" told not to ride out feigns illness: rode a horse the day before yesterday and showed in the evening that it had tired him, schooled a jennet and made a show of hurting his back, and "havemo questa matina mandato fori alli medici ... orine fatte tingere a posta con sangue ... facendo uscire voce che havemo ... orinato sangue ... da poter mostrare al [..] Duca di Sessa et a chi ve parirà, ma per la verità siamo sano et gagliardo como mai fossimo". Benzoni's life of Federico II (DBI 45, 1995) tells the same deception and Federico's admission of it to Castiglione, so 68r is plausibly Federico to Castiglione, his ambassador at Rome; that is an inference from the match, as the leaf names neither. The Duke of Sessa was Charles V's ambassador at Rome in 1524.

**f. 198r.** After the clear "...prima la tregua di Spagna per il maneggio del Arcivescovo di Capua", in cipher: "se retirerà questo exercito de fiume in fiume, et poi in Pavia, Cremona et Milano", then clear "secondo dice", cipher "Barbon". A conditional, prospective retreat, not a report of an itinerary followed. The cipher reads Cremona sign for sign.

## Counts

The project's rule (issue #697): only sure words count. Strict segments are read; forced, lenient, doubtful and unread ones are holes. Since 1 Dec 2026 (corrections below, "Transcription corrections of 1 Dec 2026") that gives **54% of the 282 cipher words (151): 298r-v 42% (40/95), 68r 58% (100/173), 198r 79% (11/14)**, the figures used in `profile.json`; before the corrections 52% of 281 (145): 298r-v 41%, 68r 55%, 198r 79%. The paragraphs below give the counts on the contributor's files as they stand. On the project's reading review (PR #716) f. 68r is "decoded, not read": five of its six sentences have more than one hole in ten words, so its 55% of strict words stands as decoded words, not a reading; f. 298r-v is graded B and f. 198r A. The class stays "read in part".

The contributor's segment counts (`verify.py`):

| Leaf | Segments | Strict | Forced | Lenient | Doubt | Unread |
|---|---|---|---|---|---|---|
| f. 298r-v | 69 | 37 | 9 | 12 | 4 | 7 |
| f. 68r (incl. reserved lines 20-23) | 145 | 95 | 12 | 21 | 9 | 8 |
| f. 198r | 13 | 10 | 2 | 1 | 0 | 0 |
| all | 227 | 142 | 23 | 34 | 13 | 15 |

`aaymeloglu/running_text.py` reproduces the project's count: each whitespace-separated token of a segment's reading is a word (so an unread group with three whitespace tokens counts three, and the heading "26", a cipher row graded unread, counts one), a word split between segments is one word, read only if every segment in it is strict. It gives 145 of 281 (51.6%): 298r-v 39 of 95 (41.1%), 68r 95 of 172 (55.2%), 198r 11 of 14 (78.6%). The running texts mark holes by words instead: an unread segment with no reading is one word (the least the decode shows; an estimate), so the same 145 read words stand among 252 (57.5%); that figure is given for the reader and is not the one recorded.

## Reading and texts

For each document, in `aaymeloglu/`: the transcription (`transcription-298.tsv`, `transcription-68r.tsv`, `transcription-198r.tsv`), the decryption line by line against it (`decryption_<doc>.tsv`: units, key output, reading and tier of every segment), the running text of the leaf, every word in order with holes sized (`reading_<doc>.md`), and the English with the same holes (`translation_<doc>.md`). The running texts are generated by `running_text.py` from the transcriptions and `reading-words.tsv` (`--check` reports a stale file); the English was written by hand from them and from the contributor's `reading.md`. In the running texts a word read from a strict segment is plain, a proposal from any other segment is `[?word]`, a code sign `[?BOX]`, an unread segment `[...]` or `[... n]`.

The contributor's own reading with notes per passage is `aaymeloglu/reading.md`; the sign inventory `aaymeloglu/signs.md`.

## Blind sign check of ten doubtful places (Brice Dudout, 25 Nov 2026), a proposal

Brice Dudout (with Claude), comment on issue #697 after it was closed (25 Nov 2026,
https://github.com/dbourdeau/cyphersolver/issues/697). [contributor's report, not checked here: his sheet, rule and
edited files are not in the repository, and the contributor's files below are unchanged.]

A human reader (Brice Dudout) compared ten doubtful signs on the full-size BAV images with examples of the same hand on
the same leaf, chosen beforehand, seeing shapes only (no key, no reading); the sheet was built and scored by AI agents.
Three hidden controls (68r 11 the second 7 of *cavalcato*, 68r 19 the x of *orinato*, 298r 05 the first `m i`), all
right; selection rule and box coordinates hashed before any crop. `key.json` unchanged (sha256 f78de9d1…).

Proposed transcription changes (no key value changes):

| place | was | matched shape | proposed | tier |
|---|---|---|---|---|
| 298r H1/4 | `p# i n{m}? i 7 o o 9+ 8 m i 2` (uf[n]fctorie) | `m i` (four minims) | `p# m i 7 o o 9+ 8 m i 2` = Victorie | doubt → strict |
| 68r 05/5 | `e+ m i ss# 9 p+{?} 9+` (milauo) | x | `... 9 x 9+` = Milano | lenient → strict |
| 68r 13/6 | `3 m i 9 m{n}? o` (giam) | n | `3 m i 9 n o` = gian- | lenient → strict |
| 68r 14/1 | `-netto` | no sign change | lenient only through 13/6, so giannetto is read | lenient → strict |
| 68r 10/1 | `s 9+ p# 2 7 p# 2 x m i 8 2` (douecuenire) | 9 | `... 2 9 p# ...` = dovea venire | doubt → strict |
| 68r 18/5 | `i 7 7 2 n o s 9+` (fccendo) | 9 | `i 9 7 2 n o s 9+` = facendo | lenient → strict |

Confirmed as transcribed (no gain): 68r 19/3 *orincto* (the sign is 7, stays lenient); 298r 15/5 *dfnari* (i, not 2;
the exception "i reads e" stands); 298r 03/2 (the box sign matches IZ of 298r 20, not H or BOX, supporting the
re-transcription); 68r 18/4 CROSS (neither x nor 4, stays unread); 68r 01/5 *haveti* (`l{?}` is an l; points under the
l and under the blotted o and the raised `l a` of 01/6 look like the writer's own expunction and interlinear
correction, so *haveti*, *havesti* or *havesi*; left forced).

Counts he gives with the changes (`running_text.py`): 298r-v 39/95 → 40/95, 68r 95/172 → 100/173, 198r 11/14
unchanged, all 145/281 (51.6%) → 151/282 (53.5%) (150/281 if *dovea venire* stays one token). `verify.py` and
`running_text.py --check` pass on his edited copy. The edits are offered as a PR against `aaymeloglu/` if Andrew
Aymeloglu agrees; no answer from him on the thread by 1 Dec 2026. His "before" figures agree with the counts on the contributor's
files (52% of 281; 41%, 55%, 79%). Adopted on 1 Dec 2026 as a project-level addendum: next section.

## Transcription corrections of 1 Dec 2026 (decision by Daniel Bourdeau, 1 Dec 2026)

- **What.** Brice Dudout's six transcription changes above, in `corrections_2026-12-01.tsv` (one row per segment: old
  and new transcription, reading, tier and note). Andrew Aymeloglu's files in `aaymeloglu/` are untouched; `key.json` is
  unchanged (no value changes; its per-unit `n` counts are now off by the amounts Dudout gives: 7 -2, 9 +2, x +1, p+,
  mo and n -1 each, not edited).
- **How.** `apply_corrections_2026-12-01.py` copies the contributor's key, transcriptions, `reading-words.tsv`,
  `verify.py` and `running_text.py` to a temporary folder, applies the six rows (units and key output are recomputed by
  `verify.py`'s own functions, never typed), runs `verify.py` ("ok: key output and tiers reproduce") and
  `running_text.py` there, and writes the corrected transcriptions, `reading-words.tsv`, running texts and decryptions
  to `corrected_2026-12-01/`. The English of 298 and 68r there is the contributor's with the brackets removed from the
  words made strict (`translation_298.md`, `translation_68r.md`); 198r is unchanged.
- **Authoritative now:** `corrected_2026-12-01/` for the transcriptions, decryptions, running texts and English of
  298 and 68r (the profile points there); `aaymeloglu/` stays the contributor's record.
- **Counts** (issue #697 rule, `running_text.py`): before 145/281 = 0.516 (298r-v 39/95, 68r 95/172, 198r 11/14);
  after **151/282 = 0.535** (40/95, 100/173, 11/14), the figure Dudout expected; 282 because *dove(c)venire* (one word)
  is now *dovea venire* (two). Holes sized by words: 145/252 → 151/253. Strict segments (`verify.py`, outside the
  reserved lines): 298r 23 → 24, 68r 77 → 81. Units of 298: 395 → 393. Class unchanged: read in part. The project's
  "decoded, not read" for 68r (PR #716 review) was not re-graded.
- Credit: Brice Dudout (transcription corrections from his blind sign check); Andrew Aymeloglu (key, transcriptions,
  scripts).

## Remaining gaps

- The source of Benzoni's quotation for 68r ("orine" tinte di "sangue", "sano et gagliardo") - blocker: needs-physical-access; the candidate texts (a clear minute in Federico's copialettere, ASMn, Archivio Gonzaga; a decipherment among Castiglione's papers in the BAV; La Rocca's notes) are not online as far as checked; Vat. lat. 8211 frames 1-113 and 190-209 checked, no decipherment of 68r (Escalation, print)
- The ASMn original of f. 298 (Suardino, Archivio Gonzaga, Carteggio estero: Spagna) may carry a chancery decipherment; likewise Capino's letter of 198r (Carteggio estero: Milano) - blocker: needs-physical-access; not online, not seen; it would give the first values above grade S
- `l o` reads t in most words but l in five (canceltere twice, lattro, caualto, alti) - blocker: open-codes; no graphic rule found to separate the two; a doubling device is speculation; those words are lenient
- Code signs BOX, H and IZ (also CROSS and the looped C@), and the single-occurrence signs `p@`, `b+`, `8+`, `) )` - blocker: open-codes; the box referents are inferred from context and their exact titles remain open. H would need incompatible values
- 68r lines 01-02 blotted and partly clear; the given name at 07-08 (key output `cchilte`, probably Achille) and the clear "salve" (02, 10) remain uncertain - blocker: illegible; lines 01-02 are blotted on the only image, the given name requires two substitutions and "salve" has no secure interpretation
- 68r second check partial: 5 of 23 lines plus targeted checks of disputed signs (and Brice Dudout's blind sign check of ten places, 25 Nov 2026; its six changes adopted 1 Dec 2026) - blocker: not-attempted; the other 18 lines can be second-checked from the images
- One-word values (q, o, bb, c, S, b, g1, p+) and the weak units mo, gr, bu - blocker: too-short; about 1,200 units in this key; any further letter in it would test them

## Escalation

- [ ] print: **the source of Benzoni's quotation first.** G. Benzoni, "Federico II Gonzaga", DBI 45 (1995): "Ai medici - lo confessò F. stesso al fido Castiglione - esibì 'orine' tinte di 'sangue' ... era 'sano et gagliardo'". The decode of 68r gives "orine fatte tingere a posta con sangue" and "siamo sano et gagliardo como mai fossimo" (the latter on the reserved lines 20-23). His Fonti include Bibl. ap. Vaticana, Vat. lat. 8214; B. Castiglione, *Lettere*, ed. G. Gorni (Milano-Napoli 1969); and Id., *Le lettere*, ed. G. La Rocca, I (Milano 1978). Candidate sources: (1) a clear minute of the letter in Federico's copialettere (ASMn, Archivio Gonzaga, Copialettere, early 1524); (2) a contemporary decipherment among Castiglione's papers (Vat. lat. 8199-8213, the same bequest as 8214); (3) La Rocca's notes to the letters of early 1524, which may quote Federico's letter from either. Also unchecked: the later edition of Castiglione's *Lettere famigliari e diplomatiche* (ed. La Rocca, Stella, Morando, Einaudi 2016). What was run: archive.org has neither the Gorni nor the La Rocca edition; one web search on the quoted phrases with Federico, Castiglione and 1524 found nothing. None of the candidates is online as far as checked. Finding the source is the real test of the key and decides whether 68r counts as read from an existing text.
- [x] siblings: all 816 images of Vat. lat. 8214 paged by the contributor: cipher only on ff. 68r, 198r, 298r-v; no gloss, clear copy or key. Vat. lat. 8199-8213 searched for a clear copy of 68r (none found; 8202 not digitised; 8203-8209, 8212-8213 not paged): 8211 has the covering letter of 68r and Calandra letters in the same cipher, used for the held-out test above
- [x] clear-pages: the clear passages of all three leaves are transcribed and used as context; none is a decipherment of the cipher
- [x] known-keys: DECODE R7860 (Mantuan key of 1524-25, ASMn AG b. 423 f. 8) and R7865 (d'Atri, c. 1510) compared by the contributor and do not fit; the Gonzaga keys of the 1520s in ASMn not reached
- [x] key-rebuild: annealing with pair-unit merges, then hand refinement from words; leave-one-out and merge tests run (Controls)
- [ ] retry: after a source text or an ASMn decipherment is found, or after the second check of 68r is completed

## Credits and tools

Work by Claude Code agents (Claude Fable, Claude Opus): transcription, the volume-wide page scan, annealing with `cipherkit`, then hand refinement word by word; independent review by Codex; Andrew Aymeloglu reviewed the result. Credited as Andrew Aymeloglu (contributor id `aymeloglu`).

## Files

| File | Content |
|---|---|
| `corrections_2026-12-01.tsv`, `apply_corrections_2026-12-01.py` | the six transcription corrections of 1 Dec 2026 and the script that applies them to a copy and regenerates the outputs |
| `corrected_2026-12-01/` | the corrected transcriptions, `reading-words.tsv`, decryptions, running texts and English of 298 and 68r (generated; the text in force) |
| `aaymeloglu/key.json` | the key: every unit with its value, grade, supporting words, confidence, leave-one-out value |
| `aaymeloglu/transcription-298.tsv`, `aaymeloglu/transcription-68r.tsv`, `aaymeloglu/transcription-198r.tsv` | one row per segment (cipher, clear, raised), alternatives kept |
| `aaymeloglu/audit/heldout-8211/` | the held-out test: pre-registration, passages, frozen transcription, scorer (as run, with the contributor's local paths; `lib6.py` names the 8214 transcriptions `transcription.tsv`, `-68r`, `-198r`), results |
| `aaymeloglu/reading-words.tsv` | units, key output, reading, tier and note per cipher segment |
| `aaymeloglu/decryption_298.tsv`, `aaymeloglu/decryption_68r.tsv`, `aaymeloglu/decryption_198r.tsv` | the decryption line by line against the transcription (generated) |
| `aaymeloglu/reading_298.md`, `aaymeloglu/reading_68r.md`, `aaymeloglu/reading_198r.md` | running text of each leaf, every word in order, holes sized (generated) |
| `aaymeloglu/translation_298.md`, `aaymeloglu/translation_68r.md`, `aaymeloglu/translation_198r.md` | English, same holes |
| `aaymeloglu/running_text.py` | builds the running texts and decryption files, prints the word counts |
| `aaymeloglu/verify.py` | recomputes the key output, enforces the tier rules, prints the segment counts |
| `aaymeloglu/reading.md`, `aaymeloglu/signs.md`, `aaymeloglu/README_aaymeloglu.md` | the contributor's reading with notes, sign inventory and account |
| `aaymeloglu/images.tsv` | the BAV IIIF images used, with SHA-256 |
| `aaymeloglu/audit/` | decisions log, reserved-line protocol, the Codex review, control outputs |
