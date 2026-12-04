# Strict rule applied to batches D and H (v1.0, 5 Dec 2026)

Malcolm McBratney (Brisbane), working with Claude (Anthropic). AI session only; no person has checked the words or the judgements.

**Rule** (Malcolm McBratney's decision, 5 Dec 2026, 08:18 Brisbane): a word with a letter the scribe left out counts as a hole in every batch. Batches E, F, G, I, J, M, N and P1-P5 already count such words as holes. Batches D and H hole the words the first-pass judge marked for a missing letter, but read plain the unmarked first-pass words of that class (cross-batch audit, `AUDIT/AUDIT_PASS2_v1.0_4Dec2026.md`, Notes). This file applies the rule to D and H.

**What this is.** A disclosed application of the rule to the frozen counts, not a re-measure. No image was opened, no sign or count file was changed and nothing was re-frozen. The frozen figures stay as they are (D `freeze_count/`, H `freeze_count_v1_1/`); the strict figure is given beside them. The inputs are `D/count_D_pass2.md` and `H/count_H_pass2.md`, whose sha256 equal the values in `FREEZE_count_D.txt` and `FREEZE_count_H_v1_1.txt`.

## How the words were found

Every read word of D (971) and H (898) was listed by form with its line (`AUDIT/scripts/inspect_all.tsv`, which reproduces both frozen counts exactly) and looked at by eye, one AI reader, against the word its line wants. A word is a strict hole when the hand's form lacks a letter that the word has and that this hand or these batches write elsewhere: a vowel dropped inside the word or after a prefix (ge-, -e- of an ending) or a consonant dropped. Not counted: the hand's single consonant for a double (as batches M and N: 'ese', 'necesaria'); apocope of a final e, the regular Upper German form ('sel', 'thu'); the period spellings 'on'/'one' (ohne), 'bliben', 'getriben'; forms with another letter, not a missing one (H 'quot', 'innerthalb', 'permauens', disclosed by the audit and by H's own notes).

The audit named four of these words (D 'nich'; H 'putrfactionem', 'ggen', 'feuchtigeit'). This pass adds five: D 'abgezogne' and H 'uorgblich' (named in passing in H's notes), 'gburlich', 'algmachsam', 'gschicht'. The narrow figure counts the audit's four only. The strict figure counts all nine. The strict figure is the one under the rule.

## Cases (`STRICT_DH_cases_v1.0_5Dec2026.tsv`)

| Batch | Page.line | Hand's form | Wanted | Letter left out | Set |
|---|---|---|---|---|---|
| D | 22.16 | nich | nicht | t | narrow and strict |
| D | 21.11 | abgezogne | abgezogene | e | strict |
| H | 76.05 | putrfactionem | putrefactionem | e | narrow and strict |
| H | 78.15 | ggen | gegen | e | narrow and strict |
| H | 78.06 | feuchtigeit | feuchtigkeit | k | narrow and strict |
| H | 70.09 | uorgblich | vergeblich | e | strict |
| H | 72.01 | gburlich | geburlich | e | strict |
| H | 75.01 | algmachsam | algemachsam | e | strict |
| H | 78.02 | gschicht | geschicht | e | strict |

## Figures (`strict_DH.py`, output `strict_DH_out.txt`; need = ceil(0.95 x words))

**Batch D** (993 words; frozen 971 read = 97.78%; need ceil(943.35) = 944; frozen pass, 27 over):
- narrow: 971 - 1 = 970 / 993 = 97.68%; passes, 26 over;
- **strict: 971 - 2 = 969 / 993 = 97.58%; passes, 25 over.** p.21 100 - 1 = 99/101 (need 96), p.22 91 - 1 = 90/93 (need 89): both still pass. Pages passing 9 of 10, as frozen (p.25 still 1 short).

**Batch H** (928 words; frozen 898 read = 96.77%; need ceil(881.6) = 882; frozen pass, 16 over):
- narrow: 898 - 3 = 895 / 928 = 96.44%; passes, 13 over; p.76 95/101 and p.78 122/129 drop under 95%;
- **strict: 898 - 7 = 891 / 928 = 96.01%; passes, 9 over.** Per page: p.70 90 - 1 = 89/93 (need 89, passes with 0 over); p.72 94 - 1 = 93/94 (need 90); p.75 112 - 1 = 111/115 (need 110); **p.76 96 - 1 = 95/101 (need ceil(95.95) = 96, fails by 1)**; **p.78 124 - 3 = 121/129 (need ceil(122.55) = 123, fails by 2)**. Pages passing 6 of 10 (frozen 8 of 10): pp.71, 76, 78 and 79 do not.

**Result: neither batch changes pass/fail.** D's pages are unchanged. H loses two pages (p.76 and p.78 move from pass to fail).

With H's two disclosed doubtful forms also taken off ('quot' 73.12, t for d, which batch I holes; 'innerthalb' 72.05 is a period form and stays read), H would be 898 - 8 = 890 / 928 = 95.91%, still 8 over; p.73 73/75 still passes (need 72). That is a sensitivity line only: 'quot' has another letter, not a missing one.

## Not done

No image check of these words (H 78.15 'ggen' could carry an abbreviation mark; the audit lists it as "needs image"). The eye review is one AI reader's judgement; a person may draw the line on syncope differently. Other batches: the cross-batch audit looked at every read form of D, E, F, G, H, J and M (by eye for rarer forms, as a list for common ones) and found no other plain word lacking a letter outside D and H; batch I was corrected before the audit; P1-P5 looked at every distinct read form before their count freezes. Batch N did not search unmarked first-pass words lacking a letter ("Not searched" in its notes) and the audit did not cover it, so N may hold more such words; that is one more reason it is filed as provisional.
