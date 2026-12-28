# Collation of a fourth blind copy (b1228d, 28 Dec 2026) with the other copies (mierteran1879)

## The copy

Made on 28 Dec 2026 by an AI agent with no access to this repository, no key, no sight of the key page (PDF p. 31-32)
and no sight of the other copies: all four telegrams (T1 p. 19-20, T2 p. 21, T4 p. 26-27, T3 p. 28-30), from 300 dpi
renders of the Memórica PDF (the scans are 150 ppi). 19 figures are marked doubtful; the last group of p. 27 line 17
(after 24, where the other copies have their lost group) is unreadable under a worn patch at the top right corner (??)
(`README.txt`). The four `9925-*.txt` files and `README.txt` are as the agent wrote them. No person has checked it.

## Method

`../blind_copy_2026-12-28/collate.py` now reads this copy as `b1228d` (same file format as the blind copies b1228 and
b1228c; a "#" before 38 on p. 20 L15 is dropped as for b1228c, and this copy marks that 38 doubtful) and counts it as a
voter: the voting copies are the frozen `transcription.txt`, the copy of issue #4024 (w4024), the blind copies b1228,
b1228c and b1228d and, for six words of T3, Joshua Farrow's readings (added by hand). marcelolacanna's and twocool's
copies, made with the key, are printed for comparison and do not vote. The rule is that of 28 Dec 2026 (NOTES): a place
is settled when at least two voting copies read it the same way without doubt and no other reading has as many; a place
that only one voting copy reads without doubt, and none reads otherwise without doubt, also counts (`*`); a place left
two against two (or one against one) is not settled and its word is a hole; a slip on the form (the same in every copy,
or settled at a figure that does not give the wanted letter) stays a hole. `python collate.py --without-b1228d
ISSUE.json COMMENTS.json` gives the output in the appendix of `../blind_copy3_2026-12-28/COLLATION3.md` unchanged.

## Group by group

The same 1,118 places as before (this copy adds no place):

| | places | all agree, no doubt | differ | doubted only |
|---|---|---|---|---|
| T1 | 194 | 168 | 11 | 15 |
| T2 | 125 | 122 | 1 | 2 |
| T3 | 646 | 556 | 51 | 39 |
| T4 | 153 | 142 | 3 | 8 |
| all | 1,118 | 988 | 66 | 64 |

This copy has the frozen copy's figures at 1,090 of 1,118 places (T1 186/194, T2 125/125, T3 627/646, T4 152/153);
b1228 and b1228c have 1,091, the copy of issue #4024 1,092.

## The three places left two against two by the last recount

None is broken by this copy:

- *presencia* (T1, group 99): 90 (p) in w4024 and b1228, 70 (h) in the frozen copy and b1228c; b1228d writes `90/70?`,
  a doubt between the two. Still two against two: a hole.
- *Batallón* before *veinticinco* (T3, group 225): 68 (b) in the frozen copy and w4024, 69 (d) in b1228 and b1228c;
  b1228d has 67 (g) without doubt, a third reading. Still two against two: a hole.
- *Pérez* (T3, group 444): 90 (p) in the frozen copy and w4024, 40 (not in the key) in b1228 and b1228c; b1228d writes
  `40/90?`. Still two against two: a hole.

## Places whose class changed

Against the recount with b1228c voting (`../blind_copy3_2026-12-28/COLLATION3.md`). "Agree" = every copy the same and
undoubted.

