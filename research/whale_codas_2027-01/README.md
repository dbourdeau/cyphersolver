# Sperm whale codas treated as an unknown cipher (January 2027)

**Nothing was deciphered.** No coda can be given a meaning from this data. What can be measured is who is calling, how
whales follow each other's tempo, and how much order the sequences carry. Not a cipher target: no lead, no catalogue entry.

## Data

`github.com/pratyushasharma/sw-combinatoriality` at `7228c8e` (Sharma, Gero et al., "Contextual and Combinatorial Structure
in Sperm Whale Vocalisations"). Not copied here: the repository has no licence file. These are measured click timings, not audio.

- `DominicaCodas.csv`: 8,719 codas, 101 dates, with coda type, clan, social unit and, for some, the whale. 8,119 after dropping the NOISE types.
- `sperm-whale-dialogues.csv`: 3,840 codas in time order with the speaker, 219 exchanges; one tag deployment day (sw061b) carries about half of the transitions.
  It has no type labels: they were assigned from the first table by nearest neighbours (99.7% agreement on held-out dates).
- English comparison: *Pride and Prejudice* (Gutenberg 1342), cut to the same stream lengths.

## Results

| Question | Result | Standing |
|---|---|---|
| Can the social unit be told from one coda? | 29% balanced accuracy over 11 units on unseen dates; labels permuted over dates give 7%, at most 11% in 20 runs | holds |
| Can the whale be told? | 36% over 14 whales on unseen dates (chance 7%); 19% over 9 on `1+1+3` alone (chance 11%); no permutation null was run | indicative |
| Clan? | 95%, but clans are defined by their coda repertoire, so this is circular | not evidence |
| Do whales track each other's tempo? | A reply is closer in duration to the coda just made than to the same whale's codas 2 to 3 turns away, by 18 ms (95% interval 8 to 29) | holds, small |
| Do whales echo the coda type? | 53% of replies match against 49% under rotation (p = 0.001), but the match is as high with codas 1 to 3 turns away (difference 0.7 points, interval -2.0 to 3.2) | slow shared drift, not an echo |
| Does the last coda predict the next? | 2.45 bits to 1.24 held out; "it repeats" alone gives 1.50. Two codas of context add nothing (1.29) | mostly repetition |
| Is there a direction, as in word order? | Repeats removed: asymmetry 1.29 times chance, p = 0.003 (English, same size: 2.05). Goes to p = 0.095 without the rare type 8D, and to 0.029 without day sw061b | suggestive only |
| Zipf's law of abbreviation | rho = -0.34 over 25 types, p = 0.09 | not shown |
| Menzerath's law | rho = -0.29 over codas, which are not independent; -0.14 over types, p = 0.51 | not shown |

## Why the codebreaker's attack fails

A substitution attack against English recovered 600 enciphered English letters completely. The same attack on codas gives
`seseltethtsleleisevtstsmymymybono...`, and on the longest exchange `eviiiiiiiiii...`. The second scores -2.47 per
character, not far from real English at -2.11, only because one repeated letter scores well: a good score here is not a reading.

The attack assumes the symbols stand for the letters of a known language. Nothing supports that for codas. Scripts read without a
known language had outside evidence, such as names or a bilingual. The equivalent here is what the whales were doing at each coda
(diving, nursing, meeting another unit), which neither table records.

## Limits

One population (Dominica), one species, timing only: click spectra ("coda vowels", Begus et al.) are not in these tables. The
tests were not corrected for their number. Individual labels cover 2,081 codas.

## Rerun

    pip install numpy scipy pandas scikit-learn
    python analyze.py <data dir> results.json <pg1342.txt>
    python robustness.py <data dir> <pg1342.txt> asym|lag|unit
