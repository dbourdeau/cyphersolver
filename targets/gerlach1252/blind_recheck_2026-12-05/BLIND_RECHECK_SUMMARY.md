# Gerlach MS.309: blind shape recheck (SIGNCHECK) and image passes 3 and 4, 5 Dec 2026

Follow-up to PR #1278. Malcolm McBratney (Brisbane), working with Claude (Anthropic). **The checks were done with AI tools and no person checked each record by hand.**

**Nothing of record changes in this PR.** It adds this summary only. The figures below are what the pre-registered tests give. A maintainer decides whether any section changes class.

## Bottom line

- **The blind recheck confirms 4 of the 8 disputed shape calls (y, q, p, s) and does not confirm 4 (z, k, x, u).** On z, the judges read all 20 disputed signs as r and got all 18 controls right.
- **Once the words resting on z, k, x and u become holes, only H and P5 still pass the 95% strict line either way.** P4 sits on the line (843 to 846, need 846), depending on overlaps the frozen counts cannot settle.
- **G crossed at pass 4 (816/857) but loses the crossing to the k and x result (808 to 810, need 815).**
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

The best case assumes the lost calls fully overlap; the worst case assumes they don't overlap at all.

| Section | Words | Read before | Need | Best case | Worst case | Result |
|---|---|---|---|---|---|---|
| D | 993 | 971 | 944 | 933 | 930 | fails |
| E | 747 | 724 | 710 | 688 | 687 | fails |
| F | 830 | 796 | 789 | 775 | 765 | fails |
| G | 857 | 816 (pass 4) | 815 | 810 | 808 | fails |
| H | 928 | 898 | 882 | 891 | 884 | passes |
| I | 1133 | 1075 (pass 4) | 1077 | 1058 | 1051 | fails |
| J | 1206 | 1143 (pass 4) | 1146 | 1119 | 1115 | fails |
| M | 416 | 403 | 396 | 371 | 368 | fails |
| N | 893 | 852 | 849 | 780 | 769 | fails |
| P1 | 959 | 918 | 912 | 762 | 736 | fails |
| P2 | 992 | 963 | 943 | 870 | 859 | fails |
| P3 | 969 | 940 | 921 | 920 | 913 | fails |
| P4 | 890 | 864 | 846 | 846 | 843 | on the line |
| P5 | 523 | 504 | 497 | 501 | 501 | passes |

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

Full files are in the owner's archive, under the hashes above.
