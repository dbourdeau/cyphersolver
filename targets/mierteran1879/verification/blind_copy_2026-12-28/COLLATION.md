# Collation of the blind copy of 28 Dec 2026 with the other copies (mierteran1879)

A further blind copy (b1228c, 28 Dec 2026) votes since `../blind_copy3_2026-12-28/COLLATION3.md`, which supersedes the count
below (158 of 195). The appendix here is the recount before it; `collate.py --without-b1228c` reproduces it, except the
v2 column at T3 group 551 and T4 group 29, changed after COLLATION3.md. A fourth blind copy (b1228d) votes since
`../blind_copy4_2026-12-28/COLLATION4.md` (still 158 of 195); the recount here is `collate.py --without-b1228c --without-b1228d`.

## The blind copy

Made on 28 Dec 2026 by an AI agent with no access to this repository, no key and no sight of the key page (PDF p. 31-32):
all four telegrams (T1 p. 19-20, T2 p. 21, T4 p. 26-27, T3 p. 28-30), from 300 dpi renders of the Memórica PDF, whose
scans are 150 ppi. 19 figures are marked doubtful; one group of T4 (p. 27) is lost to a hole; T3's looped figure is read as
8 throughout, 8 against 2 being its main risk (`README.txt`). The four `9925-*.txt` files and `README.txt` are as the agent
wrote them. No person has checked it.

## Copies compared

| copy | made | telegrams | independent |
|---|---|---|---|
| frozen | `transcription.txt`, 22 Dec 2026 (hashed) | all | yes |
| v2 | `transcription_v2.txt` (frozen + AI re-reads after the decode) | all | no: the reference for the alignment, not a vote |
| mlc | marcelolacanna, issue #3198 body, 22 Dec 2026 | all | no: made with the key ("Transcription and decipherment were done with an AI assistant", decryption interleaved); compared, not a vote |
| tc | twocool, comment on #3198, frozen before seeing the issue | T1, T2, T4 (its T3 stops after five lines) | no: frozen together with the key ("my first pass had read the digit the plaintext needs rather than the digit written"); compared, not a vote |
| w4024 | `../blind_copy_4024/`, 25 Dec 2026 | all | yes (decision of 26 Dec 2026); its first agent had been told six names: Suárez, Agüero, Carogaria, Flores, Salas, Camacho |
| b1228 | this blind copy | all | yes |
| person | Joshua Farrow (warrofua), issue #4024, 26 Dec 2026: six words of T3 on enlarged pictures | six words | yes, as one more copy (added by hand below); a person, but not an outsider: Farrow directed the copy of 25 Dec |

`python collate.py ISSUE.json COMMENTS.json` (the two from `gh api repos/dbourdeau/cyphersolver/issues/3198` and
`.../issues/3198/comments`) aligns every copy with v2 group by group and prints every place where the copies are not all
the same and undoubted (appendix). Without the two files it compares frozen, w4024 and b1228 only.

## Group by group

1,118 places (1,117 groups of v2 and one group only marcelolacanna has):

| | places | all agree, no doubt | differ | doubted only |
|---|---|---|---|---|
| T1 | 194 | 176 | 10 | 8 |
| T2 | 125 | 122 | 1 | 2 |
| T3 | 646 | 568 | 43 | 35 |
| T4 | 153 | 147 | 2 | 4 |
| all | 1,118 | 1,013 | 56 | 49 |

The blind copy has the frozen copy's figures at 1,091 of the 1,118 places (T1 185/194, T2 124/125, T3 630/646, T4
152/153); the copy of issue #4024 at 1,092, marcelolacanna's at 1,075, two-cool's at 463 of 472.

## The rule (28 Dec 2026)

Where copies disagree, a place is settled when at least two independent copies read it the same way without doubt and
no other reading has as many; a place that only one independent copy reads without doubt, and none reads otherwise
without doubt, also counts (`*` in the appendix). The voting copies are frozen, w4024, b1228 and, for six words of T3,
the person. v2 does not vote. mlc and tc were made with the key or the decode in hand, so they are listed for
comparison and do not vote (session decision of 28 Dec 2026, after the claims review; the first collation of the same
day counted them and gave 160 of 195 by another route). marcelolacanna's copy leaves out the struck groups, so its gap there is
not a reading; the 65 written above the line in *Jefatura* is in a note of the frozen copy and of the blind copy, not
in their lines. A word that the blind copy confirms at figures an AI agent admitted after the decode (struck groups) is
sure when it reads them without doubt. A place that stays two against two is not settled, and its word is a hole. A
slip on the form (the same in every copy) is not settled by any copy.

