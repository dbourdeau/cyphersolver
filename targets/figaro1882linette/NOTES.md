# Linette in Le Figaro, 10 October 1882

Number A E I O U first. Reverse each successive triple of alphabetically ordered consonants. The rule gives every printed number.

| Notice and source | Reading and limits | Texts |
|---|---|---|
| [5746 · 1882-10-10](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18821010-LINETTE.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18821010) | The writer tells Linette that her silence is causing grief. Put A E I O U first. Take the other letters in alphabetical order and reverse each successive group of three. All 25 printed numbers follow this rule. | [Print](notices/5746/transcription.txt) · [Decryption](notices/5746/decryption.tsv) · [French](notices/5746/reading.txt) · [English](notices/5746/english.txt) |

The double brackets in the transcriptions mark cipher spans. In the decryption a brace lists alternative letters and a question mark leaves a position open. The last column gives the proposed literal wording in plaintext order.

The first consonant triples become D C B, H G F and L K J. For instance 19.3.2.16 reads RIEN and the last seven numbers read CHAGRIN.

## Transcription doubts

- 23 (seventh number) - read: 23; checked: image, decode, transcription; both digits are visible. The shared alphabet rule gives T at this position.

## Remaining gaps

The alphabet outside the observed signs follows from the proposed rule. A second Linette notice could test those unused positions.

## Sources and verification

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimiles. Daniel Navarro Leiva published comparison transcriptions. Craig Vander Galien directed the AI-assisted reading and takes responsibility for it. [Source index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Prior-art checks](PRIOR_ART.md)

Second reader, 14 Dec 2026 (issue 2341): Brice Dudout, a maintainer, with Claude Opus 5.5 drafting, made a blind transcription of the whole notice from the public image and decoded it with the published key: all 25 numbers agree. The smeared seventh number (23) has both digits visible, as in "Transcription doubts". The unused letters rest on the alphabet rule, as stated here. Credited as a verification, not as independent verification (a maintainer).

The [key](key.tsv) replay: `python docs/_replay.py figaro1882linette --check` applies the key to the transcription and compares the output with the French reading: all 25 numbers are the key's output. `python3 targets/figaro1882linette/replay.py` also checks the decryption and validation files and that the key follows the stated alphabet rule. The repository's French statistical test reports "too short" for this notice.
