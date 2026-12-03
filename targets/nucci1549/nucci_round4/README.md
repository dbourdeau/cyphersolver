# Round 4: held-out test of Brice Dudout's five proposed values on 401 c. 177 (29 Nov 2026)

The files of the test reported in NOTES.md, section "Tests on 401 cc. 177-178 and 427 c. 38", part 2. Added on
2 Dec 2026 at Daniel Bourdeau's invitation on #1070. No file here was changed after the run: the files named in
`MANIFEST_round4.txt` still match its hashes, and this README and `.gitattributes` are the only new files.

## Who did what

- All of it was done by AI agents (Claude Opus 5.5) on 29 Nov 2026, at Andrew Beling's request. No person has
  checked the transcriptions, the settling of their differences or the reading.
- Two agents (helpers A and B) transcribed the figures of ASF Mediceo del Principato 401 c. 177r (31 lines) and
  177v (9 lines) blind and independently (`transcripts/A_*`, `transcripts/B_*`). By their account, neither opened
  c. 178.
- The lead agent settled the places where A and B differ (`transcripts/S_*`, notes in each header; lists in
  `settle_diff_*` and `settle_eff_*`), looking at the 177 images only, before it opened c. 178 or the reading and
  before anything was decoded (its own account). It knew Dudout's proposals while settling; one settled reading is a proposed sign (16^, 177r line 20,
  a dot that helper B also saw).
- A third agent (reader R) read the decipherment of the time on c. 178r-v (`reading_401_178.txt`). By its own
  account it did not open c. 177, any transcription or any table; a strip of the facing page's figures shows at the
  left edge of the 178r photograph, and R says it did not read it. The reading has one reader. R marked 13 words as
  doubtful with "(?)", 8 on 178r and 5 on 178v, and asked for a second reader of the three lines of 178v.
- The image crops the agents worked from are not included.

## Order of work

The protocol (`PROTOCOL_round4.md`), both briefs, the round-4 table, all transcriptions, the reading, the settling
lists and the scripts are hashed in `MANIFEST_round4.txt`. FreeTSA stamped the manifest's SHA-256
(`85ba043aa1d1bed723a87a72a030a859cc110f8ba8763bccf975f0eb88a7a717`) at 16:22:04 UTC on 29 Nov 2026
(`freeze_round4.tsq`, `freeze_round4.tsr`). The stamp shows that these files existed in this form at that time. That
the protocol was written before any transcription, that the lead agent did not open c. 178 or the reading until the
settling was done, and that the test was run only once and after the stamp rest on the agents' account and on local
file times (Eastern time, 29 Nov 2026): protocol created 10:54:22; reading created and last changed 10:56:36 (its
header gives about 10:55-11:15 for the reading); manifest 11:22:03; `RESULT_round4_run1.txt` created 11:22:09, five
seconds after the stamp, and last changed 11:27:50, when the run ended. The test was not registered in the freeze
registry (#1023).

`RESULT_round4_run1.txt` is the output of the one run of `scripts/r4_test.py`, saved unedited.
`POSTHOC_dotted_signs.txt` was made after the run: a list of what stands opposite the dotted and unknown signs in the
held-out decode. It is not a test. It was made with commands that were not saved as a script, and its alignment of
some signs differs slightly from the one in `r4_test.py`.

## Not in the `tools/holdout` format

This test was made with its own scripts, not with `tools/holdout`. There is no `PROTOCOL_vN.json` or
`RESULT_vN.json`, and `tools/holdout/check.py` does not check it. A `RESULT_vN.json` is not added: `measure.py`
was never run on this passage, and the passage is spent, so it is not run again.

## Paths

The manifest header gives the path of the original work folder (`output/florence_ciphers_2026-11-28/nucci_round4/`
on Andrew Beling's machine), and the briefs quote image and folder paths on that machine. Neither was edited, because
the manifest hashes them. The entries themselves are relative and check from this folder as they are, including the
three files from earlier rounds (`../nucci_round3/table_r3_frozen.json`, `../nucci/scripts/nucci_test.py`,
`../nucci/scripts/nucci_lib.py`). The scripts find those files by the same relative paths, so they run here
unchanged. `scripts/freeze.sh` is kept because it is hashed; it points at a certificate folder on that machine and
would request a new stamp, so it is not meant to be run again.

## Check and rerun

From the repository root (`cacert.pem` and `tsa.crt` are FreeTSA's certificates, https://freetsa.org/files/):

```
cd targets/nucci1549/nucci_round4 && shasum -a 256 -c <(grep -v '^#' MANIFEST_round4.txt); cd -
openssl ts -verify -in targets/nucci1549/nucci_round4/freeze_round4.tsr -data targets/nucci1549/nucci_round4/MANIFEST_round4.txt -CAfile cacert.pem -untrusted tsa.crt
python3 targets/nucci1549/nucci_round4/scripts/r4_test.py              # = RESULT_round4_run1.txt (several minutes)
python3 targets/nucci1549/nucci_round4/scripts/r4_test.py --selftest   # S(round 3) on 395 c. 130v = 0.773
(cd targets/nucci1549/nucci_round4 && for p in 401_177r 401_177v; do python3 scripts/diff_ab4.py $p 2>/dev/null; python3 scripts/effdiff.py $p 2>&1; done)
                     # = settle_diff_<p>.txt (standard output only), settle_eff_<p>.txt (with the count line the script writes to standard error)
```

The rerun is deterministic (seed 20261129), so it repeats the recorded output; it is not a second test.

## Result in brief

Held-out part: 177r line 17 to the end and all of 177v, 767 symbols, against R's reading from letter 520 on.

| table | S | best of 1,000 controls (mean) | target's rule (S ≥ 0.70, above every control) | Dudout's rule (S ≥ 0.85 and best control + 0.30) |
|---|---|---|---|---|
| round 3 + the five values | 0.767 | 0.304 (0.262) | pass | fail |
| round 3 unchanged (reported only) | 0.766 | 0.298 (0.252) | | |

4^ 0 = non: 2 occurrences, 2 hits, supported. 16^ = franzesi: 1 of 1, not settled. 2^ = Imb.re: 0 of 1. 6^ 5 and
82^: no occurrences.
