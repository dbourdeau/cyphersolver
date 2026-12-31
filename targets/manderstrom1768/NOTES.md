# Christopher Manderström to Duke Karl, Stockholm, 27 October 1768: Swedish syllabary cipher postscript with its gloss (Riksarkivet K 370)

Stockholm, Riksarkivet, *Kungliga arkiv, Hertig Karl d.y.*, SE/RA/710003/03/010/K 370 (image series A0073765, Public
Domain Mark), images 00039-00040. A plain Swedish letter (00039 to 00040 left, dated *Stockh. d. 27. Oct. 1768*, signed
*C: Manderström*) about a commission at the goldsmith Suther's workshop, run by Hr. Halk; on 00040 right, twelve lines of
three-digit groups with the decipherment written under every line in another hand.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1556, 9 Dec 2026**, with a Zenodo deposit:
10.5281/zenodo.25002845 (downloaded 9 Dec 2026, SHA256SUMS checked; PDF report not copied). Files in `contributor_kvant/`.


## The system (his table, `key.tsv`)

- 55 three-digit values, all ending in 01-29: rows 2-9 run alphabetically a to v (201 a, 213 al, 217 an ... 909 va); row 1
  has U-syllables (101 Up, 106 ut) and two person codes (121 C., 125 B.H.). His Kendall tau 0.9922 (z = +10.16) for the
  alphabetical order; one value out of order (521 ick, between 514 ja and 604 in).
- Word separators 000, 0x0, x0x, xxx (one between every word).
- å, ä, ö written as a ring or two dots over the group (817° rå, 708¨ nä, 626¨ lö); every such
  group on the page has its mark (817° four times, 708¨, 909¨, 626¨; checked on the scan 31 Dec 2026, issue #3821).
- Two writer's slips in his reading: 507 where *henne* wants 707 (nn), 818 (re) where *korset* wants 815 (r). Both are in
  the gloss as *henne* and *korset*, so they are not holes.

## Checked here (round 28, 9 Dec 2026)

- The IIIF image of 00040 opened at full size: the twelve cipher lines and the gloss under them agree with
  `transcription.txt` and `contemporary_gloss.txt`; the struck-out group in line 10 between 817 and 706 is left out, as he
  has it; line 11 begins with 319 (blotted, his reader B saw 399).
- `decryption.txt` is the table applied to the transcription, unedited: it gives the gloss word for word up to spelling
  (the marks over the groups are not applied: raka/råka, fran/från, namde/nämde, glommer/glömmer, van/vänn; koreset/korset, henn*e/henne).
- 48 cipher words, all given by the gloss. `docs/_replay.py`: the key reproduces the reading with 909 declared as va or
  wa (*Wanoch*) and one marked letter, *ko[r]set* (the writer's 818, re, where the gloss has r); `reading.txt` spells *til*
  and *vän* as the cipher does (the gloss has *till*, *vänn*). Read share 0.979, 47 of 48 words by
  `research/reading_audit/v10_relabel.py` (the marks "a. C." and "a. C. D. u" declared as clear markup and not counted), the
  marked letter counted as a hole although the gloss gives the word.
- Statistical test (`docs/_validate.py`, sv-modern): underdetermined (162 tokens, 2.7 per type); a syllabary this short
  cannot be told from a fitted key by a letter model. The gloss is the verification.

## Check by Jacob Houtrouw (issue #3821, 25 Dec 2026)

Blind copy, twice: 161 of 162 groups the same as the transcription here. His differences were looked at in review on
31 December 2026 on the full image of 00040 (address under Sources) and all hold:

- line 9, *det*: 829, not 827. The tail of the last figure runs far below the line, as in the 9 of 319 before it and of
  829 in *korset*; the 7s of 427 and 817 are short. Round 28 had read a 7 here, wrongly.
- the ring stands over 817 also in line 3 and twice in line 10 (filled with ink or open, close under the gloss above),
  and two dots stand over 909 in line 11 (*vän*).
- line 12 ends "a. C. D. u": a large C with a flourish, written over something, before the D.

He cuts *skickade* as ki + ck where the table has k + ick (615, 521); the page cannot decide it.

Outcome: **read from existing decipherment**, class read, key recovered (rebuilt from the gloss), codes open 0.

## Prior art

The gloss on the page is the decipherment of the time. No edition was searched. His DECODE check (415 Swedish records, no
hit) is his record. The identifications of B.H. as Brita Margareta Horn and of C. as Duke Karl are his and are not
checked here.

## Remaining gaps

- the marks "a. C." (line 8) and "a. C. D. u" (line 12) among the numbers - blocker: too-short; not numbers of the table,
  left as written

## Escalation

- [x] siblings: the plain letter on 00039-00040 left is the cover letter; no other cipher in K 370 was opened here.
- [x] clear-pages: the gloss on 00040 right is the decipherment.
- [n/a] known-keys: the table is rebuilt from the gloss.
- [ ] print: not searched.
- [n/a] key-rebuild: every word is glossed.
- [n/a] retry: nothing unread.

## Transcription doubts

- 507 (line 6) - read: 507; checked: image, decode, transcription (his reader B: "unmistakably 507"); a writer's slip for 707, the gloss has *henne*
- 818 (line 7) - read: 818; checked: image, decode; the gloss has *korset*, a writer's slip
- 319 (line 11, first group) - read: 319; checked: image, decode, transcription (B saw 399, blotted); *frånvarande* wants de = 319
- 829 (line 9, in *det*) - read: 829; checked: image, decode, transcription (both his readers, and the blind copy of issue #3821); round 28 had read 827
- struck group (line 10, after 817) - read: left out; checked: image, decode (420 817 706 gives fran, the gloss *från*, with nothing missing); inked out by the writer

## Credits

Viktor Kvant (Precatio), with AI agents: found the letter, transcription, table rebuilt from the gloss, translation.
Jacob Houtrouw, with an AI agent (issue #3821): blind copy; 829 in line 9, the marks over 817 and 909, the C in line 12.

## Sources

- Riksarkivet A0073765, images 00039-00040: `https://lbiiif.riksarkivet.se/arkis!A0073765_00040/full/max/0/default.jpg`
- Viktor Kvant, *Christopher Manderström's 1768 Swedish 9x29 Syllabary Cipher to Duke Karl (Riksarkivet K 370)*, Zenodo,
  9 Dec 2026, doi:10.5281/zenodo.25002845.
- Issue #1556: https://github.com/dbourdeau/cyphersolver/issues/1556
