# Collation of a further blind copy (b1228c, 28 Dec 2026) with the other copies (mierteran1879)

A fourth blind copy (b1228d, 28 Dec 2026) votes since `../blind_copy4_2026-12-28/COLLATION4.md`, which supersedes the
list of places below (the count stays 158 of 195: *repartieron* a hole, *Robleda* sure). The appendix here is
`collate.py --without-b1228d`.

## The copy

Made on 28 Dec 2026 by an AI agent with no access to this repository, no key, no sight of the key page (PDF p. 31-32)
and no sight of the other copies: all four telegrams (T1 p. 19-20, T2 p. 21, T4 p. 26-27, T3 p. 28-30), from 300 dpi
renders of the Memórica PDF (the scans are 150 ppi). 28 figures are marked doubtful, among them a "#"-like mark before
38 on p. 20 line 15 (the copy says it may be a mark, not a figure; 38 itself is not marked doubtful); the first line of
p. 27 is damaged at the right edge after "24.", where a group may be lost (??); p. 28 has heavy show-through from its
verso (`README.txt`). The four `9925-*.txt` files and `README.txt` are as the agent wrote them. No person has checked it.

## Method

`../blind_copy_2026-12-28/collate.py` now reads this copy as `b1228c` (same file format as the blind copy of 28 Dec)
and counts it as a voter: the voting copies are the frozen `transcription.txt`, the copy of issue #4024 (w4024), the
blind copy of 28 Dec (b1228), this copy (b1228c) and, for six words of T3, Joshua Farrow's readings (added by hand).
marcelolacanna's and twocool's copies, made with the key, are printed for comparison and do not vote. The rule is that of
28 Dec 2026 (NOTES): a place is settled when at least two voting copies read it the same way without doubt and no other
reading has as many; a place that only one voting copy reads without doubt, and none reads otherwise without doubt, also
counts (`*`); a place left two against two is not settled and its word is a hole; a slip on the form (the same in
every copy, or settled at a figure that does not give the wanted letter) stays a hole. The "#" before 38 is dropped by
the parser and the group read as written. `python collate.py --without-b1228c ISSUE.json COMMENTS.json` gives the
recount of `../blind_copy_2026-12-28/COLLATION.md` (except the v2 column at the two groups changed below).

## Group by group

The same 1,118 places as before (this copy adds no place):

| | places | all agree, no doubt | differ | doubted only |
|---|---|---|---|---|
| T1 | 194 | 172 | 11 | 11 |
| T2 | 125 | 122 | 1 | 2 |
| T3 | 646 | 560 | 48 | 38 |
| T4 | 153 | 143 | 3 | 7 |
| all | 1,118 | 997 | 63 | 58 |

This copy has the frozen copy's figures at 1,091 of 1,118 places (T1 189/194, T2 124/125, T3 627/646, T4 151/153),
as many as the blind copy of 28 Dec; the copy of issue #4024 has 1,092.

## Places whose class changed

Against the recount of 28 Dec 2026 (`../blind_copy_2026-12-28/COLLATION.md`, b1228c not voting). "Agree" = every
copy the same and undoubted.

