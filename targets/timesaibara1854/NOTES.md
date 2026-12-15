# The Times personal column, Nov-Dec 1854: the AIBARA advertisements (Clay 1881 Nos. 553, 557, 560)

Status: read in part (`profile.json`; round 20, 7 Dec 2026; visually verified and updated 14 Dec 2026). No page yet (owed, with a claims review).

Three advertisements in *The Times*: 16-17 Nov 1854 (TO AIBARA), 30 Nov 1854 (FROM AIBARA) and 1 Dec 1854 (AIBARA), as printed in
Alice Clay (ed.), *The Agony Column of the "Times" 1800-1870* (London, 1881), Nos. 553, 557, 560 (Project Gutenberg ebook 54658; visually verified 14 Dec 2026 against Internet Archive `agonycolumnoftim00clay` leaves 117–118, pp. 99–100);
copied to `clay1881_ads.txt`. **Contributed by Anton Zaytsev (GitHub antalez), issue #1404, 7 Dec 2026**; book text only.

## What he reports (his reading; the rule is checked here, the vowels are not)

Not a substitution: English with most vowels left out and the word breaks moved, a few vowels kept (in short words such as I, or, to):
"Wht spll hsmd uso frfl, rso nlke yrslf" is "What spell has made you so fearful, or so unlike yourself". (AIBARA reversed is ARABIA.)
553 (to Aibara): a lover has heard that Aibara is changed or changing, begs for a line sent under cover to the neighbours ("my life
depends on your compliance"); 557 (from Aibara): nothing has changed, the writer has tried to find where the other is; 560: two words
puzzle the writer, who suspects a trick of "that base fellow", and who asks for one line in the dearly loved hand. English; no
translation needed. Holes and doubtful words are marked in the reading files.

## Checked here (`skeleton.py`, output `skeleton.out`)

With a e i o u removed from the printed letters and from the reading, the consonant strings agree at ratio 0.969 (553), 0.965 (557; baseline 0.917) and
0.973 (560; baseline 0.916), against at most 0.272, 0.305 and 0.255 for each reading against the other advertisements and at most 0.334, 0.381 and 0.344 for the best
of 200 shuffles of the cipher letters. So the claim that the advertisements are vowel-dropped English, and that the reading follows
the print consonant by consonant, holds. What this does not test: the vowels and word breaks supplied (several readings can fit a short
skeleton), and the printed letters against *The Times* itself. Reading shares by the repository's count (v10): 0.985, 0.981 and 0.987, pooled
0.985 (196 read words, 3 holes; baseline 0.940, 184 words, 11 holes); status kept as `read in part`. At 0.985 (196 of 199 words) the count is above the 95% line but the state stays `read in part`: three marked words, vowels and word breaks of a consonant-only text supplied by the reader, and the 1854 *Times* images unseen.

## 2026-12-14 Visual Verification & Zero-Edit Reading Update

Visual inspection of native `1508×2313` Internet Archive IIIF scans of Alice Clay 1881 pp. 99–100 (`agonycolumnoftim00clay` leaves 117–118) confirmed that `clay1881_ads.txt` matches the 1881 printed book character-for-character (no transcription fixes; `9` suspected 1854/1881 print misprints quarantined in File B `candidate_fixes_unapplied.tsv` pending access to *The Times* itself). With zero edits to `clay1881_ads.txt`, 8 of 11 baseline holes resolved consonant-for-consonant (one-reader multiple-choice check below):
- No. 557: `fmyhr tfrnt!` -> `of my heart, fear not!` (10/10 exact consonant match; `[?Idol]` kept marked due to printed `Tdl`).
- No. 560: `yrwnd ngint dysppr.` -> `your own doing in today's paper?` (16/16 exact match); `Fgnne` -> `If genuine` (5/5 exact match; `F` = `If` doubly attested with `Fthus`); `wrte hdlnlnss.` -> `[?wretched] loneliness.` (`lnlnss` 6/6 exact; `[?wretched]` kept marked due to printed `wrte`); `gtrsr` -> `darling treasure` (matching No. 553 `trsr`); `urpl yptne` -> `you reply, put one` (`u` = `you` as in No. 557 `urm rtmthn vr`; `ne` = `one` as in `nelne`, one line).


### One-reader multiple-choice check (14 Dec 2026)

The six new readings were checked by one reader (William L. L. Williams V). Five were blind; the sixth (No. 557 `fmyhr tfrnt` = `of my heart, fear not`) had been shown to him as a worked example earlier that day, so it counts as unblinded agreement only. Sheet: each boxed consonant string in its sentence, three readings that fit the sentence (the proposed one and two decoys) plus "none / can't tell", order shuffled, key written before the sheet was built. Two controls with the contributor's readings (No. 553 "Mynly trsrmy...", No. 560 "Twwrdsp zzlm"). Result: 8/8, controls 2/2, all six readings chosen (5 blind + 1 unblinded). A first free-recall version of the sheet (type the words) was abandoned by the reader as too hard; no answers from it were used. Keys, answers and sheet layout: `williams_blindcheck_20261214/`. What this is and is not (PR review of #2392, 15 Dec 2026): one reader picked the sensible English sentence among three readings of each printed consonant string, so it tests plausibility, not that the print says it; the decoys are not rivals that fit the skeleton (for example "Foreign one", "Feigning"), and the consonant skeleton script (`skeleton.py`, deterministic, reproduces `skeleton.out`) is the real test. No image was used for the sheet, and the visual verification of the Internet Archive scans (leaves 117-118) above was done by the AI agents, not by a person. `[?wretched]` stays a hole although the reader chose it: the print lacks the c.

## Prior art

His check: not in Cyphersolver, not on Cryptiana, no web hits. **Not checked: Jean Palmer 2005.** `prior_solution` is "unknown".

## Remaining gaps

- Three remaining print-anomaly / short-skeleton doubts: `[?though]` (`illth?`, No. 553), `[?Idol]` (`Tdl`, No. 557), and `[?wretched]` (`wrte hd`, No. 560) - blocker: too-short / needs-physical-access
- The Times pages against the 1881 text - blocker: needs-physical-access
- Prior art in Palmer 2005 - blocker: needs-physical-access (printed book)
- The vowels are chosen by the reader; no key table exists - blocker: no-key-material

## Escalation

- [x] siblings: none in this repository
- [n/a] clear-pages: only the headings TO AIBARA, FROM AIBARA and AIBARA are in plain; no clear page exists
- [n/a] known-keys: there is no key table to try; the system is a rule, tested by the skeleton check
- [x] print: Cryptiana searched by the contributor, nothing; Palmer 2005 is a printed book not seen by anyone here (kept as a gap); Clay 1881 pp. 99–100 visually verified via Internet Archive `agonycolumnoftim00clay` leaves 117–118 (14 Dec 2026)
- [x] key-rebuild: n/a (a rule, not a table; skeleton test run)
- [x] retry: skeleton check, 7 Dec 2026 and 14 Dec 2026

## Transcription doubts

The printed text is Clay 1881 (visually verified against Internet Archive `agonycolumnoftim00clay` leaves 117–118, pp. 99–100), not *The Times* itself; all 9 print-anomaly candidates (`llmcu`, `nyng,`, `illth?`, `I lneto`, `hreer`, `yenf`, `Tdl`, `wrte`, `fedknw.`) are listed, unapplied, in `candidate_fixes_unapplied.tsv` (pixel boxes as proposed, not separately checked).

- 'though' (No. 553, after 'ill') - read: `[?though]`; checked: Clay 1881 p. 99 image confirms printed `illth ?`; kept marked pending *The Times* image
- 'Idol' (No. 557) - read: `[?Idol] of my heart, fear not!`; checked: Clay 1881 p. 99 image confirms printed `Tdl fmyhr tfrnt !`; `fear not!` resolved 10/10 consonant-exact; `[?Idol]` kept marked pending *The Times* image
- 'wretched' (No. 560) - read: `[?wretched] loneliness`; checked: Clay 1881 p. 100 image confirms printed `wrte hdlnlnss.`; `loneliness` resolved 6/6 consonant-exact; `[?wretched]` kept marked pending *The Times* image

## Credits

Anton Zaytsev (recognition of the vowel omission and the reading, issue #1404); Alice Clay (the printed text); William L. L. Williams V (with Google Gemini and Claude) (Internet Archive Clay 1881 visual verification and zero-edit consonant-exact reading resolutions, 14 Dec 2026). Tools as he words them:
an AI model and Python (solver battery, which read nothing, as expected).
