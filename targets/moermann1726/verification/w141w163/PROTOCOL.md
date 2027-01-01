# Protocol: BayHStA, Gesandtschaft Wien 141 (views 032-052) and Wien 163 (views 007, 095-099)
Written on 31 December 2026, before any image of the two volumes was opened for this work.

Known before: catalogue entries 12903 and 12905. On 31 December 2026 dbourdeau tried the key of `moermann1726` on Wien 141 view 49 (97 of 99 groups have a value; phrases quoted: "disposer de la prevote d'Etting", "le cardinal Spinola") and on Wien 163 view 97 (58 of 58; "französischer Pottschafter", "Saint-Saphorin", "zwelften articel"), and compared the words above the numbers on Wien 163 view 7 (51 of 54). These three pages are not fresh and give no test.

## Keys, frozen
- Wien 141: base = `moermann1720b/key.tsv` as deposited, the key nearest in date (its letters of March 1720). Wien 163: base = `moermann1726/key.tsv` as deposited.
- Values of the sister keys are listed apart, with source and grade (`key-141-added.tsv`, `key-163-added.tsv`). Rule for two values: the better grade; if equal, the base.
- For the test, grade D is left out.

## Copies
Two copies of each page, number by number, from enlarged strips. One agent makes both; the second is made without looking back at the first and in the other order of pages. The agent knows the key folder, so the copies are not blind; the text says so. Differences are settled on the image and listed.

## Test, once
Programs of `moermann1726/verification/tools` unchanged. Numbers common to both copies; score at the joins of two neighbouring numbers with a value; 200 shuffled keys and 200 shuffled among equal length, seed 1. Pass: above all 400. French letter model for Wien 141; the German model is given beside it, not decisive.
- Test 1, decisive: all pages of Wien 141 with cipher except view 49, base key without grade D; at least 100 joins.
- Test 2: the same pages, base with added values, without grade D.
- Each piece of Wien 141 alone, if it has 40 joins (view 49 left out), same key as test 1.
- Wien 163 view 97: not fresh; score given only for completeness, not as a test.

## Count
Cipher word by cipher word. Sure: every number has a value of grade A, B or C, in a published key, or written above it in Wien 163 view 7. Probable: one value of grade D, or a sense not settled. Supplied: letters not given by the numbers. Open: no value. Only sure words count as read. A value that comes from the context of these pages is grade D. A number for a person without an attested value stays open.
The French words of the code (468 = der / le, 1121 = von / de) are kept as the key has them; a number read as the French word is counted as sure where a French gloss or a published French reading has it.
Words above the numbers on view 7 are copied without looking at the key.
