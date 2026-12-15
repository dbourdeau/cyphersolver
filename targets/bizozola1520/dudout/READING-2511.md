# bizozola1520: a person's look at nine signs of BnF fr. 3034 ff. 156-157 (sign plate 2511) and a word recount

Plate: `sign_check_2511/`. The selection rule `REGLE-SELECTION.md` (French) was hashed before any vignette; it is copied
byte for byte with its `.sha256`, with `AVENANT-1.md` (written after the vignettes, before sending) and an English
translation `RULE-2511.md`. Answers: `reponses-bizozola1520-2511.json`, byte for byte as exported, with its `.sha256`
(719897c4…). Key: `key-2511-bizozola1520.json`, the hidden option mapping derived from the private key file (opened
after the answers; its SHA-256 is given). Per-question table: `results.tsv`. Recount: `recount_2511.py`.
The reader is Brice Dudout; he saw only the boxed sign and the example shapes, never the word. No remark was given.
No image or crop is committed (the Gallica views are public; the boxes in the key file point to them).

## 1. Controls
K1 249_02 r4 `+` (papa), K2 247_11 r21 `g` (questa), K3 246_16 r18 `d` (sandro): **3 of 3 passed**, so the answers are
integrated. Every option of a set is a different sign with a different value, so each answer has a single value.

## 2. What the answers settle (labels of `codes.txt`)
| target | place | label | answer | consequence |
|---|---|---|---|---|
| A1 | 246_03 r20 | `f` | `5` | `8fz8o` -> `85z8o` = "Iulio" (as `85z8o` at 248_02, 248_12, 249_05) |
| A3 | 246_12 r20 | `+` | `q` | `J+n1o` -> `Jqn1o` = "(disco)rendo" |
| A4 | 247_01 r31 | `o` | `d` | `e3o8e8z` -> `e3d8e8z` = "Masimil(iano)" (the sign is ɗ without its ascender, see AVENANT-1) |
| A6 | 247_03 r5 | `+` | `q` | `cJ+1o` -> `cJq1o` = "credo" |
| A7 | 247_06 r4 | `q` | `+` | `J8dqodgo` -> `J8d+odgo` = "risposto" |
| A5 | 247_02 r10 | `+` | `q` | third shape of the set (the rule expected ʒ). Recorded, reading not changed: see 4 |
| A2 | 246_07 r29 | `g` | `g` | label confirmed: "roturi" is not a label slip and stays a hole |
| A8 | 247_06 r26 | `3` | `3` | label confirmed: "avarne" stays a hole |
| A9 | 247_08 r25 | `5` | `5` | label confirmed: `Jog53` is not "rotta"; the stretch stays doubtful |

Patch proposal (not applied): `codes-planche-2511.patch`, the five label changes above. With it the five words come
from the key, not from the tall cross / ꝗ look-alike, so they move from {probable} to sure. The tall cross and ꝗ were
confused both ways (A3, A6 `+` for ꝗ; A7 `q` for the cross); the plate does not say how often elsewhere.

## 3. Recount (Daniel's rule: 95 % of the words read by sense, on a portion of 300 characters or more)
Portion: the whole cipher text of ff. 156r-157v as worded in `texts/f156_reading.md` (1,850 letters).
Words split on spaces and apostrophes; the label "Postscript" is not counted; each [...] of `doubtful.txt` counts as
many words as the cipher has there (246_11-12: 5, 247_08: 2, 248_02: 1, 248_04: 2, 249_09: 1, 249_10: 2).
Marks: sure = the letters come from the key (its own homophones a/u and f/s resolved by context, as in the reading's
rules; the writer's spelling kept); {probable} = a word taken from sense alone (the [?word] of the reading: one letter
rests on a look-alike sign); [restored] = a letter supplied that the sheet does not have; ‹unresolved› = a hole, a
doubtful-stretch word, a partial word, or a word the figures give without sense. "dongari" (248_13), which the
reading leaves unbracketed but the October audit lists with sifione and mali ere as not holding, is counted
‹unresolved› both before and after.

| | words | sure | {probable} | [restored] | ‹unresolved› | read by sense | sure only |
|---|---|---|---|---|---|---|---|
| before the plate | 451 | 404 | 7 | 9 | 31 | 420 = **0.931** | 0.896 |
| after the plate | 451 | 409 | 1 | 9 | 32 | 419 = **0.929** | 0.907 |

Counted by the maintainer review (4 Dec 2026) on the reading as it stands on main: the brackets added on 1 Dec 2026 inside
words (di[ss]e, [f]are, duc[a], coss[i], u[n]a, qu[a], q[u]atro, and [e] ne altro) put seven words into [restored] that
the first count (411 / 416 sure, 450 words, sure only 0.913 / 0.924) still had as sure. `recount_2511.py` is adjusted to
run on the present text. The plate's effect is the same: five words probable -> sure, no read word added.

