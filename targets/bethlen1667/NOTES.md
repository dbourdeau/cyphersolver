# The enclosure in Bethlen’s letter of 13 August 1667

Miklós Bethlen sent László Gyulafi a short cipher with his letter from Teremi. The number groups identify László Baló, his return from the Grand Vizier and the deferral of the matter under discussion. Bethlen says that a fuller written account will follow.

The seven rows in József Jankovics’s edition give continuous text without spaces. The Hungarian reading restores accents, modern letter shapes and consonant length. The table records all 22 editorial units, including *fo uezertol* and *meg iot*, each normally written as a compound in modern Hungarian. The printed numbers spell *acceptaltaltaltatot*, repeating *tal* three times. The suggested sense “was accepted” needs an editorial repair. The repeated syllables could derive from the writer or transmission. [Edition, vol. I, no. 70, p. 186](https://szovegtar.iti.mta.hu/site/assets/files/24889/rmpe06-bethlen_1657--1716_1987-1.pdf#page=188)

## Key and controls

An injective substitution was fitted to the first four printed rows (89 figures) against a character five-gram model of 384 other letters from the same edition. The target, its immediate sequel and a separate planted letter were excluded. The editor’s suggestion about a returning envoy was known. The fit fixes 19 assignments. Symbol 41 first appears in the last three rows (46 figures). Given the other assignments, h, x and y tie on the fit. One saved seed selected h and two selected y. Only h gives both *halasztatot* and *hamar*. The fit-supported assignments specify 44 of the 46 reserve letters and four of its six whole words.

With h, the reserve scored −1.899 per letter. None of 2,000 permuted keys matched it. Five independent fits on shuffled training figures gave between −5.275 and −4.333 on the reserve. A reduced corpus without the folded full name produced the same 19 training assignments. Against the entire enclosure, all 40 one-assignment and 1,330 two-assignment alternatives scored lower, and fresh full-text fits recovered the same key. This supports the 20 attested assignments. The full historical table is unknown. Nineteen codes fit a six-row, four-column arrangement, but the attested 8 for p lies outside it.

## Transcription doubts

- none: both reviewers compared the edition’s figures with the printed page, including the three repetitions and the isolated final 21. A marginal line number and the final punctuation were excluded. Only the edition was available for collation.

## Other witnesses

Jankovics prints the numbers and suggests the subject. Láng’s repertory marks C.BethM.03 unresolved and prints 1666; the signed date reads 1667, as the Cyphersolver catalogue already notes. The Teleki correspondence supplies a distinct clear report of Baló’s return and a favorable answer with delay. The previously published news and this cipher transcription have distinct sources. Searches of Google Books, searchable GitHub code including JOPPA5/hcsolve, Cyphersolver and Zenodo-indexed publications found no earlier reading of these numbers. Prizmic’s studies concern Teleki in 1678 and Gábor Bethlen in 1627–29. [Láng, p. 281](https://real-d.mtak.hu/922/7/dc_758_13_doktori_mu.pdf) · [Teleki correspondence](https://books.google.com/books?id=cnDAdxVEDSgC) · [Prizmic on Teleki](https://zenodo.org/records/24234165) · [Prizmic on Gábor Bethlen](https://zenodo.org/records/24213402)

## Reproducing the language test

Set BETHLEN_CORPUS to a local scratch directory. Put the linked edition there as rmpe06.pdf. With Poppler and Python/NumPy installed, run the following commands from this target folder. The last command replays the random, shuffled-fit and planted controls and writes the result in the scratch directory. The other seed fits use 21 and 31 in place of 11.

```sh
pdftotext -layout "$BETHLEN_CORPUS/rmpe06.pdf" "$BETHLEN_CORPUS/rmpe06.txt"
python3 fit/build_corpus.py
python3 fit/lm.py
python3 fit/solve.py --inj --restarts 40 --iters 60000 --seed 11
python3 fit/heldout.py
```
