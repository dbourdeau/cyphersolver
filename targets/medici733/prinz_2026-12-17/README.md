# What the future Clement VII would not put in writing

*Florence, 14 May 1522 · Cardinal Giulio de’ Medici to an unidentified correspondent · prinz and GPT-6.3 Astra*

[Italian and English](Reading.md) · [Printable edition](Clement-1522.pdf) · [Ciphertext and decryption](lines.md) · [Key](key.tsv) · [Method](method.md) · [Sources](Sources.md)

> El predetto homo voleva che noi gli dessimo el tutto in scriptis, il che non ci è parso di fare.

“The man in question wanted us to give him the whole thing in writing. We did not think it right to do so.”

Giulio de’ Medici, then a cardinal and later Pope Clement VII, writes that he will get an answer to Ascanio by another route. He tells his correspondent to keep quiet about the proposal, so as not to offend Ascanio. The details survive because Giulio set them out in cipher.

## A proposal concerning Urbino

The envoy appears to have offered help against the Orsini, followed by a move against the Duke of Urbino. Giulio says accepting would mean betraying the duke. He describes a way to pursue Ascanio’s claim to Urbino through intermediaries instead.

Baldassarre Castiglione helps identify the parties. In a letter of [6 May](https://archive.org/download/bub_gb_CbcpV2IS7C8C/bub_gb_CbcpV2IS7C8C.pdf#page=178) he reports that Ascanio Colonna had already met a rebuff. On 27 May he describes seeing a letter in which Giulio refused Ascanio. We cannot identify it with this sheet. A dispatch of 12 June naming Don Gio. Emanuel makes the imperial ambassador Juan Manuel a likely match for the cipher’s *Don Gio.* See [sources 6–11](Sources.md).

The letter changes subject halfway down the back. In ordinary writing Giulio says that the Cardinal of Sion wants to borrow a thousand ducats. Why is money so tight? Four more lines in cipher appear to say that Giulio must also help *l’impresa di Genova*, the undertaking at Genoa. The thousand ducats are the amount of the requested loan. Giulio gives no cost for the Genoa operation. He goes on to suggest ways of raising money, without reporting that anyone paid.

## Eight signs you can read

On the back of the sheet, [v3.13–20](lines.md#v3) falls between *el tutto* and *il che*. Each column pairs a transcription label with its proposed value.

```text
position    13   14   15   16   17   18   19   20
form        V-   J-   N-   r-   A.   c-   B/   N-
value        I    N    S    C   RI    P   TI    S
```

That gives *in scriptis*, “in writing.” The next line supplies *è parso di fare*, completing the refusal. The small curl under the nineteenth sign marks the I of TI. [Compare the other T signs](method.md#one-shape-five-vowels).

## What remains open

Of **368 proposed words and fragments in cipher**, 241 have strong readings and 110 probable ones. Eleven are tentative. Six remain open. The 351 strong or probable readings give **95.4% editorial coverage**. These are judgments about word divisions and readings, with no estimate for text completely lost at the edge. Ordinary handwriting is excluded. No matching period key or complete contemporary decipherment has been found.

| Position | What is still missing |
|---|---|
| [r13.22](lines.md#r13) and [r18.5](lines.md#r18) | The same ring on a stem appears after *Don Gio. et* and again after *et da*. We call it Y. An earlier report pairs Charles V with Juan Manuel. The sign alone cannot identify Charles. These count as two occurrences. |
| [r17.32–33](lines.md#r17) | A barred oval and a separate J-shaped hook after *dependeno da*. The pair occupies one open unit, X and its continuation. |
| [v1.7–8](lines.md#v1) | After *el duca* a silent arch precedes a wide ring. A spot inside it may be deliberate. |
| [v1.17](lines.md#v1) | The B-shaped sign between two matching fillers after *fatto* could change the relation between the two clauses. |
| [v11.22](lines.md#v11) | The dots belong with the tall sign below. It may be padding. We leave it open. |

The most difficult sentence crosses the page turn. The paper breaks off after parts of *volu⟨ntà⟩* and *Ur⟨bino⟩*. Near the end of r23 an extra stroke might cancel a syllable. We cannot tell exactly how the agreement and the military contract fit together. [All 17 tentative and open units](open-cases.tsv) include the alternatives and their locations.

## Manuscript and earlier work

Archivio di Stato di Firenze, *Mediceo avanti il Principato*, filza CXXXVII, document **733**, c. 741 and 741 bis. [CypherSolver catalogue 2395](https://cyphersolver.com/solve/2395.html).

[741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186) · [741 bis r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134187) · [741 bis v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134188)

The closing reads *Florentiae xiiij Maii M.D.xxij.* The address gives no name. The adjacent letter, **734**, names Galeotto de’ Medici and uses a different cipher. Its solution should be kept separate.

**minimumnz with OpenAI Codex GPT-6** supplied the [public transcription and sign comparisons](https://github.com/dbourdeau/cyphersolver/tree/3ab6451b0c296c8b984934d75e445dd6348d738b/targets/medici733) for CypherSolver and the starting reading of the ordinary passages. Andrew Beling and the maintainers reviewed the date. The [ledger](ledger.tsv) incorporates that work under the [project’s MIT licence](CypherSolver.LICENSE). The proposed key, reading of the encrypted sections, renewed comparisons of both faces and English translation here are by prinz and GPT-6.3 Astra.

## Check the reading

Run `python3 clement-1522/verify.py` from the repository root with Python 3.9 or later. Use `python3 clement-1522/verify.py --lines` to print each line. No downloads or extra packages are needed.

The script checks all 1,104 ledger positions, applies the key, reconstructs the 38 lines and 368 word units, and checks the counts and the six open units. It also applies the [first key](first-key.tsv) to the earlier transcription so you can see what changed after the scans became available. It cannot decide whether a pen stroke belongs to the front or the back or whether a particular name is right.

[Back to Historical ciphers](../README.md)
