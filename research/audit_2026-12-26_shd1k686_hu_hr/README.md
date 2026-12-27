# Three HU v HR radiograms of March 1915 (SHD 1K686): a negative test of the ABC cipher

Catalogue 3098 (4 March, 1045, 43 letters), 3097 (4 March, 1040, 38 letters) and 3311 (6 March, 0940, 39 letters). Nothing is read.
Work by Vincent Johansson with Google Gemini (issue #4184, 26 December 2026, after issue #915); repeated in the review with Claude the same day. No person has checked it.

The texts are on ww1ciphers.com and are not copied here: [1045](https://www.ww1ciphers.com/message/shd-1k686-134-19150304-hu-v-hr-1045-abc), [1040](https://www.ww1ciphers.com/message/shd-1k686-134-19150304-hu-v-hr-1040-abc), [0940](https://www.ww1ciphers.com/message/shd-1k686-134-19150306-hu-v-hr-0940-unidentified). The contributor's script is in [the linked package](https://github.com/OrjanLax345/computational-philology-cryptanalysis/tree/f13e5ec/02_historical_cryptanalysis/submissions/cyphersolver_packets/deep_strike/cat3098) (MIT licence for the code).

## 1. The day key of 4 March does not read them

Key: 3 8 2 4 9 14 13 7 10 6 15 1 16 17 11 5 18 12. Sixteen variants, which are all combinations of:

- one column transposition, or two with the same key and three nulls taken off between them;
- key numbers as the order of the columns, or as the places of the columns;
- columns written down or up;
- rows read from the left or from the right;

each followed by taking off the ABC shift (0, 1, 2, repeated; 25 letters, I = J). These are the contributor's sixteen. The sixteen of issue #915 are still not on record.

| Message | Best of the 16 | Best of 200 random keys | Random keys as good |
|---|---:|---:|---:|
| 3098 | -18.196 | -16.117 | 42.5% |
| 3097 | -18.293 | -14.691 | 67.0% |
| 3311 | -18.121 | -16.990 | 13.5% |
| control: DO v BF 1615, 4 March | -9.862 | | reads: "Rapport Februar und Angabe ueber Eisenbahnfahrt und ..." |
| control: BF v DO 1035, 6 March | -10.227 | | reads: "Bitte Mitteilu[n]g von Ergebnis der heutigen Ortsbest..." |

Score: mean log probability of three-letter runs, German. The script was run in the review and gives these figures.

## 2. The letters do not fit the ABC cipher under any transposition

A transposition does not change which letters occur. The review tested the letter counts with a script of its own (chi-square, 4,000 random texts of the same length):

| Text | Letters | Against German under ABC (textbook) | Against seven solved ABC messages of February and March 1915 (558 letters) |
|---|---:|---:|---:|
| 3098 | 43 | p < 0.0003 | p = 0.0005 |
| 3097 | 38 | p < 0.0003 | p < 0.0003 |
| 3311 | 39 | p = 0.0003 | p < 0.0003 |
| all three | 120 | p < 0.0003 | p < 0.0003 |

Control: each of the seven solved messages, tested against the other six, passes (p from 0.04 to 0.60).

S and T do not occur in the 120 letters (expected in ABC: about 14). The pair was chosen after looking. Allowing for that, a gap of this size in any two letters came in 9 of 20,000 random texts for the 81 letters of 4 March, and in none for the 120.

## What follows

- The three messages are probably not in the ABC cipher with the shifts 0, 1, 2. The label "ABC" of 3097 and 3098 is doubtful. Another cipher, another shift or a wrong copy is possible.
- They have the same stations, similar lengths and the same missing letters (J, S, T), so 3311 belongs with the other two. The two messages of 4 March were taken at Toul and Verdun, the one of 6 March at the Eiffel Tower.
- 120 letters are too few to solve an unknown system. More HU, HR traffic of 4 to 6 March 1915 would help. A look at the French sheets would show whether the copies are right.
