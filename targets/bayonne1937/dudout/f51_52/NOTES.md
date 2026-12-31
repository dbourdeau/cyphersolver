# AHE 0001/027942 f. 51 / f. 52: the key of 26 January 1937 also fits the radiogram of 12 January

**What this is.** A test of a known key on a second pair. The clear is in the archive's file (f. 51), so nothing here is a new reading. What is added: the transposition key rebuilt from f. 111-112 (26 January 1937) was tried unchanged on f. 52 (12 January 1937), and it fits.

Archivo Histórico de Euskadi (AHE), 0001/027942 (Badator 3431673). f. 52 is the enciphered radiogram no. 62 from Bayonne, 12 January, 17.30, "Para Jefe", signed Nicolás: 12 groups of 10 letters and one of 6, 126 letters. f. 51 is its clear on a radiogram form with a "received" stamp of the same day, also 126 letters without spaces. f. 111-112 went the other way, "Para Nicolás".

## The key

Single columnar transposition, 7 columns, here 18 full rows with no padding. Write the clear in rows of 7 and read down the columns in the order **5 7 1 3 2 6 4** ([key.tsv](key.tsv)). STOP is written as letters and counted. The keyword, if there was one, is not known.

`python3 apply_key.py undo FILE` deciphers a typed copy of the groups; `check` repeats the main test on typed copies of both sheets.

## Tests

The protocol was hashed (SHA-256, on our machine only, not posted beforehand) before anyone opened f. 51 or f. 52.

| Test | Result |
|---|---|
| **Main test, set beforehand:** the key of f. 112 unchanged, place by place; pass mark 0.85 and 0.30 above the best control | **met**: 124 of 126 (0.984); best of 200 shuffled ciphertexts 18 (0.143) |
| Set beforehand: the same with free alignment (longest common subsequence); pass mark 0.85 and 0.25 above the best control | met: 124 of 126; best of 200 shuffled ciphertexts 57 (0.452) |
| Set beforehand, no pass mark: rank of this order among all 5,040 orders of 7 columns, free alignment | rank 1; the next has 108 |
| Exploratory: search of widths 2-40, three kinds of transposition, best column matches | width 7, 124 of 126; next width 79; best of 200 shuffled ciphertexts 84 |

SHA-256 of the protocol: `e14efcbe73bdcad479a946d40c90348bf02f06670012201bac5d49b703e9331e`; of the frozen ciphertext copy: `9d38932270c44257a06f8b64e0da6242c3a77a2da870df2f67b0e6ffb9fa1749`.

Two departures from the protocol. The session that ran the test had the copies of f. 52 in front of it before the clear was frozen; both copies of the clear were already written and agree, and nothing was chosen. The planned arbiter was not called, because the two copies had no letter in dispute on either sheet.

## The pencil marks on f. 52

Fact: six pencil bars cut the 126 letters into seven strips of 18, and a pencil figure stands over the start of each strip. Both blind copyists read the figures as 5, 7, 1, 3, 2, 6, 4, the key itself. They were less sure of the 5 (or 3) and the first 7 (or 4); as 3 and 4 stand elsewhere, a complete numbering leaves only 5 and 7. The copyists did not know the key.

Fact: faint figures under the text include "126" and "7". Hypothesis: they are the division 126 : 7 = 18, made to find the length of a column.

Analysis: the marks look like the working of whoever deciphered the sheet in 1937. They support the key without using the clear of f. 51.

## The two letters that differ

[differences.tsv](differences.tsv): *u* for *n* in group 2, *j* for *t* in group 5. Both copyists read them so, and a further look at an enlargement, made after the test, gives the same. They are therefore probably on the sheet itself, put right in the clear. How they arose is not known.

## What follows, and what does not

- The same column order was in use on 12 and on 26 January 1937, in both directions between Bayonne and Bilbao. That it was used on every day between, or before and after, is a hypothesis.
- No other transposed piece was tried.

## Beside this pair: 0001/027940 f. 29

Descriptive only; there is no clear for its groups. The sheet reports a telegram received on 1 February 1937: 22 five-figure groups (21 different; 68504 comes twice), five strings of letters, and one sentence in clear. Two blind copies agree on every group.

- The *Clave Bayon* does not fit: cut into pairs from the first or the second figure, 9 of the 54-55 pairs have no value in the published table, and the rest gives no Spanish.
- 21 of the 22 groups are entries already listed in the key of [lizaso1937](../../../lizaso1937/NOTES.md), the dictionary code of the London delegation (all but 76415). Random five-figure groups give at most 2 of 22 in 200 draws; the same page numbers with a random entry from 1 to 40 give at most 11. This comparison was added after the copy was made.
- So the sheet is probably in that dictionary code. The strings of letters are not explained, and no reading is offered here.

## Prior work

- Craig Vander Galien, [bayonne1937](../../NOTES.md) (PR #5426): he read f. 50, looked at the neighbouring sheets and listed f. 51-52 as a transposition of 12 January; he did not treat it. The printed lists of the dictionary code in issue #5428 are also his find.
- The key was rebuilt from f. 111-112 in a separate contribution of ours (`targets/bayonne1937/dudout/f111_112/`), which may not be merged yet.
- Mikel García Larragan published the *Clave Bayon* (post CDXXXVI, 18 November 2026), another system.
- No network was used here, so his blog was not searched again for f. 51-52. An earlier publication of this key is possible.

## Texts and images

The archive allows its images for private use only. No image is included. The full clear and the full ciphertext are left out, as are the groups of f. 29. They can be read in the archive's viewer. Our images were screen captures of that viewer, in which the edges of the sheets are cut.

## Who read it

Claude models: two blind copies of each sheet, by copyists who saw one sheet only. They agree on all 126 letters of f. 52 and on the body of f. 51. No person has checked the copies or the figures.
