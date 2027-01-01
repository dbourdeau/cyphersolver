# times1874kate: The Times, 7 May 1874, personal notice KATE to FRANK (catalogue 10609)

Status: read in part (17 Dec 2026). New target from issue #2564 (bexisbored, credited as "Bex"); written up 17 Dec 2026 (docs/times1874kate.html; claims review owed).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notice

The Times (London), Thursday 7 May 1874, issue 27996, p. 1, personal column, second column from the left, below the TO MINE notice (the contributor's description; the Times Digital Archive groups the adverts under "General Nursing Institute, 5, Henrietta-"). Four lines of cipher under the heading KATE to FRANK. A horizontal rule above KATE separates it from the preceding farewell, and the notice ends before "IF the GENTLEMEN" (contributor).

Catalogue 10609 came in as "LATE to FRANK", from the Agony Column corpus OCR (Ciphers of The Times, `Newspapers/0FFO-1874-MAY07-001.txt`, lines 7-9, markers Zthnaf and gwihwh). The contributor reads the heading as KATE (the large K descends into line two) and supplies the fourth line, which the OCR lost, from the print. **Neither the heading nor the fourth line was checked here: the Times Digital Archive is gated and no image of the print was seen by this project** (image not seen).

## The cipher and the key

Vigenere, A = 0, key KIDNABUDJA (10 8 3 13 0 1 20 3 9 0), subtracted from the letters of the four lines (heading excluded), restarted at the start of each sentence of the printed text: after each full stop, including the one after the abbreviated street name `Bt.` (St.), not at line breaks and not after `Sdp` (Sth). No nulls. The key is not a word. Found by the contributor from the ciphertext alone: hill-climbing on English four-letter statistics (Vigenere, Beaufort and variant, keys of 1-20 letters, restart at each sentence), with Claude (Anthropic) for the first cryptanalysis and ChatGPT, Python and C++ for the scan comparison and checks; a separate run on the original OCR alone, with newspaper letter frequencies, is said to have recovered the same key (not seen here).

## Checked here (PR review, an AI agent, 17 Dec 2026)

`key.tsv` and `decode.py` (written here from the issue text) apply the key to `transcription.txt`. The unedited output (`decryption.txt`) is

    i wrote uou to pump court. want very much to see sou. please write to twhnty sth polton st. letter mill be quite safe. you may trusk my discretion. give me some address.

- 125 of the 131 letters equal the contributor's proposed English, as he states; six differ, all single letters (positions 7, 38, 56, 63, 77, 102: uou/you twice, twhnty/twenty, polton/Molton, mill/will, trusk/trust). The output is grammatical English throughout, including the fourth line ("Give me some address", whose first four letters tswq are what the truncated OCR "tion" predicts, as the contributor says).
- The restart rule: the first three sentences have 20, 20 and 30 letters, multiples of the key length, so a restart there cannot be told from none. The fourth has 21 letters, so without restarts the key decodes the first four sentences and then fails ("atk zzf kldim ..."); the restarts after "safe." and after "discretion." are what make the last two sentences read. **The restart rule is a free choice fitted to the text, tested at two boundaries only.** (An earlier draft of the review said the key fails after the first sentence without restarts; that was wrong, it fails after the fourth.)
- Chance is negligible for 131 letters of grammatical English from a 10-letter key plus a restart rule; a ciphertext-only solution. The six differing letters are the kind a compositor, a transcriber or an OCR step makes; which of them it was is open.
- Not done: the print was not seen; the contributor's CSV ("records every position") is not linked in the issue and was not received; the context paragraph below was not checked.
- **The six letters against the corpus OCR (write-up, 17 Dec 2026).** The Agony Column corpus OCR of the notice (Ciphers of The Times, `1874-MAY07`, the three lines it has; read from a local copy of the corpus in the main checkout, `.archive850/times.json`, not tracked) was compared letter by letter with `transcription.txt` over its 110 letters. At all six positions where the key's output differs from the English (7, 38, 56, 63, 77, 102: o, v, i, s, g, u) the OCR has the same letter as the contributor, which supports their being printed so (slips of the encipherer or the compositor). It does not prove it: the contributor's lines 1-3 may start from this OCR (his transcription source is given as the OCR for lines 1-3 and the print for the heading and line 4), and he does not say whether he checked these six letters on the print. The OCR differs from the contributor at 12 other letters (Glog/Giqg, vilb/vflb, wh/wb, sty/sfy, Zthnaf/Zthnsf, qurte/qurto, sbluig/sbluiq, St./Bt., im/lm, thiny/thiuy, vifo/vjfo); with the OCR letters the key gives non-words there (courtwdlt vhry much tu sse, pleaae writu, poltod jt, ye quime szfe), with the contributor's it gives English, so his reading of the print is the better one at those letters. The OCR has no full stop after dixat; sentence 1 has 20 letters, so the restart there makes no difference.

## Reading and its repairs

`reading.md` / `english.txt`: "KATE to FRANK. I wrote [you] to Pump Court. Want very much to see [you]. Please write to [twenty] Sth [Molton] St. Letter [will] be quite safe. You may [trust] my discretion. Give me some Address." The brackets are the six words with one repaired letter (counted as holes by README Conventions, "a letter supplied inside a word is a hole"). Words: 33 (Sth and St counted singly), holes 6, so 27 of 33 = 81.8%. Under 40 words the short-text floor allows at most 2 holes, so this is **read in part, not read**; the sense is not in doubt. The contributor writes "Status: read".

## Contributor's context (not checked, not an identification)

The contributor reads Pump Court (the Temple, barristers' chambers) and 20 South Molton Street as the two addresses: two cooks advertising for places gave No. 20 as their reply address in the Morning Post of 21 May and 9 June 1874 (a shop or office that took in letters, not Kate's home), and at least four men named Frank or Francis are listed in Pump Court in Shaw's Inns of Court Calendar (1877): Frank Ricardo, Frank H. Hill, F. T. D. Barrow, F. P. Labilliere. He also says no other notice in the agony column for 1860-79 uses this key. **None of this was checked here**; it is his search and his inference.

## Prior art

None found: catalogue 10609 vetting (13 Dec 2026; DECODE, Cryptiana, Lasry, the Agony Column corpus) and the contributor's own search. Jean Palmer (Tony Gaffney), The Agony Column Codes & Ciphers (2005) was not compared (printed book). Other Times notices in this repository (`timesdominoes1853`, `timesaibara1854`, `blackseal1874aug`) use other keys.

## Transcription doubts

- heading KATE (not LATE) - read: KATE to FRANK; checked: image, decode; the contributor reads K on the print (large K descending into line two); the corpus OCR has LATE; the Times image was not seen here and the heading is not part of the cipher, so the decode cannot settle it; unresolved
- line 4 as a whole (tswq Qqyr mf mrve Klgeetm) - read: as in transcription.txt; checked: image, decode; missing from the OCR and read from the print by the contributor; it decodes to "(discre)tion. Give me some address." with the key and the first four letters match the truncated OCR; the print was not seen here; settled by the decode only
- Qqyr (line 4) - read: Qqyr; checked: image, decode; a first pass read "Q?yz", a closer look at the print Qqyr (contributor); it decodes to "give"; settled by the decode only
- six differing letters (positions 7, 38, 56, 63, 77, 102 of the 131 letters; decode.py prints them: y of the two "you", e of "twenty", m of "Molton", w of "will", t of "trust") - read: as typed, repaired in the reading; checked: image, decode, transcription; the print was not seen here, but the corpus OCR of the print has the same six letters as the contributor (17 Dec 2026), which supports their being printed so (not independent proof: his lines 1-3 may start from the OCR); holes kept by the read bar; unresolved

## Remaining gaps

- The six repaired letters (you, you, twenty, Molton, will, trust): Blocker: needs-physical-access (the corpus OCR agrees with the contributor at all six, which supports their being printed so; only the gated Times Digital Archive image or a library copy could confirm them, and no other witness of the notice is known that could give the intended letters).
- The context (addresses, the four Franks) and the claim that no other notice of 1860-79 uses this key: Blocker: needs-physical-access (Morning Post 21 May and 9 June 1874, Shaw 1877, a search of the agony column; none opened here).
- Prior art: Palmer, The Agony Column Codes & Ciphers (2005), may already hold a reading: Blocker: needs-physical-access (printed book, not seen).

## Escalation

- [x] siblings: no sibling notice is known; the contributor's claim that no other notice of 1860-79 uses this key is not checked here; the other Times targets of this repository use other keys.
- [x] clear-pages: nothing clear belongs to the notice (the farewell above it is a different advertisement).
- [x] known-keys: no known key of the series exists; the contributor tried Vigenere, Beaufort and variant keys of 1-20 letters (his account).
- [x] print: the catalogue vetting (13 Dec 2026) searched DECODE, Cryptiana and Lasry and found nothing; Palmer 2005 is a printed book not seen by anyone here (kept as a gap) and so is the Times image. The corpus OCR of the print was compared with the transcription on 17 Dec 2026 (see above): it has the same six letters (support, not proof).
- [x] key-rebuild: the key was recovered from the ciphertext alone and replayed by `decode.py`.
- [x] retry: replay of the key by `decode.py`, 17 Dec 2026; the six letters retried against the corpus OCR the same day: it has the same letters, so they stay holes.

## Catalogue and ledgers

Catalogue 10609 was removed from catalogue.json on 17 Dec 2026 (integration commit c2c06838bd9), now that the notice is read; SOLVED_CATALOGUE row 717 carries it as KATE to FRANK ("catalogue 10609, removed"; the heading on the contributor's reading of the print, image not seen). No DECODE record is involved (the Times); nothing is queued for DECODE. Credit: Bex (`bex`, GitHub bexisbored), solution and new-cipher correction, issue #2564.