`profile.json` gives read_share 0.93 (v2_score, explicit holes, 24 Oct). Under the word rule the letter stays at 0.93 (sure and probable and restored; sure only 0.907):
the plate turns five probable words into sure ones but adds no read word, and A5 moves one word from probable to
unresolved. **The letter stays "read in part"; 95 % would need 429 of 451 words, 10 more (sure words only: 429 against 409).** `profile.json` is not touched.

## 4. For you to decide (not applied)
- A5, 247_02 r10: the sign is ꝗ (e), so the word is "regione", not "ragione". The rule says a third-shape answer leaves
  the word not read, and it is counted so. But the writer spells ragionamento "regonamento" (246_17 `Jq2on3eqngo`), so
  "regione" may be his spelling of ragione ("che di ragione li vene"). If you accept it, 420/451 = 0.931.
- "avarne" (247_06, `353Jnq`, ʒ confirmed) could be the same kind of spelling (a for e) for averne.
- The remaining holes that a shape could settle are listed in our notes as a possible second plate (about six words:
  contentrare, ea, luo, mali ere, fte, t farbar). Even with all of them, 95 % needs words from the doubtful stretches.

## 5. Proposed changes to `texts/f156_reading.md` (not edited here)
[?Iulio] (first, f. 156r) -> Iulio; [?Discorendo] -> Discorendo; [?Maximiliano] -> Masimiliano (the writer's spelling,
as the figures give it); [?credo] -> credo; [?risposto] -> risposto. [?ragione] stays marked (see 4). The second
[?Iulio] (248_18 `8z8o`, f. 157r) was not on the plate and stays as it is.

## 6. The reading after the plate, with the marks used in the count
```
Per le e mie ultime di Cremona e ‹t› ‹farbar›, e de qui averete intese molte cose. Dico de le acione de misere
Iulio, como sono passato li soui nigoci con lo imperatore, et che molte volte si e miso ognia cosa in rotta.

Qua o saputo per uno omo degno degno di fede, che per per questi ‹roturi›, che il consiglio del imperatore piu volte
anno fatti di grandi [discorci] sopra il ducato di Milano, dicendo che il duca Francesco negociava ‹…› ‹…› ‹…› ‹…› ‹…› a uno altro.
Discorendo disseno de fare molte parte dil stato: al duca di Savoia, al marcheso di Monferrato, al marcheso di
Mantuda, al duca di Ferrara, et Milano al duca Alisandro. In questo regonamento dise l'arciapescho ‹luo› di Baro:
meglio io seria darlo al duca Masimiliano, che di ‹regione› li vene. Uno altro disse: credo certo, se questo si
fasesse, che il duca Francesco hi a ‹contentrare› che il fratello l'avesse. Anno altro risposto, che meglio sarebe
‹avarne› partita con Franza; et feceno fino al parlare in questa ultima ‹…› ‹…› a scritto al papa che pensi fare altro
duco di Milano che il duca Francesco.

Cessero questa sera e gionto a la Certosa, che e ‹ea› uno miglio da questo terra; domane sara l'intrata. Nondmeno ogi
li e andato incontra tutti li cardinali et ambassatori, quello di Venecia et de Milano; ano parlato ‹a› sua maiota
cossi a cavallo.

Per Dio gracia una altra volta si e ataca ‹…› pratica di mi misere Iulio, et se negociara insime con Veniciani. Si
sepera molto che la cosa de ‹…› ‹…› in bene. Io sto qua a aspetara s'el duca avera a venire qua o no.

O trovato misere Alesandro Atavante et il Lobino, ‹qal› sa il spenditore del reverendisimo Triultio. Sin e atanto
abia vostri ‹ri› aviso, o ‹so…› pato per vis de misere ‹sifione›, che con ci ando la cosa di misere Iulio se li dara
‹mali› ‹ere›, et creso sera ‹qaella› ‹dongari›, et che subto voi a iaverete il capello roso. O fato intendere al Atavante
in decorse fa fatto per il consiglio de Cessero per o se la mala sorte volesse che la cosa di misere {Iulio} non
[reassioe] in bene, et che vasse in potere dil papa, de elelere altri vogli tenirne qualche preposto con misere
Iacobo Salviati, che quando la cossa no reuose con misere Iulio, voglia parlare al papa per voi; et che se la cossa
annesse a rea sire, che li prometta deca mili scuti di intrata l'anno ‹…e› ne altro.

Bologna, quatro del ‹…› ‹…› novembre.

Sono molti giorni non o vostre litere, avere il recepto di questa ‹fte›.
```
