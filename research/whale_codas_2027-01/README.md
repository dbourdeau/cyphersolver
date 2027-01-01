# Sperm whale codas treated as an unknown cipher (January 2027)

**Nothing was deciphered.** No coda can be given a meaning from this data. What can be measured is who is calling, how
whales follow each other's tempo, how much order the sequences carry, and how tone varies apart from rhythm. Not a cipher target: no lead, no catalogue entry.

## Data

`github.com/pratyushasharma/sw-combinatoriality` at `7228c8e` (Sharma, Gero et al., "Contextual and Combinatorial Structure
in Sperm Whale Vocalisations"). Not copied here: the repository has no licence file. These are measured click timings, not audio; the audio used for tone is listed below.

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

## Tone

From audio: the Dominica Sperm Whale Project set (`huggingface.co/datasets/orrp/DSWP`, 1,501 files, CC BY 4.0; Paradise et al.,
NeurIPS 2025). The files name no whale, date or order (one recording's were recovered, below). Tone here is the click spectrum between 2 and 10 kHz with the file's
noise subtracted: its centre, and whether it has one peak or more. Begus et al. describe this contrast as the coda vowels a (one
peak) and i (two); their labels were not available here, so "one" and "two" below are this script's own measure.

516 of 1,501 files were used (2,580 clicks). The rest had no clear set of 3 to 10 clicks, or timing unlike any labelled coda.

| Question | Result | Standing |
|---|---|---|
| Do the clicks of one coda share a tone? | Centre frequency: 0.85 of the variance lies between codas; 0.66 if clicks are mixed among 5 neighbouring files (at most 0.69 in 200 runs) | holds, beyond the recording session |
| Are there two kinds of coda? | 210 codas have two-peak clicks under 20% of the time and 125 over 80%; mixing the clicks gives 99 and 46 | holds |
| Is tone free of rhythm? | Nearly: knowing the rhythm removes 0.08 of 0.92 bits. That link is above chance (0.04 with session and loudness held, p = 0.002): 73% of 4R2 codas have two peaks, 15% of 5R1 | tone is a mostly separate channel |
| Does tone glide within a coda? | Median fall of 0.02 octaves, 61% falling; drift 0.09 octaves against 0.05 with clicks reordered | holds, small |

So tone adds up to about 0.8 bits per coda beyond rhythm. That is capacity, not meaning, and some of it must be which whale was
calling and how the recording was made: louder codas show fewer second peaks (rho = -0.42), and whale identity is not controlled in this table.
Results are in `tone_results.json`; a stricter detection floor (`FLOOR=8`) gives the same conclusions.

### Do whales answer each other's tone?

**No sign of it, in one recording.** The DSWP files carry no metadata, but their click timings match rows of
`sperm-whale-dialogues.csv` to a median of 0.025 ms, which gives each file its whale, time and place in the exchange
(`match_audio.py`, `tone_dialogue.py`). The 120 kHz files are the tag recording sw061b001: 165 of its 207 codas with four clicks or
more were placed. Across all files and channels there were 455 matches, against 20 from 5 altered decoys per coda.

| Tone (centre frequency) compared with | Pairs | Correlation | Expected from slow drift alone |
|---|---|---|---|
| the other whale's coda just before (under 10 s) | 67 | 0.07 | 0.30 |
| the same, each exchange's average removed | 67 | 0.00 (95% interval -0.13 to 0.22), p = 0.46 | -0.01 |
| the whale's own coda just before | 80 | 0.86 | 0.72 |
| the same, each exchange's average removed | 80 | 0.52, p = 0.28 | 0.41 |

The one-peak or two-peak measure gives the same answer (0.05, p = 0.44). A whale's tone stays steady from one of its codas to the next and
does not follow its partner's. Simulated samples of this size detect a true correlation of 0.3 in 79% of cases and 0.5 in all, so strong
copying is ruled out here and weak copying is not. Nearly all pairs are between two whales, one of them wearing the tag.

![Click spectra of one-peak and two-peak codas](tone.png)

## Why the codebreaker's attack fails

A substitution attack against English recovered 600 enciphered English letters completely. The same attack on codas gives
`seseltethtsleleisevtstsmymymybono...`, and on the longest exchange `eviiiiiiiiii...`. The second scores -2.47 per
character, not far from real English at -2.11, only because one repeated letter scores well: a good score here is not a reading.

The attack assumes the symbols stand for the letters of a known language. Nothing supports that for codas. Scripts read without a
known language had outside evidence, such as names or a bilingual. The equivalent here is what the whales were doing at each coda
(diving, nursing, meeting another unit), which neither table records.

## Limits

One population (Dominica), one species, and tone in conversation order comes from a single recording.
The larger set (3,948 codas with speaker and hand-labelled vowel, Begus et al., OSF 9T6QU and A32KE) was not used: OSF answers this
cloud server with 403 on its site, API and file host. Figshare c.8383586 lists only a PDF supplement. Downloading the OSF files in a
browser would allow the same test on many more exchanges. The
tests were not corrected for their number. Individual labels cover 2,081 codas.

## Rerun

    pip install numpy scipy pandas scikit-learn
    python analyze.py <data dir> results.json <pg1342.txt>
    python robustness.py <data dir> <pg1342.txt> asym|lag|unit
    python tone.py <DSWP wav dir> <DominicaCodas.csv> tone_results.json tone.png
    python match_audio.py <DSWP wav dir> <data dir> match.csv
    python tone_dialogue.py <DSWP wav dir> <data dir> tone_dialogue.json
