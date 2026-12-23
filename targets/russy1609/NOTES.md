# russy1609: Russy to Henri IV, The Hague, November and 5 December 1609 (BnF Français 15954)

**Status: already solved (deciphered between the lines in 1609). Key partial, not validated.** The pre-set bar of 0.85 was not met (0.808 and 0.707). No new reading is claimed.

## The letters

- Élie de La Place, sieur de Russy, French ambassador at The Hague, to Henri IV. BnF Français 15954, Gallica [ark:/12148/btv1b90612214](https://gallica.bnf.fr/ark:/12148/btv1b90612214).
- November 1609: ff. 28-36, views 62-77. 5 December 1609: ff. 41-45, views 87-95.
- Lead 7047, found by Brice Dudout in the TAMIS sweep of 7 Dec 2026 (issue #1519), vetted on 19 Dec 2026 by Muthana03.
- The same lead covers Du Maurier's letter of 3 April 1623. That is another cipher and is not treated here.

## The lines "without a gloss" are covered by the gloss

The vetting of 19 Dec 2026 lists cipher lines with nothing written above them. The clerk wrote the plaintext smaller than the cipher and started it higher up, so the text runs ahead of the signs: on f. 43r four lines of gloss cover seven lines of cipher. With the key we checked these places:

| Place | What the cipher lines say | In the gloss |
|---|---|---|
| f. 29v (view 64), "4 47," and "d n" | (I)mperialistes de quitter leur possession | yes, one to two lines higher |
| f. 42r (view 89), line 4 | (con)tribuer que des parolles | yes |
| f. 43r (view 91), lines 5-7 | (moy)en d'asseoir un plus asseuré fondement en ces affaires | yes |
| f. 43r (view 91), last lines | a ces princes, mais que de se declarer ouvertement | yes |

Not checked: ff. 30r, 30v, 32r, 34v and 35r (views 65, 66, 69, 74, 75). On ff. 33r and 34r (views 71 and 73, the second test) every passage has a gloss.

## The system

Signs and single digits for letters, with several signs for the common letters; syllables; numbers up to 99 for words and names. A comma after a number or letter belongs to the code: `17` = faict, `17,` = leur. A few signs at the ends of passages look like marks without a value.

## The key and the two tests

`key.tsv` has 164 codes: 96 seen more than once in the working pages, 51 seen once, 17 taken from an earlier table of 7 Dec 2026. The glosses gave every value. Single occurrences can be wrong.

| Test | Held-out pages | Score | Best of 200 shuffled keys | Bar | Result |
|---|---|---|---|---|---|
| 1 | views 92-93 | 0.808 | 0.307 | 0.85 | failed |
| 2 | views 71 and 73 | 0.707 | 0.267 | 0.85 | failed |

- Score: 1 minus edit distance over length, on letters, i = j = y, u = v, doubled letters reduced (`measure.py`). The gap to the best shuffled key (0.501 and 0.440) met the second condition (0.30); the first was not met.
- Protocol, script and table were frozen and time-stamped by DigiCert (RFC 3161) before the held-out views were opened: 22 Dec 2026, 14:53:33 and 14:55:24 GMT (`test1/gel1.tsr`, `test2/gel1.tsr`, over `GEL-1.sha256`). The transcriptions of the held-out pages were hashed locally only (`GEL-2.sha256`), not time-stamped.
- Test 2 was written after test 1 failed, with a table that had taken in views 92-93.
- The agent that transcribed the cipher could see the gloss on the same image. A second agent read the gloss without the table or the transcription. The tests are therefore not fully blind. A few codes on views 91-93 had also been looked at on 7 Dec 2026, without entering the table.
- Most errors come from number codes absent from the table; the spelled words come out. The five and sixteen values learned from the test pages were added to `key.tsv` afterwards and marked; no score was computed again.
- All four views are used up for testing.
- To replay: `python3 -I -X utf8 -B measure.py TABLE.tsv held_cipher.txt held_gloss.txt` in `test1/` or `test2/` (without `-X utf8` a Windows console misreads the signs and test 1 gives 0.799). The protocols (`PREREG.md`, `PREREG-2.md`) are in French, as frozen; the points above are their content.

## Other keys

- `targets/jeannin1607` (George Lasry, fr. 3516, letters to Jeannin, Buzanval and Russy, 1607): the values compared on 7 Dec 2026 differ (0 of 15; la 53 there, `13,` here; le 54, `14,` here). `targets/aerssen1601`: 1 of 28. Tomokiyo's Buzanval 1601: 2 of 16, and his Du Maurier 1616: 0 of 20. Not compared: `berny1607` and `laboderie1608`.
- Jeannin and Russy to the King, 20 January 1609 (fr. 15952, f. 214r, view 432): some words fit this key by eye (la deliberation prise, pour, provinces). Not measured. The vetting notes that these joint letters are printed in clear in the *Négociations du président Jeannin*, which would make a better test.

## Prior work searched

- 22 Dec 2026, this repository (main a14c5ccc397, targets, leads.json, the 93 open pull requests with their files): no table for these letters; only leads 7047 and 7048.
- 22 Dec 2026, DECODE record list: 0 rows for Russy, 15954, 15952 and Buzanval. Not conclusive: a basic search of the list, with no record opened.
- 22 Dec 2026, Cryptiana (pages henryiv, louisxiii, GL): no match for Russy, 15952 or 15954. Not conclusive: three pages, text only, and its tables are images.
- 22 Dec 2026, HCPortal register (2,184 entries): no entry for these letters; one entry names Russy as addressee in 1607 (Lasry, fr. 3516).

## Who did what

Brice Dudout found the item and set the rules. Claude Opus 5.6 transcribed the cipher, built the key and ran the tests; Claude Sonnet 5.6 read the glosses of the held-out pages. The table of 7 Dec 2026 was made by Claude agents; proposals from one run of Claude Fable 5.2 on it had been seen. No person has checked the readings. Images: Source gallica.bnf.fr / BnF, linked, not reproduced.

## Remaining gaps

- Number codes not met in the pages used, and codes seen once: blocker, open codes.
- Views 65-70, 74 and 75 not transcribed in this pass: blocker, not attempted.
- No validated key: a new test needs pages not listed above, or the printed letters of Jeannin and Russy.
