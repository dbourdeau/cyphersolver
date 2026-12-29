# A Vienna cipher table in Rome and Madrid, 1681–82

Seven signs in Carpio’s [12 April 1681 letter](texts/1681-04-12/rome_0412_cipher.txt)
to Villagarcía give *el sentimiento*. The [margin](texts/1681-04-12/period.txt)
has the same words. Each value occurs in at least two of Borgomanero’s four
training dispatches. No Roman letter supplied a value.

```text
MSS/7946, f. 402r                 0412R L05, groups 4–10
First readings    ef   71-   j   ix   62   eh   ox
Vienna table      el   se    n   ti   mi   en   to
Office margin     el Sentimiento                  M06
```

The second and third signs also admit `tt` and `f/`. The unchanged table gives
`128` as *francia* in both training letters B2 and B6, in B4 and again in Rome.
In Madrid, the recurring values alone give `g ra na al conde de la to [?]`
beside *Grana al Conde de [gutter] / Torre* (0131L L15 and 0132L L14–15).

These correspondences support shared assignments across three posts. The Spanish
office in Venice already deciphered the passages. The contribution here is a
partial reconstruction and its transfer to other writers. The eight comparison
texts are **decoded, not read**. Full codebook identity remains open.

## How the table was obtained

Borgomanero wrote to the Marqués de Villagarcía in Venice. “Vienna” denotes the
imperial post, which also wrote from Ödenburg and Neustadt. Only these four
pairs from the Biblioteca Nacional de España, [MSS/7942][vienna], supplied
[table_vienna.tsv](table_vienna.tsv). L and R denote scan halves, Lnn a line
and Mnn a marginal line. For this section of MSS/7942 subtract 707 from the
scan number for the viewer page.

| Alignment | Date in 1681 | Cipher folios (scans) | Venice office text |
|---|---|---|---|
| [B2](train/b2_alignment.tsv) | 8 Jun | 804r–v, 809r, 810v–811r (826R–827L, 831R, 833L–R) | 805r–808v |
| [B3](train/b3_alignment.tsv) | 21 Jun | 826r–v (848R–849L) | margins |
| [B5](train/b5_alignment.tsv) | 5 Jul | 835r–v (857R–858L) | 835r margin only |
| [B6](train/b6_alignment.tsv) | 2 Aug | 845r–v, 850r–851v (867R–868L, 872R–874L) | 846r–849v |

Each alignment keeps the original token, the sign used for fitting, its proposed
value and confidence (high, medium or low). “Wave 1” denotes the initial
transcription. The scorer applies [specific sign variants](train/canon.tsv)
and takes the most frequent attested value, leaving ties open unless a
[documented decision](train/decisions.tsv) intervenes. Of 254 rows, 109 text
values recur across dispatches, 78 occur in only one, eight may be nulls or
framing signs and 59 have no assignment. No test letter changed these choices.

## What transferred

B1 and B4 were held out of fitting. Rome and Madrid were zero-shot comparisons
with no local adjustment. Each date links the cipher, period text and full output. The last column restricts the table to values attested
in at least two training letters. All comparisons use the same sign map.

| Post and date | BNE folios, cipher → office text | Assigned / groups | Exact / ortho (%) | Recurring exact / ortho (%) |
|---|---|---:|---:|---:|
| [Vienna · B1 · 26 Apr 1681](texts/1681-04-26/) | 7942 · 774v, 777r–v → 775r–776v | 630 / 703 | 71.32 / 71.76 | 64.81 / 65.09 |
| [Neustadt · B4 · 29 Jun 1681](texts/1681-06-29/) | 7942 · 829r–v, 832r–833r → 830r–831v | 606 / 760 | 63.32 / 64.12 | 58.09 / 58.74 |
| [Rome · 5 Apr 1681](texts/1681-04-05/) | 7946 · 397r–v → margins | 135 / 171 | 32.19 / 32.19 | 29.29 / 29.29 |
| [Rome · 12 Apr 1681](texts/1681-04-12/) | 7946 · 402r → margin | 62 / 92 | 47.40 / 48.05 | 40.44 / 41.18 |
| [Rome · 19 Apr 1681](texts/1681-04-19/) | 7946 · 408r–v → 409r–v | 126 / 184 | 35.74 / 36.39 | 33.33 / 33.33 |
| [Rome · 3 May 1681](texts/1681-05-03/) | 7946 · 420r → margin | 65 / 84 | 48.23 / 48.57 | 39.23 / 39.23 |
| [Madrid · probably 17 Jul 1681](texts/1681-07-17/) | 7945 · 130r–v, 133r–v → 131r–132v | 486 / 581 | 66.72 / 67.33 | 57.93 / 58.32 |
| [Madrid · 8 Apr 1682](texts/1682-04-08/) | 7945 · 244r–v → 245r | 179 / 202 | 73.99 / 74.55 | 67.93 / 68.70 |

