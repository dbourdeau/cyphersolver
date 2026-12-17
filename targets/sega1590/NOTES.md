# Sega 1590: Filippo Sega, Bishop of Piacenza, Paris, 26 November 1590 and 16 January 1591 (AAV Francia 32, ff. 17r-v and 71r-v)

Status: read in part (18 Nov 2026, recounted over cipher words, sure words only: 26 Nov 1590 79 of 84, 94.0%; 16 Jan 1591 46 of 52, 88.5%). Was read (Brice Dudout, 29 Oct 2026; two letters, 134 of 136 enciphered words read in their sense: 26 Nov 1590, 82 of 84 (79 certain, 3 probable, 2 unresolved); 16 Jan 1591, 52 of 52 (46 certain, 6 probable); Daniel Bourdeau's 95% rule).

Contributed by Brice Dudout (Europe chiffrée), 29 Oct 2026. Not in the current catalogue (it was listed as no. 881, "Sega, Francia 32", an entry since withdrawn); submitted as a new cipher with solution.
Published write-up (local, to be pushed when the GitHub account is restored): https://bdudout.github.io/europe-chiffree/en/documents.html#sega-1590

## Document

Archivio Apostolico Vaticano, Segreteria di Stato, Francia 32, f. 17r-v: letter of Filippo Sega ("il Vescovo di Piacenza"), dated "Di Parigi li 26 di Novembre 1590",
to a cardinal ("Ill.mo et R.mo Mons. Padron mio Col.mo"; other letters of the series are addressed to Cardinal Enrico Caetani). Mostly in clear; one enciphered passage
of 14 lines on f. 17r and 1 line at the top of f. 17v. Images: DECODE R5612 (views 3-4), https://de-crypt.org/decrypt-web/RecordsView/5612 - not included (DECODE terms: research use only).

Second letter (added 29 Oct 2026): Francia 32, f. 71r-v, Sega to Cardinal Caetani ("Ill.mo Caetano"), "Di Parigi li xvi di Genn.o 1591": in clear with about twenty short enciphered groups set inside the sentences. Images: DECODE R5616 (views 3 and 7), https://de-crypt.org/decrypt-web/RecordsView/5616 - not included. A faint registration note at the head of f. 71r ("... Decifrata 17 ...") shows that a contemporary decipherment once existed; it is not among the DECODE images.

Not included here: a third letter of Sega, the duplicate ("Dupp.ta") of early January 1591 in Francia 32, ff. 49v-54v (DECODE R5615, https://de-crypt.org/decrypt-web/RecordsView/5615, images not included), was transcribed and decoded with the same key 65 over its whole enciphered text, but read only in part: 1,319 enciphered words, 1,094 read in their sense (82.9%: 886 certain, 205 probable, 3 restored, 225 unresolved), below Daniel Bourdeau's 95% threshold; the copy is also incomplete (f. 54v ends in the cipher, with no subscription). It is published on our site as a partial reading with the unresolved words shown in place (https://bdudout.github.io/europe-chiffree/en/documents.html#sega1591-dupl), and is not counted here as a reading: it is submitted separately, read in part, as targets/sega1591b (10 Nov 2026).

## System and key

Meister (1906), key no. 65, "cifra servita in legatione sub Sisto V" (pp. 435-436): letters as digit pairs, vowels as signs on the pair or on a single digit,
nulls 7 8 9 0, code letters and symbols for common words, three-digit nomenclator. George Lasry identified this key for Sega's letter of 9 January 1591 (BnF fr. 3613; see targets/sega1591).
Applied here unchanged (`key.tsv`).

## Validation (held out)

Protocol written and hashed before calculation. Sega's letter of 21 December 1590 (Francia 32, ff. 228v and 231) has a contemporary decipherment on f. 230
("decifrato 26 di Marzo 1591"; DECODE R5621, https://de-crypt.org/decrypt-web/RecordsView/5621). The decifrato was transcribed and frozen first; the cipher was then decoded with key 65 unchanged:
268/287 characters (0.934) and 56/65 words (0.862) agree, against at most 0.551 / 0.492 for 200 controls with permuted letter values (word codes unchanged).
Criterion 0.85 / 0.75 met. Caveat: the transcriptions were made with the key in mind.

## Reading

26 Nov 1590: 84 enciphered words (345 signs): 82 read in their sense (97.6%) under Daniel Bourdeau's 95% rule: 79 certain (94.0%), 3 probable (3.6%), 0 restored, 2 unresolved (2.4%): <canonizatorio> (digits certain, sense not established) and <c> (22 followed by a dotted 9, a null).

16 Jan 1591: 52 enciphered words, all read in their sense (100%): 46 certain (88.5%), 6 probable (11.5%), 0 restored, 0 unresolved. Clear text of the letter in quotation marks (abridged "...").

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`.

## Notes

- Context: Paris, end of November 1590, just after the siege was lifted by Farnese. The clear text before the cipher speaks of a bishop held prisoner, of the "sacrilege" that causes a great stir and of requests for his "rilassatione"; the cipher keeps Sega's judgement (the bishop leans to the "opposite party", Navarre's) and his plan to temporise. On f. 17v, in clear, he asks that the Pope unmask those who "seguitano il partito contrario".
- Contemporary decipherment of the letter of 9 January 1591 (your targets/sega1591): AAV Francia 32 keeps it next to the cipher (DECODE R5613, https://de-crypt.org/decrypt-web/RecordsView/5613, "Decifrato", beginning "Che Lignerac è stato inviato d'ordine di Umena in Poitù et Bretagna a sollecitare l'impresa di Tours"), which agrees with Lasry's reading. The sega1591 profile says "plaintext: none known" - this is a catalogue correction.
- Sega's letter of 2 July 1591 (DECODE R5618, https://de-crypt.org/decrypt-web/RecordsView/5618) uses another system (digits without signs, many 1s, 7s, 9s): by a criterion fixed before calculation, key 65 segments only 62.5% of its pairs (threshold 85%) and was rejected.
- Letter of 16 Jan 1591: Sega says Mayenne ("Umena", 128) wrote "non so che di bono per me a Roma", that he needs no stronger intercession with the Pope than that of the Duke of Bavaria, and that he has awaited "quel pomo" for many years (hypothesis: the red hat; Sega was made cardinal by Innocent IX in December 1591).
- Prior work: no edition of Sega's 1590-1591 dispatches found (the Acta Nuntiaturae Gallicae do not cover Sega; M. Penzi 2017 is a study).

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

From the counts already in these notes, over the enciphered words only: 26 Nov 1590 **79 of 84 certain (94.0%)**, the 3
probable and 2 unresolved words (<canonizatorio>, <c>) as holes; 16 Jan 1591 **46 of 52 (88.5%)**, the 6 probable words
as holes. Both letters and the target go **read -> read in part** (was 134 of 136, 98.5%). The key is Meister's
published key no. 65; the probable words are the reader's. No image re-read. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

## contributed Francia 32 transcriptions

[Prabal Gupta's Francia 32 files](francia32/README.md) ([PR #823](https://github.com/dbourdeau/cyphersolver/pull/823)) contain the sign rows, the literal output and the two checks against contemporary decipherments. R5612 and R5616 ff. 71r–71v supply alternate transcriptions of the two letters read here. R5614, R5616 ff. 61v–63v, R5617 and R5621 are supplementary mechanical decodes. They need readings in sentences and have no measured word share. R5618 and R5620 remain undecoded under key 65 and belong with catalogue 881. The percentage for this target covers its two original readings.

## 17 December 2026 · Catalogue 881, the July figures

**Ciphertext-only key recovery, partial key. R5618 and R5620 are decoded,
not read.** See the [July report](july1591/README.md), [group table](july1591/key.tsv),
[Italian and English fragments](july1591/reading.md), [alignment](july1591/words.tsv)
and [work log](WORKLOG.md). These results are supplementary. The parent
profile still describes Dudout’s two letters in Meister 65.

[BenHammersley](https://github.com/BenHammersley) with Codex (GPT-6),
Python, NumPy, C++17 and the shared it-cinquecento model, using Prabal
Gupta’s published rows. Dynamic programming and simulated annealing on
f. 190r gave a homophonic alphabet made of digit pairs. Reading in context
then gave word codes, including 06 *che*, 08 *non*, 09 *et*. No plaintext,
historical key or guessed name was supplied to the search. Later contextual
hypotheses and the transfer to f. 184v informed the proposed table. Synthetic
controls, errors and all six settings are recorded in the report.

At 190r C05, 08 44 54 52 43 72 84 42 38 87 gives *non ha un soldo*.
The preceding phrase probably refers to the garrison. C08 gives *Anuersa*
and C11 *scriue Umena che io*. The amounts are doubtful. The other page
appears to mention civil dissensions in [?Orleans]. Neither letter has an
established author here. Of the supplied runs, 190r has 116/241 sure word
positions (326/1,148 groups in sure words), 184v has 4/11 (13/73).
Unknown extents make these provisional. No whole-letter share is claimed.

### Scope and prior art

The [catalogue brief](https://cyphersolver.com/solve/881.html) predates some
of the evidence. Checked R5612–R5621 record descriptions, the signed-in
listings, the repository and contributions, [Cryptiana](https://cryptiana.web.fc2.com/code/crypto.htm),
the [papal cipher study](https://doi.org/10.1080/01611194.2020.1755915)
through search results, and searches for Francia 32, Filippo Sega, Caetani,
Paris, 2 July 1591 and editions of the nunciature correspondence. The full
papal article was unavailable in this pass. No prior July decipherment located.
This is an open priority check. The [1593 study](https://doi.org/10.1080/01611194.2018.1503207)
concerns later documents.

- R5613 has an existing decipherment on 46r and a Paris witness already
  treated in [sega1591](../sega1591/NOTES.md). R5621 has one on 230r.
  [The two clerk texts](francia32/decifrato/) settle those passages for
  this search. No new solution is claimed. Check the discrepant references
  to 228v and 229v against the volume before changing either.
- [R5614](francia32/r5614.md) and [R5617](francia32/r5617.md) already
  have fragmentary key-65 output. The rough figures need comparison with
  the images and the clear passages. No July values were imported there.
- [R5619](https://de-crypt.org/decrypt-web/RecordsView/5619) lists five
  pages but the signed-in record showed no thumbnails or attached text.
  R5612, R5615 and R5616 are outside the narrowed request.
- The reader showed previews for [R5618](https://de-crypt.org/decrypt-web/RecordsView/5618)
  and [R5620](https://de-crypt.org/decrypt-web/RecordsView/5620). Full
  images of R5618 P2 and R5620 were denied. The previews are approximately
  200 pixels wide. They cannot settle digits, marginalia or dates. No
  image is included. [DECODE conditions](https://de-crypt.org/termsofuse.php).

## Transcription doubts

July supplement only. Positions count source signs from 1 within each
Gupta row, including q, with one placeholder per unknown span. All doubts
were checked against the literal output. No full-size image or independent
second transcription was available to settle them. Each keeps its mark.

- 184v C01 positions 13, 34, 39, 62 and 71, C02 positions 9, 24, 59 and
  72. All alternate 9 and 8. Skipping them restores pair alignment, e.g.
  in *pericolose*, but their shapes and null function remain open.
- 190r C02–04, C06 and C08–14 position 1. Eleven doubtful 1s at the left
  edge. Several occur at broken words. No blanket deletion.
- C03 position 16 (4/1), C10 positions 26–28 (3/8, 3/8, 9/3). Broken
  passages around the proposed *disordini* and before *dupo*.
- C15 positions 9 (3/9), 12 (lost span), 15 (9/7), 48 (3/9). The last
  gives 31 = o inside *risponderli* on the first reading. Still doubtful.
- C21 positions 17 (3/8), 41 (1/9), 53 (3/9), 60 (8/7). The last two
  affect *progreso*. C23 position 28 (3/7) remains within a long gap.
- C25 position 68 is the other lost span. C29 positions 1 (1/q) and 26
  (8/1) affect the join from C28 and the proposed *stare*.
- All 73 q marks on 190r are retained. The null hypothesis works in
  *guarnigi–one* but leaves other passages broken. Alternative groupings
  in the search output have no independent confirmation.

## Remaining gaps

- R5618 and R5620, each hole in [words.tsv](july1591/words.tsv) — blocker:
  needs-physical-access or authorized full-resolution scans to check the
  transcription. The lengths of the C15 and C25 losses and of undivided
  runs marked [?] are unknown. No values inferred from a single name
  or damaged sum have been promoted.
- Rare pairs, possible nulls and unidentified groups — blocker: open-codes.
  A parallel witness or another July message would test them. The end of
  184v and omitted short or clear passages require a complete image review.
- R5614, R5617 and R5619 — the first two need clear context and sign
  checks, the third still lacks accessible source material here.

## Escalation

- [x] siblings: compared existing Francia 32 rows and the January witness.
- [ ] clear-pages: two clerk texts located, full July pages unavailable.
- [x] known-keys: reviewed and replayed Meister 65, tested Meister 40
  and Lasry F22b with controls. Further papal tables remain to check.
- [x] print: searches above, no July text identified.
- [x] key-rebuild: two-digit homophones and function words proposed.
- [x] retry: tested q handling and frequency cutoffs, revised segmentation,
  checked the disputed groups, retained gaps and replayed the final files.