## Words that change

Against the count of 26 Dec 2026:

| telegram | word | place | voting copies (mlc, tc compared only) | outcome |
|---|---|---|---|---|
| T1 | esto | last group p. 19 | 37: w4024, b1228; 34: frozen (mlc 34; tc 37, withdrawn by him: "crossed; 'esto' needs 37") | settled 37 (o): sure |
| T1 | pueden | first group p. 20 | frozen 38?, w4024 30/38, b1228 38/30?: all doubtful (30 undoubted in mlc and tc only) | not settled: a hole, as before |
| T3 | Antonio | struck 97 | 97: frozen [97], w4024, b1228 (mlc leaves it out); 37 before it: frozen (w4024, b1228 doubtful) | sure |
| T3 | Agüero | struck 37; 62, 34 | 37: frozen [37], w4024, b1228; 62 and 34: three copies against the person's 69 and 31; mlc's extra 87 in no other copy | sure |
| T3 | capitán (before Juan Manuel) | struck 30 86 | frozen [30] [86], w4024, b1228 (mlc leaves them out) | sure |
| T3 | siete | 60/66 | 66: w4024, person; 60: frozen (mlc 60); b1228 60/66? | settled 66 (i): sure, as from 26 Dec |
| T3 | repartieron | 94/92 | 94: frozen, w4024; 92: b1228 (mlc 92) | settled 94 (r): sure, as before |
| T3 | Jacinto | 84 | 84 undoubted in w4024 only, doubtful in frozen and b1228 (mlc 24) | one copy, none against: sure |
| T3 | Robleda | 98/38 | 98: frozen; 38: w4024; b1228 98? (mlc 98) | one against one: hole |
| T3 | (unread word before Lorenzo) | 19/12 | 12: w4024, b1228; 19: frozen (mlc 12) | settled 12 (s), the plural of *subtenientes*: no longer a word |
| T4 | vestuario | 82/84 | 82: frozen; 84: b1228; w4024 82? (mlc, tc 82) | one against one: hole |

Settled without changing a count: Jefe 84 (w4024, b1228; mlc 24), Juan 84 (w4024, b1228), *diez y ocho* 45 (y,
w4024 and b1228), Atanasio's first group 52 (s, w4024 and b1228: *subtenientes Atanasio*, no doubled a), *subtenientes*'
58 (w4024, b1228; the word stays a hole, 89 for b), ayudante 63 (three copies, frozen, mlc and b1228, plus the person:
a slip, a hole; frozen, b1228 and the person vote), Gutiérrez 68 (three copies, frozen, mlc and b1228, plus the person:
a slip, a hole), diez 84 (frozen, b1228; mlc too; w4024 89, person 85: a slip, a hole), Flores 86 (frozen, b1228:
*ilores*, a hole), Ruvalcaba 68 (w4024 only without doubt, none against: sure as decided on 26 Dec 2026). In T1 the c
of *Félix* is 73 in w4024 and b1228 and 43 in the frozen copy (c either way), and in T3 the c of *guarnecen* is 73
(frozen) or 83 (w4024; b1228 doubtful) and its n 21 or 91: c and n either way, the word is sure.

Not settled, the word staying a hole: *de* and *aquel* in T1 (the lone figure 7 is not in the key; 77, in w4024 and
b1228, is g where a is wanted), García (doubtful in every copy), Jefatura (63 frozen, 53 b1228).

Slips on the form that every copy has and no copy settles: T1 *Independencia* (no *den*), *Carrasco* (c twice),
*encuéntrase* (n twice), T2 *Independencia* (stray 67), *Abelardo* (99), T4 *ordenar* (23), *batallones* (25), and in
T3 the slips listed in `../../texts/reading_v2_T3.md`.

