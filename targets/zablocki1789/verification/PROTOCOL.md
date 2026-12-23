# Protocol: Zablocki, Berlin, October-December 1789 (AGAD, Zbior Popielow 13, scans 376-427; catalogue 424)

Written by an AI agent (Claude Opus 5.6) for Brice Dudout before any group of these despatches was decoded for this work
and before any reader was given an image. Already seen beforehand, and disclosed: an earlier session decoded six lines of
scan 390 (No 53) with key v8 as a feasibility check; McBratney's keys v3 and v4 were tested on scans 377, 389 and 401.
The writer of this protocol has seen contact sheets of all the scans, scan 426 (top half) and scan 427 at reading size, and a
thumbnail of the clear copy of No 65.

## Key
Key v8 by Malcolm McBratney (targets/zablocki1780/key/v8/key_v8.tsv, SHA-256 f90fb1b2..., key_v8_SP.tsv 610fa367...). Not ours.
Used unchanged. No value is added, corrected or promoted in this work.

## Control piece (known plaintext)
No 65, 26 December 1789: cipher ZbPop 13 scans 426-427; Warsaw clear copy ZbPop 372 scans 310-311. Not used in keys v1-v8
(its inventory row in the published folder has no cipher scan). It tests the key on this volume, and the transcription.
1. Cipher copied by two key-blind readers (A, B), clear copy by two other readers (C, D) who do not see the cipher.
2. Cipher of record: groups on which A and B agree; each difference is settled on the image before any decoding, or is `?`.
   Clear of record: same rule for C and D; what stays open is [...].
3. Conversion: cut_clear.py and to_holdout.py as published. Scorer A as published: R = S+P strict hit rate.
   Pass: R >= 65 % and rank 1 of 5,001 in the four A14 runs. measure.py, metric char, 1,000 controls, threshold 0.50, margin 0.25.
4. Shared errors of the two AI readers: every group on which A and B agree and whose S/P value does not match the clear copy is
   looked at again on the image after the measurement. The number of wrong agreed groups over all agreed groups is reported as
   the shared-error rate. The measured file is not changed.

## Bare despatches, lot 1
No 58 (1 Dec, scans 410-411), No 60 (8 Dec, 414-415), No 62 (15 Dec, 418-419), No 64 (22 Dec, 424-425): whole despatches, chosen
from the contact sheets for length before any decoding. Later lots follow the same rules, unchanged.
1. Transcription: two key-blind readers, as above. Differences settled on the image before decoding, or `?`.
2. Decoding once: decode.py as published, key v8.
3. Control: measure.py, metric lex (words of >= 5 letters built from >= 2 groups), word list lexicon_1790-93.txt made from the
   published clear copies of 1790-1793 (make_lexicon.py), 1,000 shuffled keys, seed 20261223. Pass: score >= 0.06 and
   >= best control + 0.03 (levels set on five published despatches of the H2 set: real 0.086-0.227, best control 0.020-0.050).
4. Reading: two readers, blind to each other, work from the decoder output under neutral labels, with one decoy per batch (a despatch decoded
   with a shuffled key). Convention: McBratney's reader brief of 4 Dec 2026 (every supplied letter, tentative value, guess or
   unvalued group is a hole).
5. Count: v10_relabel.measure_text on each reading. Figure of record: the LOWER of the two readers' shares, per despatch, never pooled.
   A word is "sure" only if both readers give it without a mark.
6. State: `read` only if the figure of record is >= 0.95; `read in part` if >= 0.80 (project rule); otherwise `decoded, not read`.
   A despatch that fails step 3 is `decoded, not read (test failed)`, whatever its share. A decoy scoring >= 0.50 is reported.
7. No translation is published for a despatch or a passage that has not gone through steps 1-5.

## Timing
The freeze is local (SHA-256 manifest and local git commit). Nothing was sent to GitHub or to a time-stamping service, so the
project's rule of publishing the freeze before measuring is NOT met; the results say so (measure.py runs as `dry_run`).
