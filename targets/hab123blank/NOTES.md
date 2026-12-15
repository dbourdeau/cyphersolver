# hab123blank: notes

This is catalogue 3807: ciphered recipes on the last leaf of a recipe book in Wolfenbüttel.
- **Shelfmark:** Herzog August Bibliothek, Cod. Guelf. 123 Blank., f. 59v, scan 00120. The facing index of recipes is scan 00119.
Status: in progress (read in part: 106 of 169 cipher words sure, 0.627, recounted 3 Dec 2026). The key K1 is **not validated**: the held-out measure failed (0.406 < 0.503; see prereg/RESULT.md). The 16 unresolved words and a new validation are still workable, and Butzmann puts the other cipher in ff. 23v–45r.

## Prior work and credits

- **Catalogue:** Hans Butzmann, *Die Blankenburger Handschriften* (catalogue of the Herzog August Bibliothek), p. 131, as quoted in the HAB online catalogue.
  - He reports the cipher on the last verso and in some earlier recipes, without a reading.
  - He is credited for the identification of the cipher.
- **Pointer:** the catalogue entry 3807 (Codex vetting, 23 Nov 2026) supplied it. No mapping had been tested there.
- **Images:** Herzog August Bibliothek Wolfenbüttel, http://diglib.hab.de/mss/123-blank/start.htm?image=00120.
  - The images were studied from the HAB's full-resolution files (max/00119, max/00120), fetched on 27 Nov 2026.
  - The scan bears a CC BY-SA badge in its footer, but the licence was **not confirmed** on a HAB web page.
  - So **no image or derivative is included in this folder**.
- **Earlier decipherments:** none found. The checks covered DECODE, Tomokiyo's list, Lasry's inventory, the catalogue, the leads, and the open pull requests and issues.

## System

K1 is a simple substitution:
- **Vowels** move one place: a→b, e→f, i→k, o→p, u→x.
- **Consonants b to m** are numbered: b=1 (written like j), c=2, d=3, f=4, g=5, h=6, k=7, l=8, m=9. The value k=7 is attested only in *schlacken* (L31).
- **Other letters:** n→o, p→+ (a cross-shaped t), r→t (a tau-shaped t) or r, s→d, t→c (also e), q→q.
- **Word division:** words are divided, and the cipher alternates with clear Latin and German.
- **Unresolved signs:** the big z (rare, with contradictory values) and the 4-shaped q (= f in *perfecte*, not separated from q in the transcription) are left open.

## How the work was done

1. Two blind transcription passes were made by AI agents, with no key hypothesis: blind/PASS-A.txt and blind/PASS-B.txt.
2. A third agent arbitrated their 38 discrepancies on enlargements. That agent had not seen the key.
3. The key was built on lines L01–L18 only. Line L18 was decoded while the key was being built; it lies outside the held-out portion, and this is declared in the PREREG.
4. The freeze was posted on #1023, and then the single measure was run: it failed.
5. The reading by sense of the whole page comes after the measure: reading.md and reading.tsv.

All work was done by Claude Opus 5.5 agents run by Brice Dudout.

## Count

`reading.md` and `reading.tsv`: 169 cipher words, **106 sure (0.627)**, 38 probable, 9 restored, 16 unresolved (recounted
3 Dec 2026 after the maintainer's review of PR #1027: sixteen words with a place the AI arbiter settled between look-alike
shapes are probable; *compositionis* and *capellarum* are one word each; *viginti* is probable. As first filed: 125 of 171).
Length unit: words. Weight sigils and clear cursive words are not counted.

## Remaining gaps

- validation of K1 - blocker: not-attempted; the held-out test of 27 Nov failed (0.406 < 0.503) and its portion is burnt. Next: a blind transcription of an unread portion with the same system (right column of scan 00098, recipes 55-67 on 00100), a new pre-registration with a corrected `groups.py` and a lexicon without key-portion words, then one measure.
- 16 unresolved cipher words (L08 dpecf9; L09 d+p8kbdbfe, bcfrff; L11 kxbf, tf_; L13 2pH; L16 6fe; L17 tf3xxk; L19 tkk; L31 d268k25c, qxt; L36 cf, +br, fer; margin 8+, 8kof) - blocker: illegible; probably single misread signs; a blind sign sheet (q / 4-shaped q / z / 2) could settle some.
- the other cipher of the volume (Butzmann: ff. 23v–45r; scans 00096 and 00098-00100) - blocker: not-attempted; the period table on 00096 was tested on 2 Dec 2026 against our frozen reading of f. 59v and failed (0.096, below random keys; reported on this PR, not in these files): the volume uses at least two systems.
- the big z and the 4-shaped q - blocker: ambiguous; contradictory values, not separated in the transcription.
- images - blocker: not-attempted; HAB licence not confirmed on a HAB page; none included.

## Escalation

- [x] siblings: the facing index (scan 00119) read; the other cipher pages of the volume located on 2 Dec 2026 (00096, 00098-00100), a period table on 00096 tested (failed)
- [x] clear-pages: the clear Latin and German around the cipher read and used as context
- [x] known-keys: the volume's own period table (00096) tested on 2 Dec 2026: not the key of f. 59v; no other key known
- [x] print: Butzmann's catalogue (p. 131) checked; no edition or decipherment found (DECODE, Tomokiyo, Lasry, the catalogue vetting)
- [x] key-rebuild: K1 rebuilt from the page (lines L01-L18); held-out test failed
- [ ] retry: a fresh blind transcription and freeze on 00098/00100; a blind sign sheet for the unresolved signs

## Transcription doubts

From the two blind passes and the arbiter (`prereg/frozen/transcription/ARBITREE.txt`, 38 discrepancies). The arbiter is an AI agent, so every word holding a place it settled between look-alikes is counted probable.
- tau-shaped t against cross + - read: two signs (r and p); checked: arbitration on enlargements; may be one letter
- d against b at the head of bcxt (saturnus) - read: d (bowl left of the stem); checked: arbitration; words probable where settled
- 9 against g against q / 4-shaped q - read: 9 = m in cipher groups, g only in clear; the 4-shaped q left with q
- b against 6 - read: by the stem (straight b, curved 6); often hard; checked: arbitration
- 2 against z against 3 against r rotunda - read: 2 small, z large with descender (rare, value open), 3 with two bowls
- e against c in fe (et) - read: e by sense; checked: arbitration
- x against barred t in fx (L10, L17, L18) - read: x (ex), the u not shifted; probable
- r against t after f; j against i against y - read: by shape where clear, else by sense (probable)
- grouped sigil fh / fk (weights) and isolated barred B - read: clear sigils, not counted

## Maintainer review, round 5 (3 Dec 2026, PR #1027)

The points of our 28 Nov review are answered: the sixteen arbiter-settled words are probable, *compositionis* and
*capellarum* are one word each and *viginti* is probable (recounted from `reading.tsv`: 106 sure, 38 probable,
9 restored, 16 unresolved of 169, 0.627); NOTES has `Status: in progress`, `## Remaining gaps` with blockers,
`## Escalation` and `## Transcription doubts`; the contributor's own reading_review is removed; steps are dated,
`outcome.key` is partial, the country is Austria (Salzburg?), and Butzmann is credited for the identification. Added
here: the reading_review (grade B, recorded by the maintainer review; the key failed its held-out measure, so the sense
of the post hoc reading is the only evidence), `holes` 63, the credit source. The 2 Dec test of the 00096 table is
reported on PR #1027 only, not in these files. Not checked: the transcription against scan 00120.
