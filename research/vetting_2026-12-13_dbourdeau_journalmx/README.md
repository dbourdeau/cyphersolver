# Le Journal, 27 November 1901 · M.X.

Restore 10577 as a low-confidence class C entry. Probable private number code after the abbreviation for a missed rendezvous. The OCR gives 16, 14, 27, 18, 1, 15, 16, 5 between French clauses. No plaintext is supplied. The leading initial and the 27 need a facsimile check. The uninterrupted comma-separated list has seven different values. The first recurs at position seven. Its position within a personal message and its length support a coded insertion. No unit, amount or calendar label accompanies this sequence. Neither the alphabet nor the purpose is established.

## Source and boundaries

[Issue](https://gallica.bnf.fr/ark:/12148/bpt6k76242648) in the [pinned newspaper corpus](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204). Use zero-based gallica_presse_140.parquet row 2649, complete_text[313039:313136], SHA-256 2a8b07ba8209d5915624be1f96befb9d237d254563267cff341ec924c2022cd3. The previous notice ends A. J. and the next begins L.N.22. The line after the numbers continues the sentence about arrival. Only the machine transcription was available for inspection.

## Related notices

Searched 442 extracted column windows in 301 issues from July 1901 through April 1902 by variants of M.X. and the opening numbers. No second occurrence of the exact run located. Notices headed A. M. X. on 20 November and 7 December give meeting details in ordinary French. The similar headings suggest a correspondence but establish neither identity nor a key. The comparisons below use gallica_presse_200.parquet and SHA-256 of the UTF-8 slices before normalization.

* [20 November](https://gallica.bnf.fr/ark:/12148/bpt6k76242574), row 1677, complete_text[308853:308943]. Mentions 10 January. Hash 7d92edbbac285ecd05d80444d47fc42ece150241ff1c77bfa36cac5abafac8a4.
* [7 December](https://gallica.bnf.fr/ark:/12148/bpt6k7624274n), row 4719, complete_text[332522:332573]. Mentions a train and 11 January. Hash a91becdb9bdb93505213359d8ae6c739ebae98ab33b7882b051f0fd5edc656e9.

## Number alphabets

Map n to (a × n + b) modulo the alphabet length, indexing from zero. Test every invertible slope with every offset. This includes ordinary and reversed shifts. Rank by the sum over the five overlapping four-letter windows of ln(0.1 + training count) from the [French screen](../audit_2026-12-13_french_shifts/training.tsv), stripping accents and nonletters per text.

| Alphabet | Trials | Highest scoring a, b | Output |
|---|---:|---|---|
| A–Z | 312 | 3, 1 | xredeuxq |
| omit W | 500 | 7, 13 | alcousay |
| omit J and W | 192 | 5, 23 | hxpsecha |

The embedded word deux in the top A–Z output is insufficient evidence of a reading. The model wraps 27, which could instead represent an extra character, an index or an OCR error.
