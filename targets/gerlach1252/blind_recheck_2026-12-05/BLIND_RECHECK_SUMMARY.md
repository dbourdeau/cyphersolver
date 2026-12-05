# Gerlach MS.309: blind shape recheck (SIGNCHECK) and image passes 3 and 4, 5 Dec 2026

Follow-up to PR #1278. Malcolm McBratney (Brisbane), working with Claude (Anthropic). **The checks were done with AI tools and no person checked each record by hand.**

**Nothing of record changes in this PR.** It adds this summary only. The figures below are what the pre-registered tests give. A maintainer decides whether any section changes class.

## Bottom line

- **The blind recheck confirms 4 of the 8 disputed shape calls (y, q, p, s) and does not confirm 4 (z, k, x, u).** On z, the judges read all 20 disputed signs as r and got all 18 controls right.
- **Once the words resting on z, k, x and u become holes, only H (886/928) and P5 (501/523) still pass the 95% strict line.** P4 falls to 843/890, 3 short of 846. Its k, x and u words do not overlap (word-level count, v1.1 of this file).
- **G crossed at pass 4 (816/857) but loses the crossing to the k and x result (809, need 815).**
- **I, J and K stay fails after pass 4, the last pass at the current image size. N is filed as a fail, read in part (R5TEST not confirmed; 725/893).**

## Registry trail (#1023)

| Step | Comment | MANIFEST sha256 |
|---|---|---|
| PASS3 and R5TEST results | issuecomment-7427745488 | 6a8fa416...7e40ae |
| SIGNCHECK departure v1.1 | issuecomment-7428377426 | 07b1faea29b2ba3976e843e10489db036775a8d6ceb8c27b727c1bb22c036f57 |
| SIGNCHECK re-run answers | issuecomment-7428441599 | 279fb0feff53ba9fe50d8f217abb239ac433fa208c5f566b3f4c7502cf0f8cb1 |
| PASS4 prereg and crops | issuecomment-7428509177 | ae9f27796b4a1d9c9df364eaf73b01d0324d496602eff5f9607694c4c5aa6242 |
| SIGNCHECK departure v1.2 | issuecomment-7428574673 | f34476c5ed620f9f00664cf2bbeee20c46fba00772b6f690bf288509f474cdcc |
| PASS4 answers | issuecomment-7428616763 | f6f71092d1ce0deee442661cff7236477402e92a147065f264d48c9be8c42c90 |
| PASS4 result | issuecomment-7428636250 | d28ea580ca4126f4f4f91464105d7a01ff8e83467075f070dbe0584db3fd11f9 |
| SIGNCHECK J2 set2 answers | issuecomment-7428651517 | 13d2ddfd67f2452eae4a2f48d68a4be0372e935431dfc30cdae8bbee0e52fade |
| SIGNCHECK result | issuecomment-7428695239 | 02a79c3be61c3c7a9d0980c52f1bd69cfd16c5dd634facfbc16de5da91058da7 |

Every manifest is stamped by FreeTSA and Sectigo, and OpenTimestamps is submitted.

## SIGNCHECK (three blind judges per call, verdict by 2 of 3, never pooled)

| Call | A (disputed seen as call) | C (controls) | Outcome |
|---|---|---|---|
| z | 0/20 (need 16) | 18/18 | NOT CONFIRMED: all read as r |
| y | 8/8 (need 7) | 14/14 | CONFIRMED |
| q | 20/20 | 11/12 | CONFIRMED |
| k | 13/20 | 17/18 | NOT CONFIRMED (7 read as l) |
| x | 19/20 | 6/7 (need 7) | NOT CONFIRMED: controls failed |
| u | 14/20 | 18/18 | NOT CONFIRMED |
| p | 20/20 | 11/12 | CONFIRMED |
| s | 20/20 | 12/12 | CONFIRMED |

## Section figures after SIGNCHECK (words on z, k, x and u become holes)

The figures count words, not signs: every word of the reading that rests on a lost call is listed and counted once. Where a section has its own sensitivity list, the count matches it to within one or two words split over a line end. D, E, F, G, H and J have no per-word list, so the count there is ours alone.

| Section | Words | Read before | Need | Lost calls (words) | Union | After | Result |
|---|---|---|---|---|---|---|---|
| D | 993 | 971 | 944 | z 38, u 3 | 42 | 929 | fails |
| E | 747 | 724 | 710 | z 38, u 1 | 37 | 687 | fails |
| F | 830 | 796 | 789 | k 21, x 10 | 32 | 764 | fails |
| G | 857 | 816 (pass 4) | 815 | k 2, x 6 | 7 | 809 | fails |
| H | 928 | 898 | 882 | k 6, x 6 | 12 | 886 | passes |
| I | 1133 | 1075 (pass 4) | 1077 | k 17, x 8 | 24 | 1051 | fails |
| J | 1206 | 1143 (pass 4) | 1146 | k 28, x 4 | 32 | 1111 | fails |
| M | 416 | 403 | 396 | k 3, u 34 | 37 | 366 | fails |
| N | 893 | 852 | 849 | k 11, u 72 | 83 | 769 | fails (666 with R5TEST) |
| P1 | 959 | 918 | 912 | k 26, u 155 | 179 (1 overlap) | 739 | fails |
| P2 | 992 | 963 | 943 | k 10, x 1, u 93 | 103 (1 overlap) | 860 | fails |
| P3 | 969 | 940 | 921 | k 3, x 4, u 20 | 28 | 912 | fails |
| P4 | 890 | 864 | 846 | k 1, x 2, u 18 | 21 (no overlap) | 843 | fails by 3 |
| P5 | 523 | 504 | 497 | u 3 | 3 | 501 | passes |

P4's words: k 153a.12 klar; x 150a.20 bixe and 155.14 borax; u the 18 words of the P4 sensitivity list.

## Image passes (two blind Fable readers per section; a sign counts only where both agree; strict word count)

| Section | Pass 2 | Pass 3 | Pass 4 | Need |
|---|---|---|---|---|
| G | 813/857 | invalid (gate 19/25) | 816 (crosses) | 815 |
| I | 1073/1133 | invalid (gate 18/25) | 1075 | 1077 |
| J | 1142/1206 | invalid (gate 18/25) | 1143 | 1146 |
| K | 843/911 | 858 (+15) | 861 | 866 |

N: R5TEST gave 35/40 (needed 36), so it is not confirmed. 725/893. **Filed as a fail, read in part.**

## Departures and limits, all disclosed

- The runners could not enforce tool limits. In SIGNCHECK, 20 of the 24 judges used shell commands inside their own folders, a departure from the stamped note. The owner accepted the runs under option A, and every run kept was audited by the prompt's own test (no outside path, no web use). In PASS4, all 8 readers passed the same audit.
- SIGNCHECK J2 set2 came back empty twice (the Unix path did not resolve). Under departure v1.2 it was run once more with the Windows path.
- The first SIGNCHECK scorer run did not read ids written as `crop_X###.png`. Scorer v1.1 reads them, with no rule change.
- The I scan range in an earlier note has an erratum: 0073-0082.
- PASS3 and PASS4 credited 'dn' and 'dr' (K) and 'wedr' (J) as read. They look like words with a letter left out, which would be holes under the strict rule. No result changes either way.
- v1.1 of this file (5 Dec 2026) replaces the best and worst case ranges of v1.0 with the word-level union counts above.

Full files are in the owner's archive, under the hashes above.
