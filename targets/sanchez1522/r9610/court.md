# From the June court copy to four other Sánchez letters

R9614, Venice, 18 June 1522, survives in another version with a
[contemporary decipherment](../R9613_decifrado_f206.txt). The court
copy already gives the contents. Aligning its words with the second
version's groups supplies a way to decipher passages elsewhere.
This trial uses the deposited transcriptions, without fresh images.

At f. 209r.20–21, what troubled the Venetians was the offer that the
Infante *would promise the truce* when he *could not promise peace*.
The repetition matters. The earlier [summary](../dudout/R9614_en.md)
suggested *aceptar* or *hazer* for loc. In the cipher the difference
between the two verbs is entirely in their endings.

| Second copy | Signs | With loc = promete | Court line |
|---|---|---|---|
| 208v.1 | loc g | prometer | 20 |
| 208v.15 | loc g ai n | prometeria | 30 |
| 208v.16 | loc g | prometer | 31 |
| 209r.20 | loc g ai n | prometeria | 51 |
| 209r.21 | loc g | prometer | 52 |

The [trial table](court.tsv) lists 16 values and all 44 paired
positions. Each reference after the equals sign is a numbered line
of R9613. The [full comparison](court_hits.tsv) includes 37 more
occurrences in four separate dispatches. Positions are one-based
within the sign row, counting clear words and nulls. The raw trial
column applies every value mechanically. The last column keeps gaps
where that produces a doubtful passage. Braces mean probable and
daggers flag further uncertain signs. No new word counts as sure.

## Evidence and limits

- **la, xec.** Compare *platicado, platicar, platicaron* with
  *consultado, consultarian*. On 208r.18 the n of *sin* was grouped
  with the next word. On 208r.15 the following *cosigo* remains
  defective beside the clerk's *conmigo*. The four October occurrences
  of xec on R9640 140r.18–19 and 140v.1, 4, 7 all have vuc = do,
  including across the page's line break. Gerónimo had consulted
  the emperor, and the later discussion concerns whether he had
  consulted Don Joan Manuel. Compare *consultado entre ellos* in
  June. The earlier [October summary](../dudout/R9640_en.md) suggested
  *comunica-* or *trata-*. The two apparent la groups of the earlier
  [March transcription](../R9593_signs.txt) 27r.10 and 19 resist
  *platica*. Check their shapes before extending that value to March.
- **nid, peb, xam, mac.** Four instances of nid plus *cion* give
  *negociacion*. Three in November require the c/d correction
  already familiar in those transcriptions. At 258r.13 Sánchez reports
  secret negotiations with an ambassador. The June copy has *liga*
  three times, including *liga para defension* and *para offension*
  on successive lines. Xam also fits *para la defension de Cremona*
  in May. Mac has no second test here.
- **zap, voc.** Compare *assentar la dicha paz* in both versions.
  At 208v.12 the signs give the conditional *assentaria*, where the
  clerk has *assentava*. At 209r.11 they give *assentar lo* against
  *assentarlas*. On 209v.15 the c/d problem remains. In May 65v.14
  zap xof Q gives *assentadas*. The next six signs and plural Q
  suggest *treguas* if oo is the g sign. Two earlier leads are visible
  on [R9635 f. 20r](../edition/r9635_f20r.md), bands 4 and 11.
  Compare [lines 3–4 and 8](../R9635_decifrado_f22r.txt) for *assentada*
  and *la dicha* just before a tear. Band 16 also has voc after *las*.
- **vig, xol, ref.** The sequence *en ella … en Italia … della*
  at 208r.11–12 distinguishes the pronouns from the place. The November
  letter has both *la enpresa de Italia* and *fuera de Italia*. Ref
  followed by nuf Yo in October gives *italianos*. On R9610 132v.16,
  *Italia no partió* can also be divided *italiano partió*. The
  mechanical division in the table does not settle the negation.
  The [existing November transcription](../R9653_cipher.txt) 299v.2
  had already proposed Italia.
- **ni, pod, na, vun.** *Mucho dinero* occurs in both June and
  November. Compare *dolia [ni] que* at R9593 27r.14. At R9610
  133r.25 the second pass gives ni xof t4 g #, *mucho danyo*,
  matching xof t4 gp # at R9614 210r.2. At 133r.14 only the first
  pass has ni. *De manera que* recurs across four letters and
  *en qualquier manera* in the fifth. Compare *mostrava* twice
  (tt # as U) and *mostrando*. On 209v.11 en ends *estoviesen*.
  Finally *algunos dias* and *cinco dias* take different plural signs.

Six positions stay open in the edited lines. R9607 66r.1 and 25 have
unconvincing endings after nid, and 66v.18 leaves the tense after
xec unclear. R9610 133v.11 gives only *negocia-ci…*. At R9614
210r.12, *en tiempo manera* does not match the clerk's *en gran
manera*. The adjoining fud needs checking. R9647 258r.29 has na?
with an uncertain ending. The two tables preserve these failures.

## Reproduce

From targets/sanchez1522 run the following. The last command writes
the trial key, comparison and complete before/after readings outside
the repository. Without an argument it verifies the saved comparison.

```sh
python -B r9610/replay.py
python -B r9610/numbers.py
python -B r9610/court.py
python -B r9610/court.py /tmp/sanchez-court
```

| Record | Tokens | Unmapped before → trial | Word positions before → trial | Unresolved angle groups before → trial |
|---|---:|---:|---:|---:|
| R9607 | 3530 | 107 → 93 | — | — |
| R9610 | 2722 | 45 → 40 | 1139 → 1138 | 129 → 124 |
| R9614 | 2965 | 72 → 28 | 1254 → 1253 | 149 → 106 |
| R9640 | 2661 | 57 → 48 | 1203 → 1199 | 239 → 229 |
| R9647 | 2437 | 50 → 41 | 1072 → 1072 | 143 → 135 |

Raw counts exclude explicit nulls, dividers, clear words and unread
brackets. The five whole decodes use only the 16 additions against the
repository key. The four archived raw decodes must match before adding
them. For R9607 the comparison uses the lot 2 decoder. Its mixed
word fragments do not reproduce the published word count with the
later counter, so only raw counts are used there. For the word comparison
R9610 and R9614 start from the [December number trials](numbers.md).
Joining fragments can lower the number of unmarked words. In R9640
three unmarked *do* endings become part of probable *consultado*.

All values were selected with the court text visible. A check looks for
each stem in its paired line, joining across line breaks for *pla|ticar*
and *pri|mera negociacion*. The correct assignments match 44 positions.
The 15 cyclic shifts of the values score 0–6. This detects table errors
and illustrates incidental substring matches. It is a retrospective
comparison, with no independent accuracy estimate. The project's
archived key, grading and failed preregistered test are unchanged.
