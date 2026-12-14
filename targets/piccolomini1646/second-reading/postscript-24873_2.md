# What did the writer ask for on the thirteenth?

The signed letter of 13 November 1646 ends with six cipher lines under the signature. The earlier [excerpt](../heldout_24873_2_transcription.txt) starts its second line at *sono*. Just before it the photograph appears to give **di Fiandra come**. That would connect this request to 24874 twice. The later letter mentions *la mia delli tredeci* at L01–02 and asks about the *Paesi Bassi* at L07–08. Those clues informed this reading, so the place name cannot independently prove the identification.

A provisional sense in English is “His Highness wants an account of how things stand in Flanders and also what you judge best … so that when the occasion arises he can conduct himself accordingly and reply in time.”

## How much is visible?

Use [Vlnas’s appendix photographs](https://theses.cz/id/p3p2kb/P_lohy_A_a_B.zip), 24873_2.jpg rotated clockwise 90 degrees. Coordinates in the upright 1650 × 2200 image start at top left. The lines slope down to the right. The [sign copy and marked Italian](postscript-24873_2.tsv) use the same conventions as the two later letters. Word divisions are editorial. A question mark after a sign flags doubt even where the Italian looks natural.

- L01 (y about 1575–1655). The title gives *altez*. The 4 is null. After *ragguaglio di*, the long strokes near x1140 and 1180 could be l or t. Reading both as t gives *tute*. The end *le cose* is tentative. The earlier [independent copy H1](../VERIFY.md) distinguished more strokes here, including another S near the end. Do not count this as agreement.
- L02 (y about 1655–1740). At x225–620 the first sign after *di* has a dark patch over its descending stroke. Taking it as F and the following S as i gives *Fiandra*. The 2, probable u and 6 contribute nothing. Without the initial the support is only **-iandra**. The stretch *come sono … come ancora lei* helps delimit the name.
- L03 (y about 1755–1830). The prior H2 copy also gives hS near x500–575 between *giudica* and *il*. Its function remains unclear. Both G signs survive in *megglio*.
- L04 (y about 1845–1905). The opening suggests *l’ocasione*. The old group p7S24 gives only *pos*. The sense assumes *possa*. The loop after *governare* looks like a null.
- L05 (x105–735, y about 1930–1960). The signs around x310–450 are indistinct. With 2 and 4 as nulls, *risp[o]ndere* needs an inserted o. A better photograph could change the reading of this cluster. The isolated final stroke may be 1.
- L06 (x255–550, y about 2020). Reading the initial as t yields *tempo*, with 4 null. Together the last two lines suggest *et rispondere a tempo*.

## Replay

Run from this directory with Python 3.10 or later. Omit the JPEG argument to skip its digest check.

```sh
python check_postscript.py /path/to/24873_2.jpg
```

The script checks the earlier excerpt groups in order within their lines, applies the frozen key and checks the marked Italian. It prints unresolved classes before editorial changes. The check cannot validate the shapes in the photograph. This later reconstruction leaves the original test and the two-letter word counts unchanged.
