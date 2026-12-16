# French newspaper review, 13 December 2026

Initially held 931 distinct OCR passages outside the calendar. See the subsequent decisions in [Numeric notices](numeric.md). They include 646 from the second proposed batch and 285 from the third. The initial prior-art checks missed easy readings. A failed automatic test also gives no assurance that a passage is unsolved.

## Evidence

* [9669, Le Journal](https://gallica.bnf.fr/ark:/12148/bpt6k76265853) reads “Suis toujours tout à vous et davantage” after shifting letters back one place and restoring the accent.
* [10228](https://gallica.bnf.fr/ark:/12148/bpt6k7619228p) opens “Mardi irait bien” and mentions “lundi matin” and “tendresses amoureuses” under the same shift.
* [9752](https://gallica.bnf.fr/ark:/12148/bpt6k7625302t) opens “Si mon envoi est perdu” after the shift. The second half is already French, so scoring only the complete passage misses the change.
* The Aimée notices 9748 and 9982 warrant separate review even with low scores. In the December notice, substituting aeipulnorstdmlcb for 234689abcdelpqyz gives “ensemble” for 3ad3pzq3 and “compromettre” for ybp6cbp3eec3. The February notice has 62c4d for “Paris”. The shared mapping may reflect OCR errors.

## Reproducing the screen

Use the [pinned PleIAs dataset](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204). Both TSVs use zero-based rows and SHA-256 of the UTF-8 complete_text field or specified Python slice before normalization. Original IDs are provenance only.

Lowercase each passage, decompose with Unicode NFD, discard non-ASCII characters, replace runs outside a–z with one space and strip. Apply the same normalization to each of the 70 issues in training.tsv. Count overlapping four-character strings within each issue, including spaces. Use the pooled frequencies.

For each passage test (sign × letter + offset) modulo 26 with a=0, signs +1 then −1 and offsets 0 through 25, skipping the identity. Retain spaces. For each consecutive window of 42 four-character strings, average the natural logarithms of one plus each frequency. For shorter passages use all available strings, with a minimum of 20. Record the best mean to two decimals, the zero-based start and the full transformed text. Zero denotes insufficient length.

Of 931 passages, 340 scored at least 5.00, including 243 with offset 25 and positive sign. These scores prioritize inspection. They do not establish complete solutions. Compare the facsimile, isolate the encoded span, check adjacent issues for recurring alphabets and review published readings before restoring individual cases.

See also [B.G.7](bg7.md) for the repeating shifts found in a further 22 held notices.

[Transpositions](transpositions.md) records three further series with a replay script and source checks.
