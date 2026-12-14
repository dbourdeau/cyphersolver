# Shared substitutions in 27 newspaper notices

Hold all 27 outside the open count. The [readings](substitutions.tsv) give mechanical output from the original [review slices](review.tsv), including the headings. The identifiers refer to that review. The words recovered across issues show why a failed ordinary shift test was insufficient. Several individual lines remain uncertain.

## Reproduction

Check the SHA-256 of each UTF-8 source slice against review.tsv. Lowercase it, decompose accents with Unicode NFD, and retain ASCII letters a through z. Replace each letter by the corresponding letter of the key column in alphabetic order. No spelling corrections or inferred word breaks enter the output.

## La Dépêche tunisienne

An affine search grouped nine notices under the approximate map 5x + 4 modulo 26, with A equal to zero. Adjusting the last letters of the alphabet gave a better common substitution. In 10471 the result includes PRIVE DE TOI and ME LAISSER. In 10477 it gives MA PENSEE QUITTE PAS BELLE. In 10511 it gives PAS CESSE PENSER A TOI. These are partial readings. Assignments for rare letters remain uncertain.

## A. Z. 53

Omit W and move each letter nine positions backward around the resulting 25-letter alphabet. Leave any W in the OCR unchanged. The sequence MILLION BONS BAISERS appears in 9728 and COMMENT VAS TU in 10143. The result for 10217 includes POUR LETTRE ECRIS PLUS BUREAU. Attribution of badly damaged lines such as 10572 rests in part on the repeated heading.
