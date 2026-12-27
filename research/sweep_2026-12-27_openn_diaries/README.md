# OPenn PACSCL Diaries sweep (2026-12-27)

Run for William L. L. Williams V by Anthropic Claude (claude-opus-5-6). **Result: no cipher, 0 candidates.** Two passes; 10 of the 83 volumes paged in full, one sampled.

## Why this one

Private code turned up in the journals of whaling crews (`targets/sanford1822`, `targets/moctezuma1844`), in words no catalogue mentioned. OPenn's PACSCL Diaries (openn.library.upenn.edu, 83 volumes from Philadelphia libraries, 1737 to 1984) are private diaries with free images. The earlier OPenn lanes (`hunt_2026-12-23/penn` to `penn4`) paged Penn Codex and LJS books. No sweep README names this collection.

## Routes

- List: `/html/pacscl-diaries_contents.html`. Descriptions: the TEI file of each volume. Images: the web JPEGs named in the TEI (`/Data/<repository>/<volume>/data/web/`). Plain curl, one request at a time, 3 s apart, about 2,050 requests over two passes on the same day, more than the 300 a host that SWEEP.md suggests; the contributor asked for the second pass. No 403, 429 or bot check.
- `api.finna.fi`, `handrit.is` and `www.europeana.eu` gave 403 to one test request each and were not tried again.
- Open issues could not be searched for a claim (no GitHub API access here), so check for one before going on.

## Descriptions

The TEI text of all 83 volumes was searched for: ciph, cyph, shorthand, short-hand, stenog, secret, code, coded, symbol, undeciph, illegib, cryptic. One volume mentions any private writing: XI.2.Lincolniana, James Tanner's shorthand notes of the Lincoln assassination testimony, which he wrote out in longhand himself. Shorthand, so not a lead.

## Volumes paged

Images numbered from 0 at the front cover, viewed on contact sheets. All 1,735 images of ten volumes:

| Volume | Images | What it is |
|---|---|---|
| Penn Ms. Codex 2031, Henry Jones, 1837 | 0-41 | farm diary, with columns for day and thermometer |
| Union League UL XI.4.3, John M. Butler, 101st Ohio, 1862-63 | 0-245 | Civil War diary: Perryville, Stones River, prison in Richmond |
| Union League 1805.003.057, John N. Parker, 4th Rhode Island, 1861-62 | 0-224 | Civil War diary: Roanoke, New Bern, Fort Macon; tallies of letters |
| Penn Ms. Codex 1819, William B. Hadden, 1865 | 0-152 | soldier's voyage home from India, stories and drawings |
| Union League 1805.003.042, Frederick J. Sorber, 29th Pennsylvania, 1861-63 | 0-151 | Civil War diary |
| Penn Ms. Codex 1770, Mary Emma Jocelyn, 1851-52 | 0-181 | personal diary |
| Penn Ms. Coll. 842, Georgietta W. Savage McLaughlin, 1860-67 | 0-249 | school essays marked "strictly private", then a diary of the war in Hampton, Williamsburg, Richmond and Lynchburg; loose papers at the end |
| Seaport Museum 1978.5.1, W. W. Dwier, USS Wyoming, 1862-63 | 0-196 | ship carpenter's journal: Manila, China, Japan, the fight at Shimonoseki; stores tables at the back |
| Seaport Museum 1978.5.2, the same, 1861-64 | 0-94 | abstract log with positions, then the journal |
| Seaport Museum 1965_076, Benjamin Etting, 1821-37 | 0-192 | voyages to Canton, and notes on trade there, written from the back |

Sampled, not paged: State Library of Pennsylvania 973.781 Sn62 vol. 1 (George R. Snowden, 1862, 196 images). The hand is tiny, about 70 lines a page. Images 3, 5, 6, 26, every eighth image from 34 to 194, 190 and 192 were read at larger size, and 0-29 seen on a contact sheet. Clear English, with lines inked out and names cut to dashes; no cipher seen.

Blank by script (an ink measure), not looked at closely: 1805.003.057 images 3, 210-213, 215; Codex 1819 images 82-110 even numbers and 115; Codex 1770 images 1, 5, 7, 21, 86, 133, 134, 169, 178, 179; Ms. Coll. 842 images 3-25 odd numbers, 73, 81, 83, 85, 233, 234, 236; 1965_076 images 3, 114, 182-184.

Looked at enlarged and rejected: Codex 1819 inside covers (tally strokes marked A and B), images 17 and 114 (latitudes and longitudes), image 113 (a comic rhyme that spells words with letter names, all readable); 1805.003.057 images 221-222 (a clothing list and sums); Ms. Coll. 842 image 39 (a line of verse struck out with loops, readable) and image 247 (four short words on the back of a later envelope, one under the flap: a jotting, too short to judge); 1965_076 sun and moon signs (lunar distances).

## Limits

- Contact sheets show a coded line or a block of signs. One or two coded words inside faint pencil could be missed; the later pages of the Parker, Sorber and Hadden diaries are faint, and so are Ms. Coll. 842 images 189-206.
- One reader, not blind.

## What is left

- 72 of the 83 volumes were not opened, and 973.781 Sn62 vol. 1 only sampled. Ms. Coll. 723 (William Gravell) was partly fetched, not viewed.
- Suggested next: Ms. Coll. 723 (William Gravell, 1863-67), Ms. Codex 1948 (James Adam, 1857-63), Ms. Coll. 682 (John Clifford, 1784-1812), 1805.045 (George R. Snowden, 1862), 973.781 Sn62 vols. 1-4 (Snowden, 1862-65; needs large images).
