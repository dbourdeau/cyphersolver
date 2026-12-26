# The same code in G. C. van Spaen's Dutch dispatches from Vienna, 1804 (Nationaal Archief, 2.01.08 inv. 245)

Status: in progress. The code is identified; the four pages are **decoded, not read**. Made by Claude Opus 5.6 agents for Brice Dudout, 26 December 2026; no person has checked it.

**Update, same day: `full/NOTES.md`.** From images of 5,000 pixels, four whole or nearly whole dispatches (N° 8, 32, 40, 54) were copied again with their clear copies, and the 57 candidates below were tested: passed, 25 of 33 occurrences in place. Fourteen of the 57 codes were misread here and should not be used. Where the two notes differ, `full/` is right.

**Result.** The marked numbers in Van Spaen's Dutch dispatches of February to August 1804 are Van Haeften's code of 1796-1798, whose table is in this folder.
On the one page that lies beside its clear copy, 77 of the 82 groups with a sure value in table v5 fall at their place in the clear text; the best of 200 permuted tables has 25.
The later use of the code at Vienna, in 1808-1809, was already established (`../NOTES.md`, from the values of Team CIARA). This puts 1804 between the two.

## Pages

https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/245

| view | content | groups | not settled | sure value in v5 |
|---|---|---:|---:|---:|
| 0432 left, lines 1 to 13 (second group) | N° 8, 18 February 1804, beside its clear copy | 152 | 4 | 82 |
| 0432 left, from there to the catchword | same letter, past the end of the clear page seen | 47 | 0 | 33 |
| 0096 right | end of a dispatch, signed, date not seen | 58 | 6 | 24 |
| 0236 right | N° 40, 4 August 1804, first page | 115 | 33 | 43 |
| 0292 right | N° 32, 9 June 1804, whole (one page, signed) | 113 | 25 | 56 |

**The cipher on 0432 left belongs to the clear copy on 0432 right.** The first page of the clear copy, headed "Van den Minister Van Spaen", N° 8, begins with a report that Bonaparte had proposed an alliance to the court of Berlin.
The cipher page starts at its 376th letter of 895, "is de Pruissische legatie alhier in de vaste verbeelding", and runs past its last word, "aanleiding".

**Not seen.** Only every 28th view of the volume was at hand, at 900 pixels for a double page. The first cipher page of N° 8 and the rest of its clear copy are not here. The views next to 0096, 0236 and 0292 were not opened, so clear copies of those letters may well exist. The text past "aanleiding" is probably in clear on the next page of the copy.

## Tests

`PROTOCOL.md` was hashed on our machine before the transcription (SHA-256 `6485cc26…`, no third-party time stamp), and the groups and the clear text before the only run. The marks were matched beforehand, from the comparison with 1808:
v = no mark, cross = `-`, ring = `"`, double cross = `+`, two dots = `°`.

| test | result | best of 1,000 permuted tables | best of the other ways to match the marks | outcome |
|---|---:|---:|---:|---|
| 1. page 0432: neighbouring pairs of sure values found letter for letter in the clear copy | 31 | 4 | 18 (of 119) | **passed** |
| 2. pages 0096, 0236, 0292: letter model across the joins of sure values | -2.650 | -2.639 | -2.449 (of 27 with 20 joins or more) | **not passed** |

Test 2 rests on 54 joins; the permuted tables have a mean of -3.186. It does not prove the code on the three pages without clear text. They come from the same envoy and the same year, and the output of N° 32 has runs of plain Dutch
(*waarschijnlijk … en grond dat de … keizer der fransch-en*; *deze keizer te laaten*), but that was seen after the test and is an impression, not a measure.

The figure of 77 of 82 was computed after test 1, with the aligner of this folder (`../validation/src/pairs-2312/hae.py`). Of the five misses, one looks like a figure misread by both copyists: `212o` stands where the clear has *laaten*, which is the value of `218"`. It is left as copied.

## Candidate values

`values_1804.tsv`: 57 values proposed from page 0432 by the fixed rule of `hae.py`, none changed by hand. 34 are for codes absent from table v5 (5 "sure" by the rule), 23 for codes that were only probable (10 now "sure").
They come from one page and are **untested**. `../key.tsv` is unchanged.
Some cuts are plainly off by a letter or a word, such as `657+` *hofen* (two places that do not agree) or `911°` *deernst*. Compared with the 1808 values of Team CIARA (pull request #4100), `363-` *graaf* is the same, and `871-` differs (*rz* here, *in* there).

## Copies

- Cipher: two agents, each alone, without table or clear text: 485 groups, 104 differ. 36 were settled on the image before any decoding; 68 are left as `?`. Pages 0236 and 0292 are faint, and agreement of two readers of the same small image is weak evidence for a figure.
- Clear copy: two agents, each alone. They differ in two words (*regt* / *rigt*, *wysen* / *wyzen*). The name *Blanche*, *vertrek*, *zich vry* and *ernstige* are partly read from the sense.
- Images fetched by our agent from the archive's public image service on 26 December 2026. No image is included. The rights statement of these scans was not checked.

## Next step

Larger images of the four pages and their neighbours, above all the rest of the clear copy of N° 8, on which the 57 candidates and the last 47 groups can be tested.

## Files

`groups.txt` (settled groups), `copy_a.txt`, `copy_b.txt`, `clear_0432_a.txt`, `clear_0432_b.txt`, `decoded.txt` (literal output, nothing supplied), `alignment.tsv`, `values_1804.tsv`, `result_tests.txt`, `result_alignment.txt`.
`python3 test.py` replays the two tests; `python3 align.py` the alignment (needs numpy, about a minute). Both scripts are those that were run, with only the paths changed.
