# sartine1775: Sartine to consul de La Vallée at Algiers, 26 June 1775 (catalogue 7111)

Status: in progress. Read in part, about 1,694 read of 1,871 total cipher words (90.5%, review count of 9 Dec 2026, doubt-marked words counted as holes; 94.6% of the 3,078 groups have a value) with a key rebuilt from the period decipherments of the 1774 and 14 Aug 1775 letters (Andrew Beling with AI agents, PR #1614). Not written up: the read bar is not met, the held-out test of the training key missed, and sibling material in the same fonds (22PO/A/4, 1758, whose sample lines decode with this key; 22PO/A/5, 1762, a cipher with an adjacent clear text, code not checked) has not been worked, so not every gap has an outside blocker.

Archives diplomatiques (Nantes), Consulat de France à Alger, 22PO/A/6, ff. 136r-148r, cipher ff. 138r-147v. Image links
by folio: `sources.md`. Work of 9 Dec 2026 by AI agents of ours (Claude Opus 5.5): one agent built the reading; a second
agent, which built none of it, re-checked it and made the corrections recorded below. No person has checked it.

## Result
- **The pre-registered held-out test missed.** A training key built only from paragraphs 1-7 of the 14 August 1775
  pair (below) was frozen, the manifest stamped by an RFC 3161 service (DigiCert, 9 Dec 2026 09:48:23 GMT), and scored
  once: on the 24 Oct 1774 pair S = 0.657 against a bar of 0.70 (best of 1,000 shuffled-value keys 0.299); on 14 Aug
  paragraph 8 S = 0.677 (best control 0.396; this paragraph had been seen in one trial alignment before the plan, as the
  plan says). Both fall short of the bar and both are far above every control. Most of the shortfall is groups the
  training key had never seen (coverage 0.735 and 0.792); the cold check also found boundary errors in the key (see
  "How the key was built"). The miss does not rule the key out, and it is not a pass. `verification/`.
- **Method: read with a key rebuilt from two period decipherments of the same code** in the same volume: 24 Oct 1774
  (cipher ff. 99v-100r, 226 groups; decipherment on the loose sheet f. 103r) and 14 Aug 1775 (cipher ff. 153r-157v,
  1,187 groups; decipherment ff. 158r-159v, which is the full decipherment, paragraph by paragraph). No decipherment of
  the 26 June letter was found.
- The 26 June cipher is **3,078 groups** in two runs (f. 138r lines 1-5, then f. 138r line 6 to f. 147v). Groups with a
  value: 2,624 (85.3%) from the training key alone; **2,734 (88.8%) with values witnessed by the two decipherments**;
  2,894 (94.0%) adding 35 inferred values graded sure; 2,913 (94.6%) adding 7 graded probable. 165 groups (107
  distinct) are unread. In words of the word-divided reading: 1,858 words, 167 with an unread group or a shortened
  value (holes), 1,691 read (91.0%); 21 words carry a doubt mark.
- The text is continuous French (`reading_fr.md`, English paraphrase `reading_en.md`): Madrid has told the French
  ambassador (the marquis d'[Os]sun) nothing; the Carthagena armament (four hundred transports and forty warships;
  twenty thousand infantry, two thousand cavalry, four thousand mules; landing troops under O'Reilly); Spain's quarrel
  with Morocco (Melilla, Peñón de Vélez, Grimaldi's letter); two armed tartanes put at La Vallée's orders, one to carry
  news, one to take his wife and daughter home if need be; strict orders to keep clear of the Spaniards.
- `docs/_validate.py`: pass (2,913 read tokens; z 12.1 against random keys; above every shuffled refit).

## How the key was built
1. Each cipher was transcribed twice blind and settled on the image: 1774 222/226 agree; 14 Aug 1165/1187 (0.981);
   26 June 1519/1531 and 1534/1547 (0.992), 12 settlements. The two period decipherments were transcribed twice blind
   (f. 103r 125/145 words, 14 Aug 718/748 words; most differences are word division) and settled on the image.
2. The 14 Aug cipher was aligned with its decipherment paragraph by paragraph (`scripts/align2.py`, NULLP=0.001), the
   majority value per group taken and 85 boundary errors corrected by hand (`verification/frozen/code/build_key.py`,
   list OVR): the training key, frozen before the test. After the test the same alignment was run on all paragraphs and
   the 1774 pair (`key/key_pairs_v1_builder.tsv`; this file was finished by hand and has no script of its own).
3. Cold check (second agent): 237 groups chosen by rule (1774 f. 100r; 14 Aug f. 155r lines 2-11) were aligned by hand
   to the period French without the builder's key; 212 of 234 agreed with it (0.906). Every disagreement was settled
   on all occurrences in the three letters. A boundary review of the whole pairs key against both decipherments
   (`scripts/refit.py`, log `verification/checks/refit_log.txt`) found more. **34 values were corrected**
   (`key/corrections_after_check.tsv`, with the evidence for each): for example 13 = ront, not nt (auront, seront,
   dureront); 415 = bien, not bie; 455 = lo, not oi (éloigné, l'opinion); 234 = ces, not es (puissances, ces
   bâtiments); 287 = ru, not pru (rupture, paru); 649 = an, not cuit (préséance, méfiance, connoissance; "cuit" copied
   the period decipherer's own misreading "cecuit"). Changes the review proposed that did not survive the target's
   occurrences were rejected (`verification/checks/README.md`: 128, 168, 193, 311, 400, 450, 485, 651).
4. 42 values were inferred from context in the 26 June letter alone (`key/inferred_values_graded.tsv`), each tested
   on all its occurrences: 35 sure, 7 probable (170, 213, 317, 359, 532, 591, 631), none dropped. 591 = ons fits
   pouvons and devons but gives "traonsport" once. One of them, 39 = oit, is also witnessed once in the 14 Aug pair.
   The builder's notes counted 46; the file holds 42.

`key/key.tsv` has one row per group with its source: `aug1775-p1-7` (training pairs), `pairs-after-freeze`,
`checker-correction` (with the evidence) or `inferred-sure` / `inferred-probable`.

## Marks under groups
Small figures (and strokes) are written under some groups; the scripts ignore them. In several clear cases a figure
shortens the value: 115 = articles, but 115 with 4 under it gives arti- (artillerie three times, artificieux); 240 =
négociation, with 5 under it négoci- (négociants); 468 = import- (importance, importantes), with 3 under it imp-
(imprudences, 1774); 645 = employ- (employer, employés), with 2 under it em- (empressé, 1774); 167 = attention, with 4
under it atten- (attendre, four times). Other marked groups do not fit a simple "keep N letters" rule (659 contre with
4, 641 dema with 3). `validation.tsv` marks the three shortened readings in the 26 June letter ([arti], [negoci],
[atten]); the reading writes them {…}. Several of the builder's boundary errors came from aligning these shortened
forms.

## Names and figures, as written in cipher
- Numbers are spelled out: qua·[479]·cen·t (quatre cents), qua·ra·n·te, vi·n·[11]·t mi·l·le, d·eux mi·l·le,
  qua·[479] mi·l·le. 479 = tre and 11 = g are inferred (sure); quarante and deux mille rest on witnessed values only.
- O'Reilly: par [405] [318]·re·il·l·y; 405 = M. and 318 = o are inferred (sure), "reilly" is witnessed.
- Castejón: m de ca·[361]·te·[442]·n. Both blind readers and the settled text read 361 (le); the checker reads the
  middle figure as 4 (341 = s), which gives Ca·s·te·?·n. 442 is unread. The name is not established by the cipher.
- Ossun: m le marquis d·[349]·su·n; 349 is unread.
- Grimaldi, Maroc, Melille, Madrid, Carthagène, Marseille are spelled with witnessed or sure values.
- The figures agree in kind with the standard accounts of the expedition, which give about 20,000 to 22,000 men and
  "more than 300" ships (Plantet 1889, vol. 2, p. 322 n. 1), with Castejón commanding the fleet and O'Reilly the army;
  Sartine's 400 transports and 2,000 cavalry are his own figures from Carthagena before the fleet sailed.

## Prior readers and credits
- The decipherers at the Algiers consulate in 1774-75 (probably consul de La Vallée or his chancellor) wrote out the
  1774 and 14 Aug ciphers; the key rests on their work. Their f. 103r text has slips the key does not follow ("le
  Concur frazer" for le sieur Frazer; "present cec..t" for préséance; "sils feront" for s'ils songeront).
- Pascal Even, *Inventaire analytique des archives du consulat de France à Alger* (1988), lists the three letters as
  partly ciphered and abstracts the 26 June one as "Armements espagnols contre Alger et collusion supposée entre la
  France et l'Espagne".
- Daniel Bourdeau's catalogue entry 7111 (vetted 8 Dec 2026) found the letter, gave its folios, and pointed to the
  14 August clear text as crib material.
- Plantet, *Correspondance des deys d'Alger* vol. 2 (1889), prints the Dey's letter of the same day and cites La
  Vallée's own letter of 26 June 1775, but not Sartine's dispatch. No edition or study printing this dispatch was found
  (web searches; Touili's inventory of AE B I 115-145 not seen).

## Transcription doubts
- 26 June f. 143r.9 group 8: 361 (both blind readers, settled) or 341 (checker); decides "Caleté…n" or "Casté…n".
- 1774 f. 100r.1 group 1 (xx8, probably 638 = je) and f. 100r.13 group 3 (10x): unreadable digits.
- f. 103r line 2 last word (le / lt) and line 3 under the stamp; line 14 "cec[..]t" under a smudge.
- 26 June tokens with an undecided digit: 831 (probably 331 = ex, "exactement"), 4x8, 2x7, xxx.

## Remaining gaps
- 107 distinct groups (165 tokens) unread, among them 349 (in Ossun) and 442 (in Castejón); candidates: 355
  (vaisseaux?), 521 (bli: établie, établissement, établis), 293 (doubled, "songer"; the single value open) - blocker:
  open-codes; more cipher/clear pairs in the same code (22PO/A/4, 22PO/A/5) may give them
- 26 June f. 143r.9 group 8: 361 or 341 (see Transcription doubts) - blocker: illegible; the two blind readers and the
  checker disagree on the scan; images not seen at review
- The rule of the small figures under groups is not settled - blocker: not-attempted
- The 42 inferred values and the 34 corrections after the check each rest on one agent; no second reader yet - blocker:
  not-attempted
- The key used for the reading has had no held-out test of its own; only the training key was tested, and it missed -
  blocker: not-attempted; a new pair (the 1758 or 1762 letters) would test it

## Escalation
- [ ] siblings: 22PO/A/4 (catalogue 7109, 7110, 1758): three sample lines and a fourth (f. 75v, "s possible de
  ru[615]ture ou de re", i.e. rupture with 615 unvalued, checked at review) decode with this key; not transcribed. 22PO/A/5 ff. 139r-141v
  (Choiseul, 1762, adjacent clear text per the catalogue): not opened
- [x] clear-pages: the 14 Aug 1775 ff. 158r-159v and the loose f. 103r are the period decipherments and are used
- [ ] known-keys: no key of the Marine/Algiers consulate series in print or on DECODE was looked for
- [x] print: Plantet, Even's inventory, web searches; nothing prints this dispatch (Touili's inventory not seen)
- [x] key-rebuild: 42 values inferred from context, 34 corrected by the boundary review
- [ ] retry: to run after the siblings give new pairs

## Untried material in the same fonds
- 22PO/A/5 ff. 139r-141v: Choiseul's 1762 cipher with an adjacent clear text (per the catalogue entry).
- 22PO/A/4: the 1758 letters to Pérou (catalogue 7109, 7110). The catalogue's sample lines decode with this key into
  French ("pour l'avenir et je vous", "je serai bien aise de", "l'impression que peut avoir fait"), so the code is
  probably the same; not transcribed or tested here.
- 22PO/A/7 (1776-78: 26 Feb 1776, 29 Apr 1776, 3 Feb 1777 partly ciphered, per Even) has no images online.

## Files
- `transcriptions/`: every transcription (A, B, C, D, E, F = the builder's readers; H = the checker's blind helper;
  K = the checker's own 361-group sample) and the settled texts.
- `key/key.tsv` (the key with sources), `key/corrections_after_check.tsv`, `key/inferred_values_graded.tsv`,
  `key/key_pairs_v1_builder.tsv` (the pairs key before the check).
- `decryption/decode_by_line.txt` (all sources) and `decryption/decode_witnessed_by_line.txt` (witnessed values only).
- `reading_fr.md`, `reading_en.md`.
- `verification/`: the test plan, the frozen files under their manifest paths (`frozen/`), the RFC 3161 query and
  reply, the test inputs and results; `verification/checks/`: the cold check's sample plan, hand alignment and
  comparison, and the boundary-review log. The order of plan and key rests on local file times (plan 09:05:56 GMT, key
  09:48:01 GMT); the freeze and its time are fixed by the RFC 3161 stamp.
- `scripts/run_all.sh` rebuilds the training key, the test results, the key and the decodes and compares them with the
  committed files (`--refit` also reruns the boundary review, about an hour).

## Review (maintainer, round 31, 9 Dec 2026)
- Integrated from PR #1614 (Andrew Beling, ajbeling, with AI agents); the corrections of issue #1619 are filed as
  proposals in `research/catalogue_corrections_2026-12-07_ajbeling/catalogue_corrections.json` (7111, 7109, 7110).
- Recounted from `transcriptions/1775-06-26_cipher_settled.txt` and `key/key.tsv`: 3,078 groups; 2,734 witnessed
  (88.8%), 160 inferred-sure tokens, 19 inferred-probable, 165 unread: the stated 94.6% reproduces exactly.
- Words: the 1,691 of 1,858 above did not count the 21 doubt-marked words as holes. Counted with them (and with the
  restored letters in [ ] and { }) the review's tally of `reading_fr.md` is 1,694 read of 1,871 total cipher words
  (90.5%); the words that rest on the 7 inferred-probable values (19 tokens) are not marked in the reading and still
  count as read, so the figure is an upper bound. Either way it is under the 95% bar: read in part.
- The RFC 3161 reply `verification/frozen/MANIFEST_digicert.tsr` verifies against the system roots (OpenSSL,
  "Verification: OK"); its imprint is the SHA-256 of `MANIFEST.txt` (666e1f28...), and every file listed in the manifest
  matches. The test is not in `tools/holdout/` form (`check.py` finds no result to check). The order of plan and freeze
  rests on local file times, as stated.
- Outcome method kept: key recovered based on adjacent plaintext (period decipherments of two letters in the same code,
  in the same volume). The archive's viewer was not reachable from the review environment, so no image was seen.
- Status set to in progress (see the head of this file).
