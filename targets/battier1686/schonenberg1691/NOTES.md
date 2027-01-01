# The States General to Schonenberg in Madrid, 18 January 1691: enciphered passage (catalogue 12917)

Status: **read after matching with key from external sources**, 1 January 2027. All 172 cipher groups have a value. The clear draft of the same passage stands on scans 137 and 138 of the same volume and agrees.

The catalogue lists this page as "Prince of Waldeck to the States General, Maastricht, 14 January 1691". **The cipher is not Waldeck's.** It is the secret part of the instruction that the States General resolved to send to Schonenberg, who looked after their affairs in Madrid.

## Document

Nationaal Archief, The Hague, 1.01.02 (States General), inv. 4048 (secret minutes, 1691). Images are on the archive's site; none is copied here.

- Scan 131, right page: 18 lines of cipher, no heading, no clear text. The left page is the cover of the minute before it ("Secreet Mercurij den 17 January 1691, Missive Prins van Waldeck"), which is how the page came to be listed under Waldeck. Scan 129 has that minute: a letter of Waldeck of 14 January from Maastricht, no resolution taken.
- Scan 133, right page, heads the next day: Thursday 18 January 1691. Scans 134 to 136 have the resolution on Schonenberg's letter from Madrid of 27 December, about help for the Spanish Netherlands.
- Scan 137, right page, and scan 138, left page: a further resolution in another hand, with corrections. It is headed in the left margin "Secreet, den 18 January 1691" and refers to "haer Ho: Mo: resolutie op huyden genomen" (the resolution taken today). Schonenberg is to be written to "boven het geen" (beyond what) is in that resolution. In it "want" and, further down, "en dat" are underlined. The cipher starts at the first and stops just before the second: the underlining marks what was to be enciphered.

## Key

The manuscript code book Nationaal Archief 1.10.29 (Fagel family), inv. 1209, headed for "den Heer Battier, Extraordinaris Envoyé". Battier wrote from Madrid in 1686-1688. Feyseel Nur found and used the same book for Battier's letters (`targets/battier1686`), later extended by WAINUT and others. I found the book for this page by going through the Fagel code books for one with 16 marks, then saw it was theirs.

- Numbers 2 to 98 without a mark are letters, several for each letter (table on scan 5 of the book).
- Single letters stand for vowels (same table). The round sign in L17 is read as the letter o (= e).
- Other numbers are words of an alphabetical book. A mark on the number (accent, small letter, stroke through a figure) says which of the lists it belongs to.
- `key.tsv` has the 57 word values used here, each read on the scans of the book with its place.

## Order of work (our own record)

1. `blind_transcription.txt`: scan 131 copied by shape before any key was tried. SHA-256 `217d84f1d32c4e5273d486f55ede8ee04715d27653b01065a0441d029ca385a4`.
2. Nine other Dutch keys of the repository (hop1687, hop1689, hop1692, heemskerck1683, heemskerck1694, rijssel1708, vandermeer1710, haersolte1703, rumpf1716) were tried and looked at by eye: none reads. No score was computed.
3. Inv. 1209 reads. Word values, decode and `reading_frozen.txt` were hashed at 15:39 UTC: `e7a70313...` (key.tsv), `1932688221...` (decryption.txt), `1964ade097...` (reading_frozen.txt).
4. Scans 137 and 138 with the draft were opened after that (noted 15:43 UTC).

What had been seen before step 3: scans 129 and 131, a small view of scans 126 to 134 (the summary of Schonenberg's letter is on 134), and clear letters of Waldeck in inv. 11689, scans 4, 6, 7 and 8, which are about other matters. That the order is as stated rests on our own record.

After the draft was read, one typing slip in `key.tsv` was put right (10:815 is *gerecreuteert* in the book, not *gerecruteert*), so the two files no longer have those hashes. The blind transcription file is unchanged. One group in it is wrong: L02 has 742 (*alhier*), marked doubtful there, but the page has 741 (*aldaar*), the word of the draft. The last figure is the clerk's L-shaped 1, as in 21 (L05), 112 (L03) and 291 (L10). The maintainers' review found it on the scan; `decode.py` applies the correction.

## Check against the draft (`compare_draft.py`, `compare_draft.txt`)

Share of the decoded letters that fall in runs of three or more shared with the draft, spelling levelled: **0.924** (0.930 once L02 is corrected to 741). 500 shuffled keys (letter values permuted among letters, word values among words) give a mean of 0.176 and a best of 0.275.

The 0.930 is the maintainers' own recount; the test with shuffled keys was not repeated.

`corrections.tsv` lists every place where cipher and draft differ in more than spelling. Two are plain slips of the cipher clerk, one figure off: *goedthertigh* 575 for *genoegh* 375, *werkdagh* 568 for *werden* 578. The groups were looked at again at high zoom and do have the wrong figures.

## Count (`count.py`)

94 words: 88 read from the cipher, 6 corrected from the draft (they are in brackets in `reading.md`). `fraction_read` 0.936 counts the 88 only.

Key replay (`python docs/_replay.py battier1686/schonenberg1691`, adapter `replay.py`, written by the maintainers): 88 of 94 words are exactly what the key gives, 6 differ and are marked, none differs without a mark.

## What is new, and what is not

New: who the cipher is for and what it is, its key, the reading, and the match with the draft. Not new: the content, which anyone could read in the draft in the same volume, and the code book, which Feyseel Nur had already used.

Searched on 1 January 2027 for earlier work on this page: the catalogue, and the repository's issues and pull requests for "Waldeck", "12917" and "Schonenberg". Nothing found. Printed editions of the resolutions were not searched, nor was the letter as sent to Madrid.

`docs/_validate.py` (file `validation.tsv`, written by `mkval.py`): **underdetermined**. The reading scores -2.501, better than 200 random keys (best -2.877), but a key fitted to shuffled text scores higher (-2.278). With 172 groups of 109 kinds a fitted key can do that on any text. The model is modern Dutch; the project's period Dutch corpus could not be built here. The evidence for the reading is the surviving code book and the clear draft, not this test.

`docs/_check_reading.py` calls `reading.md` "marginal": 6 of 9 sentences clean, 9.8% of the words not in its Dutch word list. Every word is in the code book or the draft; the spelling is that of 1691.

## Who

Found by Brice Dudout (catalogue 12917). Key: Nationaal Archief inv. 1209, first used by Feyseel Nur. Transcription, reading and translation by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked the transcription, and no Dutch reader the translation.

## Transcription doubts

- 742? (L02) - read: 741 *aldaar*; checked: image, decode; the last figure is the clerk's L-shaped 1 (corrected in review)
- 696 1/ (L02), marked ? in the blind file - read: 696 1/ *soo verre*; checked: image, decode; the draft has "soo verre"
- x (L09) - read: x = a; checked: image; "magazijn-an". The sign may be a small r, which is e in the table and would give *magazijn-en*; open, the word is counted as corrected
- 0 (L17) - read: the letter o = e; checked: image, decode; "en", as in the draft
- [27]? (L06), struck out by the clerk - read: not used; checked: image

## Remaining gaps

- The two places where *a* is written for *e* (L06 "langh-ar", L09 "magazijn-an") have no explanation beyond a slip.
- The rest of the letter to Schonenberg, and his answers from Madrid in the same code, if they survive, were not looked for.
