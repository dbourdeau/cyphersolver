# Evidence supporting the WINDSOR alphabet

[PLAN.md](PLAN.md) describes the December 13 keyword search. It applied a
fixed family of reciprocal keyword alphabets to the four transcriptions
already recorded on December 6. An independent blind crop reading
([BLIND_CROP.md](BLIND_CROP.md)) chose G in position 9. The subsequent glyph
comparison favors Q. The blind reading links to the source region. The public frame and region are linked in [the source notes](../NOTES.md).

[RANKED.tsv](RANKED.tsv) gives the leading candidates for each tape and the
three known controls. Target 1 is preferred (Q/N), 2 is G/N, 3 is Q/U and 4
is G/U. The 234,467 spellings yielded 414,123 distinct alphabets, 206,918
with merged I/J. WINDSOR is a representative spelling of the winning
alphabet. The preferred target score was −4.340586. The highest raw score
on any target variant was −4.296090 on target 3, giving REESAMINATION.

[NULL.tsv](NULL.tsv) stores all 199 familywise shuffled maxima. A single
position permutation, from NumPy’s default generator seeded with 19140226672,
was applied to all four tapes for each trial. Each trial maximized the
mean English tetragram score over those tapes and the full key search.
The greatest shuffled score was −4.979708. No draw reached the preferred
score. [CONTROL.tsv](CONTROL.tsv) records two rank-one synthetic positives
and a July 1912 extract ranked third with HONESTY. The results are stored
observations from the originating search, and the text-only standalone
replay verifies the alphabet and projections independently of that scorer.

[BOUNDARIES.tsv](BOUNDARIES.tsv) and [KNOWN-STRUCTURE.tsv](KNOWN-STRUCTURE.tsv)
preserve comparisons with the earlier Sudan tables. The V signs already
identified as boundary nulls in the 1908–09 traffic project to Z under
VERSION. The Katfia F/T alternative remains uncertain. These parallels
support the possibility that the opening Z in 672 is a framing sign.

[may-keys.tsv](may-keys.tsv) records the failed earlier May 1913 keys and
[the letter ledger](FEBRUARY-1914-LEDGER.tsv) preserves both ink alternatives
and both I/J projections.

## Optional search reproduction

The default replay in the parent folder needs no dictionary or model. The
[original search adapted for comparison](search.py) needs NumPy and the
same external inputs. From this folder run
`python3 -IB search.py /usr/share/dict /path/to/quadgrams.json --controls`.
It checks the SHA-256 of both dictionary files (web2 and propernames) and
the English score table, then compares all three result files without
overwriting them. Omitting `--controls` skips the 199 shuffled suites.

The model was built from English text of the *Official Records of the
Union and Confederate Armies*. The input JSON contains `q`, the base-10
log frequencies of uppercase four-letter sequences seen at least twice,
and `floor`, log10(0.01 divided by the total number of sequences). Spaces
and nonletters were removed before counting within each volume. The
original frequency file and operating-system dictionaries are not
distributed here. A different corpus will change the scores. The July
control comes from the Railhead telegram, HIL/64/890, and retains VONG.
