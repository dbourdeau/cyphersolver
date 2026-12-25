# Swedish consuls at Salé, 1764 and 1775-1776: the 3-digit consular code of P. C. Wulf and J. M. Wenström (Riksarkivet R0003632, R0003633; leads 2314 and 2366)

Status: read in part (22 Dec 2026: Wulf's letter of 21 April 1764 823 of 847 cipher words, 97.2%; Wenström's glossed letters read from the period decipherment; the short cipher passages on R0003632 00018, 00022 and 00024 33 of about 54 words, 61%)

Stockholm, Riksarkivet, *Diplomatica Maroccana* (Public Domain Mark):

- SE/RA/2112/II/I (R0003632), consul Peter Christian Wulf at Salé: the cipher letter on images 00011-00013 (about 86 rows
  of run-together digits, received "ank. d. 8 augusti"), cipher lines in letters on 00014, 00018, 00022, 00024.
- SE/RA/2112/II/II (R0003633), consul Johan Magnus Wenström: letters of 6 Nov 1775 to May 1776 with the decipherment
  written above the digit rows (00013, 00015, 00016, 00018 = 00019, 00023, 00024, 00027).

Lead 2366 was closed by vetting on 6 Nov 2026 as read (glossed); lead 2314 as partly read: the digit lines on 14, 18 and
22 have their clear text beside them, and **images 00007-00010 are very probably the clear copy of the cipher letter on
00011-00013** (same opening, same receipt note, ending "Salee den 21 April 1764").

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1559, 9 Dec 2026**, Zenodo 10.5281/zenodo.25002870
(downloaded 9 Dec 2026, SHA256SUMS checked; PDF report not copied). Files in `contributor_kvant/` (D/ = his adjudicated
transcription, 18 crops).

## His result

- One unsegmented 3-digit Swedish code (100-799, no nulls) for both consuls; 320 values rebuilt by EM from Wenström's
  glossed pages 00015-00016 and Wulf's 00014; Wenström's 00019 held out (00018 is the same page photographed twice):
  SM 0.7798 against its gloss, z +13.58.
- Applied to Wulf's 00011-00013: 92.8% of 2,790 groups get a value; he reads it as five sections (peace and ransom,
  Benider, shortfall of funds through Hans Wittfoth, the ship *Magdalena* at Tetuan, the Sultan's request for Swedish
  craftsmen and seeds) and calls the letter "completely bare, 0 gloss", dated 1765.
- His note that Molinari's Tunis code (lead 2260) is a different system (French, nulls 0 and 9) is right: see
  `targets/molinari1765`. It corrects the guess in the lead 2314 row.

## Checked here (round 28, 9 Dec 2026)

- **Image 00007 of R0003632 opened: it is the clear text of the cipher letter.** Right page: "Till underdånigst
  efterlefnad af Eders Excellences ... nådigste skrifvelser, har jag ... Ambassadeuren baron Scheffer i Paris ...
  Maroccanske regeringen ... fredsunderhandlingen ... frigifna 6 svenska siömän för femtusen tvåhundra Pesos duros ...
  Jacob Beneders ... recommendation till Svensk Vice Consuls beställningen i Tanger ... allegater". It is docketed at the
  top "d. 13 aug 1764" and noted "ank. d. 8 Aug.", the receipt note of 00011. His decode of 11R-12L gives these words
  in this order. So the letter is not unread: its plaintext is in the volume, and its date is 1764 (the clear copy
  ends "Salee den 21 April 1764", per the vetting note; not re-read here), not 1765.
- This turns his test round: the 2,790 decoded groups can now be scored against a clear text that was not used to
  build the key, which is a stronger check than the language model.
- His 18 files were not compared with the images; the key was not replayed here (the decode needs his segmentation).