| telegram | place (v2 group) | word | voting copies | before | now | word |
|---|---|---|---|---|---|---|
| T1 | 14, 74, 124, 142 | four groups (contexts penc[i]a, talc[o]m, ispe[n]sa, hesa[l]ga in the appendix) | all the same; b1228d doubtful | agree | settled as before | no change |
| T2 | 58 | Independencia (n) | 91: frozen, w4024, b1228d; 71: b1228, b1228c | not settled | settled 91 | hole, as before (stray 67 on the form) |
| T3 | 62 | repartieron (r) | 94: frozen, w4024; 92 (k): b1228, b1228d; b1228c 92? | settled 94 | not settled (two against two) | sure > **hole** |
| T3 | 78 | guarnecen (c) | 73: frozen, b1228d; 83: w4024; b1228 83?, b1228c 73? | not settled | settled 73 | c either way: sure, as before |
| T3 | 98, 101, 621 | siguiente (twice), corresponden | all the same; b1228d doubtful | agree | settled as before | no change |
| T3 | 115 | siete (i) | 66: w4024, b1228c and the person; 60 (h): frozen, b1228d; b1228 60? | settled 66 | 66 with the person (three against two); two against two without | sure, as before |
| T3 | 221 | Robleda (l) | 98: frozen, b1228d; 38 (ll): w4024; b1228 98?, b1228c 38? | not settled | settled 98 | hole > **sure** |
| T3 | 233 | veinticinco (e) | 81: frozen, w4024, b1228; 71: b1228d; b1228c 81? | settled 81 (doubted only) | settled 81 (differ) | no change |
| T3 | 301 | García (c wanted) | 68 (b): b1228c; 62 (a): b1228d; the others doubtful | settled 68* | not settled (one against one) | hole, as before |
| T3 | 307 | subtenientes (t) | 58: w4024, b1228, b1228d; 68: frozen, b1228c | not settled | settled 58 | hole, as before (89 for b) |
| T3 | 398 | Gutiérrez (68 for t) | 68: frozen, b1228, b1228d (and the person); 58: w4024, b1228c | settled 68 with the person | settled 68 | hole, as before (a slip) |
| T3 | 475 | one group (context caaq[e]spas) | 81: frozen, w4024, b1228, b1228c; 84: b1228d | agree | settled 81 | no change |
| T3 | 581 | ciertos (s) | 42: frozen, b1228c, b1228d; 52: w4024, b1228 | not settled | settled 42 | s either way: sure, as before |
| T4 | 114 | one group (context asfa[l]tan) | all the same; b1228d doubtful | agree | settled as before | no change |

Unchanged and still not settled: *de aquel* (T1; b1228d has 7? and 77), *Arroyo* (T4; b1228d also has the group after
24 lost). Unchanged and settled: *esto* (37: w4024, b1228, b1228d), *pueden* (38* in b1228c; b1228d 38?, doubtful),
*Jefe* (84: w4024, b1228, b1228c; 24 in b1228d), *Juan* after the first capitán (84: w4024, b1228, b1228d), *Jacinto*
(84: w4024, b1228c, b1228d), *Ruvalcaba* (68* in w4024; b1228d 68?), the struck groups of *Antonio*, *Suárez*, *Agüero*
and *capitán* (b1228d reads them as the frozen copy does), *Jefatura* (53: b1228, b1228c, b1228d), *vestuario* (84, j,
in the three blind copies of 28 Dec against 82 in the frozen copy: a slip, a hole).

`../../transcription_v2.txt` is unchanged: every group settled here already has its settled figure there. At the
places left unsettled (repartieron 94, García 6?) it keeps its figure, as at presencia, Batallón and Pérez.

## Count

| doc | with b1228c voting | with b1228d voting too |
|---|---|---|
| T1 | 27 / 34 (0.794) | 27 / 34 (0.794) |
| T2 | 21 / 23 (0.913) | 21 / 23 (0.913) |
| T3 | 87 / 111 (0.784) | 87 / 111 (0.784): *repartieron* a hole, *Robleda* sure |
| T4 | 23 / 27 (0.852) | 23 / 27 (0.852) |
| all | 158 / 195 (0.810) | 158 / 195 (0.810) |

The holes stay 37: T1 7, T2 2, T3 24, T4 4. Two words change class in T3 and the totals do not move.

## Appendix: output of collate.py with both issue files (b1228c and b1228d voting)

