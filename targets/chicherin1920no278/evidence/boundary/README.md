# Local placement of the first three groups after interference

The calculations preserve the fitted order, 40 rows, 21 columns and original irregular-group repairs. The group break after OAPOA is visible on the Warsaw tape. The proposed received positions below are coordinates in the 840-cell model. They carry no claim about positions directly visible on the tape. The 130-cell test interval is one-based 366–495, between fixed groups 73 and 77.

The project lead’s Sol high grammar sweep ranked GTICY uniquely first at 391, with all five letters matching and zero contradictions. Either choice of which blank column precedes the other leaves its placement the same. Its exploratory contiguous three-group test exceeded all 999 shuffled arrangements in each order. The later additive language-model sweep ranked GTICY at 391 first as well. Its top additive triple uses starts 391,396,471 or 391,396,431 when the two blank columns exchange. Global additive score 33.153965 exceeded the largest of 9,999 fixed-triplet shuffle results, 30.683307. The approximation omits possible between-column interactions. [Grammar sweep](boundary.log) · [Language-model sweep](islands.log)

A separate Sol high reader searched all ordered placements, using the earlier fit-derived grammar anchors. The masked check excludes anchor positions originally occupied by any of the three moved groups. In both full and masked checks the best triple, 391/413/440, scored net +8 against a maximum +7 among 499 within-group shuffled refits. Group 74 starts at 391 in all 42 triples within two score points of the masked optimum. Excluding that start drops the attainable maximum from +8 to +4. On the individual searches, the empirical upper-tail probabilities are .010 for GTICY, .768 for LZRRI and .256 for PEAEU. These conditional controls share the fitted grid and the earlier language or grammar evidence. They do not validate the key on new text. [Independent exhaustive sweep](placements.log) · [Individual group scores](per_group.log) · [Context and retained alternatives](context.log) · [Frozen search plan](PLAN.md)

LZRRI ranks differently at 396, 413 and 437, and PEAEU varies from 440 in the grammar test to 471 or 431 in the marginal fit. The revised edition places GTICY only. The alternatives and all ten unlocated letters are retained. The placement adds support to GUCHKO[V]A, the T in PRED?TOIASC?M, the I in UAPADENII, the C in PODCHERKI?AT and the Y in ?ROOOKACIONUYI. The original scores and word alignment remain recoverable. [Placement alternatives](../../placement-variants.tsv) · [Projection of all retained variants](../../variant-grids.tsv) · [Full received-ink ledger](../../ink-ledger.tsv)

## Replay

Run these commands from the target folder. The first two use Python’s standard library and verify the deposits in place. Use a scratch directory for the exhaustive diagnostics, which generate large tabulations. The optional islands rerun needs the already rebuilt marginal model with SHA-256 `652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c`. Its training recipe remains in [the original replay notes](../README.md).

```sh
python3 -IB replay.py
python3 -IB replay_revision.py
python3 -IB evidence/boundary/boundary.py | cmp - evidence/boundary/boundary.log
python3 -IB evidence/boundary/per_group.py | cmp - evidence/boundary/per_group.log
python3 -IB evidence/boundary/placements.py /path/to/existing/scratch | cmp - evidence/boundary/placements.log
python3 -IB evidence/boundary/context.py /path/to/existing/scratch | cmp - evidence/boundary/context.log
python3 -IB evidence/boundary/islands.py /path/to/marginal.bin | cmp - evidence/boundary/islands.log
```
