# Protocol, test 4: whole drafts of Wien 246 (written 26 December 2026, before any copy or calculation)

## Seen before writing
- Images 045 and 057 of Wien 246: copied, read and used to extend the key in the earlier commit. They are therefore not test material here.
- Images 042, 043, 044, 046, 047, 048, 053, 054, 055, 056, 058, 059, 060: not opened by this agent in full size. Small images of the volume had shown cipher on some of them, and image 053 is known to carry a date (12 November 1735) and the name of Count Törring.

## Key
`key.tsv` of commit 248906bff57, 285 entries, unchanged. No entry comes from the thirteen images above, only from 045, 057 and other volumes.

## Copies
Copy A by this agent, copy B by another agent without the key, copy A or any reading. Differences are looked at again on the image and listed. The test uses copy A as corrected after that comparison and before any decoding by program; the corrected copy is hashed before the test.

## Test 4 (once)
- Text: clear words and decoded numbers of the thirteen new images together, in page order. A number without value cuts the text; numbers of the second code, in the writer's brackets, are excluded. An image without cipher, or with words written above the numbers, or in another code, is left out and this is said.
- Score: log-likelihood per letter, order 5, same French corpus and same method as test 2. Only runs that contain at least one number and four letters count.
- Controls: 2,000 keys with the values shuffled inside each grade, as in test 2.
- Passed if rank 1 and z >= 3. Also reported, not decisive: grades A and B alone; each image alone (200 controls).
- If words stand above numbers on a new image, they are instead compared with the key: exact places over places, against 5,000 shuffled keys; passed at 0.70 and best control + 0.30.
- A pass says the key holds for these pages, not that they are read.

## Values added after test 4
New values found from the sense and the alphabetical order get grade C or D, are listed in `additions-4.tsv`, and are tried once on the older copies of Wien 215, 226, 227 as in test 3 (only the added values shuffled, 2,000 controls; passed at rank 1 to 20 and z >= 3). If too few places exist (fewer than 20), the result is reported as not decisive.

## Classes
Cipher words: sure (every number grade A or B, and the sense holds), probable (a grade C value is needed), weak or supplied (grade D, correction or supply), open. The share read is strict: sure words only; the share with probable words is given beside it. "Read in part" below 95 % of words read as sense; "decoded, not read" where the decoded text makes no sense. A letter is called whole only if its start and its end are seen.
