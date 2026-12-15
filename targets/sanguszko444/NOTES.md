# Sanguszko to Sanguszkowa, catalogue 444

Status: in progress (73 of 99 cipher groups read as sense, 73.7%).

A 23-value substitution table reconstructed from the facing pencil decipherment of R7532 reads a substantial part of R7533 unchanged. Two independently transcribed versions give the same twelve consecutive groups in the request near the end. They ask when Sanguszko should come to Warsaw. Years, several names, and parts of both passages remain open.

## Documents and credits

Both letters are in the National Archives in Kraków (Archiwum Narodowe w Krakowie), Archiwum Sanguszków, teka 408/17. DECODE attributes them to Józef Paulin Sanguszko writing to his mother, Barbara Sanguszkowa (née Dunin). R7532 has no date on the inspected leaves. R7533 reads “13 Juli” on f. 307, without a year. The catalogue's 1765 is an index value for c. 1760–1781. The itinerary and the political news suggest [13 July 1764](DATE.md). The year is inferred. [Catalogue 444](https://cyphersolver.com/solve/444.html).

- R7532. F. 247 begins in Polish clear text. The end of the left page on the f. 249 spread has eight cipher lines. The right page has a French valediction and seven pale pencil lines. These are a partial earlier decipherment by an unidentified reader of unknown date. Brice Dudout identified the pencil witness on 29 October 2026 and noted that R7533 uses the same system. [DECODE R7532](https://de-crypt.org/decrypt-web/RecordsView/7532).
- R7533. The cipher is on f. 309 and has 15 lines in three paragraphs. No decipherment was seen on that leaf. Brice Dudout recorded the same observation. The public record search located no previous plaintext for these lines. R7523, covered by pull request 1965, is a separate sign cipher with its own earlier decipherment. [DECODE R7533](https://de-crypt.org/decrypt-web/RecordsView/7533) · [Dudout’s October notes](../../research/dudout_2026-10-29/CORRECTIONS-FOR-DANIEL-2026-10-29.txt) · [R7523](https://github.com/dbourdeau/cyphersolver/pull/1965).

Andrew Beling directed this work. One Sol agent performed the first image transcription, key reconstruction, and replay on 12 December 2026. A second Sol agent independently transcribed both cipher blocks and the visible annotation before opening the first reader’s work, and reran both versions twice. The archive supplied the images via the DECODE records. The package links the restricted record images.

## Cipher and reading

Letters and one- or two-digit numbers are separated by dots. Longer slashes divide the word groups. Some groups carry joined words. R7515's separate archive key fails as written on the R7532 opening. The table in [key.tsv](key.tsv) instead comes from matching R7532's cipher with the facing pencil. The original 23 values are unchanged in the working and blind replays.

R7532's pencil says he wants to be in Warsaw two weeks before the Sejm and asks how to join with honour. The second letter’s request includes these twelve consecutive groups, reproduced independently by both transcriptions.

> ze wraz zdomem przystac chcesz kiedy przyiechac mam do warszawey oznaymiec proszę

“[That] you want to join together with the household. Please let me know when I should come to Warsaw.”

[The R7532 reading](reading_R7532.txt) retains the cipher spelling, with 21 sure groups of 31. [The R7533 reading](reading_R7533.txt) has 52 sure groups of 68. The total is 73 of 99 slash-delimited cipher groups (73.7%). A hash mark records a hole. Every group without that mark reproduces the unchanged table exactly. Separate English translations retain holes. Coverage of signs with assigned values is much higher than the share of groups read as sense.

## Checks and reproduction

- First transcript. The frozen key maps 208/208 signs on R7532 and 365/370 on R7533. The R7533 mean four-gram log score is −4.467214, ahead of all 999 permutations (best −5.921666, rank 1/1000).
- Independent transcript. It aligns on 205/208 R7532 signs and 368/370 R7533 signs. The unchanged table maps 208/208 and 364/369 signs. R7533 scores −4.493517 (best shuffled −5.925921, rank 1/1000). Both runs produce the same opening of the Warsaw request quoted above.
- These are local cross-letter replays. The first agent saw the R7533 page layout and group overlap before fixing the key on R7532. The first and blind hashes preserve the recorded inputs. No external registration or timestamp supports the order.
- Run `python3 -I replay.py` to reproduce the working text and count sure groups. To reproduce the scored runs, add `--version first --corpus /path/to/corpus` and `--version blind --corpus /path/to/corpus` on separate runs. The optional score reads the eight byte-checked Project Gutenberg UTF-8 files listed in [the corpus manifest](evidence/corpus.sha256). Their editions are Gutenberg IDs 6000, 8119, 15201, 17473, 27062, 27081, 27178 and 27208. Exact texts may be fetched with the documented Gutenberg source URL form `https://www.gutenberg.org/cache/epub/<id>/pg<id>.txt`. The script checks each hash before scoring.

## Remaining gaps

- R7532. Several places in the pale pencil and the middle and end of the underlying passage remain uncertain. Literal replay produces apparent copying slips. The pencil reader's name and date are unknown.
- R7533. The key has no values for the opening d-shaped sign and four occurrences of 14. Context suggests 14 = ł, which remains outside the frozen key. The place written `wlumowli` might be Lubowla, and `o?ykę` might mean Ołyka. They remain holes. The year needs documentary confirmation. The middle narrative and the last phrase remain open.
- The Stasiewicz study was not inspected. Earlier catalogue searches did not identify it as an edition of these letters.

The 12 December all-state GitHub search found no issue or pull request for either record or the shelfmark. The Sanguszko and catalogue searches returned the separate R7523 and R7516 work. The upstream target tree and full claims thread had no reservation or matching target.

## Transcription doubts

- R7532 cipher line 2. The second reader saw a descending stroke like p where the first read r. The image and pencil support `warszawie`, with p. Cipher line 4's faint third sign of `36 4 6 k` is kept as 6, matching the first reading and the pencil reference to honour. On line 7, the heavily overwritten sign after `18 b` remains a hole.
- R7533 cipher lines 3–4. At the cut edge the working transcription follows the blind reader's f with no certain divider, continued `g b` on the next line. The frozen first reading has 8 and a separator. This affects `dniami` versus `dnie mi`. It is a hole in the reading. Line 12 omits an extra 36 from the first transcription: the scan shows `69 h 88 r g`. The table therefore gives the partial spelling `utrymywa?a`.
- The blind file uses its first-listed alternatives for replay, while its annotation records both alternatives and damaged signs. The working transcription differs from the blind one by the tentative line-4 R7532 6. Both initial transcriptions and their original scores are retained in [evidence](evidence).

## Additional statistical check on the second letter

The repository's validator returned **pass** on the literal R7533 transcription. The [alignment](validation.tsv) gives all 369 signs, preserving all five unknowns and all apparent copying errors. Using the pl-1790 model, the 364 assigned positions scored −2.440, against a maximum of −4.415 among 200 random keys and −3.750 among six refits to shuffled texts. The optimizer reached −2.440 from a random key on the real text. This is a check after the reading. It tests whether the unaltered key gives Polish-like sequences. It cannot settle the date or any individual gap. Build the model with the repository's lang.build_pl1790 and run python docs/_validate.py sanguszko444 to repeat it.
