# AGAD 1/338/0/1/130, scans 2-3: reading of the cipher block

**Route.** The grille of `s2-3_key.tsv` applied to `s2-3_transcription.txt` by `s2-3_decode.py` gives
`s2-3_decryption.txt`; this file makes it into French sentences. Each grid is read in the steps 0, 1, 2, 3 of the key
(turns 0, 3, 2, 1), the order of letter no. 129. Grid 1 = scan 2 (rows 0-13), grid 2 = scan 3 left, grid 3 = scan 3
right (rows 0-6). The text runs on across the grids ("deja | a' parler", "mieux que de | brouiller").

**Language.** French of the 18th century. Spelling as written (demendée, audiance, reponce, satisfesante, toiours,
dessident, flate, tettes, ce rendre, étté, impàtiance). Word division and punctuation are mine.

**Marks (letter by letter, the notation of the pre-registration).**

- plain = sure: both blind passes give this letter in this cell, with no doubt mark.
- `{x}` = probable: one of the two pass readings where they differ, or a letter both passes mark as doubtful, or a
  letter both give in another case or as a variant form of the same letter.
- `[x]` = restored: x is supplied by the sense where the cell is empty or illegible, or holds another letter
  (u for n, ß for t, v c for r e, the f-like glyph for t: one rule for every letter read otherwise than written).
- `‹x›` = unresolved: written there, not placed by the reading (kept as transcribed).

Every word with a `{x}`, `[x]` or `‹x›` is a hole on the README read bar.

## Reading

### Grid 1 (scan 2)

Le Pr Repnin et Benoit Ont demendée hier verba[l]ement au Roi dans une audiance particuliere le {c}hangeme[n]t de la Cons[t]i[t]ution de [1][7]{6}[4] á l'egard de la pluralité et la Ca{ss}a[t]ion d{e} la confederation ; s'ils ne recoivent pas une [r][e]ponce sa{ti}sfesante, ils vont donner une declaration publi{q}ue sur {l}es {p}oints, e[t] ils comme[n]cent deja‹s›

### Grid 2 (scan 3, left)

a' pa{r}ler de reconfed[e]ration. Il es[t] inconceva{b}le sur {q}uoi le Roi s{e} fonde en s'obstinant comme il {f}ait, car j{u}s{q}{u}'{i}ci il a toiours repondu [n]egativement a to{u}tes les demendes de ses ministres. Les vie{u}x ‹tt› dis{e}[n]t {q}ue {c}'est {l}{e} [c]onseil d{e} {j}eunes qui dessident, et on croit q{u}e c'est le Ge{n}{e}{r}al autrichien q[u]i {f}late le Roi {e}{t} lui prom{e}{t} l'a[p]pui de cette {C}our, {e}{t} ‹du› dit au{ss}{i} q[u]e toutes ses jeunes [t]ettes ne souhait[e][nt] pas [m]ie[u]x q{u}e de

### Grid 3 (scan 3, right)

brouiller tout {p}our avoir o[cc]{á}si{on} de ce rendre necessaire. Repnin a donne hi{e}r u[n] diné republicai[n] dont j'ai étté au{ss}i, avec [t]{o}ut notr{e} parti. J'attend av{e}{c} im{p}àti{an}ce {M}o{k}ronow{s}[k]{i}.

## Counts

| Count | Read | Share |
|---|---|---|
| letters, sure + probable (pre-registered measure) | 722 / 756 | **0.955** |
| letters sure | 661 / 756 | 0.874 |
| **words with no marked letter (README read bar)** | **107 / 168** | **0.637** |
| words, probable counted as read | 141 / 168 | 0.839 |

Letters: 661 sure, 61 probable, 29 restored, 5 unresolved. The year digits are not letters and are not counted; the
word they form is a hole.

## Weak points

- **The year of the Constitution, "de [1][7]{6}[4]".** Only the 6 is read; the "7" has the form of this hand's r, the
  1 and the 4 are not legible. 1764 (the Convocation Sejm and its reforms on plurality) comes from history, not from
  the cells.
- **"o[cc]{á}si{on}" (occasion).** One cell, read u by both passes, has to stand for "cc". The sense is strong.
- **"{e}{t} ‹du› dit au{ss}{i}".** "et du dit aussi" is not French; "et lui dit aussi" would need d -> l and one
  more letter. Left unresolved.
- **"Les vie{u}x ‹tt› dis{e}[n]t".** One cell between "vieux" and "disent", a #-like sign (two crossed t?), is not
  placed.
- **The f-like glyph.** In "Constitution", "et ils" and "tettes" (têtes) a tall hooked letter that both passes call f
  stands for t; in "il es[t]" it is a true long-barred f. All five are counted restored. In "fait" and "flate" a third,
  4-like form stands for f (probable).
- **"dessident" (décident).** The ß cell is clear and agreed, so its letters count as sure; the spelling is the
  writer's. The same ß stands for t in "Cassa[t]ion" (restored).
- **"Mo{k}ronow{s}[k]{i}".** The agreed cell reads "hr"; the name is Mokronowski, so h is counted probable k; the
  last cell is "ssi" in pass A and "ski?" in pass B.
- **Grids 1 and 3 are partial** (14 and 7 rows): the writer used only the top rows of the grille, in all four turns.
  The text runs on without a break at every step and grid join.