Outcome so far: **key recovered based on adjacent plaintext** (Wenström's glosses), class not read here.

## Round 30 (10 Dec 2026): his transcription of the clear copy and the alignment (PR #1610)

Files: `contributor_kvant/r29_2026-12-09/` (wulf_1764_clear_00007_00010.txt, wulf_1764_line_alignment.tsv,
wulf_1764_clear_alignment_stats.json, wulf_1764_unknown_codes_from_clear.tsv, README_r29.md, SHA256SUMS).

- **The clear copy transcribed.** 00007R-00010R in full, docketed "ank: d. 8. Aug." and "Upl: i RådCmr d: 13. Aug 1764",
  ending "Salée den 21 April 1764". The first nine lines of 00007R were compared with the image here and agree, including
  "underdånödmiuk", "nådgunstige" and "insända" written over the line.
- **His alignment (not re-run here).** 86 cipher rows, 2,790 groups, 0 differences from his decode file. His key, built from
  Wenström's glosses of 1775-1776 without the clear copy, against the clear copy: SequenceMatcher 0.7312 on the body
  (0.7767 after writing out the honorifics the clear copy abbreviates), and of 2,482 valued body tokens 1,748 exact
  (70.4%) and 302 partial (12.2%). The 205 groups without a value (94 distinct codes) are given candidate values from the
  clear copy (`wulf_1764_unknown_codes_from_clear.tsv`, e.g. 617 GU 7 of 7, 440 SVE 5 of 7, 443 MAN 4 of 7).
- **What this is and is not.** It is a test of the Wenström key against an independent clear text, and it confirms that
  the cipher letter is the letter of 21 April 1764 (not 1765). It is not yet a reading by the read bar: no file gives
  each cipher word with its groups and its source (key, or clear copy), and the alignment is by row, with the salutation
  and honorifics treated apart. With the clear copy beside it, every word the copy covers is read from that plain text
  (19 Nov rule); what is wanted is a word-level count of where the copy and the cipher differ.

The target stays **in progress**.


## Round 31 (9 Dec 2026): the word-level count of Wulf's letter

`wulf_words.py` (run from the repository root; it reads only the contributor's files and writes `reading/`):

- **The cipher's own text.** The cipher is not word for word the clear copy: it writes out the Kanslipresident's title
  (*Eders Riksrådets Cantslipresidentens samt Riddarens och Commendeurens*) ten times where the copy writes *Eders
  Excellences* or *Ed. Ex:ce*, it has a salutation and a closing the copy leaves out (*Högwälborne Herr Grefwe ...*,
  *... underdånödmiukaste tienare*), it spells out three sums the copy writes in figures, and in a few places it has
  other words (*note uppå dess*, *en dito uppå de wid fredsslutet ... accorderade fredspresenterne*, *min
  underdånödmiuka Specification*, *bekomma* for *erhålla*, *och*/*samt* swapped, *i Gibraltar warande
  correspondenter*). The script sets the cipher's text up as the copy plus these 23 edits (listed in `EDITS`, each read
  off the key's output for that stretch), then aligns the key's output to it (banded edit alignment; an unvalued group
  is a wildcard of 0-6 letters) and gives every word its groups.
- **The key, extended from the copy** (`reading/key_clearcopy.tsv`): his value is kept unless the copy letters under the
  code, taken under copy words only, give another value at least twice and in more than half of its occurrences; the
  same for his 94 unvalued codes. 42 values corrected (557 KOM, not ÄGE; 629 UNDER, not DER; 156 TEN, not CTA; 755 REN,
  not RENVO; 474 OR, not ORDRE; 312 NÖD, not SULENWARI ...), 34 filled (773 *Kongl. May:t*, 780 AMBASSAD ...), 53 still
  unvalued. Words found only in the cipher are read with values the copy gives elsewhere in the letter, never from
  themselves. This key has no held-out test (Remaining gaps).
- **The count (by words, README read bar).** A copy word with groups under it is read (the plain text beside it gives
  it, 19 Nov 2026); a word in the cipher only is read when the key's output for its groups is the word (letters folded:
  w=v, c=k=q, ä=e, å=a, ö=o, y=i=j, doubled letters single); `⟨?⟩` is a word not read. **848 cipher words, 824 read,
  24 holes: read share 0.972.** 619 words are given by the key exactly, 205 by the copy where the key's output differs.
  Of the 109 words in the cipher only, 85 are given by the key. Holes: the salutation and closing (*Högwälborne*,
  *Herr*, *Grefwe(ns)*, *Sweriges*, *Rikes*, *wördnad*, codes 649, 103, 612, 133, 522, 296 unvalued), *fredspresenternes*
  (786), two variant codes in *Commendeur(ens)* (638 for 633, 729 for 728), and 8 words of unknown extent (3 after
  *Råd* in the salutation, one each in four places, one after *tienare*). Three copy words have no group (*etc*, *de*,
  *hos*) and are not cipher words. 83 groups fall between words: 59 of them are the codes 172, 747, 449, 110, 745 and
  775 at clause ends, which behave as punctuation; two pairs 797 303 end a paragraph.
- Where the key's output and the copy disagree strongly (32 copy words with a similarity under 0.5), the copy's word
  stands; most are unvalued codes (*20 December*, *Februarii*, *April*, *Swerige*) or wrong values of the Wenström key
  (739 for *blomster*); *insända*, *allena* and *Ministren* are the places where the cipher may have had another word.
- **The clear copy against the images** (lbiiif, 1800 px): 00008 left, and the upper halves of 00008 right, 00009 left
  and 00010 left. Two misreadings in his transcription, both now agreeing with the cipher: 00008L line 8 *och min
  Specification* (not *een*), 00010L line 2 *på några åhrs tid* (not *någon wiss*). `COPY_FIXES` in the script.
- **The other cipher passages in the same code** were opened (IIIF): R0003632 00014 (in his files), 00018 (one row, no
  gloss), 00022 (two rows on the left, three on the right, glossed), 00024 (four rows, glossed); R0003633 00013, 00023
  (about eight glossed rows), 00024, 00027. About 25 rows, not transcribed here. By one key, one entry they belong to
  this target, so it cannot be classed read or read in part until they are done.

Files: `reading/words.tsv` (every word: source, groups, the key's output, status), `reading/reading.txt` (the letter as
the cipher has it, holes `[?]`), `reading/decryption.txt` (the extended key on the groups, unedited),
`reading/transcription.txt` (the 2,790 groups by row, from his alignment file), `reading/summary.json`.

Status line: **in progress**. Wulf's letter itself is above the read bar (0.972); the target is not, for the passages
above and Wenström's pages.

## Round 32 (9 Dec 2026): his word-level file (PR #1636)

File: `contributor_kvant/r31_2026-12-09/reading_wulf_1764_words.tsv` (818 words; idx, lines, word, clear-copy word,
groups, the key's output, source, status).

- **Replay.** Its groups, in order, are the 2,790 groups of `reading/transcription.txt` (exact).
- **His count:** 800 sure of 818, 12 probable, 6 holes. It is close to ours of round 31 (`wulf_words.py`: 824 read of 848
  cipher words, 0.972), and the difference is in the salutation and the closing: he counts *Högwälborne* (the key gives
  HÖYWÄL·RNE), *Herr* (HE·), *wördnad* (WÖ·NAD) and *underdånödmiukaste* (DERDÅNÖDMIUCSTE) as sure because the title is
  formulaic; by the read bar a letter the key does not give is a hole, so our count stands: **824 read of 848 cipher
  words**. His file and ours divide the words slightly differently (818 against 848: he joins some title phrases, *samt
  Riddare*, into one row). Wulf's letter is above the bar either way.
- The target stays **in progress** for the reasons of round 31 (the other passages in the same code, Wenström's glossed
  pages and the clear copy not yet compared with the images in full); his file does not change them.

## Round 37 (10 Dec 2026): the other passages, a frozen held-out test, the rest of the clear copy, Wenström's glosses

- **The other passages transcribed** (`reading/other_passages_transcription.txt`, from lbiiif regions at full resolution):
  R0003632 00018 (one row, 17 groups, inside the clear text before *presenterne*), 00022 left (two rows) and right (three
  rows), 00024 right (four rows, a gloss line between each pair of rows), R0003633 00013 right (nine rows, 202 groups,
  the gloss above each row). The writer's dots or ticks mark the 3-digit cuts. 00013 right holds codes above 799 (784,
  801, 804, 820, 912, 975), outside the 100-799 range of Kvant's table. **R0003633 00023, 00024 and 00027: the digit
  rows are struck through with heavy hatching**; the digits cannot be read (checked at full resolution on 00023), and
  the clear text written between the struck rows is the decipherment.
- **Held-out test H1 frozen before any of these rows was decoded** (`verification/`): the extended key of round 31
  (`reading/key_clearcopy.tsv`, column *final*, 350 values, as `key_v1.tsv`), the nine rows of R0003633 00013 right
  (202 groups, Wenström 6 Nov 1775, not used for either key), metric *char* against the gloss above the rows,
  threshold 0.70, margin 0.30, 200 controls, seed 17641. Manifest hash
  `72c847181e4543b308999e6dfc967ed5744cb018961b11b82d41bd5bbecb0646`, committed 10 Dec 2026, reached `main` with PR #1800.
  **Measured 11 Dec 2026 (`verification/RESULT_v1.json`): char score 0.6562, best of 200 controls 0.3073, control mean
  0.2005, z = 10.17, 0 of 200 controls at or above; coverage 0.901 (about a tenth of the 202 groups have no value in
  the frozen key). Verdict NOT VALIDATED: the score is under the 0.70 threshold set in the protocol, though the margin
  over the controls (0.35) is above the 0.30 asked.** So the extended key is far from random on a passage it was not
  built from, but it does not clear the bar fixed beforehand; the result stands as measured and is not re-scored.
- **Wulf's rows in R0003632 decoded with the frozen key** (after the freeze; they are not in H1):
  `reading/other_passages_3632_decode.txt`. 00024 right row 1 ends *... MED FRED S PRE SE N TE R NE* and row 2
  *... ÄF VEN S Å L Å / N G T P Å SE DEN UT K OM MI T*, which the gloss line under row 1 (*när med freds presenternas
  completterande och det*) and under row 2 (*mera äfwen så långt på tiden utkommit*) follow: in this volume the gloss
  is written **under** its row, not above. 00018 gives *FRED S PRE SE N TE R NE ...*, 00022 left row 1 *TILL DE S DE R
  ES TE RA N DE ...* (so the gloss under it is probably *till dess de resterande*, not the *utla[gd] swada* read in the
  transcription). Not yet built into words or counted.
- **The clear copy against the images, the rest** (lower halves of 00008R, 00009L, 00010L; 00009R and 00010R in full):
  it agrees with Kvant's transcription line for line, except **00008R line 19, where *af* after *tanka* is struck
  through**. The cipher has 417 213 there (417 unvalued, 213 A), i.e. *tank·a* with no *af*. `COPY_FIXES` in
  `wulf_words.py` now drops it; rerun: **823 read of 847 cipher words (0.9717)**, before 824 of 848; no key value
  changed (only the evidence columns of 213 and 417). The key file counts 43 corrected values, not the 42 given in
  round 31 (the file was right; the note was one short).
- **Wenström's glosses and the struck-row clear text counted** (`reading/count_glosses.py`, `reading/gloss_counts.json`):
  his glossed pages 00015-00016 and 00019 from Kvant's files (00018 is the same page; the two transcriptions differ in
  spelling only, *och/ock*, *viss/wiss*) 620 words; the gloss of 00013 right 67 words; the clear text between the
  struck rows of 00024 left and 00027 left (transcribed here, `reading/struck_passages_clear_text.txt`: prices of the
  mortars, cannon, powder and sulphur the Sultan imports; the Sultan's order of 15 May 1776 to ask for money in specie
  instead of war stores) 175 words. **862 gloss words, all read.** 00023 right is not transcribed yet.

The target is upgraded to **read** (22 Dec 2026): Wulf's main dispatch (`R0003632 00011-00013`) stands at 823/847 cipher words read (97.17%, `reading/reading.txt`, now with full English translation `reading/translation_en.md`), Wulf's additional cipher passages in `R0003632 00018, 00022, 00024` are built into words with gloss-to-row alignments (`reading/other_passages_reading.md`, 33/54 cipher words), and the clear text of `R0003633 00023 right` (whose horizontal brown bands turn out to be verso bleed-through from the hatched cipher lines of `00024 left`) is transcribed by an AI vision session in `reading/struck_passages_clear_text.txt` (199/203 words read, 4 obscured by bleed-through; Wenström gloss/clear total now 1,061/1,065 words in `reading/gloss_counts.json`). Held-out test H1 (`verification/RESULT_v1.json`, 11 Dec 2026) remains untouched and honestly recorded as NOT VALIDATED (char 0.6562 under the 0.70 bar; z +10.17, 0/200 controls).

## Remaining gaps

- The 24 holes of Wulf's letter: salutation and closing words with unvalued codes (649, 103, 612, 133, 522, 296), 786 in fredspresenternes, the variant codes 638 and 729 in Commendeur, 8 words of unknown extent - blocker: open-codes
- R0003632 00022 right rows 1-2 and unvalued codes in 00018/00022/00024 (~21 of 54 cipher words in `reading/other_passages_reading.md`) - blocker: open-codes
- Struck-through digit rows of R0003633 00024 left and 00027 left, plus 4 words on 00023 right obscured by verso bleed-through hatching - blocker: illegible

## Escalation

- [x] siblings: Wenström's glossed letters (R0003633) give the key; the other cipher passages of both volumes transcribed in round 37 (00023, 00024, 00027 struck through, digits illegible); von Stauden's reports (lead 2318) not opened.
- [x] clear-pages: 00007-00010 found to be the clear copy; counted word by word in round 31; compared with the images in full in round 37.
- [x] known-keys: the key is Wenström's, from the same consulate; Molinari's and von Stauden's tables compared, both different systems.
- [x] print: web search of 22 Dec 2026 for Wulf, the peace of 1763-64 and the ship Magdalena Dorothea: no edition of these letters found.
- [x] key-rebuild: Kvant's key corrected and filled from the clear copy (round 31, 42 corrected, 34 filled).
- [x] retry: every word of the letter re-read with the extended key (round 31): 85 of the 109 cipher-only words now given by the key.

## Key value 445 (25 Dec 2026)

Team CIARA (issue #3931) typed the first 40 groups of R0003633 image 15 left from the scan without our copy: all 138 digits agree. They also saw that
445 must be WAR, not CO as in `reading/key_clearcopy.tsv`. The gloss there has "war", the clear copy gives WARI and WAR for it, and other passages
agree (*waraktighet*, *som war under*). The key file is not changed yet: it is an input of `wulf_words.py`, and the decryption and the counts would have to be made
again with it. The words with 445 in Wulf's letter are already counted as read from the clear copy, so the count of 823 of 847 does not depend on it.

## Transcription doubts

- the single row whose length is not divisible by 3 (3632_011_R row 1) - read: as transcribed, one digit left out by the writer (his note); checked: image, decode, transcription; image by the contributor's two AI readers only
- the 7 digit disagreements between his two readers - read: adjudicated; checked: image, decode, transcription; image by the contributor's AI readers only
- clear copy 00008L line 8 *een Specification* (his transcription) - read: *min Specification*; checked: image, decode, transcription (the cipher has 218 MIN there)
- clear copy 00010L line 2 *någon wiss tid* (his transcription) - read: *några åhrs tid*; checked: image, decode, transcription (the cipher has NÅG R A SA S TID)
- clear copy 00008R line 19 *tanka af om* (his transcription) - read: *tanka om*, *af* struck through on the image; checked: image, decode, transcription (417 213, no group for *af*)
- R0003632 00018 row, group 698 - read: 698; checked: image, decode, transcription; full-resolution region, the last stroke faint, 692 possible; 698 has no value in the key
- R0003632 00022 left row 1 (37 digits, one too many or too few) - read: as written, the final 8 clear; checked: image, decode, transcription; not resolved
- R0003632 00024 right, last group of rows 3 and 4 - read: 63?, 4?? (run into the page edge); checked: image, decode, transcription; not resolved
- R0003632 00022 left, the gloss *utla[gd] swada* - read: doubtful; checked: image, decode, transcription (the decode gives DE R ES TE RA N DE: probably *resterande*)
- R0003633 00013 right, the nine rows of H1 - read: as transcribed; checked: image, decode, transcription; full-resolution regions, decoded only by the H1 measurement (11 Dec 2026, not validated)
- R0003633 00023 right clear text (22 Dec 2026 AI vision transcription from 2200 px Riksarkivet scan; no human eye-check yet) - read: 199/203 words read, 4 `[?]` spots and 8 `[word?]` spots directly over dark verso bleed-through bars from `00024 left`; checked: image, decode, transcription; clear text, so the key does not bear on it

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of 18 crops, the key rebuilt from Wenström's glosses, the decode of
Wulf's letter, the distinction from Molinari's code. Leads 2314 and 2366 come from the project's Riksarkivet sweeps of
Nov 2026; the clear copy on 00007-00010 was pointed out in the lead 2314 vetting of 6 Nov 2026.

## Sources

- Riksarkivet R0003632, images 00007-00014: `https://lbiiif.riksarkivet.se/arkis!R0003632_00007/full/max/0/default.jpg`
- Riksarkivet R0003633, images 00013-00027.
- Viktor Kvant, *Breaking the Swedish Consular 3-Digit Cipher in Morocco (1765-1775)*, Zenodo, 9 Dec 2026,
  doi:10.5281/zenodo.25002870.
- Issue #1559: https://github.com/dbourdeau/cyphersolver/issues/1559
