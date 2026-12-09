# The Times personal column, Nov-Dec 1854: the AIBARA advertisements (Clay 1881 Nos. 553, 557, 560)

Status: read in part (`profile.json`; round 20, 7 Dec 2026). No page yet (owed, with a claims review).

Three advertisements in *The Times*: 16-17 Nov 1854 (TO AIBARA), 30 Nov 1854 (FROM AIBARA) and 1 Dec 1854 (AIBARA), as printed in
Alice Clay (ed.), *The Agony Column of the "Times" 1800-1870* (London, 1881), Nos. 553, 557, 560 (Project Gutenberg ebook 54658);
copied to `clay1881_ads.txt`. **Contributed by Anton Zaytsev (GitHub antalez), issue #1404, 7 Dec 2026**; book text only.

## What he reports (his reading; the rule is checked here, the vowels are not)

Not a substitution: English with most vowels left out and the word breaks moved, a few vowels kept (in short words such as I, or, to):
"Wht spll hsmd uso frfl, rso nlke yrslf" is "What spell has made you so fearful, or so unlike yourself". (AIBARA reversed is ARABIA.)
553 (to Aibara): a lover has heard that Aibara is changed or changing, begs for a line sent under cover to the neighbours ("my life
depends on your compliance"); 557 (from Aibara): nothing has changed, the writer has tried to find where the other is; 560: two words
puzzle the writer, who suspects a trick of "that base fellow", and who asks for one line in the dearly loved hand. English; no
translation needed. Holes and doubtful words are marked in the reading files.

## Checked here (`skeleton.py`, output `skeleton.out`)

With a e i o u removed from the printed letters and from his reading, the consonant strings agree at ratio 0.969 (553), 0.917 (557) and
0.916 (560), against at most 0.32, 0.31 and 0.26 for his reading against the other advertisements and 0.33, 0.37 and 0.37 for the best
of 200 shuffles of the cipher letters. So the claim that the advertisements are vowel-dropped English, and that his reading follows
the print consonant by consonant, holds. What this does not test: the vowels and word breaks he supplies (several readings fit a
skeleton), and the printed letters against The Times. Reading shares by the repository's count (v10): 0.985, 0.962 and 0.893, pooled
0.940, so read in part; the unmarked words are his confident readings, not key output.

## Prior art

His check: not in Cyphersolver, not on Cryptiana, no web hits. **Not checked: Jean Palmer 2005.** `prior_solution` is "unknown".

## Remaining gaps

- 560 'yrwnd ngint dysppr' and 'Fgnne', the end of 557 ('Tdl fmyhr tfrnt'), and the doubtful words marked [?] - blocker: too-short
- The Times pages against the 1881 text - blocker: needs-physical-access
- Prior art in Palmer 2005 - blocker: needs-physical-access (printed book)
- The vowels are chosen by the reader; no key table exists - blocker: no-key-material

## Escalation

- [x] siblings: none in this repository
- [n/a] clear-pages: only the headings TO AIBARA, FROM AIBARA and AIBARA are in plain; no clear page exists
- [n/a] known-keys: there is no key table to try; the system is a rule, tested by the skeleton check
- [x] print: Cryptiana searched by the contributor, nothing; Palmer 2005 is a printed book not seen by anyone here (kept as a gap)
- [x] key-rebuild: n/a (a rule, not a table; skeleton test run)
- [x] retry: skeleton check, 7 Dec 2026

## Transcription doubts

The printed text is Clay 1881 (Gutenberg), not The Times; there is no image to enlarge, so the checks are against the consonant skeleton of the reading (skeleton.out) only.

- 'though' (No. 553, after 'ill') - read: though; checked: image (none exists here: the text is Clay 1881 as on Gutenberg, no image of The Times was seen), decode (printed 'llth'); the vowels are his choice, doubtful
- 'Idol' and the gap after 'heart' (No. 557) - read: idol of my heart [...]; checked: image (none), decode (printed 'Tdl fmyhr tfrnt'); the end is unread
- 'yrwnd ngint dysppr' and 'Fgnne' (No. 560) - read: your [...] [...] despair / [...]; checked: image (none), decode (no confident reading from the printed letters); left as holes, 'despair' doubtful
- 'and loneliness', 'If', 'one' (No. 560) - read: as written; checked: image (none), decode (marked [?] by him; the vowels and word breaks are his, several fillings may fit the skeleton)

## Credits

Anton Zaytsev (recognition of the vowel omission and the reading, issue #1404); Alice Clay (the printed text). Tools as he words them:
an AI model and Python (solver battery, which read nothing, as expected).
