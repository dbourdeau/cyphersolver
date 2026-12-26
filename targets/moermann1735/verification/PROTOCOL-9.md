# Protocol, tests 6 to 8: drafts of January 1736, Wien 253 (written 26 December 2026, before any copy or calculation)

## Seen before writing
- Image 081: copied, read and used in the first commit. Not test material.
- Images 069 to 076, 078 to 101 and 121 to 149: seen once, 660 pixels wide, to find where the letters begin and end and which pages have words above the numbers. A few numbers and words could be read at that size. No value was looked up.

## Texts chosen, for their content and for the words above the numbers
- Letter 5: "Continuation" of the postscript of 7 January, dated 11 January 1736, images 069 right to 073 left. Image 071 right has words above the numbers. Image 074 is a second photograph of 073.
- Letter 6: postscript dated 18 January 1736 (day to be checked on the image), images 078 right to 084 left. Images 082 right, 083 left, 083 right and 084 left have words above the numbers. Image 081 comes from the first commit.
- Letter 7: postscript of 21 January 1736, images 084 right to 086 right.
- Letter 8: second postscript of 21 January 1736, images 087 right to 088 right.

## Key
`key.tsv` of commit c24f0cad17f, 402 entries, unchanged. The entries whose source names Wien 253 come from image 081 only.

## Copies
Copy A by this agent, copy B by another agent without the key, copy A or any reading. Differences are looked at again on the image and listed. The tests use copy A as corrected after that comparison, hashed before any decoding by program.

## Test 6 (once): key against the words of the time
- Pairs number / word written above it, on 071 right, 082 right, 083 left, 083 right and 084 left. A word that runs over several numbers is split only where the writer splits it. Cancelled numbers, numbers of the second code, and places where the word cannot be read are left out and counted.
- Exact places over places whose number is in the key; spelling normalised as in test 1 (accents out, i/j/y and u/v/w one letter). Strokes under the first or last figure are applied as in test 4; a value and a word that differ only by what the strokes drop count as wrong unless the key has the form with strokes.
- 5,000 keys with the values shuffled inside each grade. Passed at 0.70 and best control + 0.30.
- Also reported: grades A and B alone, grade C alone, grade C and D of this folder's own additions being those most in need of a test.

## Test 7 (once): key on the pages without words
- Letters 5 to 8 without the pages above and without 081; same score and controls as test 4 (order 5, same French corpus, 2,000 shuffled keys). Passed if rank 1 and z >= 3. Also reported, not decisive: grades A and B alone; each image alone (200 controls).

## Test 8 (once): words of these pages used elsewhere
- Values taken from the words above the numbers (new numbers only, or numbers whose value they change), put in the key and tried on the pages without words of letters 5 to 8 and on the letters of Wien 246: only these values shuffled, 2,000 controls. Passed at rank 1 to 20 and z >= 3; under 20 places it is reported as not decisive.

## Classes
As in protocol 4. A word above the number gives grade A. New values from the sense and the order get grade C or D. Words that stand on the pages with words of the time are not counted in the share read. "Read in part" below 95 % of words read as sense.
