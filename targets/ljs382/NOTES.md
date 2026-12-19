# Penn LJS 382 · graphic cipher, ff. 57r–60v

Status: in progress. **Active research**, with partial lexical readings. A partially reconstructed graphic alphabet reads short Latin sequences within the manuscript. The unchanged lookup reproduces 14 complete sampled word tokens on four further leaves; the denominator is 18 selected groups. The packet covers one manuscript and leaves the extent of the unread cipher open. The profile records each excerpt as decoded, not read, so the sampled words stay outside continuous-reading scores.

## Evidence

- F. 57r, 118 cipher-body calls in seven sampled strips. The earlier reconstruction used visible word and context clues. The 12 descriptive matches in its replay were selected during collation.
- Ff. 57v–58r, 65 independently recorded bodies in 11 runs. The unchanged lookup gives a letter at 56 positions, including 24 of 29 on 58r. These are assigned positions, with plausible-looking conflicts left in the output. On f. 57v, `MA?IS SIT` and on f. 58r, `LIN?VA`, contain the same conspicuous long-sweep loop. The local G proposal supplies both.
- Ff. 58v–60r, 97 bodies in 18 sampled groups and cipher visible on all four pages. Fourteen groups are exact and countable with the unchanged key, giving seven distinct literal spellings. Most of the count is one word: AVRVM is 7 of the 14 tokens, and AVRI, the genitive of the same word, is an eighth. MELLE occurs twice. The independent-word count is therefore 7 distinct spellings, or 6 distinct words if AVRVM and AVRI are taken together, not 14. None contains a secure long-sweep loop. Forcing a low oval on f. 58v to G yields `GVNA`.
- F. 60v, 23 calls in three earlier sampled groups. The unchanged key agrees at 20 positions with the proposed reading, one sign is unknown and two values differ. The clear German and Latin gloss supports the dawn word `AVRORA`, where the strict replay gives `VVRORA`.

The samples above have different denominators and use different kinds of evidence. The 14-word minimum concerns only the newly checked groups on ff. 58v–60r. [Word decisions](evidence/new/WORDS.tsv) · [New glyphs](evidence/new/NEW_LITERAL.tsv) · [Sources](evidence/SOURCES.tsv)

## Transcription doubts

- The long-sweep loop is morphologically distinct from the straight-stem ring in the enlarged images. Its proposed G fits two words on facing folios. The earlier D value and the reversed direction tests give poorer readings.
- The straight-stem ring gives D in earlier f. 57r readings. The repeated `VICIDVS` skeleton on ff. 57r and 58r and `PNTADILE` on f. 60r favor B in particular words. The second f. 60r sign is square-like and reads N under the frozen lookup. The manuscript's earlier clear title supports `POTABILE` as a contextual reading. Each clash remains visible in the literal output.
- The group after `Hora` on f. 60v remains an alignment with the historical gloss. Its initial shape gives V under the frozen key.
- Ff. 57v–58r contain uncertain dots, a joined roof and slash, and an obscured opening on f. 57v.25. The independent glyph transcription records the marks and the candidate overlay keeps the lexical restorations explicit.

## Prior readers

The Kremsmünster catalogue (Bibliotheca Cremifanensis, compiled by Sebastian Mayr and Beda Lehner from Hugo Schmid, c. 1903–1913) names the section and identifies cipher after its first line. Regina Cermann (2022) identifies the secret writing and traces the codex to Penn. Both are credited in the profile as prior solutions; neither gives a reading of the cipher. The medieval scribe supplies the lexical gloss on f. 60v. The project earlier reconstructed parts of the lookup and tested ff. 57v–58r and f. 60v. The Crofton Black exhibition catalogue entry, no. 3, pp. 110–111, remains uninspected for a previous reading. Penn associates the compilation with Georg Hayniger near Vienna. Cermann locates it in 1460s Bohemia, probably Prague, and questions Hayniger's identification as the scribe. Attribution of the cipher hand remains open. [Early catalogue, item 28](https://manuscripta.at/_scripts/php/cat2pdf.php?cat=CCn1824&ms_code=AT5100-381#page=4) · [Cermann](https://manuscripta.at/?ID=39294) · [Penn](https://bibliophilly.library.upenn.edu/viewer.php?id=LJS+382) · [Black](https://uwapress.uw.edu/book/9781903470503/transformation-of-knowledge/)

## Remaining gaps

- Full cipher inventory and uncertain word divisions on ff. 57r–60v. blocker: workable. The current word count covers selected groups.
- Straight-stem ring, hooked arches and the joins on ff. 57v–58r and f. 60r. blocker: workable. Higher-quality collation can test stable distinctions and letter boundaries.
- The earlier published catalogue entry by Crofton Black. blocker: needs-physical-access. No accessible scan of the two cited pages has surfaced.
- Wider confirmation of G. blocker: workable. The sampled intervening leaves provide no unequivocal long-sweep loop.

## Escalation

- [x] siblings — Inspected the intervening four page sides and checked the results against the independently read facing surfaces and the recorded f. 60v comparison.
- [x] clear-pages — Checked the f. 60v gloss and the clear headings used for word alignment.
- [x] known-keys — Replayed the original same-manuscript lookup and its documented alternatives.
- [ ] print — Black 2006 remains open.
- [ ] key-rebuild — B/D, O/N and several joins remain unresolved.
- [ ] retry — A full run-by-run transcription and reading review remains open.

## Replay

From the target folder, run `python3 -I -B replay.py` and compare the output with `evidence/new/RESULTS.tsv`. The preserved earlier scripts run from their dated folders under `evidence/previous`. For the script with a local import, use `python3 -B penn_transfer.py`. Use `python3 -I -B replay_f60v.py` for the gloss. In the facing-page folder use `python3 -I -B replay.py` with each of `no_overlay.tsv`, `LOOP_COLLAPSE.tsv` and `CANDIDATE_OVERLAY.tsv`. The checksums record the original inputs and scripts.

## Independent check, 12 December 2026

A separate Sol high reader inspected the four page sides on three leaves before seeing the proposed readings. The check confirmed 14 exact occurrences in the 18 groups. The unchanged key gives PNTADILE where the heading suggests POTABILE. The first group of PREPARATVM has doubtful shapes. Neither word enters the exact count. No secure instance of the proposed long-sweep G occurred in these samples.
