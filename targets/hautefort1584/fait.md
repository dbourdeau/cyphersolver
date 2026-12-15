# Hautefort’s own use of fait ouyr

On 10 February 1574 Jean de Bellièvre, sieur d’Hautefort, wrote to
Gordes from Soleure. In a passage about Maugeron’s journey he relays
news from Langes. In the same letter he reports what several men
had said about a possible further levy. Both reports use *fait ouyr*
with a reflexive pronoun and a following *que* clause.

| [Projet Gordes, XXII, ff. 170–171](https://www.projetgordes.fr/displayLettres%5B1461%5D%5BlettresGordes%5D) | Text of the edition |
|---|---|
| 19 | sest fait ouyr à Lyon que |
| 35 | se sont fait ouyr que |

Compare the [two manuscript details](f160r/README.md#what-servain-said).
The ciphers have the same construction in the present tense.
On 158r.18 *Il se 14 ouïr que* introduces the report of a royal
summons. On 160r.14 *Servain se 1 4 ouïr qu’il* introduces a report
of close association. The older letter supports the expression.
It does not establish whether the first *il* is impersonal or refers
to the man who has just left. The English keeps the passive rendering
there and takes Servain as the subject in the second passage.

## Check the other uses

Run the following from this folder. Omit the file argument to check
the cipher tables alone. The optional file is the published edition
of letter 1461. The script prints lines containing *ouyr*, *ouir*
or *ouïr*, without testing for *fait*.

```sh
page=$(mktemp)
curl -fsSL 'https://www.projetgordes.fr/displayLettres%5B1461%5D%5BlettresGordes%5D' -o "$page"
python fait.py "$page"
```

[The script](fait.py) checks each sign table separately, ignoring
slash dividers and retaining line breaks in the location labels.
It finds six grouped occurrences and three adjacent pairs.
Only one split pair repeats the exact *se … ouir* surroundings
of a grouped occurrence. At 160r.16 and 161v.3 the individual
letters *ba* fit the proposed *combatte* and the repeated *bastilon*.

* [158r.4](f158r/lines.tsv) has *qu’il 14 [tout] ce qu’il peut*.
  The reading of [the next sign](f158-enclosure.md) remains tentative.
* [160r.8](f160r/lines.tsv) needs a participle in *du long sejour
  qu’il a 14 à Montpelier*. A competing *laisse* in *se laisse ouïr*
  fails here.
* The [three second-hand uses](f208v/README.md) reported in
  [issue 1162](https://github.com/dbourdeau/cyphersolver/issues/1162)
  include two nouns and a participle. They suit the same word.

Adopt *fait* at four first-hand positions. Keep the existing
spelling *faict* in the other hand. The figures alone do not specify
whether the word includes c.
