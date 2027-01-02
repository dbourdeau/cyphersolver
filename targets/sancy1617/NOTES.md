# Achille de Harlay, baron de Sancy, three letters from Pera, 23 December 1617 (BnF fr. 16148, ff. 200-217)

Status: read (2 Jan 2027). To the King 1,737 of 1,878 cipher words (92.5%); to Villeroy 437 of 479 (91.2%); to Puisieux 1,502 of 1,676 (89.6%); strict count. Key state: S. Tomokiyo's "Sancy's Cipher-2" with added values.

Contributed by Alex4DB: issues [#5994](https://github.com/dbourdeau/cyphersolver/issues/5994) (Villeroy), [#6006](https://github.com/dbourdeau/cyphersolver/issues/6006) (the King), [#6125](https://github.com/dbourdeau/cyphersolver/issues/6125) (Puisieux). The contributor's line on tools: Claude Opus 5.6, Python scripts.
S. Tomokiyo made the key and found the letters to the King and to Villeroy; the contributor asked that this be said first.

One key, one folder. `targets/sancy1595` is a letter of Nicolas de Harlay, another Sancy, in another cipher.

## The letters

BnF, Français 16148 ([Gallica btv1b90640555](https://gallica.bnf.fr/ark:/12148/btv1b90640555)). The writer was French ambassador at Constantinople. All three letters have the same place and day.

| Letter | Leaves | State of the paper | Cipher |
|---|---|---|---|
| to Louis XIII | 200r-205r | marked "Copie" | 6,141 signs, mostly cipher |
| to Villeroy | 206r-209v (address 210v) | marked "Copie" | 1,684 signs in 20 passages |
| to Puisieux | 211r-217r | signed | 5,088 signs, about half of the text |

The contributor saw no decipherment on any of them.
Villeroy died late in 1617 (12 November or 12 December, the contributor's sources differ), so he probably never read his letter.

## Earlier work

- S. Tomokiyo, [Cryptiana, louisxiii.htm](https://cryptiana.web.fc2.com/code/louisxiii.htm), "Sancy's Cipher-2": the key, made from deciphered letters of the same volume. His page lists ff. 200 and 206 as letters without a decipherment. It does not mention f. 211: that letter was found by Alex4DB.
- Our CATALOGUE.md (item 311) had taken ff. 200 and 206 from that page as letters that this key should read.
- Searched by the contributor without finding the letters: Hurmuzaki, *Documente*, Supplement I-1; E. C. Antoche's articles of 2015 (hal-04634941) and 2024 (hal-04608835).
- **Not checked by anyone here:** E. C. Antoche's thesis (EHESS, 2008). Its appendix has about thirty unpublished letters of this embassy, and these three may be among them. So we say "we found no earlier reading", not "first reading".

## The key

`key_king_villeroy.tsv` and `key_puisieux.tsv`. Letters have one to five signs each; some 70 signs stand for common words and parts of words; four or five nulls. Two kinds of sign do not stand for a letter: a cancel sign (the sign beside it does not count) and a doubling sign (the letter beside it is doubled).

Two files, because the sign lists of the two older letters use the name `c` for two shapes. The contributor separated them only for the letter to Puisieux: the small closed c (`ec`) is p, the open c is o. In the two older lists `c` is p or o by the sense.

Values that Alex4DB added are marked in the last column:

- *context*: j'ay (`ec:`), mauvais (`i:`), tousjours (`sv:`), fu (`t,`), avanie (66), compagnie (76), empereur (16), marchands (`x:`), Espagne and Espagnols (97, 98), nostre (`3:`), hommes (`n^`), general de mer (20), ainsi (51), frere or predecesseur (`p,`), voir (`ii:`), si (`4-`).
- *guess*: parole, lettres, chasse, maistre, gens, France, part.

That makes 24 values. The contributor also names *honte*, *oultre*, *jamais* and *vie* as values that these letters add or confirm.

**83.** Tomokiyo's table has *com*. In all 23 uses *comme* fits: *comme le prevost*, *comme ne sachant*, and inside words: comme-n-cement, comme-n-de, comme-ise. The build reads it as *comme*. The contributor had put the missing letters in brackets.

## Count (strict)

The cipher passages are split at spaces and apostrophes. A word is a hole when any letter of it is supplied, lost or guessed, or when its value rests on the context and stands in one letter or two at most (*avanie*, *compagnie*, *empereur*, *marchands*, *Espagne*, *general de mer*). `decode.py` counts; `counts.tsv` holds the result.

| Letter | Signs | Cipher words | Holes | Read |
|---|---|---|---|---|
| King | 6,141 | 1,878 | 141 | 1,737 (92.5%) |
| Villeroy | 1,684 | 479 | 42 | 437 (91.2%) |
| Puisieux | 5,088 | 1,676 | 174 | 1,502 (89.6%) |
| All | 12,913 | 4,033 | 357 | 3,676 (91.1%) |

The review (2 Jan 2027) had 1,785 of 1,878, 444 of 477 and 1,567 of 1,670, and a list of 208 words in which its program did not find every letter. In the build each of these words, and every other word, was compared with the signs (`words_*.tsv`). Where a letter is really absent it now stands in [ ]: for example *q[u]i*, *autre[s]*, *mouft[i]*, *donne[r]*. Where the signs give a spelling of their own, the reading now keeps it: *senblables*, *fain*, *faulce*, *barbarie*, *point*, *chastiet*, *commendement*. Most of the 208 were only double letters or a cancel sign that acts on the next letter.

Other changes of the build: a second "de" before *tous les princes chrestiens* taken out of the letter to the King (no sign for it); "je [fus] pris, m'a[y]ant envoyé" (Puisieux, f. 213v) moved to the clear text, because neither sign list nor first decode has cipher there; *[comme] ayant promis* (f. 213r.18) for an open place.

## How the signs and the words fit

`words_*.tsv` ties every word of the reading to its signs. 80 signs with a value are left out of the reading (26 King, 25 Villeroy, 29 Puisieux); they are marked ^ there. Three are plain figures listed under the name of a letter sign (2, 2, 3); the others are slips of the writer or of the copy, or stand beside an open place. 220 signs that a cancel sign takes out are marked ~.

`python docs/_replay.py sancy1617 --check` reproduces: 3,690 of 3,950 words are the exact output of the key, 224 differ with a mark, none without.

## What the letters say

- **To the King.** The Polish prisoner (Prince Koretski) has escaped, and the kaymakam has tortured Sancy's people and put a price on the affair. Sancy advises the King to give up the Levant trade: two goods, silk and indigo, take more than two million in gold a year; silk can be had in Persia, and cotton in Brazil. Then the new Sultan, Mustafa I: he draws his sword in the street, shoots a guard with an arrow, threatens his boatman, was circumcised by force; but he also hears complaints and seals them. Last, an envoy goes to the Shah with an ultimatum.
- **To Villeroy.** The motive was greed, and the need of money at the accession of a new Sultan. Sancy owes what he paid, and the principal is due in six months. He fears new false witnesses. A promise that no ambassador will be seized again might be had for money and with the threat to end the alliance.
- **To Puisieux.** The torture of the household over a pie and a rope ladder; Sancy is told that he would be the first to die under torture; he buys his way out through the mufti's children. The presents from Persia. Mustafa's prison, "a cellar with no light but from above", left him like a child.

**One report is false**, as the contributor points out: Sancy writes that Mustafa had three sons of his brother smothered and their mother killed. The sons of Ahmed I and their mother Kösem were alive after this reign. Not checked by us in a source.

The contributor cites Baki Tezcan (*The Second Ottoman Empire*, 2010, p. 109), who finds too few sources on this reign to judge whether Mustafa was mentally incompetent. These letters are such a source, but a hostile and partly second-hand one.

## Transcription doubts

- c (ff. 200-209, all uses) - read: p or o; checked: decode; two shapes under one name in these two lists; the contributor separated them for ff. 211-217 and compared only 17 places on ff. 211r-215r with the image
- i: / ec: (f. 200v.18, f. 207r.11) - read: j'ay; checked: image (contributor), decode; first listed as one sign with the *mauvais* of f. 201r.20; renamed here after the contributor's correction
- f. 211v.1 - read: "vr|ay de [c]este legere et [avanie]"; checked: decode; the line is missing from the posted sign list; the first post of the issue decodes it
- r: (f. 213r.0) - read: [marchands]; checked: decode; no value in the key; the context asks for it
- 51 inside "injures" (f. 213r.12) - read: not used; checked: decode; *ainsi* does not fit there
- 96 (f. 206r.16), 75 (ff. 209r.12, 209r.22) - read: open; checked: decode; no second text gives a value

## Remaining gaps

- 75, 96, 81, bl, and about a dozen rare signs of the letter to the King (one use each) - blocker: no-key-material
- Line ends of ff. 207v, 208v and 211-216 cut by the binding, and blots - blocker: needs-physical-access
- Values that rest on the context alone (*avanie*, *compagnie*, *Espagne*, *marchands*, *general de mer*; *parole*, *lettres*, *chasse*, *maistre*, *gens*, *part*) - blocker: no-key-material; another letter in this key could settle them

## Escalation

- [x] siblings: the three letters were read together; each settled signs of the others (*traicté*, *subiects*, *cause*, *tousjours*, *fu*)
- [x] clear-pages: the contributor compared signs with the letters of ff. 241-243, which carry a decipherment of the time
- [x] known-keys: Tomokiyo's Sancy's Cipher-2
- [x] print: Hurmuzaki and two articles by Antoche, by the contributor; the thesis is not online
- [x] key-rebuild: 24 values added
- [x] retry: the contributor went over all signs again after the review of 1 Jan 2027

## Not checked

The scan (the BnF asked for no more page requests), the glossed leaves ff. 241-243, the printed works, Antoche's thesis. No person has checked the signs or the reading. No image is in the folder.

## Files

`key_king_villeroy.tsv`, `key_puisieux.tsv`; for each letter `transcription_`, `decryption_`, `reading_`, `translation_` (.txt) and `words_` (.tsv); `counts.tsv`; `decode.py` (`--check` compares); `replay.py`, `replay.tsv`, `replay.json`.