On 5 April, 146 legible reference letters face 292 output positions, including
gaps. Even a perfect subsequence could score only 50%. Three Roman references
are gutter-clipped margins. The 19 April reference is a faint insert. None of
these percentages measures the share of the original prose recovered.

### Negative controls

| Dispatch | BNE folios, cipher → office text | Assigned / groups | Exact / ortho (%) | Recurring exact / ortho (%) |
|---|---|---:|---:|---:|
| [Falces · F11 · 10 Aug 1681](texts/1681-08-10/) | 7942 · 757v, 760r–v → 758r–759v | 379 / 786 | 19.85 / 20.15 | 19.71 / 19.85 |
| [Carpio · 16 Nov 1680](texts/1680-11-16/) | 7946 · 275r → margin | 35 / 90 | 14.29 / 14.29 | 10.28 / 10.28 |
| [Medinaceli · 20 Jun 1680](texts/1680-06-20/) | 7945 · 115r → 116r | 79 / 127 | 20.38 / 20.95 | 19.91 / 20.00 |

These applications give no sustained Spanish. F11 is a **contemporary** control
in the older [Falces system](../falces1680/NOTES.md). Its docket on 758r
reads 1681. The [1678 numeric system](../falces1678/NOTES.md) is also separate.

## When the forms changed

- **Carpio, [MSS/7946][rome].** Rome still shows the older pattern on 18 January
  1681 (328r–v). The later letter pairs probably occur on 15 March (377r–v)
  and clearly occur with `128` and `106` on 29 March [1681] (392r–v, year from
  sequence). These are visual bounds. The first scored example is 5 April.
- **Medinaceli, MSS/7945.** The [July insert][madrid] and the 16 August reply
  support the 17th, though the signed day is uncertain. In the second scan
  section the 8 April 1682 pair (242R–243L and 243R) gives 73.99% exact.
  Mixed forms persist on 9 June (264r–v, 262R–263L). By 22 October (294r–v,
  292R–293L) a numeric system with `>>` appears. June and October are visual
  comparisons. The exact transition and possible parallel use remain open.
- Cuvelier and Lefèvre, [*Correspondance de la Cour d’Espagne*, V, no. 911][brussels],
  pp. 368–369, summarize a December 1681 order to change from No. 1 to No. 2.
  Madrid continued using these assignments in 1682. Neither number has been
  established for this table.

## Transcription doubts

The cipher files retain alternatives (`a|b`, first scored), doubtful signs
(`?`), crossings (`-`), clipped groups and line-level notes. Training corrections
are in the aligned token and sign columns. A crop check applies only to the ink
shown.

### Observations after scoring

The following five signs are absent from the frozen table. No proposal or
correction below enters a score.

| Absent sign | Suggestion | Where to compare |
|---|---|---|
| `12-` | *de* | B4, 0855R L11, `la dieta [12-] ra ti s bo na` against 0854L L17. |
| `98-` | *do* | Rome, 0418R L03, `te ni [98-]` against *tenido* at 0419R L10. Also read as `48-`. Compare `se na [98-]` at 0430R L03. |
| `152` | *gran/grande* | Rome, 0412R L01 and 0418R L07. Madrid, 0133R L07 against *la grande prudencia* at 0132R L07. Both 0412R and Madrid admit `182`. |
| `211` | *medio* | Madrid, 0133R L14 plus plural *s* against *medios* at 0132R L13, then 0242R L16 against *el medio de* at 0243R L16. |
| `212` | *motiuo* | Rome, 0419L L10 and 0430R L05 after `co n es te`, against 0420L L04 and 0430R M08. |

Three conflicts involve existing entries.

- `B` gives *reyno* from one B6 alignment (0873L L09). Madrid has *Rey* at
  0132R L12 opposite 0133R L13. The recurring table withholds the value.
- `102` gives *españa* in B2 (0831R L21). The inserts instead have *Emperador*
  in B1 (0799R L09 against 0798L L13) and B4 (0855R L10 against 0854L L16).
- Madrid, 0242R L13.6, keeps `128`. It gives `francia n ci a` against
  *importanzia* at 0243R L13. The candidate `178` would give *importa*
  before *n ci a*. The middle digit remains in question.

## Reproduce the comparison

From the repository root with Python 3 and a POSIX shell, run the following.
The alignment order preserves the order of tied readings in the notes.
The [first ten comparisons](scores/results.json) and [April 1682](scores/results_1682.json)
retain their original files. Both include full and recurring-only scores.