## Count

| doc | before (26 Dec) | first collation (28 Dec, mlc and tc voting) | recount (28 Dec, mlc and tc compared only) |
|---|---|---|---|
| T1 | 27 / 34 (0.794) | 29 / 34 (0.853) | 28 / 34 (0.824) |
| T2 | 21 / 23 (0.913) | 21 / 23 (0.913) | 21 / 23 (0.913) |
| T3 | 85 / 112 (0.759) | 86 / 111 (0.775) | 88 / 111 (0.793) |
| T4 | 24 / 27 (0.889) | 24 / 27 (0.889) | 23 / 27 (0.852) |
| all | 157 / 196 (0.801) | 160 / 195 (0.821) | 160 / 195 (0.821) |

The recount is the counted one. Against the first collation: *pueden* (T1), *Robleda* (T3) and *vestuario* (T4) become
holes; *repartieron*, *siete* and *Jacinto* (T3) become sure. The claims review's own run of the same change gave
158 of 195, with *esto* a hole; here *esto* has 37 in two voting copies against 34 in one, so it is settled and sure.

`../../transcription_v2.txt` took nine settled groups in the first collation (T1 41>71 twice, 34>37, 38?>30; T3
46>45, 82>52, 53>63, 68>58, 19>12) and takes one more in the recount (T3 60>66, *siete*); 38?>30 stays written, but
*pueden* is not settled and is a hole.

## Appendix: output of collate.py with both issue files (recount, mlc and tc not voting)