```
== T1: 194 groups in v2; copies frozen mlc tc w4024 b1228 b1228c b1228d
  doubted v2 line  1 grp  13  v2=63  epen[c]iaha  frozen=63 mlc=63 tc=63 w4024=63 b1228=63? b1228c=63 b1228d=63  -> settled 63 (c)
  doubted v2 line  1 grp  14  v2=76  penc[i]ahab  frozen=76 mlc=76 tc=76 w4024=76 b1228=76 b1228c=76 b1228d=76?  -> settled 76 (i)
  differ  v2 line  4 grp  42  v2=43  elix[c]carr  frozen=43 mlc=43 tc=43 w4024=73 b1228=73 b1228c=73 b1228d=73  -> settled 73 (c)
  differ  v2 line  4 grp  49  v2=73  rras[c]oenc  frozen=43 mlc=43 tc=73 w4024=73 b1228=73 b1228c=73 b1228d=73  -> settled 73 (c)
  differ  v2 line  4 grp  50  v2=97  rasc[o]encu  frozen=97 mlc=94 tc=97 w4024=97 b1228=97 b1228c=97? b1228d=97  -> settled 97 (o)
  doubted v2 line  5 grp  56  v2=91  ncue[n]ntra  frozen=91 mlc=91 tc=91 w4024=91 b1228=91 b1228c=91? b1228d=91  -> settled 91 (n)
  differ  v2 line  5 grp  61  v2=71  ntra[e]nesa  frozen=41 mlc=41? tc=71 w4024=71 b1228=71 b1228c=71? b1228d=71  -> settled 71 (e)
  doubted v2 line  5 grp  66  v2=43  nesa[c]apit  frozen=43 mlc=43 tc=43? w4024=43 b1228=43 b1228c=43 b1228d=43  -> settled 43 (c)
  doubted v2 line  6 grp  74  v2=97  talc[o]mand  frozen=97 mlc=97 tc=97 w4024=97 b1228=97 b1228c=97 b1228d=97?  -> settled 97 (o)
  doubted v2 line  7 grp  80  v2=91  anda[n]tedi  frozen=91 mlc=91 tc=91 w4024=91 b1228=91 b1228c=91? b1228d=91  -> settled 91 (n)
  differ  v2 line  9 grp  99  v2=90  ndos[p]rese  frozen=70 mlc=90 tc=90 w4024=90 b1228=90 b1228c=70 b1228d=90?  -> not settled
  differ  v2 line  9 grp 103  v2=71  pres[e]ncia  frozen=41 mlc=71 tc=71 w4024=71 b1228=71 b1228c=71 b1228d=71  -> settled 71 (e)
  doubted v2 line  9 grp 108  v2=79  ncia[d]··qu  frozen=79 mlc=79? tc=79 w4024=79 b1228=79 b1228c=79 b1228d=79  -> settled 79 (d)
  differ  v2 line  9 grp 109  v2=7   ciad[?]·que  frozen=7? mlc=7? tc=4 w4024=7 b1228=4? b1228c=7? b1228d=7?  -> settled 7* (not in key)
  differ  v2 line  9 grp 110  v2=77  iad·[?]quel  frozen=47 mlc=77? tc=47 w4024=77 b1228=77 b1228c=77 b1228d=77  -> settled 77 (not in key)
  doubted v2 line  9 grp 111  v2=36  ad··[q]uele  frozen=36 mlc=36? tc=36 w4024=36 b1228=36 b1228c=36 b1228d=36  -> settled 36 (q)
  doubted v2 line 10 grp 124  v2=21  ispe[n]sabl  frozen=21 mlc=21 tc=21 w4024=21 b1228=21 b1228c=21 b1228d=21?  -> settled 21 (n)
  doubted v2 line 10 grp 127  v2=68  ensa[b]lemi  frozen=68 mlc=68 tc=68 w4024=68? b1228=68? b1228c=68 b1228d=68  -> settled 68 (b)
  doubted v2 line 10 grp 128  v2=98  nsab[l]emis  frozen=98 mlc=98? tc=98 w4024=98? b1228=78? b1228c=98? b1228d=76?  -> settled 98* (l)
  doubted v2 line 12 grp 142  v2=28  hesa[l]gade  frozen=28 mlc=28 tc=28 w4024=28 b1228=28 b1228c=28 b1228d=28?  -> settled 28 (l)
  doubted v2 line 13 grp 164  v2=81  erto[e]vita  frozen=81 mlc=81 tc=81 w4024=81 b1228=81 b1228c=81? b1228d=81  -> settled 81 (e)
  doubted v2 line 14 grp 169  v2=94  vita[r]male  frozen=94 mlc=94 tc=94 w4024=94 b1228=94? b1228c=94 b1228d=94  -> settled 94 (r)
  doubted v2 line 14 grp 170  v2=99  itar[m]ales  frozen=99 mlc=99 tc=99 w4024=99 b1228=99 b1228c=99? b1228d=99  -> settled 99 (m)
  differ  v2 line 14 grp 178  v2=37  sest[o]pued  frozen=34 mlc=34 tc=37 w4024=37 b1228=37 b1228c=34? b1228d=37  -> settled 37 (o)
  differ  v2 line 15 grp 179  v2=30  esto[p]uede  frozen=38? mlc=30 tc=30 w4024=30? b1228=38? b1228c=38 b1228d=38?  -> settled 38* (l)
  differ  v2 line 15 grp 189  v2=79  reme[d]iars  frozen=79 mlc=79 tc=49 w4024=79 b1228=79 b1228c=79 b1228d=79  -> settled 79 (d)
  T1: agree 168, differ 11, doubted 15
  T1: mlc has the frozen copy's figures at 189 of 194 places
  T1: tc has the frozen copy's figures at 186 of 194 places
  T1: w4024 has the frozen copy's figures at 186 of 194 places
  T1: b1228 has the frozen copy's figures at 185 of 194 places
  T1: b1228c has the frozen copy's figures at 189 of 194 places
  T1: b1228d has the frozen copy's figures at 186 of 194 places
== T2: 125 groups in v2; copies frozen mlc tc w4024 b1228 b1228c b1228d
  doubted v2 line  4 grp  46  v2=91  anda[n]tede  frozen=91 mlc=91 tc=91 w4024=91? b1228=91 b1228c=91 b1228d=91  -> settled 91 (n)
  differ  v2 line  5 grp  58  v2=91  pori[n]depe  frozen=91 mlc=91 tc=91 w4024=91 b1228=71 b1228c=71 b1228d=91  -> settled 91 (n)
  doubted v2 line  8 grp  93  v2=63  avli[c]enci  frozen=63 mlc=63 tc=63 w4024=63? b1228=63 b1228c=63 b1228d=63  -> settled 63 (c)
  T2: agree 122, differ 1, doubted 2
  T2: mlc has the frozen copy's figures at 125 of 125 places
  T2: tc has the frozen copy's figures at 125 of 125 places
  T2: w4024 has the frozen copy's figures at 125 of 125 places
  T2: b1228 has the frozen copy's figures at 124 of 125 places
  T2: b1228c has the frozen copy's figures at 124 of 125 places
  T2: b1228d has the frozen copy's figures at 125 of 125 places
== T3: 645 groups in v2; copies frozen mlc w4024 b1228 b1228c b1228d
  differ  v2 line  1 grp   1  v2=84  [j]efey  frozen=84? mlc=24 w4024=84 b1228=84 b1228c=84 b1228d=24  -> settled 84 (j)
  doubted v2 line  1 grp   3  v2=85  je[f]eyof  frozen=85? mlc=85 w4024=85 b1228=85 b1228c=85 b1228d=85  -> settled 85 (f)
  doubted v2 line  2 grp  15  v2=85  ales[f]uerz  frozen=85? mlc=85 w4024=85 b1228=85 b1228c=85 b1228d=85  -> settled 85 (f)
  differ  v2 line  2 grp  25  v2=45  diez[y]ocho  frozen=46 mlc=45 w4024=45 b1228=45 b1228c=46? b1228d=45  -> settled 45 (y)
  differ  v2 line  3 grp  30  v2=19  ocho[v]inoa  frozen=17 mlc=19 w4024=19 b1228=19 b1228c=19 b1228d=17  -> settled 19 (v)
  doubted v2 line  4 grp  44  v2=85  zarn[f]undi  frozen=85? mlc=85 w4024=85 b1228=85 b1228c=85 b1228d=85  -> settled 85 (f)
  differ  v2 line  4 grp  47  v2=69  nfun[d]irse  frozen=69 mlc=64 w4024=69 b1228=69 b1228c=69 b1228d=69  -> settled 69 (d)
  differ  v2 line  5 grp  62  v2=94  rtie[r]oncu  frozen=94 mlc=92 w4024=94 b1228=92 b1228c=92? b1228d=92  -> not settled
  doubted v2 line  6 grp  73  v2=53  posg[u]arne  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53 b1228d=53  -> settled 53 (u)
  differ  v2 line  6 grp  78  v2=73  arne[c]enes  frozen=73 mlc=73 w4024=83 b1228=83? b1228c=73? b1228d=73  -> settled 73 (c)
  differ  v2 line  6 grp  80  v2=21  nece[n]esta  frozen=21 mlc=91 w4024=21 b1228=91 b1228c=21 b1228d=21  -> settled 21 (n)
  doubted v2 line  6 grp  82  v2=42  cene[s]tado  frozen=42 mlc=42 w4024=42 b1228=42 b1228c=42? b1228d=42  -> settled 42 (s)
  doubted v2 line  7 grp  91  v2=99  mane[m]asig  frozen=99 mlc=99 w4024=99 b1228=99 b1228c=99? b1228d=99  -> settled 99 (m)
  differ  v2 line  7 grp  94  v2=86  emas[i]guie  frozen=86 mlc=76 w4024=86 b1228=86 b1228c=86 b1228d=86  -> settled 86 (i)
  doubted v2 line  8 grp  96  v2=53  asig[u]ient  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53 b1228d=53  -> settled 53 (u)
  doubted v2 line  8 grp  98  v2=81  igui[e]nteb  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=81 b1228d=81?  -> settled 81 (e)
  doubted v2 line  8 grp 101  v2=81  ient[e]bata  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=81 b1228d=81?  -> settled 81 (e)
  doubted v2 line  8 grp 102  v2=88  ente[b]atall  frozen=88? mlc=88 w4024=88 b1228=88 b1228c=88 b1228d=88?  -> settled 88 (b)
  doubted v2 line  8 grp 106  v2=93  bata[ll]onji  frozen=93? mlc=93 w4024=93 b1228=93 b1228c=93 b1228d=93  -> settled 93 (ll)
  differ  v2 line  8 grp 109  v2=84  allon[j]iezy  frozen=84 mlc=84 w4024=89 b1228=84 b1228c=84 b1228d=84  -> settled 84 (j)
  differ  v2 line  8 grp 110  v2=86  llonj[i]ezys  frozen=86 mlc=26 w4024=86 b1228=86 b1228c=86 b1228d=86  -> settled 86 (i)
  differ  v2 line  9 grp 115  v2=66  ezys[i]etec  frozen=60 mlc=60 w4024=66 b1228=60? b1228c=66 b1228d=60  -> not settled
  doubted v2 line  9 grp 120  v2=88  etec[b]pita  frozen=88? mlc=88 w4024=88 b1228=88 b1228c=88 b1228d=88  -> settled 88 (b)
  differ  v2 line  9 grp 126  v2=84  itan[j]uanu  frozen=24 mlc=14 w4024=84 b1228=84 b1228c=94 b1228d=84  -> settled 84 (j)
  doubted v2 line 10 grp 135  v2=91  astr[n]bata  frozen=91 mlc=91 w4024=91? b1228=91 b1228c=91 b1228d=91  -> settled 91 (n)
  doubted v2 line 10 grp 136  v2=78  strn[b]atall  frozen=78? mlc=78 w4024=78 b1228=78 b1228c=78 b1228d=78  -> settled 78 (b)
  doubted v2 line 10 grp 140  v2=33  bata[ll]ovei  frozen=33 mlc=33 w4024=33? b1228=33? b1228c=33 b1228d=33  -> settled 33 (ll)
  doubted v2 line 11 grp 142  v2=19  tallo[v]einj  frozen=19 mlc=19 w4024=19? b1228=19 b1228c=19 b1228d=19  -> settled 19 (v)
  differ  v2 line 11 grp 145  v2=91  ovei[n]jitr  frozen=91 mlc=41 w4024=91 b1228=91 b1228c=91 b1228d=41  -> settled 91 (n)
  doubted v2 line 11 grp 149  v2=54  njit[r]esca  frozen=54 mlc=54 w4024=54 b1228=54? b1228c=54 b1228d=54  -> settled 54 (r)
  differ  v2 line 11 grp 151  v2=52  itre[s]capi  frozen=52 mlc=52 w4024=52? b1228=52 b1228c=58 b1228d=52  -> settled 52 (s)
  differ  v2 line 11 grp 152  v2=83  tres[c]apit  frozen=83 mlc=23 w4024=83 b1228=83 b1228c=83 b1228d=83  -> settled 83 (c)
  doubted v2 line 11 grp 154  v2=90  esca[p]itan  frozen=90 mlc=90 w4024=90 b1228=40? b1228c=90 b1228d=40?  -> settled 90 (p)
  differ  v2 line 13 grp 172  v2=81  llezt[e]nien  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=84 b1228d=81  -> settled 81 (e)
  doubted v2 line 13 grp 181  v2=13  teag[u]stin  frozen=13 mlc=13 w4024=13? b1228=13 b1228c=13 b1228d=13  -> settled 13 (u)
  doubted v2 line 13 grp 182  v2=52  eagu[s]tini  frozen=52 mlc=52 w4024=52? b1228=52 b1228c=52 b1228d=52  -> settled 52 (s)
  differ  v2 line 14 grp 186  v2=86  stin[i]lore  frozen=86 mlc=76 w4024=86? b1228=86 b1228c=86 b1228d=86  -> settled 86 (i)
  doubted v2 line 14 grp 194  v2=88  essu[b]nien  frozen=88? mlc=88 w4024=88 b1228=88 b1228c=88 b1228d=88?  -> settled 88 (b)
  differ  v2 line 15 grp 200  v2=81  ient[e]sata  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=84 b1228d=84  -> settled 81 (e)
  differ  v2 line 15 grp 201  v2=52  ente[s]atan  frozen=82 mlc=52 w4024=52 b1228=52 b1228c=52 b1228d=52  -> settled 52 (s)
  doubted v2 line 15 grp 208  v2=52  anao[s]ayja  frozen=52 mlc=52 w4024=52? b1228=52 b1228c=52 b1228d=52  -> settled 52 (s)
  differ  v2 line 15 grp 211  v2=84  osay[j]acin  frozen=84? mlc=24 w4024=84 b1228=84? b1228c=84 b1228d=84  -> settled 84 (j)
  differ  v2 line 16 grp 213  v2=83  ayja[c]into  frozen=83 mlc=63 w4024=63? b1228=83 b1228c=83 b1228d=63  -> settled 83 (c)
  differ  v2 line 16 grp 221  v2=98  orob[l]edab  frozen=98 mlc=98 w4024=38 b1228=98? b1228c=38? b1228d=98  -> settled 98 (l)
  doubted v2 line 16 grp 224  v2=62  bled[a]bata  frozen=62 mlc=62 w4024=62? b1228=62 b1228c=62 b1228d=62  -> settled 62 (a)
  differ  v2 line 16 grp 225  v2=68  leda[b]atall  frozen=68 mlc=64 w4024=68 b1228=69 b1228c=69 b1228d=67  -> not settled
  differ  v2 line 17 grp 233  v2=81  llonv[e]inti  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=81? b1228d=71  -> settled 81 (e)
  differ  v2 line 17 grp 243  v2=83  inco[c]apit  frozen=83 mlc=88 w4024=83 b1228=83 b1228c=83 b1228d=83  -> settled 83 (c)
  doubted v2 line 18 grp 244  v2=82  ncoc[a]pita  frozen=82 mlc=82 w4024=82? b1228=82 b1228c=82 b1228d=82  -> settled 82 (a)
  differ  v2 line 19 grp 259  v2=24  iolo[r]edoa  frozen=24 mlc=24 w4024=24 b1228=24 b1228c=84 b1228d=24  -> settled 24 (r)
  differ  v2 line 19 grp 265  v2=63  doay[c]dant  frozen=63 mlc=63 w4024=53 b1228=63 b1228c=63 b1228d=63  -> settled 63 (c)
  doubted v2 line 20 grp 277  v2=53  rnlg[u]zman  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53 b1228d=53  -> settled 53 (u)
  doubted v2 line 20 grp 281  v2=91  uzma[n]teni  frozen=91 mlc=91 w4024=91? b1228=91 b1228c=91 b1228d=91  -> settled 91 (n)
  doubted v2 line 21 grp 291  v2=53  ntej[u]anca  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53 b1228d=53  -> settled 53 (u)
  differ  v2 line 22 grp 301  v2=6   ogar[?]iasu  frozen=63? mlc=- w4024=63? b1228=6? b1228c=68 b1228d=62  -> not settled
  differ  v2 line 22 grp 307  v2=58  asud[t]eent  frozen=68 mlc=58 w4024=58 b1228=58 b1228c=68 b1228d=58  -> settled 58 (t)
  differ  v2 line 22 grp 311  v2=58  teen[t]eslo  frozen=58 mlc=52 w4024=58 b1228=58 b1228c=58 b1228d=58  -> settled 58 (t)
  differ  v2 line 22 grp 313  v2=12  ente[s]lore  frozen=19 mlc=12 w4024=12 b1228=12 b1228c=12 b1228d=12  -> settled 12 (s)
  doubted v2 line 23 grp 323  v2=69  zope[d]raza  frozen=69 mlc=69 w4024=69? b1228=69 b1228c=69 b1228d=69  -> settled 69 (d)
  doubted v2 line 24 grp 334  v2=37  oant[o]nior  frozen=37 mlc=37 w4024=39? b1228=37? b1228c=37 b1228d=37  -> settled 37 (o)
  differ  v2 line 24 grp 337  v2=97  toni[o]ruva  frozen=97 mlc=- w4024=97 b1228=97 b1228c=97 b1228d=97  -> settled 97 (o)
  differ  v2 line 24 grp 343  v2=63  uval[c]a·aj  frozen=63 mlc=68 w4024=63 b1228=63 b1228c=68 b1228d=63  -> settled 63 (c)
  doubted v2 line 25 grp 345  v2=6   alca[?]ajos  frozen=6? mlc=- w4024=68 b1228=6? b1228c=68? b1228d=68?  -> settled 68* (b)
  differ  v2 line 25 grp 348  v2=37  a·aj[o]suar  frozen=37 mlc=37 w4024=37 b1228=97 b1228c=37 b1228d=37  -> settled 37 (o)
  differ  v2 line 25 grp 354  v2=47  uare[z]ague  frozen=47 mlc=- w4024=47 b1228=47 b1228c=47 b1228d=47  -> settled 47 (z)
  differ  v2 line 25 grp 359  v2=-+  ague[+]ocom  frozen=- mlc=87 w4024=- b1228=- b1228c=- b1228d=-  -> settled - (gap)
  doubted v2 line 26 grp 361  v2=83  uero[c]oman  frozen=83 mlc=83 w4024=83? b1228=83 b1228c=83 b1228d=83  -> settled 83 (c)
  differ  v2 line 26 grp 372  v2=99  ncia[m]ilit  frozen=99 mlc=44 w4024=99 b1228=99 b1228c=99 b1228d=99?  -> settled 99 (m)
  differ  v2 line 27 grp 376  v2=58  mili[t]arca  frozen=58 mlc=52 w4024=58 b1228=58 b1228c=58 b1228d=58  -> settled 58 (t)
  doubted v2 line 27 grp 380  v2=62  tarc[a]pita  frozen=62 mlc=62 w4024=62? b1228=62 b1228c=62 b1228d=62  -> settled 62 (a)
  differ  v2 line 27 grp 381  v2=30  arca[p]itan  frozen=30 mlc=- w4024=30 b1228=30 b1228c=30 b1228d=30  -> settled 30 (p)
  differ  v2 line 27 grp 382  v2=86  rcap[i]tanj  frozen=86 mlc=- w4024=86 b1228=86 b1228c=86 b1228d=86  -> settled 86 (i)
  doubted v2 line 27 grp 387  v2=53  tanj[u]anma  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53 b1228d=53  -> settled 53 (u)
  differ  v2 line 28 grp 398  v2=68  elgu[b]ierr  frozen=68 mlc=68 w4024=58 b1228=68 b1228c=58 b1228d=68  -> settled 68 (b)
  doubted v2 line 30 grp 423  v2=62  naac[a]pita  frozen=62 mlc=62 w4024=62? b1228=62 b1228c=62 b1228d=62  -> settled 62 (a)
  doubted v2 line 30 grp 431  v2=39  alco[m]anda  frozen=39 mlc=39 w4024=39 b1228=39 b1228c=39? b1228d=39  -> settled 39 (m)
  differ  v2 line 31 grp 444  v2=90  acio[p]erez  frozen=90 mlc=90 w4024=90 b1228=40 b1228c=40 b1228d=40?  -> not settled
  differ  v2 line 33 grp 475  v2=81  caaq[e]spas  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=81 b1228d=84  -> settled 81 (e)
  doubted v2 line 35 grp 502  v2=67  ospa[g]ados  frozen=67 mlc=67 w4024=67? b1228=67 b1228c=67 b1228d=67  -> settled 67 (g)
  differ  v2 line 38 grp 530  v2=61  esor[e]riag  frozen=61 mlc=61 w4024=61 b1228=61 b1228c=67 b1228d=67  -> settled 61 (e)
  differ  v2 line 39 grp 538  v2=98  gral[l]anac  frozen=98 mlc=97 w4024=98 b1228=98 b1228c=98 b1228d=98  -> settled 98 (l)
  differ  v2 line 40 grp 548  v2=65  nnje[f]atur  frozen=- mlc=65 w4024=65 b1228=- b1228c=- b1228d=-  -> settled 65* (f)
  differ  v2 line 40 grp 551  v2=53  efat[u]raha  frozen=63 mlc=- w4024=53? b1228=53 b1228c=53 b1228d=53  -> settled 53 (u)
  differ  v2 line 41 grp 571  v2=37  stad[o]cufb  frozen=37 mlc=27 w4024=37 b1228=37 b1228c=37 b1228d=37  -> settled 37 (o)
  doubted v2 line 42 grp 573  v2=53  adoc[u]fbie  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53 b1228d=53  -> settled 53 (u)
  differ  v2 line 42 grp 581  v2=42  erto[s]refe  frozen=42 mlc=52 w4024=52 b1228=52 b1228c=42 b1228d=42  -> settled 42 (s)
  doubted v2 line 43 grp 594  v2=63  sofi[c]iale  frozen=63 mlc=63 w4024=63? b1228=63 b1228c=63 b1228d=63  -> settled 63 (c)
  differ  v2 line 45 grp 613  v2=34  scor[r]espo  frozen=34 mlc=24 w4024=34 b1228=34? b1228c=34 b1228d=34  -> settled 34 (r)
  doubted v2 line 46 grp 621  v2=21  onde[n]anlo  frozen=21 mlc=21 w4024=21 b1228=21 b1228c=21 b1228d=21?  -> settled 21 (n)
  differ  v2 line 47 grp 640  v2=58  anes[t]etad  frozen=58 mlc=52 w4024=58 b1228=58 b1228c=58 b1228d=58  -> settled 58 (t)
  T3: agree 556, differ 51, doubted 39
  T3: mlc has the frozen copy's figures at 609 of 646 places
  T3: w4024 has the frozen copy's figures at 628 of 646 places
  T3: b1228 has the frozen copy's figures at 630 of 646 places
  T3: b1228c has the frozen copy's figures at 627 of 646 places
  T3: b1228d has the frozen copy's figures at 627 of 646 places
== T4: 153 groups in v2; copies frozen mlc tc w4024 b1228 b1228c b1228d
  doubted v2 line  2 grp  12  v2=15  allho[y]gael  frozen=15 mlc=15 tc=15 w4024=15 b1228=15 b1228c=15? b1228d=15  -> settled 15 (y)
  differ  v2 line  4 grp  29  v2=84  estu[j]riop  frozen=82 mlc=82 tc=82 w4024=82? b1228=84 b1228c=84 b1228d=84  -> settled 84 (j)
  differ  v2 line  4 grp  30  v2=94  stuj[r]iopr  frozen=94 mlc=94 tc=94 w4024=94 b1228=94 b1228c=74 b1228d=94  -> settled 94 (r)
  doubted v2 line  7 grp  58  v2=19  iete[v]eint  frozen=19 mlc=19 tc=19 w4024=19 b1228=19? b1228c=19 b1228d=19  -> settled 19 (v)
  doubted v2 line  8 grp  68  v2=15  tres[y]vein  frozen=15 mlc=15 tc=15 w4024=15 b1228=15 b1228c=15? b1228d=15  -> settled 15 (y)
  doubted v2 line  8 grp  69  v2=49  resy[v]eint  frozen=49 mlc=49 tc=49 w4024=49? b1228=49 b1228c=49 b1228d=49?  -> settled 49 (v)
  doubted v2 line 13 grp 114  v2=98  asfa[l]tanl  frozen=98 mlc=98 tc=98 w4024=98 b1228=98 b1228c=98 b1228d=98?  -> settled 98 (l)
  doubted v2 line 15 grp 134  v2=82  ndan[a]gust  frozen=82 mlc=82 tc=82 w4024=82 b1228=82 b1228c=82? b1228d=82  -> settled 82 (a)
  differ  v2 line 15 grp 136  v2=13  anag[u]stin  frozen=13 mlc=15 tc=13 w4024=13? b1228=13 b1228c=13? b1228d=13  -> settled 13 (u)
  doubted v2 line 16 grp 151  v2=??  oarr[?]yo  frozen=??? mlc=??? tc=- w4024=??? b1228=??? b1228c=??? b1228d=???  -> not settled
  doubted v2 line 17 grp 152  v2=55  arr·[y]o  frozen=55 mlc=55 tc=55 w4024=55? b1228=55 b1228c=55 b1228d=55  -> settled 55 (y)
  T4: agree 142, differ 3, doubted 8
  T4: mlc has the frozen copy's figures at 152 of 153 places
  T4: tc has the frozen copy's figures at 152 of 153 places
  T4: w4024 has the frozen copy's figures at 153 of 153 places
  T4: b1228 has the frozen copy's figures at 152 of 153 places
  T4: b1228c has the frozen copy's figures at 151 of 153 places
  T4: b1228d has the frozen copy's figures at 152 of 153 places
== all: agree 988, differ 66, doubted 64
== all: mlc has the frozen copy's figures at 1075 of 1118 places
== all: tc has the frozen copy's figures at 463 of 472 places
== all: w4024 has the frozen copy's figures at 1092 of 1118 places
== all: b1228 has the frozen copy's figures at 1091 of 1118 places
== all: b1228c has the frozen copy's figures at 1091 of 1118 places
== all: b1228d has the frozen copy's figures at 1090 of 1118 places
```
