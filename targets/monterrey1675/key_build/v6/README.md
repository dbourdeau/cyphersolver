# Realignment used for key v6, 26 December 2026

The translated letters (`key_build/pairs_v5.json`) were aligned again with their translations, now letting one group stand for up
to ten letters instead of four, so that codes for whole words are no longer cut. Suspect codes were left out of the starting values.
The starting values for the long code words were taken by hand from the translations, so the alignment is not independent evidence for them. The sentences in which they stand are the evidence (`verification/key_v6_evidence.tsv`).

- `seed_v6.json`: starting values. `em_v6.log`: the run (12 rounds).
- `places_v6.tsv`: every group of the translated letters, the letters it was given, and its place on the page. The places were found
  by matching the groups with the transcription files; a few groups have none.

To run it again (more than a minute; it was not rerun when these files were put together):
`LMAX=10 SEED=key_build/v6/seed_v6.json python3 -I scripts/em_align2.py key_build/pairs_v5.json OUTPREFIX 12`
