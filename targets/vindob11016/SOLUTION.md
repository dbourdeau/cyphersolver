# PERF 844 · The Ihnās cipher

**Proposed solution, 16 December 2026.** A fixed substitution reads Arabic from right to left. The colon-like marks usually separate words. The clearest test is to derive the key on each inventory number separately. The best assignments match at **all eleven signs common to the two searches**. The exact text of the damaged letter remains incomplete.

The original source is [Claudia Szemethy, Austrian National Library, “Eine Geheimschrift?”](https://www.onb.ac.at/mehr/blogs/detail/abertausende-arabische-papyri-auf-dem-weg-ins-digitale-inventar). Szemethy reports the recovery of 49 sheets of Karabacek’s notes and the identification of the three upper fragments. [Her figure 7](https://www.onb.ac.at/fileadmin/_processed_/7/c/csm_Abb.7_f467606157.jpg) shows his copy and the joined papyrus. The [original problem](https://cyphersolver.com/perf844.html) covered only the lower eleven cipher lines. minimumnz transcribed the drawing and located the printed examples in the [earlier investigation](NOTES.md).

## The check across the join

A.P. 24215 supplies the upper part. A.P. 11016 supplies the lower part. The following outputs use only signs whose values were available from the other part. Every fully predictable word in the selected opposite set is listed.

| Fit from | Apply to | Predictions in manuscript order |
|---|---|---|
| Upper, 8 groups | Lower | 8 بدخوله · 10 الامر · 11 وهو · 12 انه |
| Lower, 13 groups | Upper | 1 عن الخبر · 4 هو وابن · 7 عنده |

For example, the upper key gives ب for the fork, د for the flat upright bowl, خ for a barred cross, و for a ring, ل for a pointed loop and ه for a wavy bowl. Reading precisely those six signs on the lower sheet gives **بدخوله**, “upon his entry”. In the opposite direction the lower key reads **عن الخبر**, “about the news”, on the first surviving upper line.

Each search enumerated injective keys that made every selected group a word in the same [OpenITI edition of al-Ṭabarī](https://github.com/OpenITI/0325AH/tree/master/data/0310Tabari/0310Tabari.Tarikh). It ranked keys by the product of individual token counts in that text. No adjacency, fixed plaintext or supplied letter values were required. Results of the searches are separate conditional on the sign transcription, word selection and common dictionary. These choices were informed by earlier work on both pieces. The comparison is retrospective.

| Training set | Positions | Different labels | Keys satisfying the word constraints | Rank of the joint choice within this piece |
|---|---:|---:|---:|---:|
| Upper | 34 | 15 | 541,900 | 4 |
| Lower | 56 | 17 | 1,095 | 1 |

Both sets have a unique highest score. They agree on B د, C ن, J خ, L ر, R و, S ا, T ل, U ع, V ب, W ه and Z م. Their individual winners cannot simply be pasted together. The best upper key reads منزلي “my house”, assigning ي to the star. The lower fit already assigns ي to the short hook. Enforcing a single one-to-one key for both pieces changes the star to ك, giving **منزلك** “your house”. Exactly four combinations survive. They agree on 19 of 21 labels across 90 positions.

**Exact comparison with rearranged signs.** With the opposite key fixed, preserve word lengths, permute initial letters among themselves, likewise medial letters and final letters, and count distinct resulting texts. A nonword receives zero, otherwise score each arrangement by the product of the word counts. Searching only dictionary matches suffices to exhaust every positive score.

| Predicting | Arrangements | All words attested | Tie or exceed actual |
|---|---:|---:|---:|
| Upper, five words | 9,072,000 | 618 | 4 |
| Lower, four words | 26,127,360 | 2,352 | 2 |

The totals include the original arrangement. All other ties simply exchange entire words of the same length. No different set of words scores as highly. This tests the order of letters within the selected words. It gives neither the probability that the key is correct nor proof of syntax between words. The counts are conditional on the chosen groups.

## Surviving text

The following diplomatic reading retains the spellings produced by the key. Square brackets enclose weaker readings, dots mark lost or omitted text, and question marks leave unresolved signs. **Do not read straight through the missing margins.** The older eleven lines are rows 8–18 here.

| Row | Reading | Local sense |
|---|---|---|
| 1 | …ته عن الخبر | … about the news |
| 2 | …[ط] البارحه | … last night |
| 3 | … | Gap in the drawing |
| 4 | …يد هو واب[ن] | … he and the son of … |
| 5 | …؟ير بناته | … his daughters, if the triangle is ت |
| 6 | …ل منزلك | … your house |
| 7 | … عنده [و]… | … with him / in his possession … |
| 8 | …يح بدخوله | … upon his entry |
| 9 | …[ميدان] وليس | … [a square / open ground] and is not … |
| 10 | …ب الامر وا؟ت… | … the matter … |
| 11 | … اليوم وهو | … today, and he … |
| 12 | … ويقولو[ا] انه | … and they say that he … |
| 13 | …[ت]مه و[ق]طع | … and he cut / crossed … |
| 14 | [س]مس وقد | Possibly شمس, then وقد |
| 15 | …اد وخرج[ا]… | … and he went out … or “the two went out” |
| 16 | …[غد]وه اليه | Possibly “… in the morning, to him …” |
| 17 | …ر علي ا؟ح… | “On” or the name ʿAlī, then damaged signs |
| 18 | …كون ونسل | Possibly “… and we ask …” |
| 19 | …نه | Two signs followed by ordinary Arabic |

The three samples in [Karabacek’s 1894 catalogue, p. 226](https://archive.org/details/papyruserzherzog00kara/page/n297/mode/2up) can now be placed on rows 5, 8 and 11. In that order his readings زروعك, زد تلاك and لكل give way here to بناته, بدخوله and وهو. The first sample was absent from the lower piece. The ring above the last bowl of 11 is explicit in the copy and supplies the final و.

## Reproduction

Run `python -X utf8 solve844.py` here with Python 3.12. The first run caches the OpenITI Shamela0009783BK1 edition in the temporary directory and verifies its SHA-256 digest. The script removes the header, lengthening and vowel marks, folds variant forms (including final ة to ه and ى to ي) and counts 1,458,900 tokens. These normalized spellings cannot settle the original orthography.

The following concordance maps [the drawing transcription](tr/karabacek19.txt) to the solver alphabet. Both lists run in reading order. The Arabic values are outputs. H and I have alternatives ث and ص respectively.

```
Drawing   A K F U B T X- Y J P D Q O E J- S Q+ C H V C- X: X I
Solver    Y W U C S T J  V L M D B R Z E  F B  K H C K  A  X I
```

[Selected groups](tr/selected.txt) lists the drawing row before each word, in search order. Treat E? on 10 as E (solver Z) and ignore a broken initial trace on row 12. Take the last four signs on 13 as a word even though the divider is missing. On 15 provisionally read the first of the last two loops as a leaning alif sign (solver S) in place of the recorded ring (O), leaving the last loop outside the group. The ending remains uncertain. A different grouping or treatment of bars and dots changes the search space.

## How far the evidence goes

* **H and I.** The proposed values س and غ give وليس and غدوه. Alternatives ث and ص yield وليث and صدوه. Vocabulary and the separate lower fit favor the first pair. A broken edge may hide the beginning of the word on 16.
* **10 and 14.** If a bar changes س to ش, the last group on 10 begins واشت… . Of the nine combinations using س, ش or ث around م on 14, only شمس appears in the primary comparison text. The required distinction is not secure on the image. No place or personal name follows from this alone.
* **17.** The copy has seven positions after علي where the photograph may show six. No reading of the damaged group is assumed.
