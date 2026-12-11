# leopold1680 worklog

- 2026-11-04 access: BNE Digital viewer for RES/261/58 opened in Chrome (no Cloudflare challenge). Page 5 is the letter; fetched `/bd/es/pdf?id=...&page=5` (454 KB, one embedded image 1654 x 2473 px) into `img/` (git-ignored) and cropped strips.
- 2026-11-04 transcription: 20 lines of number groups, 250 groups, into `transcription.txt`; doubtful readings marked `?` (181?, 75?, 45?, 104?, 120?). Strokes through the groups not transcribed.
- 2026-11-04 statistics: 85 distinct values (86 with the `?` variants), min 10, max 224, IoC 0.0165, top 39 x13, 50 x11, 62 x9, 123 x9. Block structure 10-17 / 30-67 / 72-105 / 108-154, nothing in the 20s. Bigram 62 39 x6, trigram 59 129 104 x2.
- 2026-11-04 prior art: web searches (English, German), vetting pass of the same day (known.py, Tomokiyo habsburg.htm): no decipherment, no key. Leads: Auer's chapter, OeStA, AHN.
- 2026-11-04 control: `solve_homophonic.py control` on two 250-letter Spanish texts of my own, enciphered with random 81-82-symbol homophonic keys; 300,000 steps x 6 restarts, es-golden-age-nospace (order 5). Letter accuracy 4-22%, best scores -487 to -540 against a true plaintext at about -380: the search does not reach the answer at this size. Added `es-golden-age-nospace` to `lang/models.json` for this.
- 2026-11-04 solver: same annealer on the letter, 6 restarts, best -488.6; output is pseudo-Spanish with no stable words; rejected because the control fails.

- 2026-12-11 key comparison (minimumnz with OpenAI Codex): applied only the 29 numerical assignments printed on the Grana side of Tomokiyo's chart. Checked all consecutive runs of three or more covered groups in ten Spanish diplomatic margins and the Gutenberg Quijote. An independent reader reproduced the counts.
- 2026-12-11 key comparison: tested the two Cg.52 ranges and the reported Cg.51 vocabulary against the transcription, preserving its five doubts. Cg.52 fails on 160 certain groups; no title accepted from Cg.51.
- 2026-12-11 archives: matched Láng's fascicle to 24 DECODE record descriptions and found three digit-only, variable-length candidates for inspection. Located Vienna and Madrid source references for a parallel witness. R1688's transcription requires login. No plaintext recovered.
- 2026-12-12 repeated pairs: compared the same-line count with 10,000 line-preserving shuffles. Checked the first recurring pair against the opening crop.
- 2026-12-12 stroke comparison: found crossed and uncrossed examples of 36 in the opening crop and checked the last group against the closing crop. Full BNE viewer returned HTTP 403.
- 2026-12-12 key comparison: located a published excerpt of Vienna R1686 and checked its above-line and below-line instructions against the written position of the strokes on the visible examples of 30. No assignment recovered from the excerpt.
- 2026-12-12 key comparison: applied the reconstructed Balbases key and measured overlap with the Wesselényi alphabet. Neither gives a continuous reading.
- 2026-12-12 number ranges: conditioned on the number inventory of each line and tested a joint discrepancy over adjacent ranges. The observed statistic falls within the line-shuffled controls.
- 2026-12-12 parallel correspondence: located French diplomatic volumes covering Madrid and the imperial court in 1680. Checked the dates reported for the Madrid wedding celebrations. No notice of the exact royal exchange found.
- 2026-12-12 couriers: checked the Prague news dateline and the Madrid gazette's end date. Located two May manuscript references to Grana's embassy and checked the date of Villars's arrival notice. No dispatch identified as the cipher folio.
- 2026-12-12 parallel correspondence: verified the Florence inventory date range and draft-reply description for filza 5065, and located the Genoese Madrid dispatch run and a dated Villars dispatch close to the reply.
- 2026-12-12 repeat alignment: checked the six pair starts against both fixed two-group alignments and compared the contexts of the only repeated certain triple.
- 2026-12-12 parallel letters: located three Leopold-to-Charles II letters from 1679, 1683 and 1686. Verified that a similar printed Spanish opening in a separate letter to Valero is translated from Latin. No opening crib accepted.
- 2026-12-12 key comparison: tested Carpio's plain and crossed number tables. The stroke convention has a concrete period parallel, but the published table covers at most 102 certain Prague groups.
- 2026-12-12 historical controls: compared exact repeat counts in same-length Balbases and Charles XI windows. Three Balbases letters reach or exceed the six-repeat count.
- 2026-12-12 historical repeats: identified the high-frequency Balbases pairs and checked examples against two contemporary margins. The same pair can occur within one word or form a word on its own.
- 2026-12-12 key comparison: directly applied five more numerical tables. Dörffler covers 237 certain groups and still yields no coherent run. No reading accepted.
- 2026-12-12 transcription: aligned stroke observations for 73 groups with the numeric transcription. Five gaps and two uncertain marks are recorded. The full folio could not be retrieved in this session.
- 2026-12-12 pair comparison: checked all seven published Dörffler transcriptions for 62 39. Each number occurs three times separately. The 1683 sample contains six instances of a different pair.
- 2026-12-12 key comparison: printed the local contexts of all six 62 39 pairs under the available tables that map both values. None produced a continuous reading across the pair and its neighbors.
- 2026-12-12 key comparison: required Carpio's plain or struck entry to agree with the visible stroke at 70 certain positions. Coverage falls from 33 to 24 on the crops and the full-letter upper bound falls from 102 to 93.
