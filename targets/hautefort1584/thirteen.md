# Who owns the company in code 13?

The same two figures occur twice on [158r, right](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item)
and once on [209v, left](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f218.item).
Compare 158r.22.4 and 24.6 with the adjacent 12 and separate 3
on line 23. In 13 the second digit has a curved lower return.
The 2 in 12 ends with a horizontal stroke. On 209v the return
is visible just before the last 4 on line 4.

| Site | Key output around 13 | Current proposal |
|---|---|---|
| 158r.22 | sur [13] compainie | sa compaignie |
| 158r.24 | de [13] [15] e compagnie | sa dite compagnie |
| 209v.4–5 | en [13] amitie | bonne amitié |

Two other references in this correspondence spell out *sa*.
On [207v.2](f207v/lines.tsv) S G precedes *compagnie* in the
account of Lesdiguières slipping away from his companions. On
[208r.25–26](f208r/lines.tsv) S 4 ends the line before *compaignie*
in the account of Captain Beauregard. Both give *de sa* directly.
Neither has the construction with *dite*. They show that *sa* was
available letter by letter. They cannot supply a value for 13.

## Testing one word across both hands

Run `python thirteen.py "$folder"` here with the [five OCR files](mais.md#reproduction).
The cipher check uses the sign columns and single-letter key values
with the proposed m for gamma in the second hand. The prose check
counts every contiguous run of a–z after lowercasing, stripping
accents and replacing y with i. It accepts *compaignie* or *compagnie*
for C and *dicte* or *dite* for D. Punctuation and line breaks do
not interrupt matches. Counts include editorial matter and OCR errors.

| Candidate X | X C | X D C | en X amitié | sur X C | de X D C |
|---|---:|---:|---:|---:|---:|
| sa | 42 | 2 | 0 | 0 | 0 |
| bonne | 7 | 0 | 1 | 0 | 0 |
| nostre | 0 | 0 | 0 | 0 | 0 |
| vostre | 62 | 5 | 3 | 0 | 1 |
| la | 78 | 13 | 0 | 2 | 3 |

Searching all tokens, only *vostre* appears in each of the first
three columns. This holds when any one volume is dropped. Using the
last two columns in place of the first two leaves no common word.
The two *sur la compaignie* examples both concern Captain Belsunce
or Belsunse in [volume I](https://archive.org/details/recueildeslettre01henr).
The sample can give several hits for the same episode.

The context limits the value of the short matches. All five examples
of *vostre dicte compagnie* concern military service. See
[IV, OCR lines 25932 and 42813](https://archive.org/details/recueildeslettre04henr)
and [V, lines 12549, 12736 and 12744](https://archive.org/details/recueildeslettre05henr).
The last two are in the same letter. On 158r the company is mentioned
alongside the Estates and could be a [judicial body](hooks.md).
No passage here identifies it as Villeroy’s. Likewise, *en vostre
amitié* in V, line 29792, concerns trust in the recipient’s friendship.
Hautefort is discussing the advantage of keeping a prince friendly.
The shift to *your* would need independent support in both passages.

Thus *vostre* is a possible shared reading worth testing in another
letter. Neither this search nor the proximity of 12 (*vous*) to 13
establishes it. Keep the existing alternatives bracketed. The proposed
*bonne* on 209v comes from [issue 1162](https://github.com/dbourdeau/cyphersolver/issues/1162).
The two hands could also use different values. No key change.

Source gallica.bnf.fr / Bibliothèque nationale de France, Français
15567 and 15568. Comparison by minimumnz with OpenAI Codex GPT-6.