```sh
set -eu
cd targets/borgomanero1681
out=$(mktemp -d)
python3 scripts/score.py build --align train/b6_alignment.tsv train/b3_alignment.tsv \
  train/b2_alignment.tsv train/b5_alignment.tsv --canon train/canon.tsv \
  --decisions train/decisions.tsv --out "$out/table_vienna.tsv"
cmp "$out/table_vienna.tsv" table_vienna.tsv
for batch in '' _1682; do
  python3 scripts/score.py score --table table_vienna.tsv --canon train/canon.tsv \
    --spec "scores/spec$batch.json" --out "$out/results$batch.json"
  cmp "$out/results$batch.json" "scores/results$batch.json"
done
for input in texts/*/*_cipher.txt; do
  stem=$(basename "$input" _cipher.txt)
  python3 scripts/score.py decode --table table_vienna.tsv --canon train/canon.tsv \
    --cipher "$input" --out "$out/${stem}_decode.txt" >/dev/null
  cmp "$out/${stem}_decode.txt" "$(dirname "$input")/mechanical.txt"
done
echo "Table, scores and full outputs match. Both sets of decodes are in $out"
```

The [scorer](scripts/score.py) emits one placeholder per unknown or unread
group, counts assigned nulls in coverage and omits them from the character
stream. If an unrecognized sign ends in an accent or swash, it also tries
the bare sign. Struck and overlined forms have no such fallback. The specs
select the insert (L) or margin (M). Dockets and bracketed additions drop out.
Exact agreement is one minus Levenshtein distance divided by the longer
normalized length. Case, punctuation, spacing and accents drop out. Ortho also
folds ç/z, v/u, j/y/i, ss/s and ph/f.

## An original key sheet compared, 29 December 2026

An original key sheet (AGR Brussels, SEG 2560; private images) was transcribed twice by AI agents and compared with
`table_vienna.tsv` (`original_key_agr2560/`, PR #5015, Brice Dudout): 124 of 161 shared signs have the same value (77.0%;
126 of 159 in the first reading). The bar fixed in advance (80%) is not met; the best other sheet of the same bundle has
5 of 78. A common origin is probable, not shown. Nothing was applied to the dispatches; the table is unchanged.

## Remaining gaps

- **Open codes.** The eight transfer cases have 414 unassigned groups and 74
  unread groups among 2,777. Each output marks its gaps in place. A sign missing
  from the table differs from a row left unresolved during training.
- **Illegible.** The stain on 397v, the Roman margins and the Madrid fold
  obscure the extent of some losses. A clearer copy would help.
- **Workable.** Check the five suggestions and three conflicts against further
  occurrences. The original order of the table and the function of the eight
  possible nulls or framing signs are uncertain.

## Escalation

- [x] siblings - Compared letters from three posts with three negative controls.
- [x] clear-pages - Located the corresponding office inserts or margins.
- [ ] known-keys - An official chart matching the assignments has yet to be located.
- [ ] print - No exhaustive edition search or historical priority claim.
- [x] key-rebuild - Rebuilt the partial table from four alignments.
- [ ] retry - Later suggestions are untested on a new pair.

## Prior work and credit

The Spanish office in Venice supplied the period decipherments. The public
scans come from the Biblioteca Nacional de España ([reuse conditions][bne-use]).
No images are redistributed. [fauxnatty](https://github.com/fauxnatty) directed the work
with Anthropic Claude, OpenAI Codex and Google Gemini. Claude and Codex worked
on Vienna and Rome, Codex on Madrid in 1680–81, and Gemini on screening and
the 1682 comparison. The [Falces comparisons](../falces1680/NOTES.md) use the same collection.

**Human spot checks by fauxnatty** covered the following selections only.

- MSS/7942, B2 f. 809r L21 against 807r L05–06, B4 ff. 832r L17 and 833r
  L10–11 against 831r L01–02 and 831v L16–17.
- MSS/7946, f. 392r L12–13 and 392v closing, f. 402r L05 and margin M06,
  f. 408v L10 against 409v L03–04.
- MSS/7945, July ff. 130r L10, 130v L02 and L15, 133r L12–13 against the
  corresponding insert passages on 131r–132r. Four 1682 crops show 244r
  L01–04 and L09–14, the April date and signature on 246r, and the October
  numeric passage on 294r. The October date on 294v was outside that crop.

The remaining bulk transcriptions and screening are AI-assisted, including
the April 1682 insert and the June identification. Held out means excluded
from fitting. Earlier screening exposed dockets, thumbnails, samples and
parts of an earlier F11 decode. The initial run saved the table and raw
outputs before transcribing the eight references. The Madrid researcher
knew the July topic and names. For April 1682, Gemini decoded the cipher
before opening the insert at full size. These local
comparisons carry no claim of independent blinding or public preregistration.

[vienna]: https://bnedigital.bne.es/bd/es/viewer?id=53cdf8eb-6c2e-4f14-8ba7-3c939852f2b3
[rome]: https://bnedigital.bne.es/bd/card?id=0a5fd854-799e-428b-bab0-99e9306913e7
[madrid]: https://bnedigital.bne.es/bd/es/viewer?id=436cb19c-20ca-48b4-94b4-2a2a7741d47c&page=130
[brussels]: https://www.heuristiek.ugent.be/wp-content/uploads/2019/11/CCE.5.OCR_.pdf#page=199
[bne-use]: https://www.bne.es/sites/default/files/repositorio-archivos/procedimiento_normas_reproduccion_0.pdf#page=3
