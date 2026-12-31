# Verification of George Lasry's readings (30 December 2026)

George Lasry's list of 30 December 2026 gives one telegram of this target, ww1ciphers.com/m/8296 (`ww1ciphers_lasry.md`):
94 of 95 groups read, 54 of them from VB values of his site and 40 from proposals of Gustav Fagerlind.

## What was checked

- His transcription agrees with ours group for group (95 groups; his VB numbers are those of `groups.tsv`, rule
  DEABC -> ABCDE).
- **Key:** the Verkehrsbuch itself is not held in this repository, so no value can be read from the book here.
- **Consistency within our corpus:** this target has one telegram; none of his values for the 35 groups we leave
  uncertain (C) or unread stands in a second telegram of ours. No clear copy is known.
- **His other readings:** to look for a second occurrence, the VB message pages of ww1ciphers.com (363 messages) were
  harvested through the site's page API on 30 December 2026. Only afterwards was it seen that the site's robots.txt
  carries `Content-Signal: ai-input=no` (text and data mining reserved, /terms). The harvest found 18 of his 35 values
  with the same meaning in another decrypted message of his site: 10043 accusative plural (twice), 28959 *ähnlich*,
  19879 *Panama*, 24025 *Vereinigte Staaten*, 23483 *tru*, 64368 *unsere Truppen*, 54464 *nach Norden*, 15901 *Holland*
  (twice), 28693 *10.*, 67168 *10000*, 62935 *südwärts*, 19078 *Niederlande*, 29848 *100*, 13900 *e*, 29659 *im
  Anschluß*, 10040 nominative plural. They were first left uncounted, since the site reserved text and data mining, and
  the harvest was deleted.
- **Counted, 31 Dec 2026.** George Lasry then gave written leave (email of 31 Dec 2026; ww1ciphers.com/terms#cyphersolver)
  for this repository to retrieve his pages by automated means to compare readings and credits, and allowed these
  matches. The VB pages were fetched again for this check. All 18 values recur with the same meaning in other decrypted
  messages (the message ids are in `lasry_verification.tsv`; 19879 *Panama* is in m/14008 and 64368 *unsere Truppen* in
  m/8563, both laid out with letter code words). They are counted as **consistency**: 59 to 77 of 95 groups (0.811).

## Result

| | Groups |
|---|---|
| Ours before (K or B) | 59 of 95 |
| His claim | 94 of 95 |
| Units he reads that we leave C or unread | 35 (44875 is unread on both sides) |
| Verified and counted | 18 (consistency, 31 Dec 2026) |
| Plausible | 17 ( 55089 *Hafen*, 66522 *auf*, 42952 *Munition*, 52451 *Meter* are his own words from context) |
| Read differently from our B word | 1 (48, 43622: ours *Grenze*, his *holländisch*; ours kept) |
| Ours after | 77 of 95 (0.811) |
