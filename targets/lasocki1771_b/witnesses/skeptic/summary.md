# Job 29 · Skeptic check of Lasocki’s System B

**Both dispatches are partly solid.** The frozen table produces connected Polish and recognizable diplomatic passages in both. The unresolved groups, unstable manuscript readings and damaged clauses prevent a continuous reading. No. 19 has the stronger transcription and higher Polish scores.

| Dispatch | Verdict | Groups mapped | Blind scan agreement | Independent Polish scores |
|---|---|---:|---:|---|
| **No. 19, 3 October 1771** | **Partly solid** | 552/612 (90.2%) | 68/72 exact, 71/72 including compatible doubts | −11.049 per 4-gram; 11.56 dictionary hits per 100 letters |
| **No. 23, 18 November 1771** | **Partly solid** | 1,624/1,895 (85.7%) | 169/210 exact, 182/210 including compatible doubts | −11.143 per 4-gram; 11.14 dictionary hits per 100 letters |

## Freeze and leakage

All five SHA-256 checks passed against the local files. The table hash is `59254b12b12a9d7a22e8c047387b829d94ba9867eddd13ab47b15a8102fdc60a`. In UTC on 11 December 2026, the freeze declares 19:13:00.072876, the table’s last-write time is 19:13:00.072877, and the freeze file’s last write is 19:13:00.092875. The transcriptions used for s98–99, s126–127 and s130 already existed at 18:36:07.617. The s128–129 transcription was written at 19:14:27.097. The replay files were last written at 19:17:35.923 and 19:17:37.864. Git first records the freeze, hard-coded values and replays together in `66815ed` at 19:22:25 UTC. Its text matches the working files after normalizing line endings.

I rebuilt the table, alignment and reconciled October figures byte for byte in an isolated directory containing the compiler, its hard-coded probe and the October inputs. A separate application of the table matched all 49 rows of No. 19 and all 135 rows of No. 23 in the saved replays. This establishes that the checked build and replays require no reserved input for the table. The probe’s values were entered by hand, and local timestamps plus a single later commit cannot independently establish what the analyst consulted before entering them.

All **217** codes occur in the October figures. Every one of the **2,345** cited numeric positions matches the October transcriptions. That checks figure occurrences. I also checked the readings against the clear copies. An exact two-sided text search, withholding the value under test, found at least one literal October anchor for **160** codes. Manual checks of the random sample and the remaining replayed codes brought exact, accent-normalized or stem support to **190/217**. The automated search uses Job 28’s coarse line windows and neighboring decoded values as anchors. It is conservative about spelling and depends on those neighboring values.

Only **four** entries the replays actually use fall outside the stricter evidence set. October supports `428 = si` through the i/y spelling of *Sessyach* and `750 = msci` through the abbreviation *Mci*. October supports a *sposob-* word at `595`, whose frozen `sobu` fails as a literal reading. `378 = sie` is plausible in two October contexts where the clear witness recasts or omits the clause. I found no entry whose evidence came solely from the reserves. For 378 the exact value remains weak, and the surviving records cannot exclude undocumented use of the reserves. Keeping only the 190 entries with stricter support still maps **548/612** groups in No. 19 and **1,614/1,895** in No. 23. Their 4-gram scores are **−11.055** and **−11.140**.

**43 values** occur only once in the reconciled October figures. Twelve of these types contribute 16 tokens to No. 19, and 15 contribute 39 tokens to No. 23. The union is 18 types, all with October clear-copy support, though some depend on inflection, manuscript spelling or the reading of an individual digit. Removing all 43 leaves **536/612** and **1,585/1,895** mapped and scores of **−10.999** and **−11.076**. The aggregate Polish result survives without singletons. [Hash, position and replay audit](audit.json) · [All 43 singletons](singletons.tsv) · [October witnesses for the 18 used singletons](singletons_used.tsv) · [October context results](october_contexts.json) · [Additional October evidence for replayed values](october_values_used.tsv)

## Independent alignment

I sampled 30 distinct codes uniformly from the 217 sorted IDs with seed 29030. I read the figures and located the matching words in the clear scans, using row references and diplomatic transcriptions to navigate. I had seen the Job 28 notes and table-building code before this comparison. The 30 entries were re-derived from local manuscript windows, and the alignment check was open to the prior reading.

**28/30 agree** under accent, abbreviation and inflection conventions. **One is conditional**. At s110.30.06, 424 can be `bu` in *Czambuły*, with an overwritten preceding figure. **One disagrees**. The locally isolated code 595 corresponds to *sposobu* or *sposobem* in three October clear contexts, with no preceding `spo` supplied by the surrounding groups. The expected code value is a form of *sposob-*. This weakens any target word division that relies on literal `sobu`. [All 30 comparisons and manuscript positions](alignment.tsv)

## Blind transcription

I sampled three cipher-bearing lines on **each of the seven** requested frames, including three each on s128 and s129. I counted the rows from the images, excluding catchwords, and used seed 29519. I saved my first-pass figures, including alternative readings, before opening the target transcriptions or replays. The saved file’s SHA-256 is `6aa92bca499268b1c34212d16baf0c028b03637dafcdcd4a23a73d587706abba`. I compared figures rather than decoded words. A compatible doubt means that both readers allow at least one common number. The denominators count aligned positions and include splits or extra fields at disputed line endings.

