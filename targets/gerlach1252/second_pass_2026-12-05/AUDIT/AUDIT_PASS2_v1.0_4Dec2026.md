# Gerlach MS.309 pass-2 read-word audit v1.0 (4 Dec 2026)

Malcolm McBratney (Brisbane), working with Claude (Anthropic). AI session only; no person has checked the words or the judgements. A separate, disclosed check: no batch file was edited, re-run or re-frozen. Batches D, E, F, G, H, J, M (batch I found the faults and is already corrected).

## Bottom line

- **Fault 1 (auto rule takes back a pass-1 partial correction): 2 words, both in H.** 72.05 innerthalb (real period form) and 73.12 quot (doubtful). H's own pass-2 notes already disclose both. No non-word was read this way in D, E, F, G, J or M.
- **Fault 2 (line-start call made against the judge's line): none.** 116 image-check rows touch the first word of a line that continues a word from the line above. In every one the call fits the continued word, or the joined word is already a hole.
- **The same scan found 4 more read non-words or doubtful forms, all pass-1 plain words** (outside the two named faults): H 76.05 putrfactionem, H 78.22 permauens, J 93.22 ge (catchword); doubtful H 78.15 ggen, H 78.06 feuchtigeit, H 78.14 dennest, D 22.16 nich.
- **No batch changes pass/fail.** H passes on every variant (lowest 892/928). J stays a fail (4 or 5 short). Page results change: H p.76 and J p.93 drop to 1 short, H p.78 to 3 short with the doubtful cases.

## Per-batch figures

need = ceil(0.95 x words). "Not a word" = cases judged not a word made holes. "+ doubtful" adds the doubtful cases.

| Batch | Words | Read (frozen) | Need | Frozen | Cases (not a word / doubtful) | Read, not-a-word as holes | Read, + doubtful | After |
|---|---|---|---|---|---|---|---|---|
| D | 993 | 971 (97.78%) | ceil(943.35) = 944 | pass +27 | 0 / 1 | 971 - 0 = 971 | 971 - 1 = 970 (97.68%) | pass, pass |
| E | 747 | 724 (96.92%) | ceil(709.65) = 710 | pass +14 | 0 / 0 | 724 | 724 | pass |
| F | 830 | 796 (95.90%) | ceil(788.5) = 789 | pass +7 | 0 / 0 | 796 | 796 | pass |
| G | 857 | 813 (94.87%) | ceil(814.15) = 815 | fail -2 | 0 / 0 | 813 | 813 | fail -2 (unchanged) |
| H | 928 | 898 (96.77%) | ceil(881.6) = 882 | pass +16 | 2 / 4 | 898 - 2 = 896 (96.55%) | 898 - 6 = 892 (96.12%) | pass +14, pass +10 |
| J | 1206 | 1142 (94.69%) | ceil(1145.7) = 1146 | fail -4 | 1 / 0 | 1142 - 1 = 1141 (94.61%) | 1141 | fail -5 (unchanged fail) |
| M | 416 | 403 (96.88%) | ceil(395.2) = 396 | pass +7 | 0 / 0 | 403 | 403 | pass |

J with 'ge' dropped as a not-word instead of a hole (the better treatment for a catchword): 1142 - 1 = 1141 / (1206 - 1 = 1205) = 94.69%; need ceil(0.95 x 1205) = ceil(1144.75) = 1145; fail -4, as frozen.

**Page effects** (need = ceil(0.95 x page words)):
- H p.76: 96 - 1 = 95 / 101; need ceil(95.95) = 96. Frozen pass, now fail -1 (putrfactionem).
- H p.78: 124 - 1 = 123 / 129; need ceil(122.55) = 123. Pass +0 (permauens). With the 3 doubtful cases: 124 - 4 = 120, fail -3.
- H p.73: 74 - 1 = 73 / 75; need ceil(71.25) = 72. Pass +1 (quot, doubtful).
- J p.93: 84 - 1 = 83 / 88; need ceil(83.6) = 84. Frozen pass, now fail -1. If 'ge' is dropped: 83 / 87, need ceil(82.65) = 83, pass.
- D p.22: 91 - 1 = 90 / 93; need ceil(88.35) = 89. Pass +1 (nich, doubtful).
- Pages passing: H 8/10 frozen, 7/10 not-a-word, 6/10 + doubtful. J 6/10 frozen, 5/10 (6/10 if 'ge' dropped). D, E, F, G, M unchanged (9/10, 7/9, 7/10, 5/10, 4/4).

## Case list (AUDIT_PASS2_cases_v1.0_4Dec2026.tsv)

| Batch | page.line | Fault | Read form | Pass-2 decode | Pass-1 form (decoded) | Judgement | Reason |
|---|---|---|---|---|---|---|---|
| H | 72.05 | F1 | innerthalb | innerthalb | ⟨innerthalb⟩ (inmerthalb) | real word | m for n corrected, t left; innerthalb is a period form; H notes say the image confirms the t |
| H | 73.12 | F1 | quot | aqua quot \| fit | ⟨quot⟩ (puot) | doubtful | p for q corrected, t for d left; a common t-for-d spelling, but batch I made the same form a scribal hole |
| H | 76.05 | other | putrfactionem | putr \| factionem | putrfactionem | not a word | Latin putrefactionem, e left out; the strict rule holes this class elsewhere |
| H | 78.22 | other (line start) | permauens | perma= \| uens | permauens | not a word | aqua permanens wanted; the u is 78 L23 sign 0, not an image-check target; **needs image** (4U or H) |
| J | 93.22 | other | ge | ge | ge | not a word | catchword for p.94 'geleichwol' (pass-1 note 5), counted again at 94.01 |
| H | 78.15 | other | ggen | ggen | ggen | doubtful | gegen with e left out (or a lost abbreviation mark); judge accepted it as period spelling; **needs image** for a mark |
| H | 78.06 | other | feuchtigeit | feuchtigeit | feuchtigeit | doubtful | no k; the hand writes feuchtikeit at 78.08 |
| H | 78.14 | other | dennest | dennest | dennest | doubtful | no known form; judge's own judgement call |
| D | 22.16 | other | nich | nich | nich | doubtful | 'und nich zu klein'; attested ENHG/LG form, but batch M holed the same form (123.02) as strict |

## Method

1. **Read words**: parsed every frozen pass-2 body (`reading_<B>_pass2_body.md`) into words by the batches' own marks (plain = read; `<..>`, `?`, `[?]`, `!` = hole; `{..}`, notes and '(end mark)' not words; F's '⟨zu X⟩' one word). The parse reproduces every frozen count exactly (D 971/993, E 724/747, F 796/830, G 813/857, H 898/928, J 1142/1206, M 403/416). Each word is paired with its first-pass token and, for marked words, with the decoded form, target and note in the batch's own `marked_/reconcile_/words_` tsv.
2. **Fault 1**: every read word that was marked in pass 1 (722 words, D-M) was looked at by eye, with its decoded form; every pass-1 note naming a second slip "left as decoded" was traced (H has three: innerthalb, quot, anfengllich; anfengllich is already a hole). No partial correction exists in D, E, F, J or M notes (their notes give the decoded form only); every read form there is a word.
3. **Other read non-words**: every read form occurring 4 times or fewer over the eight bodies (1591 of 1841 forms) was looked at by eye; the 250 commoner forms were scanned as a list. As a second screen, the project lexicons (`wt-gerlach/lang/lexicons/de`, `la`) flag 522 read words in D-M; all were reviewed. Nearly all are period spellings, Latin pharmacy terms or the hand's -gck forms. Every read word was also matched against its line's pass-2 decode: all are whole words, or differ only by the decode's word spacing or a line or page end, except J 92.01 'werd' where the decode gives 'werde' (both words; no effect). No loose match gives a non-word.
4. **Fault 2**: a continued word = the line's last word runs past the decode's last word (or the decode ends in '='). For each, every image-check row on a sign of the next line's first word (D, G, H, M: `CHECK_DRAFT.tsv` token index; E, F, J: lettered-sign index) was listed with the judge's two lines and the call's note (`AUDIT_PASS2_linestart_v1.0_4Dec2026.tsv`, 116 rows). 84 rows: the call fits the continued word. 31: the joined word is already a hole. 1 (M 122.18): not a continued word.
5. **Not done**: no image was opened or fetched. Two cases are listed as 'needs image'. Line-start signs of continued words that were not image-check targets were not re-called (H 78.22 permauens is one of them and was found by the word scan).

## Notes

- H 72.05 and 73.12 are already disclosed in `H/NOTES_H_pass2.md` line 31, with the 896/928 sensitivity. The audit adds that batch I holes the same 'quot' form, so H and I disagree on it.
- Two different rules are in play for a word lacking a letter: E, G, J and M hole it under the strict rule even where the judge scored it S; D and H read plain pass-1 words of that class (nich, putrfactionem, ggen). A later pass should settle one rule for all batches.
- Project check tool: `_check_reading.py` scores whole readings by sentence; it has no mode for a case list, so it was not run on this file. Its lexicons were used as the screen in step 3.

## Files (scripts in scripts/, all read-only on the batch folders, run with python3 -I)

- `AUDIT_PASS2_cases_v1.0_4Dec2026.tsv`: the 9 cases.
- `AUDIT_PASS2_linestart_v1.0_4Dec2026.tsv`: the 116 line-start rows with judgements.
- `scripts/parse.py`, `cands.py`, `inspect.py`, `linestart.py`, `figures.py`; working tables `scripts/cands_all.tsv`, `inspect_all.tsv`, `linestart_all.tsv` (the last includes batch I rows, for reference).
