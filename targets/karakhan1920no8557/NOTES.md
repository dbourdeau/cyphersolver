# Karakhan’s SALAMBO dispatch 8557 to Kopp

Status: in progress

The clear wrapper sends dispatch 8557 from Lev Karakhan in Moscow to Viktor Kopp at Lützowufer 1, Berlin, on 12 November 1920. The projected inner address is from Dzerzhinsky to Brodovsky. The inner text appears to agree to work with Kopp and propose winding up the work at Tsentrokrest (Centrocrest), the Central Committee of the Russian Red Cross Society. A new paragraph appears to ask for a relay to Broński in Vienna about helping Varga’s wife travel to Russia. The first destination, the receipt formula and several name spellings remain uncertain. [Article](WRITEUP.md) · [Literal projection](decryption.txt) · [Russian](reading-ru.md) · [English](translation.md)

## Witness

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, f. 810, PDF p. 110. The SALAMBO heading appears with radio no. 335, whose strokes are partly doubtful. The opening spells out 55283 and the signed close repeats it as digits. The suffix 283 equals the number of body slots. The close gives 12 November 1920, 8557 and `karahan`. The Polish receiving form is dated 13 November. Its time and blue docket remain partly doubtful. The body starts with `DVHOP KVEES`, ends with `VRIOO SIPFL VPTNE OGC` and has no indicated continuation. The final group has three letters. [Facsimile](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=110) · [Wrapper](evidence/WRAPPER.md) · [Header ledger](evidence/headers.tsv) · [Source record](sources.tsv)

## Transcription doubts

- Both passes preserve 283 slots in 57 groups on nine lines. They agree at 260 of 270 mutually legible slots. There are ten conflicting letters, nine shared masks, one mask only on the fitted tape and three only on the cold tape. Forty-four groups are identical. A stray or cancelled mark between the last groups of line three stays outside the grid. [Fitted groups](evidence/groups.tsv) · [Cold groups](evidence/8557.groups.tsv) · [Cold ink notes](evidence/INK_NOTES.tsv)
- Six cold R readings differ from fitted Z. On the first and final surname or destination spans, this yields `BRODOVSKOMW` and `ROSSIW` beside fitted `BZODOVSKOMW` and `ZOSSIW`. Reinspection favors a more angular form on several disputed letters. The order is identical in both runs, and editorial plausibility alone leaves neither glyph settled. [All variants and masks](evidence/comparison.tsv) · [Reinspection](evidence/postfreeze-ink.tsv)
- The cold tape also gives `SDEBAET`, `ABRAC` and `PRIERD` where the fitted tape has `SDELAET`, `ABZAC` and `PRIEZD`. The shared `BRONSCG?U` is damaged, and both Dzerzhinsky occurrences require repairs. The pair of readings and the mask preserve the actual evidence on each slot. [Name spans](evidence/name_spans.tsv) · [Cold projection](evidence/8557.cold.projection.txt) · [Letter repairs](evidence/letter-repairs.frozen.tsv)

## Recovery and count

The candidate order deinterleaves the unchanged fitted tape into 19 ragged columns. All 283 slots invert exactly. The whole-input search tried widths 12–35 and scored the width-19 result at 0.618562066 per slot. The highest of 39 shuffled refits at width 19 scored 0.100742431. This comparison conditions on the width selected from the same telegram. The cold transcription uses the same archival witness and the same order. [Recovery and offline refit](RECOVERY.md)

The fitted projection has 39 non-service editorial spans. Twelve are exact, 22 require conjectural text, and five remain unresolved. The 20 service and separator spans are accounted for separately. This count uses the fitted projection only. The cold variants, historical corroboration and English rendering add no exact spans. The dossier records the text as `decoded, not read` pending repository reading review. The key credit covers the provisional order for this dispatch. [Count ledger](evidence/token-ledger.tsv) · [Frozen spans](evidence/spans.frozen.tsv) · [Frozen bilingual reading](evidence/READING.frozen.md)

## Remaining gaps

- The receipt formula suggests an item of the fourth received on the eleventh. `SNVP` and `ST` leave its type and syntax open. The month and the object of `Передайте` remain unidentified. `R?CU` leaves the first destination unresolved. The closing travel request is clearer, but the spelling and exact route remain uncertain.
- No exact sender’s or recipient’s clear copy surfaced in the checked record. The archives list 1920 Brodovsky correspondence in RGASPI fond 76. That is the most specific lead for an independent parallel. [Historical comparison](PRIOR_ART.md)
- Reuse on a separate dispatch remains open. The apparent prefix comparison with catalogue 6720 used a superseded indicator. The opening and closing ink of that wire agree on 05903. [Related wire](PRIOR_ART.md)

## Attribution

Polish radio intercept staff made the surviving copy. Daniel Bourdeau’s catalogue identifies the document and the related traffic. Andrew Beling directed the investigation with AI agents. GPT-6.3 Astra (high) coordinated the run and recovered the candidate order from ciphertext. GPT-6.2 Sol (high) froze or checked the image transcriptions, performed the fixed-rank check, and produced the marked bilingual reading and its historical comparison. The score builds on tttzqw’s Stomoniakov corpus and transliteration work with Gemini 4 Carbon and on the credited earlier radiogram readings in the hashed input folders. [Catalogue 6861](https://cyphersolver.com/solve/6861.html) · [Stomoniakov study](https://cyphersolver.com/stomoniakov1921.html) · [Training inputs](recovery/source-hashes.txt)

## Later control

A later check repeated the full search at all 24 widths with 39 shuffles per width. The best shuffled score rose to 0.589175 at width 35, compared with 0.618562 for the observed width-19 reading. The trial seeds depend on width, so this comparison uses 936 shuffled fits and does not assign a probability to the reading. The expanded run includes the earlier trials. [Rebuild and results](RECOVERY.md#expanded-width-comparison)

## Reading and source caveats

The [frozen English rendering](translation.md) gives one direction to the clause about a trip. The damaged words also permit the opposite sense. The proposed end of the committee work could make a trip unnecessary, or the trip itself could make the work unnecessary. The destination is conjectural. The two alternatives remain open.

The [training inputs](recovery/source-hashes.txt) include Craig Vander Galien’s editions of SALAMBO 6208, 6644 and 6645 in the Kopp collection, alongside the other credited research texts. This is a language-model contribution. None supplies clear text for 8557.

The test on the unmodified 843-position copy of Kopp 796 scored −0.779633408 against the highest shuffled orders at −0.576581470 and the highest masked-letter shuffle at −0.513830891, with 999 trials of each kind. Its corrected service group is 05903. These results cannot establish reuse of the 8557 key.
