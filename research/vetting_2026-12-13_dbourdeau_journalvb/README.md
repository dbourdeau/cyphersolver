# Le Journal, 25 November 1899, V. B.

Restore 10580 from the French review after a separate number-alphabet screen. Count one message. The source is a machine transcription. No claim of a verified facsimile or a unique solution.

[Issue](https://gallica.bnf.fr/ark:/12148/bpt6k7622690h) in the [pinned newspaper corpus](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204). Zero-based gallica_presse_25.parquet row 5388, complete_text[262963:263374], SHA-256 of the UTF-8 excerpt ae5cd97c39b2c0e0797a4bcbd30e0a1aceba74df603b16b20ce33d998745cbd8.

The November 25 notice alternates ordinary French with numerical runs. The writer asks who wrote, requests secrecy and signs V. B. The opening initials are uncertain in OCR. The sequence 8 3 8 20 8 follows the question about the writer. The next run has 12 at positions 4, 6 and 9. The signature recurs in clear.

## Comparison

Searched 61 extracted column windows in 44 distinct issues with identifiers starting bpt6k7622 from September 1899 through January 1900 for initials and numerical runs. Coverage is incomplete. [8 November](https://gallica.bnf.fr/ark:/12148/bpt6k76226730) has an opening rendered SO. R. and closes Amitiés. V. B. Compare gallica_presse_116.parquet row 4978, complete_text[161770:161919], SHA-256 e41669fcd295d30a12fed646a8d7653d70609acc59e88a5f36606270ea1286dc. The November 8 notice signed V. B. also mentions letters but supplies no numerical key. The common initials are insufficient to identify the writer.

## Tests

Take the twelve numeric runs separately, treating punctuation and spaces between numbers as separators. For each alphabet below, map number m to index (a × m + b) modulo alphabet length, starting at zero. Exhaust all invertible slopes and all offsets. Rank by mean natural log of 0.1 plus the count of each four-letter window inside the runs. Use the 70 training slices from [the earlier screen](../audit_2026-12-13_french_shifts/training.tsv), stripping accents and nonletters before counting per text.

| Alphabet | Trials | Best a, b | First three runs |
|---|---:|---|---|
| A–Z | 312 | 21, 2 | drem ztydna zojne |
| omit J | 500 | 17, 15 | agly cksarn cbtrl |
| omit J and W | 192 | 5, 12 | ohpn uztodv uekdp |

Also fitted arbitrary permutations of A–Z by annealing with seeds 19, 73 and 42, each with 80 restarts of 15,000 swaps. Scored within runs, concatenated and with the OCR letter context through demand. Isolated French words occurred but failed to give a consistent reading across runs. Neither the corpus search nor a failed fit rules out a private key.
