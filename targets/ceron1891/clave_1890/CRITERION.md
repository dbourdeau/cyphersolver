# DLI.13.2492.1 (Col. Luis Ceron, Laredo, August 1890): key from the clerk's clear text

Written 27/12/2026 before the groups were transcribed or aligned. Not blind: the reader saw both pages at screen
size and noticed that the first word "preparado" matches the first groups.

- Fit part: the cipher from the start up to the clear words "para el" (page 1). Test part: everything after.
- Each cipher run is aligned group by group with the words of the clear text between the same clear words.
- Key: built from the fit part only, a group takes its majority value; then frozen.
- Test: share of test-part groups (among those the frozen key knows) whose value equals the clear letter.
  Holds if >= 0.95 on at least 30 known groups, and above all of 200 keys with the values permuted.
- Runs whose length differs from the clear word are aligned by longest common match; mismatches count as errors.