| Frame | Sample lines | Exact | Compatible doubt | Conflict |
|---|---|---:|---:|---:|
| s98 | 3, 7, 17 | 37 | 1 | 0 |
| s99 | 1, 17, 24 | 31 | 2 | 1 |
| s126 | 2, 8, 13 | 41 | 2 | 1 |
| s127 | 22, 28, 30 | 26 | 5 | 8 |
| s128 | 2, 6, 8 | 30 | 3 | 6 |
| s129 | 7, 9, 24 | 34 | 1 | 8 |
| s130 | 1, 6, 8 | 38 | 2 | 5 |

The s99.24 difference is 209 versus 309. On s127.22 and .28 I read 500 where Job 28 offers 508 or 588, and on s127.30 I read 370 and 475 where Job 28 has 340 and 445. Some late-page conflicts reflect ambiguous figure shapes and segmentation. For example, my first pass split Job 28’s 556 on s128.08 and joined two figure groups on s130.06. These are disagreements between readings. They do not establish an error rate for either reader. Substituting single-valued blind candidates and skipping the two rows with segmentation differences gives 4-gram scores of **−11.041** and **−11.137**. Masking the conflict positions instead gives **−11.042** and **−11.126**. Neither treatment settles readings outside the 21 sampled lines. [Frozen first-pass figures](blind_target.txt) · [Position-by-position conflicts](audit.json)

## Independent controls

The independent model uses **31,271 letters** from selected period Polish primary documents in Konopczyński’s *Konfederacja barska. Wybór tekstów* (1928), excluding Lasocki’s dispatches. The 4-gram score is the mean natural log probability of windows spanning multiple code groups. A gap or page break ends a run. The dictionary counts nonoverlapping hits of at least four letters, with letter coverage maximized first. The vocabulary combines the edition with the repository Polish wordlist. Both measures have substantial chance baselines. [Konopczyński’s edition, IBL PAN](https://rcin.org.pl/dlibra/publication/197251/edition/181902/konfederacja-barska-wybor-tekstow-konopczynski-wladyslaw-1880-1952-wstep-krakowska-spolka-wydawnicza?language=pl)

| Input or control | No. 19 4-gram | No. 19 hits/100 | No. 23 4-gram | No. 23 hits/100 |
|---|---:|---:|---:|---:|
| Original figures | **−11.049** | **11.56** | **−11.143** | **11.14** |
| Shuffled within page and code width, mean / best | −12.246 / −12.019 | 8.59 / 10.37 | −12.093 / −11.967 | 8.80 / 9.67 |
| Same shuffle but preserving each value’s length, mean / best | −12.250 / −12.021 | 8.70 / 10.28 | −12.086 / −11.919 | 8.75 / 9.38 |
| Random tables permuting values of identical length, mean / best | −12.802 / −12.444 | 7.52 / 9.82 | −12.695 / −12.264 | 7.78 / 9.17 |
| Length-matched shuffle of short values only, mean / best | −12.260 / −12.014 | 8.65 / 10.00 | −12.087 / −11.945 | 8.72 / 9.44 |

The originals beat **999/999** trials of each control on both metrics, giving empirical one-sided **p = 0.001** in each comparison. The shuffles keep the known-group mask. Random tables keep the original numeric streams and the inventory of values and lengths. The short-value shuffle leaves every value of four or more letters in place, including names and titles. Even with these anchors fixed, the surrounding group order matters.

Applying B to all ten pages of **System A** from PR #1536 (s054–s063) mapped **1,190/3,797** groups and scored **−13.191** and **8.36** hits per 100 letters. I reconstructed the ten files from their cached PR patches and verified each Git blob SHA-1. The comparison is also a change of language, from Polish to French, and B covers comparatively few A groups. [Cyphersolver PR #1536](https://github.com/dbourdeau/cyphersolver/pull/1536)

A **planted fake Polish dispatch** with historical names and invented events scored **−11.076** and **14.35** hits per 100 letters when encoded with B and decoded with B. Encoding that same text with a length-matched random key and applying B scored **−12.895** and **8.33**. Both encodings could represent **432/437** letters. The genuine-code fake scored around the archival targets on 4-grams and beat both on dictionary hits. These scores measure language structure. They cannot authenticate a dispatch or establish the historical truth of its statements. [Complete scores, per-frame comparisons and fake text/figures](scores.json)

## Historical reading

No. 19 securely gives Vienna’s reply, the period spelling *Kawnitz*, a Russian-envoy phrase and *poseł francuski*. No. 23 securely gives Prussia, mediation, Russian peace proposals, the French envoy and a clause about Poland in the negotiations. I found no anachronism in those recoverable passages. The location and identity of the Russian envoy, the British/French mediation verb and the exact diplomatic claims remain uncertain. An actual Russo-Ottoman settlement in the winter of 1771–72 would be out of sequence. The text at most reports an expectation. In No. 23, s130 has the weakest dictionary coverage at **46.1% of decoded letters**, and its closing high figures remain unresolved. No. 19 also retains clusters of unknown high figures and gaps around the parties’ actions. [Historical findings and sources](history.md)
