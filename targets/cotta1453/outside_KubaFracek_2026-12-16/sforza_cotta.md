# Pietro Cotta's letters from Genoa

**Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 and 1598 · DECODE R5437, R5443, R5444, R5467, R5495, R5496, R5497, R5498, R5499, R5507 · EXP27 · 16 December 2026**

Pietro Cotta, a councillor of the Duke of Milan, writes in cipher from Genoa. He is trying to recover money and to obtain a subsidy, and he does not trust the Doge. In the longest letter he asks to be recalled, because he thinks that the Florentine ambassador, "questa bestia de Nicholo Soderini", told everything to a spy of the Doge.

The ten slips use one key, which survives in Cremona. All ten now read as continuous Italian, apart from the holes, stains and doubtful signs listed below. The [texts and translations](sforza_cotta_texts.md) are on a separate page.

## What was known and what is new

- **The key** was found by Andrew Beling, who matched it to this hand: Biblioteca Statale di Cremona, ms. Albertoni 97, f. 48r, dated 8 March 1453, "cum spect. domino petro cotta ducali consiliario" (DECODE R9784).
- **R5495** was read by Beling ([pull request 2285](https://github.com/dbourdeau/cyphersolver/pull/2285)).
- **R5437, R5443, R5444 and R5467** were decoded in part by Beling ([pull request 2306](https://github.com/dbourdeau/cyphersolver/pull/2306)), who reported strict reading shares of 37% to 59% and did not call them read. He also recognised that R5499 is a second copy of R5443.
- **R5496, R5497, R5498 and R5507**: we found no earlier reading in the CypherSolver repository, its issues or its pull requests. We have not searched the printed editions of Sforza letters, so we do not claim to be the first to read them. The Sforza chancery certainly could.

Many of our names for the signs follow Beling's tables. The sign lists and the key table used here are our own readings of the DECODE images.

## What changed in the key

| Sign | Earlier value | Value here | Ground |
|---|---|---|---|
| lambda with a dot below | a or g, divided by a language model | **g** | the dot is visible on the key and in the letters |
| plain lambda | a or g | **a** | the same |
| arc and crossed v | che, inferred | **che** | the heading is legible on the key |
| arc, v, long dash, two minims below | quando or como | **la Signoria Vostra** | the minims are on the key; "ha zifera con la Signoria Vostra" |
| arc, v, long plain dash | open | **como** | position on the key |
| reversed c with two bars closed by an upright | es | **ef** | on the key; Stefano, defeto, efeto |

With these values R5495 gains two readings. Row 2 has *Signore duxe* where a word was left open, and row 6 has *la intentione de la Signoria Vostra*. Row 5 reads *non e proceduto*.

## A check that uses no language

R5443 and R5499 are two encipherments of one letter, and so are R5496 and R5497. The clerk chose the homophones afresh each time. If the values are right, the two decodes must agree, whatever the language.

| Pair | Likeness with the key | Best of 200 keys with shuffled letter values |
|---|---:|---:|
| R5443, R5499 | 0.937 | 0.782 |
| R5496, R5497 | 0.957 | 0.789 |

The test supports the grouping of homophones. It does not prove each single value, and it was run after the reading. The remaining differences are mostly real changes of wording, such as *moneta* and *pecunia*.

## Date and people

No slip gives a date. The following is inference.

- The key is dated 8 March 1453.
- Niccolò Soderini was sent to Genoa for the second time in May 1453 and recalled on 25 September 1453. The [Dizionario Biografico](https://www.treccani.it/enciclopedia/niccolo-soderini_(Dizionario-Biografico)/) says that he seems to have plotted to depose the Doge, Pietro Fregoso (Campofregoso).
- R5496 and R5497 quote the *new* Florentine ambassador and say what would happen *if* Soderini were here. They were therefore probably written after his recall, in the autumn of 1453 or later. Cotta's account of Soderini's talk fits the story of the plot from another side.
- R5443 speaks of a fleet against the King of Aragon that is slow to leave.

"Duxe" in these letters is the Doge of Genoa: he keeps his valuables in the Castelletto and speaks of "his" Doria. Spineta at Gavi is probably Spinetta da Campofregoso, with whom the same register has a key. "Thomaxe da Riete" is probably Tommaso Moroni da Rieti. We have not identified Zohane da la Guardia.

## Doubtful places

- **R5444**, row 7: one sign is lost in a hole; *[h]a* is our supplement. The last words, "ut S.", are unexplained.
- **R5467**, row 3, and **R5444**, row 11: the mark under *en* is small. We read *perveniva* and *intendesse*.
- **R5496**, row 14: a hole; R5497 gives the missing *mo* of *removiate*.
- **R5497**: the upper right corner is folded. The ends of rows 1 and 2 come from R5496.
- **R5498**, rows 3 and 4: two blots, probably cancelled signs.
- **R5507**, rows 4 to 6: the first sign of *hale* and the third of *dice* are doubtful, and the *n* of *sono* lies under a stain.
- The key's third word sign has a heading we cannot read. It does not occur in the letters.
- *os* and *om*, and *r* and *ot*, look alike; we separate them by small strokes and by sense.

Slips of the clerk are kept and marked: `[s]` adds a letter, and `[a<o]` reads *a* where the cipher has *o*.

## Reproduce

```bash
python experiments/exp27_sforza_cotta/run.py --control
```

The script decodes every sign and stops if the edition departs from the key by one letter. The [table](../data/processed/cotta_reading.tsv) gives the value of each sign. One AI-assisted reader made the transcription, knowing Beling's decodes of five slips. Nobody has repeated it blind.

## Sources

DECODE records named above and R9784, [DECRYPT project](https://de-crypt.org/decrypt-web/RecordsList). The images were used for research under the database's terms and are not reproduced here. Originals: Archivio di Stato di Milano; Biblioteca Statale di Cremona.
