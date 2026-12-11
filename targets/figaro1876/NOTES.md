# The 436 notice in Le Figaro, 2 September 1876

The published 420 table reads the continuous digit stream in groups 1–9 and 10–90. A nonzero digit takes a following zero when present. Several signs have alternative values.

| Notice and source | Reading and limits | Texts |
|---|---|---|
| [5614 · 1876-09-02](https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760902-436.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18760902) | The writer proposes communicating through the Figaro and mentions a cost in francs. Existing 420 table. The initial 4 begins écrivons. The sign 20 gives H in Fiharo. The amount, price per word and closing remain uncertain. The lengths of the two gaps in words are unknown. | [Print](notices/5614/transcription.txt) · [Decryption](notices/5614/decryption.tsv) · [French](notices/5614/reading.txt) · [English](notices/5614/english.txt) |

The double brackets in the transcriptions mark cipher spans. In the decryption a brace lists alternative letters and a question mark leaves a position open. The last column gives the proposed literal wording in plaintext order.

Didier Müller publishes the comparison tables. [Cipher systems](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php)

## Transcription doubts

- 4 and 36 (opening) - read: 436; checked: image, decode, transcription; the large 4 continues into the digits beside it and supplies the opening E. The later 36 is retained as printed.

## Remaining gaps

The two gaps in 5614 have unknown word counts. The raw stream remains legible, including the H where the newspaper name would require G.

## Sources and verification

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimiles. Daniel Navarro Leiva published comparison transcriptions. Craig Vander Galien directed the AI-assisted reading and takes responsibility for it. [Source index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Prior-art checks](PRIOR_ART.md)

Run `python3 targets/figaro1876/replay.py` from the repository root to compare the transcribed signs with the recorded [key](key.tsv).

### Limits of the statistical test across all eleven notices

The repository's French language-model test reports five systems too short to score. The four 1887 notices exceed its polyphony limit because one cipher digit represents several plaintext letters. A pooled check put all six systems in catalogue order and gave each its own sign names. Of 372 sign positions, 319 have a proposed literal letter. The resulting single-value model failed the shuffled-refit control (two of six refits equalled or exceeded the observed score). It cannot supply statistical confirmation for these readings. The per-system key agreements and the uncertainties remain available for inspection.

To reproduce the pooled result, run these commands from the repository root.

```sh
pairs=$(mktemp)
python3 targets/figaro1876/replay.py --pooled > "$pairs"
python3 docs/_validate.py figaro1876 --pairs "$pairs"
```
