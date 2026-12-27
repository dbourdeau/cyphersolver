# Station 22, radiogram no. 3, 18 May 1920 (lead 8968): part of the key

Status: already solved. Polish radio intelligence deciphered the letter groups at the time; part of the key is the contribution.

Contributed by Brice Dudout with Claude Opus 5.6, 22 December 2026. **No person has checked it, and no test was run.**

## Source

CAW-WBH, Division II NDWP, I.301.8.646, [part 2, PDF p. 6](https://web.archive.org/web/20200703141359id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_646_2.pdf#page=6), the Seventh Army copy, with a reading in red pencil. The project had already matched it with part 2 p. 3 and part 1 p. 92. The images are not reproduced.

## Key

Two-letter syllables stand for single Russian letters. [pairs.txt](pairs.txt) holds the seven runs where syllables and red letters are equal in number: 59 syllables, 25 of them different ([key.tsv](key.tsv), `python3 targets/station22no3/replay.py`). Nine rest on a single use. Two more conflict, one use each way: *ta* (щ, ш) and *we* (н, х).

The same key is in `targets/oreol1920` (Red Army radio, 20 to 30 May 1920, 58 values): of 21 shared syllables 19 agree, `we` is х there, and `ga` is п there and х here (one use each in the glosses). Four syllables here are not in that table: `la`, `no`, `ta` and `tu`. `we no` in *военком* and `tu` in *военком* and *врид* may be `wo ho` and `lu`, which give the same letters in that table; the scan has not been checked for this. Found by Vincent Johansson with Google Gemini (issue #4183, 26 December 2026).

The runs contain *дополучить*, *врид начрадио*, *один шесть* and *военком Петрухин*. Runs of unequal length were left out rather than forced.

## Prior work

- **DECODE**, 22 December 2026: "I.301.8.646", no record.
- **Cryptiana**, 22 December 2026: unsolved.htm and GL.htm, no match for "I.301.8".
- **HCPortal register**, 22 December 2026: nothing for station 22; two entries name other I.301.8 radiograms.
- **leads.json**, 22 December 2026: lead 8968, closed as a prior reading on record. We found no published key.

## Remaining gaps

- The two conflicts - blocker: workable; p. 3 may settle them. For `we` the table of `targets/oreol1920` has х.
- The four-figure groups at the head - blocker: no-key-material.
- The runs left out - blocker: workable.

## Escalation

- [ ] siblings - same key as `targets/oreol1920` (issue #4183); the copy on part 2 p. 3 was not collated for the key
- [x] clear-pages - the red reading is the source
- [x] known-keys - n/a
- [x] print - see Prior work
- [ ] key-rebuild - 25 syllables only
- [ ] retry - not done

## Next

Collate part 2 p. 3, then try the syllables on other letter-group traffic of May 1920.

Prepared with Claude agents, for Brice Dudout.
