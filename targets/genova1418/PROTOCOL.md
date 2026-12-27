# PROTOCOL genes-1585-1418 (written 25 Dec 2026, before any sign of either letter was copied or measured)
Model: genes-1580-1585/PROTOCOL.md; scripts: targets/sfondrato1582/scripts (cyphersolver).

## Pieces
A = AGS EST,LEG,1418,9 (PARES 3580770), 8 images. B = EST,LEG,1418,10 (PARES 3580775), 4 images. Both Genoa, 10 May 1585, Pedro de Mendoza to Philip II (PARES).

## Known beforehand
- Image 1 of each piece had been looked at in an earlier session with Cg.12 at hand (a few words read by eye in B, l. 2-4). The author of this protocol
  opened image 1 of both at full size, and all other images only as thumbnails 157 px wide, where no sign can be read.
- The thumbnails show cipher on A images 1-5 (image 5 about half a page) and B images 1-2 (image 2: about 6 lines, partly clear text). The rest: blank or address.

## Portions
- EXPLORATION: image 1 of A and of B. Used to fix the shape list and the notation rules, to choose the table, and to learn any extra sign.
- HELD OUT: A images 2, 3, 4, 5; B image 2. All their cipher lines, nothing left out.

## Tables (SHA-256), values unchanged
- T3 Cg.12: targets/sfondrati1583/key.tsv cff2ab9989e5ba41a961db90a58fd1ad43ef2762bffa2c21b52bca35d364d202
  + key_addendum_2026-12-01.tsv c0e78d4b6905af3ed5b1a412435ea4f3194324b6b9321815f20e222dc4b89cde, decoder targets/sfondrati1583/decrypt.py
- T1 Genoa 1577: targets/idiaquez1577/donjuan/key_frozen.json 529dd45a404925634a60352cf40b84e6badd753ebb67c2e88cc33b9c053ac9db
One table is chosen per letter on the exploration image alone (better score), then frozen.

## Copies: two passes, frozen
Pass 1 and pass 2: two copyists (models) per page, independent, given the image strips and a list of shapes; no key, no name, no language, no purpose.
Where they differ, a third blind copyist looks at the image and settles the sign (never by sense). The merged copy is hashed before the run and never changed after.

## One run on the held-out portion
Score = mean log-probability per letter of the mechanical decoding; order-4 letter model on Don Quijote (targets/esp318/lit/quijote.txt).
Controls, seed 20261225: C = consonant values permuted, V = vowel values and vowel marks permuted; 200 shuffled keys per family.
- **A: PASS if ALL hold**: at least 80 % of the signs have a value; score above the 200 C and the 200 V controls; z(C) >= 4; gap over the best V control >= 0.30.
- **B**: if fewer than 300 signs are held out (expected), the short-text rule applies: 2,000 shuffled keys per family, true key above all of them in both,
  at least 80 % of signs valued. Then "key confirmed on a short passage", never "read".
Anything else = fail, said as such. Rates are truncated, never rounded up. The figure for the published key UNCHANGED is the one that decides.
If extra signs are learned on the exploration images, they go into a separate frozen file; their effect on the held-out pages is given as a second,
descriptive line of the same run and decides nothing.

## Reading
Two readers of the sense, independent of each other. Every word: certain / probable {x} / restored [x] / not read ‹x›. Consensus = certain for both.
"Read" needs at least 95 % certain words; from 60 % "read in part"; below, "decoded, not read". Never "first" nor "unpublished".
If a decipherment of the time or a printed text is found: "already known in clear".

## Known gap
The hashes stay on this machine until the commit is pushed: no outside time stamp (convention of cyphersolver PR #1014 not met).
