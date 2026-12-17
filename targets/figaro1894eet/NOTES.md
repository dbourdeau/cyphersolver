# A request for two hundred francs in Le Figaro, 26 August 1894

**Read in part.** The [one-line notice](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18940826.jpg) in the personal column appears to ask for money. Three of the five words read exactly. Both restored words count as holes. The numeral occupies a cell and is checked separately.

| Text | Full line |
|---|---|
| [Print](notices/7219/transcription.txt) | `E.e.t.ugeen2scenevcfsunoerueuinarey.` |
| [Literal decryption](notices/7219/decryption.txt) ([positions](notices/7219/decryption.tsv)) | `envoie2centsfraucsurgeueeennuyee` |
| [French](notices/7219/reading.txt) | Envoie 2 cents fra[n]cs. Urge[nc]e. Ennuyée. |
| [English](notices/7219/english.txt) | Send two hundred [francs]. [Urgent.] Troubled. |

Brackets in the French mark letters supplied by the editor. In the English they mark the two affected words. The urgency favours an imperative. With an omitted *je*, *envoie* could instead mean “I am sending”. The final adjective has a feminine ending.

## How the apparent initials enter the text

Andrew Epstein (ae) published the [five-column method](https://github.com/Eppie/figaro-ciphers/tree/93035394b2514fa3e2fde9ac84623779f5577761/workbench/ml) for three M.L. advertisements of 22 July, 29 July and 5 August 1894. Didier Müller lists it as [4100 ML](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php). The 26 August notice has no M.L. signature. Sharing a method does not identify the writers.

Keep all three letters of *E.e.t.* and the 2. Ignore case and stops. Writing a message in rows of five leaves a last row of two signs, so the first two columns take seven signs each. Divide the print into `eetugee | n2scene | vcfsun | oerueu | inarey`. Place those columns side by side and read across.

```
e n v o i
e 2 c e n
t s f r a
u c s u r
g e u e e
e n n u y
e e
```

The first three signs supply the beginnings of the first three rows. With the same route, omitting the apparent initials or removing the 2 loses the reading. The [replay](replay.py) also tests all column orders at width five. Only the published order gives both *envoie2cents* and *ennuyee*. Those phrases were selected after seeing the output. They are a check on the reading, not a blind test.

## Transcription doubts

- u (printed positions 4 and 19, counting letters and the numeral from one) - read: u in both places. Checked: image, decode, transcription. Both have open tops in the enlargement. They give the u in *fraucs* and the second u in *urgeuee*.
- e (printed position 25) - read: e. Checked: image, decode, transcription. The crossbar is visible between two u's. It gives the penultimate letter of *urgeuee*.

[Epstein's transcription](https://github.com/Eppie/figaro-ciphers/blob/93035394b2514fa3e2fde9ac84623779f5577761/corpus/passes/1894/18940826.a.json) and [Navarro Leiva's](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Le%20Figaro%20Unsolved/Dimanche%2026.8.1894%20-%2018940826.md) agree on all three letters.

## Remaining gaps

- *fraucs* and *urgeuee* - blocker: too-short. Neither word repeats and no clear copy was located. The amount favours *francs*. Both *urgence* and *urgente* take two changes. The noun stands alone more readily. The [5 August print](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18940805-ML.jpg) has *rpueq* where [Epstein restores](https://github.com/Eppie/figaro-ciphers/blob/93035394b2514fa3e2fde9ac84623779f5577761/workbench/ml/transcription.tsv) *rpncq*, giving the n of *venu* and the c of *mercredi*. This favours the same two repairs here. The two signs occur in separate columns on 26 August. The print cannot establish whether the writer, a copyist or the compositor introduced the discrepancies.

## Escalation

- [x] siblings. Compared the three earlier M.L. crops and Epstein's readings. The other two solved notices of 26 August bear KP and TR.
- [x] known-keys. Checked the order and ragged last row against Epstein's three published reconstructions and Müller's instructions.
- [x] print. Checked the enlarged Müller crop and the [earlier attempts](PRIOR_ART.md). Gallica refused access to the issue search. No second impression was available for comparison.
- [n/a] clear-pages. A stand-alone classified notice with no known clear counterpart.
- [n/a] key-rebuild. The published route specifies every position and has no missing cells to infer.
- [x] retry. Re-enciphered the literal line, compared variants of the heading, numeral, width and order and checked the competing restorations against the August parallel.

## Source and credits

Source gallica.bnf.fr / Bibliothèque nationale de France, [issue of 26 August](https://gallica.bnf.fr/ark:/12148/bpt6k283010g). Didier Müller supplied the [indexed facsimile](sources.tsv). The [hash](SHA256SUMS.txt) identifies the crop. Daniel Navarro Leiva earlier suggested transposition for this notice.

Under Craig Vander Galien's direction, Google Gemini proposed the reading and matched the method. OpenAI Codex checked the print, replayed the route, searched for prior readings and prepared this contribution. The [key](key.tsv) is Epstein's. No maintainer review is included.