| telegram | place (v2 group) | word | voting copies | before | now | word |
|---|---|---|---|---|---|---|
| T1 | 99 | presencia (p) | 90: w4024, b1228; 70 (h): frozen, b1228c | settled 90 | not settled (two against two) | sure > **hole** |
| T1 | 127 | sablemis... (68) | 68: frozen, b1228c; w4024, b1228 doubtful | settled 68* | settled 68 | no change |
| T1 | 179 | pueden (first group p. 20) | 38: b1228c (after the "#" mark); frozen 38?, w4024 30?, b1228 38/30? | not settled | settled 38* (l) | hole, as before |
| T1 | 56, 80, 164, 170 | encuentra, comandante, cierto, males | all the same; b1228c doubtful | agree | settled as before | no change |
| T2 | 58 | Independencia (n) | 91: frozen, w4024; 71: b1228, b1228c | settled 91 | not settled | hole, as before (stray 67 on the form) |
| T3 | 82, 91, 233, 431 | este, manera, veinticinco, comandante | all the same; b1228c doubtful | agree | settled as before | no change |
| T3 | 115 | siete (i) | 66: w4024, b1228c (and the person); 60: frozen; b1228 doubtful | not settled by the script (settled with the person) | settled 66 | sure, as before |
| T3 | 140, 334 | batallón (23), Antonio (o) | b1228c undoubted with the frozen copy | settled \* | settled | no change |
| T3 | 172, 200 | teniente, subtenientes (e) | 81: frozen, w4024, b1228; 84: b1228c | agree | settled 81 | no change |
| T3 | 211 | Jacinto (j) | 84: w4024, b1228c; frozen, b1228 doubtful | settled 84* | settled 84 | sure, as before |
| T3 | 225 | Batallón (veinticinco) (b) | 68: frozen, w4024; 69 (d): b1228, b1228c | settled 68 | not settled | sure > **hole** |
| T3 | 259 | Loredo (r) | 24: frozen, w4024, b1228; 84: b1228c | agree | settled 24 | no change |
| T3 | 301 | García (c wanted) | 68 (b): b1228c; the others doubtful | not settled | settled 68* (b) | hole, as before (now a slip or misreading, not an open figure) |
| T3 | 307 | subtenientes (t) | 58: w4024, b1228; 68: frozen, b1228c | settled 58 | not settled | hole, as before (89 for b) |
| T3 | 398 | Gutiérrez (68 for t) | 68: frozen, b1228; 58: w4024, b1228c (the person 68) | settled 68 | 68 with the person; two against two without | hole, as before |
| T3 | 444 | Pérez (p) | 90: frozen, w4024; 40 (not in the key): b1228, b1228c | settled 90 | not settled | sure > **hole** |
| T3 | 530 | Tesorería (e) | 61: frozen, w4024, b1228; 67: b1228c | agree | settled 61 | no change |
| T3 | 551 | Jefatura (u) | 53: b1228, b1228c; 63 (c): frozen; w4024 doubtful | not settled | settled 53 (u) | hole > **sure** |
| T3 | 581 | ciertos (s) | 42: frozen, b1228c; 52: w4024, b1228 | settled 52 | not settled | s either way: sure, as before |
| T4 | 12, 68, 134 | hoy, y, Agustín | all the same; b1228c doubtful | agree | settled as before | no change |
| T4 | 29 | vestuario (a) | 84 (j): b1228, b1228c; 82: frozen; w4024 doubtful | not settled | settled 84 (j) | hole, as before (now a slip, settled) |
| T4 | 30 | vestuario (r) | 94: frozen, w4024, b1228; 74: b1228c | agree | settled 94 | no change |

Unchanged and still not settled: *de aquel* (T1; b1228c has 7? and 77), *Robleda* (T3; 98 frozen, 38 w4024, b1228 98?,
b1228c 38?), *guarnecen*'s c (73 or 83, c either way), *Arroyo* (T4; b1228c also marks the group after 24 lost).
Unchanged and settled: *esto* (37: w4024, b1228; b1228c 34?, doubtful, does not unsettle it), *Juan* after the first
capitán (84: w4024, b1228; b1228c 94), *Ruvalcaba* (68: w4024; b1228c 68?), the struck groups of *Antonio*, *Suárez*,
*Agüero* and *capitán* (b1228c reads them as the frozen copy does).

`../../transcription_v2.txt` takes the two settled groups that differed from it: T3 63>53 (*Jefatura*), T4 82>84
(*vestuario*, a slip on the form). The starred settlements (*pueden* 38, *García* 68) are not written into it, as
*Ruvalcaba*'s 68 was not.

## Count

| doc | recount of 28 Dec (b1228c not voting) | with b1228c voting |
|---|---|---|
| T1 | 28 / 34 (0.824) | 27 / 34 (0.794): *presencia* a hole |
| T2 | 21 / 23 (0.913) | 21 / 23 (0.913) |
| T3 | 88 / 111 (0.793) | 87 / 111 (0.784): *Batallón* (veinticinco) and *Pérez* holes, *Jefatura* sure |
| T4 | 23 / 27 (0.852) | 23 / 27 (0.852) |
| all | 160 / 195 (0.821) | 158 / 195 (0.810) |

