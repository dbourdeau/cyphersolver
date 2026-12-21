# valliere1767 — Vallière to Praslin, Algiers, 30 Dec 1767 (AN AE/B/I/133 ff. 119r-135r, catalogue 540)

Status: decoded, not read (as asked in #2819). Cipher words counted: 1,629; **sure 1,302 (79.9%)**, probable 252 (15.5%), restored
33 (2.0%), unresolved 36 (2.2%), "Q" 5 (0.3%), the four-digit group 2529 not resolved 1 (0.1%); sure + probable 1,554 (95.4%).
Not solved; no person has read it as sentences. Recount of 21 Dec 2026 after review (PR #2927): the earlier 1,624 words and
80.2% left out the 5 Q words and counted 2529 as sure.

**Q** = a word whose code group is marked "?" in the transcription (group on review plate 53-alger, still doubtful after the
plate: f121r.02 quelque, f124v.16 rien, f129v.05 pût, f130v.01 d'oublier, f131v.09 intérêt). The decode is shown in
words.tsv but the word is counted as a gap, neither sure nor probable. **2529** (f122r.10, `2529''`, four digits, written
larger, double stroke above) is a number of livres, not a code value in either key: it has no value in key.tsv, is listed
as unresolved here, and words.tsv still marks it S (no value); it is not counted sure.

## Document
Vallière, French consul at Algiers, to the duc de Praslin, "a Alger le 30. Decembre 1767", dispatch no. 86, sent by way
of Mahon; 17 leaves of mixed clear and cipher. Reproduction ordered from the Archives nationales (Nov 2026), private
research use: no image here or anywhere in this repository. Inventory: "Document non décrypté pour la partie chiffrée".

## Code and key
The numerical code of targets/sartine1775 (values 1 to about 680). key.tsv is the merged key used here (500 codes):
values of sartine1775 key_v3 (Andrew Beling, #1619; 1762 values transcribed by Craig Vander Galien, PR #1889) and of a
key built independently on this letter from the sense (Nov 2026, frozen before key_v3 was seen); 243 of 286 shared
codes agree. The 27 conflicts are decided one by one in key.tsv (column source/decision); a word resting on a decided
conflict was never counted sure unless confirmed as below. 170 = mon (7 of 7 places here) is now confirmed by PR #2907.

## Files
- transcriptions/transcription.txt — the code groups, line by line, with the clear passages in [brackets]; conventions in
  its header (`/3` figure under a stroke, `''` double stroke, `,` comma under a group, `?` doubt).
- key.tsv — code, value, source and decision.
- texts/words.tsv — every cipher word: block, line, folio, reading, groups, decode, status (S sure, P probable, R
  restored, I unresolved), reason. This is the count above.
- texts/reading_fr.md — the French text with word marks (v6 text; 117 words marked probable there are sure in words.tsv).

## 21 Dec 2026: second model reading (Claude Fable 5.2 through the API)
The 169 lines holding a probable, restored or unresolved word were cut into strips and given to Claude Fable 5.2 without
any of our digits, words or statuses. It transcribed the digits first (fixed before it saw any value), then decoded its
own transcription with a code -> value list only, and cut it into words, grading each. Digits agree on 1,234 of 1,343
aligned groups (most differences: strips one line off or cut at the edge). The rule fixed before the count: a probable
word becomes sure only if Fable read the same codes, all with high confidence, AND read the same word from them. 115 words
pass; 2 more (démontrer, montré) depended only on 170 = mon. One deviation: the format example of the prompt named an
alternative "354|355" taken from our review list. Fable's proposals for codes absent from both keys (97 "difficulté",
555 "l'Océan", 92 "quar-") are noted, not counted.

## Remaining gaps

- 36 unresolved words (codes 97, 630, 300, 555, 116, 561, 120, 442, 452, 392, 534, 579, 453, 391, 354, 92, 115, 485) - blocker: open-codes; absent from both keys, one or two occurrences each
- 5 Q words and the group 2529 (6 places) - blocker: illegible; groups still marked "?" after review plate 53-alger (2529: a four-digit number, no key value)
- 252 probable words - blocker: workable; 154 differ from the decode only by spelling, the rest rest on one-occurrence values or decided conflicts
- reading_review - blocker: workable; read by its author and re-read in part by a second model, no person has read it as sentences

## Escalation

- [x] siblings: targets/sartine1775 (same code) and its key_v3 opened and merged (PR #1889, #1619, #2907)
- [ ] clear-pages: the same bundle holds f. 136r (enciphered état des donatives secrètes) and f. 137r (its plaintext), not used here; no period decipherment of this letter in the volume
- [x] known-keys: sartine1775 key_v3 merged with the key built on this letter; 243 of 286 shared codes agree, 27 conflicts decided one by one
- [ ] print: no printed edition or calendar searched for this letter (only the AN inventory note: "Document non décrypté pour la partie chiffrée")
- [x] key-rebuild: key built from the sense alone (key_v5b, frozen before key_v3 was seen), then merged; no annealing or EM run
- [x] retry: 169 doubtful lines re-transcribed and re-read blind by Claude Fable 5.2 (21 Dec 2026), 115+2 words moved to sure

## Credits
Andrew Beling (ajbeling) and Craig Vander Galien for key_v3; Brice Dudout with Claude Opus 5.5 agents (transcription,
key, merge, reading); Claude Fable 5.2 through the API (blind re-transcription and re-reading of the doubtful lines).
