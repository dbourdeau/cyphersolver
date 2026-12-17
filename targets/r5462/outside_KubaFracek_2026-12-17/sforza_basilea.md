# A letter on peace, Rhenish florins and a march from Basel

**Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597, no. 162 · DECODE R5462 · EXP38 · 17 December 2026**

The writer tells his lords that peace must be held dear, for the good of a party hidden behind a code sign, who needs the favour of a second party to use his troops against a third. *Oportet bibere calicem*: one must drink the cup and be patient. He expects the matter to end as with "that sum of thirty thousand Rhenish florins", and thinks that *monsignore de Brosa* has already given hope of it. The prince of *Lorengia* has left Basel with six thousand men to march against the first party, and the writer expects little from it: "it will be a fly on a rudder".

We had no key and no contemporary decipherment. The cipher was solved from its own text.

## What was known and what is new

- **The method.** We wrote down the 427 signs of R5462 by shape. A program then tried letter values for the commonest signs and kept those that gave the most Italian-like runs of four letters. Its best result read *bisogna sostenire più cara la pace* and *trenta mi?a florini da reno*, with one rare sign still wrong. The rare signs were then set by hand from the words.
- **Word stops.** The writer puts a comma or a point after nearly every word. The stops are kept in the [sign list](../experiments/exp38_sforza_basilea/signs_r5462.txt), and the decode splits at them into real words, which the solver did not use.
- **A check without the image.** The letter pairs of four other Sforza editions score the decode at −2.32 a letter. The best of 200 keys with shuffled values gets −3.24.
- **Earlier work.** On 17 December 2026 CypherSolver listed R5462 in sign family I (catalogue 2407) with R5453, with no reading of R5462. For family I, prabal-rje recovered a key from the ciphertext of R5453 alone and gave a reading of R5453 (PR #928). We did not compare his key with ours, and we do not know whether the two letters share one key. We have not searched printed editions, so we claim no priority over the literature.

Clear text on the leaf is set in `{ }`. Letters in `[ ]` are supplied; `[n<p]` means that we read *n* where the key gives *p*.

## The key

The key is a simple substitution with a few extra signs for *r*, *s* and *l*. Most signs are a *d*, a *2* or a cross with a small letter above it. The small letter does not give the value: *d* with *a* above is *d*, with *e* above *h*, with *o* above *i*. The large *8* stands for the word *che*. The [full table](../experiments/exp38_sforza_basilea/key.tsv) has every sign.

Three code signs stand for people or powers:

| Sign | Printed as | Why |
|---|---|---|
| L with *i* above | `[Li]` | the party that the peace helps, and the one that the prince marches against |
| L with *t* above | `[Lt]` | a plural party, *de li [Lt]*, whose favour [Li] needs |
| L with *e* above | `[Le]` | the enemy of [Li] |

## R5462

> **{Rm Signori mi,} lio vedo, he comp[r]endo chiaramente che bisogna sostenire più cara la pace per bene et utilità del [Li], quale ha de bisogno grandamento del favore de li [Lt] per havere la gente sua contra lo [Le]. Et ideo vedo che oportet {bibere calicem} et h[a]vere patientia. He così comp[r]endo chiaramente che la cosa se haverà ha terminare como in quela soma de li trenta mila florini da Reno; et nel mio vedere già monsig[n]ore de Brosa credo ne h[a]bia dato speranza.**
>
> **Lo principo de Lorengia se levato da Basilea con ses milia persone per andare contra lo [Li]; he serà una mosca sopra u[n<p]o timone.**

**Modern Italian.** Miei signori, vedo e comprendo chiaramente che bisogna tenere più cara la pace, per il bene e l'utilità di [Li], il quale ha grande bisogno del favore dei [Lt] per avere la sua gente contro [Le]. E perciò vedo che bisogna bere il calice e avere pazienza. Così comprendo chiaramente che la cosa dovrà finire come per quella somma dei trentamila fiorini del Reno; e a mio vedere monsignore de Brosa, credo, ne ha già dato speranza. Il principe di Lorengia è partito da Basilea con seimila persone per andare contro [Li]; sarà una mosca sopra un timone.

**Polski.** Moi panowie, widzę i jasno rozumiem, że trzeba bardziej cenić pokój, dla dobra i pożytku [Li], który bardzo potrzebuje przychylności [Lt], aby mieć swoje wojsko przeciw [Le]. Dlatego widzę, że trzeba wypić ten kielich i mieć cierpliwość. Tak więc jasno rozumiem, że sprawa będzie musiała skończyć się jak przy owej sumie trzydziestu tysięcy florenów reńskich; i moim zdaniem monsignore de Brosa, jak sądzę, już dał na to nadzieję. Książę Lorengii wyruszył z Bazylei z sześcioma tysiącami ludzi, by iść przeciw [Li]; będzie to mucha na sterze.

**English.** My lords, I see and clearly understand that peace must be held dearer, for the good and benefit of [Li], who greatly needs the favour of the [Lt] to have his troops against [Le]. And therefore I see that one must drink the cup and have patience. So I clearly understand that the matter will have to end as with that sum of thirty thousand Rhenish florins; and in my view monsignore de Brosa, I believe, has already given hope of it. The prince of Lorengia has left Basel with six thousand men to go against [Li]; it will be a fly on a rudder.

## Date and people

- **Date.** The letter has no date and no signature. The leaf is in cart. 1597, whose letters read so far are of the 1450s. That is our only lead, and it is weak.
- **Lorengia** may be Lorraine or Orange. We have not identified the prince.
- **Monsignore de Brosa** is not identified. *Brosa* is as the cipher writes it.
- **The code signs** [Li], [Lt] and [Le] are not explained. *De li [Lt]* shows that [Lt] is plural.

## Doubtful places

- **Row 1:** the first cipher sign, a long *s* with a cross bar, gives *l* by the key, so the first word reads *lio*. We print it as written. It may be *io* with a stray mark.
- **Rows 1 and 7:** *compendo* is so in the cipher both times; we supply *r*.
- **Row 6:** *oportet* uses two signs seen nowhere else (`2i3` and `zi_`); their values come from the Latin. *hvere* lacks its *a*.
- **Row 8:** *ha terminare* is so in the cipher; read *ha a terminare*. **Row 11:** *monsigore* and *hbia* lack *n* and *a*.
- **Row 15:** the sign in *upo* gives *p* by the key; we read *uno*.
- **Line 13** of the leaf runs uphill and has a single upright stroke after *de*; we take it for a stop.
- One AI-assisted reader (Anthropic Claude) made the sign list. There was no blind second transcription.

## Reproduce

```bash
python experiments/exp38_sforza_basilea/run.py --control
```

The [sign list, key table and edition](../experiments/exp38_sforza_basilea/) give every row. Source: DECODE R5462, [DECRYPT project](https://de-crypt.org/decrypt-web/RecordsList). The image is not reproduced here.
