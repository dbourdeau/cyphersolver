# Pre-registration: 7142 collated with item 10, and a held-out test of the new values (K4), 11 Dec 2026

Written before item 10 was transcribed for this work and before any alignment of 7142 with item 10 was made.
AI agent (Claude Opus 5.5) with one key-blind helper; local only. Target: upstream `targets/qingwu1909` (main 60df7c7).
Answers the round-31 review of PR #1616: "collate 7142 with item 10 character by character ... Please timestamp the
next frozen test".

## Inputs (fixed now)
- 7142 cipher: upstream `data/settled_7142.tsv`, column `settled` (body = groups after the 午 marker, as in
  `scripts/heldout_test.py`'s rule; the header groups are excluded).
- K1: upstream `frozen/K1_wu_key.tsv`, entries graded A or B (unchanged).
- Item 10 (vol. 7 part 01 p. 25, Foreign Ministry 咨 to Duanfang, Guangxu 34/7): transcription A by the lead agent and
  transcription B by a helper that sees only the image, settled on the image (a character is settled only where the
  image decides it; otherwise it stays [a/b] and counts as unknown). The quoted telegram is the stretch from 據 (after
  接准電稱) to the end of the quotation (the words before 等因 / 除 that close the quotation); its exact limits are
  recorded with the settled file before alignment.

## Collation (step 1)
Align the quoted text with the 7142 body using upstream `scripts/nwalign2.py` (seed = K1 A/B), no skipped index unless
the alignment fails to start, recorded if used. Report: groups aligned to a character (match columns), groups facing a
gap, characters facing a gap; and for the 88-or-so groups that K1 decodes, how many give the aligned character
(identical, or identical up to the variant pairs 烟/煙, 于/於 listed now). This is a measurement on text already used
for K3 and K1 checks, not a test.

## K4 (step 2)
K4 = every (group -> character) pair from a match column of the alignment whose group is NOT in K1 (A/B) and NOT in
K3 (`data/K3_wu_key.tsv`), the character being a settled character. If a group faces two different characters, it is
dropped. K4 is written to `freeze/K4.tsv`, hashed, and the hash time-stamped (RFC 3161, DigiCert over http) BEFORE step 3.

## Held-out test of K4 (step 3)
Held-out telegrams: 7146, 7147, 7152 (bodies by `heldout_test.py`'s rule, from upstream `transcription_B/T<cat>.tsv`,
primary reading). 7151 reported separately (it was seen during K1's development).
- Decode each body with K1 (A/B) + K4. Count K4 pairs: adjacent decoded pairs in which at least one character comes
  from K4. A hit: the two-character string occurs in the reference text R = the T267 clear copy (upstream
  `data/T267_clear.txt`) + item 8 (`data/item8_taotai_clear.txt`) + the settled item-10 transcription.
- Score = hits / K4 pairs, pooled over the three telegrams.
- Nulls (1,000 each, seed 20261211): (a) K4's characters permuted among K4's codes; (b) K4's codes replaced by codes
  drawn at random from the codes of the three bodies that are in neither K1 nor K4, with K4's characters.
- **Pass: pooled score >= the maximum of null (a) AND >= 3 x the mean of null (b), with at least 15 K4 pairs.**
  Fewer than 15 K4 pairs: undecided. A miss is reported first.

## Disclosure
The lead agent has read the qingwu1909 NOTES, the cold check of 9 Dec 2026 (which quotes item 10's opening
光緒三十四年七月十八日接准電稱據滬道電稟日領函稱 and its closing 查美國發給在滬開萬國禁煙大會已否照會鈞部作何預備祈電示飭遵),
and has viewed p. 25 at page size once, today, before writing this. It has not opened the 7146, 7147, 7151 or 7152
readings in this session.