```
== T1: 194 groups in v2; copies frozen mlc tc w4024 b1228
  doubted v2 line  1 grp  13  v2=63  epen[c]iaha  frozen=63 mlc=63 tc=63 w4024=63 b1228=63?  -> settled 63 (c)
  differ  v2 line  4 grp  42  v2=43  elix[c]carr  frozen=43 mlc=43 tc=43 w4024=73 b1228=73  -> settled 73 (c)
  differ  v2 line  4 grp  49  v2=73  rras[c]oenc  frozen=43 mlc=43 tc=73 w4024=73 b1228=73  -> settled 73 (c)
  differ  v2 line  4 grp  50  v2=97  rasc[o]encu  frozen=97 mlc=94 tc=97 w4024=97 b1228=97  -> settled 97 (o)
  differ  v2 line  5 grp  61  v2=71  ntra[e]nesa  frozen=41 mlc=41? tc=71 w4024=71 b1228=71  -> settled 71 (e)
  doubted v2 line  5 grp  66  v2=43  nesa[c]apit  frozen=43 mlc=43 tc=43? w4024=43 b1228=43  -> settled 43 (c)
  differ  v2 line  9 grp  99  v2=90  ndos[p]rese  frozen=70 mlc=90 tc=90 w4024=90 b1228=90  -> settled 90 (p)
  differ  v2 line  9 grp 103  v2=71  pres[e]ncia  frozen=41 mlc=71 tc=71 w4024=71 b1228=71  -> settled 71 (e)
  doubted v2 line  9 grp 108  v2=79  ncia[d]··qu  frozen=79 mlc=79? tc=79 w4024=79 b1228=79  -> settled 79 (d)
  differ  v2 line  9 grp 109  v2=7   ciad[?]·que  frozen=7? mlc=7? tc=4 w4024=7 b1228=4?  -> settled 7* (not in key)
  differ  v2 line  9 grp 110  v2=77  iad·[?]quel  frozen=47 mlc=77? tc=47 w4024=77 b1228=77  -> settled 77 (not in key)
  doubted v2 line  9 grp 111  v2=36  ad··[q]uele  frozen=36 mlc=36? tc=36 w4024=36 b1228=36  -> settled 36 (q)
  doubted v2 line 10 grp 127  v2=68  ensa[b]lemi  frozen=68 mlc=68 tc=68 w4024=68? b1228=68?  -> settled 68* (b)
  doubted v2 line 10 grp 128  v2=98  nsab[l]emis  frozen=98 mlc=98? tc=98 w4024=98? b1228=78?  -> settled 98* (l)
  doubted v2 line 14 grp 169  v2=94  vita[r]male  frozen=94 mlc=94 tc=94 w4024=94 b1228=94?  -> settled 94 (r)
  differ  v2 line 14 grp 178  v2=37  sest[o]pued  frozen=34 mlc=34 tc=37 w4024=37 b1228=37  -> settled 37 (o)
  doubted v2 line 15 grp 179  v2=30  esto[p]uede  frozen=38? mlc=30 tc=30 w4024=30? b1228=38?  -> not settled
  differ  v2 line 15 grp 189  v2=79  reme[d]iars  frozen=79 mlc=79 tc=49 w4024=79 b1228=79  -> settled 79 (d)
  T1: agree 176, differ 10, doubted 8
  T1: mlc has the frozen copy's figures at 189 of 194 places
  T1: tc has the frozen copy's figures at 186 of 194 places
  T1: w4024 has the frozen copy's figures at 186 of 194 places
  T1: b1228 has the frozen copy's figures at 185 of 194 places
== T2: 125 groups in v2; copies frozen mlc tc w4024 b1228
  doubted v2 line  4 grp  46  v2=91  anda[n]tede  frozen=91 mlc=91 tc=91 w4024=91? b1228=91  -> settled 91 (n)
  differ  v2 line  5 grp  58  v2=91  pori[n]depe  frozen=91 mlc=91 tc=91 w4024=91 b1228=71  -> settled 91 (n)
  doubted v2 line  8 grp  93  v2=63  avli[c]enci  frozen=63 mlc=63 tc=63 w4024=63? b1228=63  -> settled 63 (c)
  T2: agree 122, differ 1, doubted 2
  T2: mlc has the frozen copy's figures at 125 of 125 places
  T2: tc has the frozen copy's figures at 125 of 125 places
  T2: w4024 has the frozen copy's figures at 125 of 125 places
  T2: b1228 has the frozen copy's figures at 124 of 125 places
== T3: 645 groups in v2; copies frozen mlc w4024 b1228
  differ  v2 line  1 grp   1  v2=84  [j]efey  frozen=84? mlc=24 w4024=84 b1228=84  -> settled 84 (j)
  doubted v2 line  1 grp   3  v2=85  je[f]eyof  frozen=85? mlc=85 w4024=85 b1228=85  -> settled 85 (f)
  doubted v2 line  2 grp  15  v2=85  ales[f]uerz  frozen=85? mlc=85 w4024=85 b1228=85  -> settled 85 (f)
  differ  v2 line  2 grp  25  v2=45  diez[y]ocho  frozen=46 mlc=45 w4024=45 b1228=45  -> settled 45 (y)
  differ  v2 line  3 grp  30  v2=19  ocho[v]inoa  frozen=17 mlc=19 w4024=19 b1228=19  -> settled 19 (v)
  doubted v2 line  4 grp  44  v2=85  zarn[f]undi  frozen=85? mlc=85 w4024=85 b1228=85  -> settled 85 (f)
  differ  v2 line  4 grp  47  v2=69  nfun[d]irse  frozen=69 mlc=64 w4024=69 b1228=69  -> settled 69 (d)
  differ  v2 line  5 grp  62  v2=94  rtie[r]oncu  frozen=94 mlc=92 w4024=94 b1228=92  -> settled 94 (r)
  doubted v2 line  6 grp  73  v2=53  posg[u]arne  frozen=53 mlc=53 w4024=53? b1228=53  -> settled 53 (u)
  differ  v2 line  6 grp  78  v2=73  arne[c]enes  frozen=73 mlc=73 w4024=83 b1228=83?  -> not settled
  differ  v2 line  6 grp  80  v2=21  nece[n]esta  frozen=21 mlc=91 w4024=21 b1228=91  -> settled 21 (n)
  differ  v2 line  7 grp  94  v2=86  emas[i]guie  frozen=86 mlc=76 w4024=86 b1228=86  -> settled 86 (i)
  doubted v2 line  8 grp  96  v2=53  asig[u]ient  frozen=53 mlc=53 w4024=53? b1228=53  -> settled 53 (u)
  doubted v2 line  8 grp 102  v2=88  ente[b]atall  frozen=88? mlc=88 w4024=88 b1228=88  -> settled 88 (b)
  doubted v2 line  8 grp 106  v2=93  bata[ll]onji  frozen=93? mlc=93 w4024=93 b1228=93  -> settled 93 (ll)
  differ  v2 line  8 grp 109  v2=84  allon[j]iezy  frozen=84 mlc=84 w4024=89 b1228=84  -> settled 84 (j)
  differ  v2 line  8 grp 110  v2=86  llonj[i]ezys  frozen=86 mlc=26 w4024=86 b1228=86  -> settled 86 (i)
  differ  v2 line  9 grp 115  v2=66  ezys[i]etec  frozen=60 mlc=60 w4024=66 b1228=60?  -> not settled
  doubted v2 line  9 grp 120  v2=88  etec[b]pita  frozen=88? mlc=88 w4024=88 b1228=88  -> settled 88 (b)
  differ  v2 line  9 grp 126  v2=84  itan[j]uanu  frozen=24 mlc=14 w4024=84 b1228=84  -> settled 84 (j)
  doubted v2 line 10 grp 135  v2=91  astr[n]bata  frozen=91 mlc=91 w4024=91? b1228=91  -> settled 91 (n)
  doubted v2 line 10 grp 136  v2=78  strn[b]atall  frozen=78? mlc=78 w4024=78 b1228=78  -> settled 78 (b)
  doubted v2 line 10 grp 140  v2=33  bata[ll]ovei  frozen=33 mlc=33 w4024=33? b1228=33?  -> settled 33* (ll)
  doubted v2 line 11 grp 142  v2=19  tallo[v]einj  frozen=19 mlc=19 w4024=19? b1228=19  -> settled 19 (v)
  differ  v2 line 11 grp 145  v2=91  ovei[n]jitr  frozen=91 mlc=41 w4024=91 b1228=91  -> settled 91 (n)
  doubted v2 line 11 grp 149  v2=54  njit[r]esca  frozen=54 mlc=54 w4024=54 b1228=54?  -> settled 54 (r)
  doubted v2 line 11 grp 151  v2=52  itre[s]capi  frozen=52 mlc=52 w4024=52? b1228=52  -> settled 52 (s)
  differ  v2 line 11 grp 152  v2=83  tres[c]apit  frozen=83 mlc=23 w4024=83 b1228=83  -> settled 83 (c)
  doubted v2 line 11 grp 154  v2=90  esca[p]itan  frozen=90 mlc=90 w4024=90 b1228=40?  -> settled 90 (p)
  doubted v2 line 13 grp 181  v2=13  teag[u]stin  frozen=13 mlc=13 w4024=13? b1228=13  -> settled 13 (u)
  doubted v2 line 13 grp 182  v2=52  eagu[s]tini  frozen=52 mlc=52 w4024=52? b1228=52  -> settled 52 (s)
  differ  v2 line 14 grp 186  v2=86  stin[i]lore  frozen=86 mlc=76 w4024=86? b1228=86  -> settled 86 (i)
  doubted v2 line 14 grp 194  v2=88  essu[b]nien  frozen=88? mlc=88 w4024=88 b1228=88  -> settled 88 (b)
  differ  v2 line 15 grp 201  v2=52  ente[s]atan  frozen=82 mlc=52 w4024=52 b1228=52  -> settled 52 (s)
  doubted v2 line 15 grp 208  v2=52  anao[s]ayja  frozen=52 mlc=52 w4024=52? b1228=52  -> settled 52 (s)
  differ  v2 line 15 grp 211  v2=84  osay[j]acin  frozen=84? mlc=24 w4024=84 b1228=84?  -> settled 84* (j)
  differ  v2 line 16 grp 213  v2=83  ayja[c]into  frozen=83 mlc=63 w4024=63? b1228=83  -> settled 83 (c)
  differ  v2 line 16 grp 221  v2=98  orob[l]edab  frozen=98 mlc=98 w4024=38 b1228=98?  -> not settled
  doubted v2 line 16 grp 224  v2=62  bled[a]bata  frozen=62 mlc=62 w4024=62? b1228=62  -> settled 62 (a)
  differ  v2 line 16 grp 225  v2=68  leda[b]atall  frozen=68 mlc=64 w4024=68 b1228=69  -> settled 68 (b)
  differ  v2 line 17 grp 243  v2=83  inco[c]apit  frozen=83 mlc=88 w4024=83 b1228=83  -> settled 83 (c)
  doubted v2 line 18 grp 244  v2=82  ncoc[a]pita  frozen=82 mlc=82 w4024=82? b1228=82  -> settled 82 (a)
  differ  v2 line 19 grp 265  v2=63  doay[c]dant  frozen=63 mlc=63 w4024=53 b1228=63  -> settled 63 (c)
  doubted v2 line 20 grp 277  v2=53  rnlg[u]zman  frozen=53 mlc=53 w4024=53? b1228=53  -> settled 53 (u)
  doubted v2 line 20 grp 281  v2=91  uzma[n]teni  frozen=91 mlc=91 w4024=91? b1228=91  -> settled 91 (n)
  doubted v2 line 21 grp 291  v2=53  ntej[u]anca  frozen=53 mlc=53 w4024=53? b1228=53  -> settled 53 (u)
  doubted v2 line 22 grp 301  v2=6   ogar[?]iasu  frozen=63? mlc=- w4024=63? b1228=6?  -> not settled
  differ  v2 line 22 grp 307  v2=58  asud[t]eent  frozen=68 mlc=58 w4024=58 b1228=58  -> settled 58 (t)
  differ  v2 line 22 grp 311  v2=58  teen[t]eslo  frozen=58 mlc=52 w4024=58 b1228=58  -> settled 58 (t)
  differ  v2 line 22 grp 313  v2=12  ente[s]lore  frozen=19 mlc=12 w4024=12 b1228=12  -> settled 12 (s)
  doubted v2 line 23 grp 323  v2=69  zope[d]raza  frozen=69 mlc=69 w4024=69? b1228=69  -> settled 69 (d)
  doubted v2 line 24 grp 334  v2=37  oant[o]nior  frozen=37 mlc=37 w4024=39? b1228=37?  -> settled 37* (o)
  differ  v2 line 24 grp 337  v2=97  toni[o]ruva  frozen=97 mlc=- w4024=97 b1228=97  -> settled 97 (o)
  differ  v2 line 24 grp 343  v2=63  uval[c]a·aj  frozen=63 mlc=68 w4024=63 b1228=63  -> settled 63 (c)
  doubted v2 line 25 grp 345  v2=6   alca[?]ajos  frozen=6? mlc=- w4024=68 b1228=6?  -> settled 68* (b)
  differ  v2 line 25 grp 348  v2=37  a·aj[o]suar  frozen=37 mlc=37 w4024=37 b1228=97  -> settled 37 (o)
  differ  v2 line 25 grp 354  v2=47  uare[z]ague  frozen=47 mlc=- w4024=47 b1228=47  -> settled 47 (z)
  differ  v2 line 25 grp 359  v2=-+  ague[+]ocom  frozen=- mlc=87 w4024=- b1228=-  -> settled - (gap)
  doubted v2 line 26 grp 361  v2=83  uero[c]oman  frozen=83 mlc=83 w4024=83? b1228=83  -> settled 83 (c)
  differ  v2 line 26 grp 372  v2=99  ncia[m]ilit  frozen=99 mlc=44 w4024=99 b1228=99  -> settled 99 (m)
  differ  v2 line 27 grp 376  v2=58  mili[t]arca  frozen=58 mlc=52 w4024=58 b1228=58  -> settled 58 (t)
  doubted v2 line 27 grp 380  v2=62  tarc[a]pita  frozen=62 mlc=62 w4024=62? b1228=62  -> settled 62 (a)
  differ  v2 line 27 grp 381  v2=30  arca[p]itan  frozen=30 mlc=- w4024=30 b1228=30  -> settled 30 (p)
  differ  v2 line 27 grp 382  v2=86  rcap[i]tanj  frozen=86 mlc=- w4024=86 b1228=86  -> settled 86 (i)
  doubted v2 line 27 grp 387  v2=53  tanj[u]anma  frozen=53 mlc=53 w4024=53? b1228=53  -> settled 53 (u)
  differ  v2 line 28 grp 398  v2=68  elgu[b]ierr  frozen=68 mlc=68 w4024=58 b1228=68  -> settled 68 (b)
  doubted v2 line 30 grp 423  v2=62  naac[a]pita  frozen=62 mlc=62 w4024=62? b1228=62  -> settled 62 (a)
  differ  v2 line 31 grp 444  v2=90  acio[p]erez  frozen=90 mlc=90 w4024=90 b1228=40  -> settled 90 (p)
  doubted v2 line 35 grp 502  v2=67  ospa[g]ados  frozen=67 mlc=67 w4024=67? b1228=67  -> settled 67 (g)
  differ  v2 line 39 grp 538  v2=98  gral[l]anac  frozen=98 mlc=97 w4024=98 b1228=98  -> settled 98 (l)
  differ  v2 line 40 grp 548  v2=65  nnje[f]atcr  frozen=- mlc=65 w4024=65 b1228=-  -> settled 65* (f)
  differ  v2 line 40 grp 551  v2=63  efat[c]raha  frozen=63 mlc=- w4024=53? b1228=53  -> not settled
  differ  v2 line 41 grp 571  v2=37  stad[o]cufb  frozen=37 mlc=27 w4024=37 b1228=37  -> settled 37 (o)
  doubted v2 line 42 grp 573  v2=53  adoc[u]fbie  frozen=53 mlc=53 w4024=53? b1228=53  -> settled 53 (u)
  differ  v2 line 42 grp 581  v2=42  erto[s]refe  frozen=42 mlc=52 w4024=52 b1228=52  -> settled 52 (s)
  doubted v2 line 43 grp 594  v2=63  sofi[c]iale  frozen=63 mlc=63 w4024=63? b1228=63  -> settled 63 (c)
  differ  v2 line 45 grp 613  v2=34  scor[r]espo  frozen=34 mlc=24 w4024=34 b1228=34?  -> settled 34 (r)
  differ  v2 line 47 grp 640  v2=58  anes[t]etad  frozen=58 mlc=52 w4024=58 b1228=58  -> settled 58 (t)
  T3: agree 568, differ 43, doubted 35
  T3: mlc has the frozen copy's figures at 609 of 646 places
  T3: w4024 has the frozen copy's figures at 628 of 646 places
  T3: b1228 has the frozen copy's figures at 630 of 646 places
== T4: 153 groups in v2; copies frozen mlc tc w4024 b1228
  differ  v2 line  4 grp  29  v2=82  estu[a]riop  frozen=82 mlc=82 tc=82 w4024=82? b1228=84  -> not settled
  doubted v2 line  7 grp  58  v2=19  iete[v]eint  frozen=19 mlc=19 tc=19 w4024=19 b1228=19?  -> settled 19 (v)
  doubted v2 line  8 grp  69  v2=49  resy[v]eint  frozen=49 mlc=49 tc=49 w4024=49? b1228=49  -> settled 49 (v)
  differ  v2 line 15 grp 136  v2=13  anag[u]stin  frozen=13 mlc=15 tc=13 w4024=13? b1228=13  -> settled 13 (u)
  doubted v2 line 16 grp 151  v2=??  oarr[?]yo  frozen=??? mlc=??? tc=- w4024=??? b1228=???  -> not settled
  doubted v2 line 17 grp 152  v2=55  arr·[y]o  frozen=55 mlc=55 tc=55 w4024=55? b1228=55  -> settled 55 (y)
  T4: agree 147, differ 2, doubted 4
  T4: mlc has the frozen copy's figures at 152 of 153 places
  T4: tc has the frozen copy's figures at 152 of 153 places
  T4: w4024 has the frozen copy's figures at 153 of 153 places
  T4: b1228 has the frozen copy's figures at 152 of 153 places
== all: agree 1013, differ 56, doubted 49
== all: mlc has the frozen copy's figures at 1075 of 1118 places
== all: tc has the frozen copy's figures at 463 of 472 places
== all: w4024 has the frozen copy's figures at 1092 of 1118 places
== all: b1228 has the frozen copy's figures at 1091 of 1118 places
```