The holes are 37: T1 6 > 7, T2 2, T3 23 > 24, T4 4.

## Appendix: output of collate.py with both issue files (b1228c voting)

```
== T1: 194 groups in v2; copies frozen mlc tc w4024 b1228 b1228c
  doubted v2 line  1 grp  13  v2=63  epen[c]iaha  frozen=63 mlc=63 tc=63 w4024=63 b1228=63? b1228c=63  -> settled 63 (c)
  differ  v2 line  4 grp  42  v2=43  elix[c]carr  frozen=43 mlc=43 tc=43 w4024=73 b1228=73 b1228c=73  -> settled 73 (c)
  differ  v2 line  4 grp  49  v2=73  rras[c]oenc  frozen=43 mlc=43 tc=73 w4024=73 b1228=73 b1228c=73  -> settled 73 (c)
  differ  v2 line  4 grp  50  v2=97  rasc[o]encu  frozen=97 mlc=94 tc=97 w4024=97 b1228=97 b1228c=97?  -> settled 97 (o)
  doubted v2 line  5 grp  56  v2=91  ncue[n]ntra  frozen=91 mlc=91 tc=91 w4024=91 b1228=91 b1228c=91?  -> settled 91 (n)
  differ  v2 line  5 grp  61  v2=71  ntra[e]nesa  frozen=41 mlc=41? tc=71 w4024=71 b1228=71 b1228c=71?  -> settled 71 (e)
  doubted v2 line  5 grp  66  v2=43  nesa[c]apit  frozen=43 mlc=43 tc=43? w4024=43 b1228=43 b1228c=43  -> settled 43 (c)
  doubted v2 line  7 grp  80  v2=91  anda[n]tedi  frozen=91 mlc=91 tc=91 w4024=91 b1228=91 b1228c=91?  -> settled 91 (n)
  differ  v2 line  9 grp  99  v2=90  ndos[p]rese  frozen=70 mlc=90 tc=90 w4024=90 b1228=90 b1228c=70  -> not settled
  differ  v2 line  9 grp 103  v2=71  pres[e]ncia  frozen=41 mlc=71 tc=71 w4024=71 b1228=71 b1228c=71  -> settled 71 (e)
  doubted v2 line  9 grp 108  v2=79  ncia[d]··qu  frozen=79 mlc=79? tc=79 w4024=79 b1228=79 b1228c=79  -> settled 79 (d)
  differ  v2 line  9 grp 109  v2=7   ciad[?]·que  frozen=7? mlc=7? tc=4 w4024=7 b1228=4? b1228c=7?  -> settled 7* (not in key)
  differ  v2 line  9 grp 110  v2=77  iad·[?]quel  frozen=47 mlc=77? tc=47 w4024=77 b1228=77 b1228c=77  -> settled 77 (not in key)
  doubted v2 line  9 grp 111  v2=36  ad··[q]uele  frozen=36 mlc=36? tc=36 w4024=36 b1228=36 b1228c=36  -> settled 36 (q)
  doubted v2 line 10 grp 127  v2=68  ensa[b]lemi  frozen=68 mlc=68 tc=68 w4024=68? b1228=68? b1228c=68  -> settled 68 (b)
  doubted v2 line 10 grp 128  v2=98  nsab[l]emis  frozen=98 mlc=98? tc=98 w4024=98? b1228=78? b1228c=98?  -> settled 98* (l)
  doubted v2 line 13 grp 164  v2=81  erto[e]vita  frozen=81 mlc=81 tc=81 w4024=81 b1228=81 b1228c=81?  -> settled 81 (e)
  doubted v2 line 14 grp 169  v2=94  vita[r]male  frozen=94 mlc=94 tc=94 w4024=94 b1228=94? b1228c=94  -> settled 94 (r)
  doubted v2 line 14 grp 170  v2=99  itar[m]ales  frozen=99 mlc=99 tc=99 w4024=99 b1228=99 b1228c=99?  -> settled 99 (m)
  differ  v2 line 14 grp 178  v2=37  sest[o]pued  frozen=34 mlc=34 tc=37 w4024=37 b1228=37 b1228c=34?  -> settled 37 (o)
  differ  v2 line 15 grp 179  v2=30  esto[p]uede  frozen=38? mlc=30 tc=30 w4024=30? b1228=38? b1228c=38  -> settled 38* (l)
  differ  v2 line 15 grp 189  v2=79  reme[d]iars  frozen=79 mlc=79 tc=49 w4024=79 b1228=79 b1228c=79  -> settled 79 (d)
  T1: agree 172, differ 11, doubted 11
  T1: mlc has the frozen copy's figures at 189 of 194 places
  T1: tc has the frozen copy's figures at 186 of 194 places
  T1: w4024 has the frozen copy's figures at 186 of 194 places
  T1: b1228 has the frozen copy's figures at 185 of 194 places
  T1: b1228c has the frozen copy's figures at 189 of 194 places
== T2: 125 groups in v2; copies frozen mlc tc w4024 b1228 b1228c
  doubted v2 line  4 grp  46  v2=91  anda[n]tede  frozen=91 mlc=91 tc=91 w4024=91? b1228=91 b1228c=91  -> settled 91 (n)
  differ  v2 line  5 grp  58  v2=91  pori[n]depe  frozen=91 mlc=91 tc=91 w4024=91 b1228=71 b1228c=71  -> not settled
  doubted v2 line  8 grp  93  v2=63  avli[c]enci  frozen=63 mlc=63 tc=63 w4024=63? b1228=63 b1228c=63  -> settled 63 (c)
  T2: agree 122, differ 1, doubted 2
  T2: mlc has the frozen copy's figures at 125 of 125 places
  T2: tc has the frozen copy's figures at 125 of 125 places
  T2: w4024 has the frozen copy's figures at 125 of 125 places
  T2: b1228 has the frozen copy's figures at 124 of 125 places
  T2: b1228c has the frozen copy's figures at 124 of 125 places
== T3: 645 groups in v2; copies frozen mlc w4024 b1228 b1228c
  differ  v2 line  1 grp   1  v2=84  [j]efey  frozen=84? mlc=24 w4024=84 b1228=84 b1228c=84  -> settled 84 (j)
  doubted v2 line  1 grp   3  v2=85  je[f]eyof  frozen=85? mlc=85 w4024=85 b1228=85 b1228c=85  -> settled 85 (f)
  doubted v2 line  2 grp  15  v2=85  ales[f]uerz  frozen=85? mlc=85 w4024=85 b1228=85 b1228c=85  -> settled 85 (f)
  differ  v2 line  2 grp  25  v2=45  diez[y]ocho  frozen=46 mlc=45 w4024=45 b1228=45 b1228c=46?  -> settled 45 (y)
  differ  v2 line  3 grp  30  v2=19  ocho[v]inoa  frozen=17 mlc=19 w4024=19 b1228=19 b1228c=19  -> settled 19 (v)
  doubted v2 line  4 grp  44  v2=85  zarn[f]undi  frozen=85? mlc=85 w4024=85 b1228=85 b1228c=85  -> settled 85 (f)
  differ  v2 line  4 grp  47  v2=69  nfun[d]irse  frozen=69 mlc=64 w4024=69 b1228=69 b1228c=69  -> settled 69 (d)
  differ  v2 line  5 grp  62  v2=94  rtie[r]oncu  frozen=94 mlc=92 w4024=94 b1228=92 b1228c=92?  -> settled 94 (r)
  doubted v2 line  6 grp  73  v2=53  posg[u]arne  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53  -> settled 53 (u)
  differ  v2 line  6 grp  78  v2=73  arne[c]enes  frozen=73 mlc=73 w4024=83 b1228=83? b1228c=73?  -> not settled
  differ  v2 line  6 grp  80  v2=21  nece[n]esta  frozen=21 mlc=91 w4024=21 b1228=91 b1228c=21  -> settled 21 (n)
  doubted v2 line  6 grp  82  v2=42  cene[s]tado  frozen=42 mlc=42 w4024=42 b1228=42 b1228c=42?  -> settled 42 (s)
  doubted v2 line  7 grp  91  v2=99  mane[m]asig  frozen=99 mlc=99 w4024=99 b1228=99 b1228c=99?  -> settled 99 (m)
  differ  v2 line  7 grp  94  v2=86  emas[i]guie  frozen=86 mlc=76 w4024=86 b1228=86 b1228c=86  -> settled 86 (i)
  doubted v2 line  8 grp  96  v2=53  asig[u]ient  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53  -> settled 53 (u)
  doubted v2 line  8 grp 102  v2=88  ente[b]atall  frozen=88? mlc=88 w4024=88 b1228=88 b1228c=88  -> settled 88 (b)
  doubted v2 line  8 grp 106  v2=93  bata[ll]onji  frozen=93? mlc=93 w4024=93 b1228=93 b1228c=93  -> settled 93 (ll)
  differ  v2 line  8 grp 109  v2=84  allon[j]iezy  frozen=84 mlc=84 w4024=89 b1228=84 b1228c=84  -> settled 84 (j)
  differ  v2 line  8 grp 110  v2=86  llonj[i]ezys  frozen=86 mlc=26 w4024=86 b1228=86 b1228c=86  -> settled 86 (i)
  differ  v2 line  9 grp 115  v2=66  ezys[i]etec  frozen=60 mlc=60 w4024=66 b1228=60? b1228c=66  -> settled 66 (i)
  doubted v2 line  9 grp 120  v2=88  etec[b]pita  frozen=88? mlc=88 w4024=88 b1228=88 b1228c=88  -> settled 88 (b)
  differ  v2 line  9 grp 126  v2=84  itan[j]uanu  frozen=24 mlc=14 w4024=84 b1228=84 b1228c=94  -> settled 84 (j)
  doubted v2 line 10 grp 135  v2=91  astr[n]bata  frozen=91 mlc=91 w4024=91? b1228=91 b1228c=91  -> settled 91 (n)
  doubted v2 line 10 grp 136  v2=78  strn[b]atall  frozen=78? mlc=78 w4024=78 b1228=78 b1228c=78  -> settled 78 (b)
  doubted v2 line 10 grp 140  v2=33  bata[ll]ovei  frozen=33 mlc=33 w4024=33? b1228=33? b1228c=33  -> settled 33 (ll)
  doubted v2 line 11 grp 142  v2=19  tallo[v]einj  frozen=19 mlc=19 w4024=19? b1228=19 b1228c=19  -> settled 19 (v)
  differ  v2 line 11 grp 145  v2=91  ovei[n]jitr  frozen=91 mlc=41 w4024=91 b1228=91 b1228c=91  -> settled 91 (n)
  doubted v2 line 11 grp 149  v2=54  njit[r]esca  frozen=54 mlc=54 w4024=54 b1228=54? b1228c=54  -> settled 54 (r)
  differ  v2 line 11 grp 151  v2=52  itre[s]capi  frozen=52 mlc=52 w4024=52? b1228=52 b1228c=58  -> settled 52 (s)
  differ  v2 line 11 grp 152  v2=83  tres[c]apit  frozen=83 mlc=23 w4024=83 b1228=83 b1228c=83  -> settled 83 (c)
  doubted v2 line 11 grp 154  v2=90  esca[p]itan  frozen=90 mlc=90 w4024=90 b1228=40? b1228c=90  -> settled 90 (p)
  differ  v2 line 13 grp 172  v2=81  llezt[e]nien  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=84  -> settled 81 (e)
  doubted v2 line 13 grp 181  v2=13  teag[u]stin  frozen=13 mlc=13 w4024=13? b1228=13 b1228c=13  -> settled 13 (u)
  doubted v2 line 13 grp 182  v2=52  eagu[s]tini  frozen=52 mlc=52 w4024=52? b1228=52 b1228c=52  -> settled 52 (s)
  differ  v2 line 14 grp 186  v2=86  stin[i]lore  frozen=86 mlc=76 w4024=86? b1228=86 b1228c=86  -> settled 86 (i)
  doubted v2 line 14 grp 194  v2=88  essu[b]nien  frozen=88? mlc=88 w4024=88 b1228=88 b1228c=88  -> settled 88 (b)
  differ  v2 line 15 grp 200  v2=81  ient[e]sata  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=84  -> settled 81 (e)
  differ  v2 line 15 grp 201  v2=52  ente[s]atan  frozen=82 mlc=52 w4024=52 b1228=52 b1228c=52  -> settled 52 (s)
  doubted v2 line 15 grp 208  v2=52  anao[s]ayja  frozen=52 mlc=52 w4024=52? b1228=52 b1228c=52  -> settled 52 (s)
  differ  v2 line 15 grp 211  v2=84  osay[j]acin  frozen=84? mlc=24 w4024=84 b1228=84? b1228c=84  -> settled 84 (j)
  differ  v2 line 16 grp 213  v2=83  ayja[c]into  frozen=83 mlc=63 w4024=63? b1228=83 b1228c=83  -> settled 83 (c)
  differ  v2 line 16 grp 221  v2=98  orob[l]edab  frozen=98 mlc=98 w4024=38 b1228=98? b1228c=38?  -> not settled
  doubted v2 line 16 grp 224  v2=62  bled[a]bata  frozen=62 mlc=62 w4024=62? b1228=62 b1228c=62  -> settled 62 (a)
  differ  v2 line 16 grp 225  v2=68  leda[b]atall  frozen=68 mlc=64 w4024=68 b1228=69 b1228c=69  -> not settled
  doubted v2 line 17 grp 233  v2=81  llonv[e]inti  frozen=81 mlc=81 w4024=81 b1228=81 b1228c=81?  -> settled 81 (e)
  differ  v2 line 17 grp 243  v2=83  inco[c]apit  frozen=83 mlc=88 w4024=83 b1228=83 b1228c=83  -> settled 83 (c)
  doubted v2 line 18 grp 244  v2=82  ncoc[a]pita  frozen=82 mlc=82 w4024=82? b1228=82 b1228c=82  -> settled 82 (a)
  differ  v2 line 19 grp 259  v2=24  iolo[r]edoa  frozen=24 mlc=24 w4024=24 b1228=24 b1228c=84  -> settled 24 (r)
  differ  v2 line 19 grp 265  v2=63  doay[c]dant  frozen=63 mlc=63 w4024=53 b1228=63 b1228c=63  -> settled 63 (c)
  doubted v2 line 20 grp 277  v2=53  rnlg[u]zman  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53  -> settled 53 (u)
  doubted v2 line 20 grp 281  v2=91  uzma[n]teni  frozen=91 mlc=91 w4024=91? b1228=91 b1228c=91  -> settled 91 (n)
  doubted v2 line 21 grp 291  v2=53  ntej[u]anca  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53  -> settled 53 (u)
  doubted v2 line 22 grp 301  v2=6   ogar[?]iasu  frozen=63? mlc=- w4024=63? b1228=6? b1228c=68  -> settled 68* (b)
  differ  v2 line 22 grp 307  v2=58  asud[t]eent  frozen=68 mlc=58 w4024=58 b1228=58 b1228c=68  -> not settled
  differ  v2 line 22 grp 311  v2=58  teen[t]eslo  frozen=58 mlc=52 w4024=58 b1228=58 b1228c=58  -> settled 58 (t)
  differ  v2 line 22 grp 313  v2=12  ente[s]lore  frozen=19 mlc=12 w4024=12 b1228=12 b1228c=12  -> settled 12 (s)
  doubted v2 line 23 grp 323  v2=69  zope[d]raza  frozen=69 mlc=69 w4024=69? b1228=69 b1228c=69  -> settled 69 (d)
  doubted v2 line 24 grp 334  v2=37  oant[o]nior  frozen=37 mlc=37 w4024=39? b1228=37? b1228c=37  -> settled 37 (o)
  differ  v2 line 24 grp 337  v2=97  toni[o]ruva  frozen=97 mlc=- w4024=97 b1228=97 b1228c=97  -> settled 97 (o)
  differ  v2 line 24 grp 343  v2=63  uval[c]a·aj  frozen=63 mlc=68 w4024=63 b1228=63 b1228c=68  -> settled 63 (c)
  doubted v2 line 25 grp 345  v2=6   alca[?]ajos  frozen=6? mlc=- w4024=68 b1228=6? b1228c=68?  -> settled 68* (b)
  differ  v2 line 25 grp 348  v2=37  a·aj[o]suar  frozen=37 mlc=37 w4024=37 b1228=97 b1228c=37  -> settled 37 (o)
  differ  v2 line 25 grp 354  v2=47  uare[z]ague  frozen=47 mlc=- w4024=47 b1228=47 b1228c=47  -> settled 47 (z)
  differ  v2 line 25 grp 359  v2=-+  ague[+]ocom  frozen=- mlc=87 w4024=- b1228=- b1228c=-  -> settled - (gap)
  doubted v2 line 26 grp 361  v2=83  uero[c]oman  frozen=83 mlc=83 w4024=83? b1228=83 b1228c=83  -> settled 83 (c)
  differ  v2 line 26 grp 372  v2=99  ncia[m]ilit  frozen=99 mlc=44 w4024=99 b1228=99 b1228c=99  -> settled 99 (m)
  differ  v2 line 27 grp 376  v2=58  mili[t]arca  frozen=58 mlc=52 w4024=58 b1228=58 b1228c=58  -> settled 58 (t)
  doubted v2 line 27 grp 380  v2=62  tarc[a]pita  frozen=62 mlc=62 w4024=62? b1228=62 b1228c=62  -> settled 62 (a)
  differ  v2 line 27 grp 381  v2=30  arca[p]itan  frozen=30 mlc=- w4024=30 b1228=30 b1228c=30  -> settled 30 (p)
  differ  v2 line 27 grp 382  v2=86  rcap[i]tanj  frozen=86 mlc=- w4024=86 b1228=86 b1228c=86  -> settled 86 (i)
  doubted v2 line 27 grp 387  v2=53  tanj[u]anma  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53  -> settled 53 (u)
  differ  v2 line 28 grp 398  v2=68  elgu[b]ierr  frozen=68 mlc=68 w4024=58 b1228=68 b1228c=58  -> not settled
  doubted v2 line 30 grp 423  v2=62  naac[a]pita  frozen=62 mlc=62 w4024=62? b1228=62 b1228c=62  -> settled 62 (a)
  doubted v2 line 30 grp 431  v2=39  alco[m]anda  frozen=39 mlc=39 w4024=39 b1228=39 b1228c=39?  -> settled 39 (m)
  differ  v2 line 31 grp 444  v2=90  acio[p]erez  frozen=90 mlc=90 w4024=90 b1228=40 b1228c=40  -> not settled
  doubted v2 line 35 grp 502  v2=67  ospa[g]ados  frozen=67 mlc=67 w4024=67? b1228=67 b1228c=67  -> settled 67 (g)
  differ  v2 line 38 grp 530  v2=61  esor[e]riag  frozen=61 mlc=61 w4024=61 b1228=61 b1228c=67  -> settled 61 (e)
  differ  v2 line 39 grp 538  v2=98  gral[l]anac  frozen=98 mlc=97 w4024=98 b1228=98 b1228c=98  -> settled 98 (l)
  differ  v2 line 40 grp 548  v2=65  nnje[f]atur  frozen=- mlc=65 w4024=65 b1228=- b1228c=-  -> settled 65* (f)
  differ  v2 line 40 grp 551  v2=53  efat[u]raha  frozen=63 mlc=- w4024=53? b1228=53 b1228c=53  -> settled 53 (u)
  differ  v2 line 41 grp 571  v2=37  stad[o]cufb  frozen=37 mlc=27 w4024=37 b1228=37 b1228c=37  -> settled 37 (o)
  doubted v2 line 42 grp 573  v2=53  adoc[u]fbie  frozen=53 mlc=53 w4024=53? b1228=53 b1228c=53  -> settled 53 (u)
  differ  v2 line 42 grp 581  v2=42  erto[s]refe  frozen=42 mlc=52 w4024=52 b1228=52 b1228c=42  -> not settled
  doubted v2 line 43 grp 594  v2=63  sofi[c]iale  frozen=63 mlc=63 w4024=63? b1228=63 b1228c=63  -> settled 63 (c)
  differ  v2 line 45 grp 613  v2=34  scor[r]espo  frozen=34 mlc=24 w4024=34 b1228=34? b1228c=34  -> settled 34 (r)
  differ  v2 line 47 grp 640  v2=58  anes[t]etad  frozen=58 mlc=52 w4024=58 b1228=58 b1228c=58  -> settled 58 (t)
  T3: agree 560, differ 48, doubted 38
  T3: mlc has the frozen copy's figures at 609 of 646 places
  T3: w4024 has the frozen copy's figures at 628 of 646 places
  T3: b1228 has the frozen copy's figures at 630 of 646 places
  T3: b1228c has the frozen copy's figures at 627 of 646 places
== T4: 153 groups in v2; copies frozen mlc tc w4024 b1228 b1228c
  doubted v2 line  2 grp  12  v2=15  allho[y]gael  frozen=15 mlc=15 tc=15 w4024=15 b1228=15 b1228c=15?  -> settled 15 (y)
  differ  v2 line  4 grp  29  v2=84  estu[j]riop  frozen=82 mlc=82 tc=82 w4024=82? b1228=84 b1228c=84  -> settled 84 (j)
  differ  v2 line  4 grp  30  v2=94  stuj[r]iopr  frozen=94 mlc=94 tc=94 w4024=94 b1228=94 b1228c=74  -> settled 94 (r)
  doubted v2 line  7 grp  58  v2=19  iete[v]eint  frozen=19 mlc=19 tc=19 w4024=19 b1228=19? b1228c=19  -> settled 19 (v)
  doubted v2 line  8 grp  68  v2=15  tres[y]vein  frozen=15 mlc=15 tc=15 w4024=15 b1228=15 b1228c=15?  -> settled 15 (y)
  doubted v2 line  8 grp  69  v2=49  resy[v]eint  frozen=49 mlc=49 tc=49 w4024=49? b1228=49 b1228c=49  -> settled 49 (v)
  doubted v2 line 15 grp 134  v2=82  ndan[a]gust  frozen=82 mlc=82 tc=82 w4024=82 b1228=82 b1228c=82?  -> settled 82 (a)
  differ  v2 line 15 grp 136  v2=13  anag[u]stin  frozen=13 mlc=15 tc=13 w4024=13? b1228=13 b1228c=13?  -> settled 13 (u)
  doubted v2 line 16 grp 151  v2=??  oarr[?]yo  frozen=??? mlc=??? tc=- w4024=??? b1228=??? b1228c=???  -> not settled
  doubted v2 line 17 grp 152  v2=55  arr·[y]o  frozen=55 mlc=55 tc=55 w4024=55? b1228=55 b1228c=55  -> settled 55 (y)
  T4: agree 143, differ 3, doubted 7
  T4: mlc has the frozen copy's figures at 152 of 153 places
  T4: tc has the frozen copy's figures at 152 of 153 places
  T4: w4024 has the frozen copy's figures at 153 of 153 places
  T4: b1228 has the frozen copy's figures at 152 of 153 places
  T4: b1228c has the frozen copy's figures at 151 of 153 places
== all: agree 997, differ 63, doubted 58
== all: mlc has the frozen copy's figures at 1075 of 1118 places
== all: tc has the frozen copy's figures at 463 of 472 places
== all: w4024 has the frozen copy's figures at 1092 of 1118 places
== all: b1228 has the frozen copy's figures at 1091 of 1118 places
== all: b1228c has the frozen copy's figures at 1091 of 1118 places
```
