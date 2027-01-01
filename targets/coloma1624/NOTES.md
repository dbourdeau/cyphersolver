# The Spanish ambassador in London to Olivares, 2 July 1624 (BNE Mss/9373)

Status: in progress. Read in part: 290 of 363 words of the cipher passages are sure (79.9%), with the royal key of 1624-25 (30 Dec 2026).
Key state: partial. 149 of 175 signs have a value; 26 (27 places) have none.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11987. Madrid, Biblioteca Nacional de España, Mss/9373, ff. 235-236v ([scan](https://bnedigital.bne.es/bd/card?oid=0000139724&site=bdh), images 238-240): 57 lines of cipher in a letter otherwise in clear. The library's record names the writer as Carlos Coloma; this was not checked further.

[Signs](transcription.txt) · [key now used](key_k8.tsv) · [script](decode_k8.py) · [key output](decryption_k8.txt) · [division into words](words_k8.txt) · [reading](reading.md) · [English](translation.md)

First key, from the signs of this letter alone (25 Dec 2026): [key.tsv](key.tsv), [decode.py](decode.py), [decryption.txt](decryption.txt).

## The key is Philip IV's royal cipher of 1624-25

Andrew Sabo (issue #4449, 27 Dec 2026) compared Carlos Ortega's key of this letter with the other keys here. It agrees with Brice
Dudout's K8 ([santacruz1624](../santacruz1624/NOTES.md), built from 20 letters of Philip IV with their decipherments of the time) on 75 of
the 88 signs that both have. Repeated here: 75 of 88, and at most 6 of 88 when Ortega's values are shuffled among the signs (2,000 times).
So this letter belongs to the key of `santacruz1624`; it keeps its own folder for now, with this pointer.

Seven of the 13 signs that differ were marked secure in the first key. K8 has *que* for `fre`, `fri`, `fra` (first key: se, si, sa),
*como* for `glu` (que), *i* for `29` (no), *de* for `A` (s); `y` is *l* (que). For `4` the first key's *yo* is kept against K8's *de*
("mayores", "que yo lleve"). Other signs that K8 supplies: *aunque, era, enemigo, trato, seguridad, ocasion, paz, poder, conviene, el, Dios, mente*.

`key_k8.tsv` gives for each sign the value, a grade and the evidence. A: both keys agree. B: from K8 or from Craig Vander Galien's key of
the same papers, or it stands in several clear words. O: only in Ortega's key. C and B-: from the sense of one or two places.

## What the letter says

The person who is leaving by Calais goes with little security from the malice of the people and the insolence of the Dutch. He could ask
revenge for treatment so unworthy that it has offended even the greatest enemies. The writer wonders at the freedom of the pens. Parliament
has concluded nothing, and with what the clergy has given the money does not come to two and a half millions. The writer does not want to
carry the weight of a war, and would rather wait than strike when it suits the enemies. The last lines name don Francis Cottington.

## How the first key was found

Carlos Ortega (coforfe), with Claude Code, from the signs alone, with a search restricted to rows as in [ronquillo1687](../ronquillo1687/NOTES.md). The key of [coloma1622](../coloma1622/NOTES.md) does not fit. Ten lines (f. 235v, 21-30) were set aside; the frozen table beat all 2,000 shuffled tables on them (contributor's record; not repeated here). Twelve values were added afterwards from context.

## What was checked

- The review applied the key to all 57 lines: 863 groups, 175 different, the same output as the contributor's.
- Lines 235r.1-4 agree with a crop of the scan published by the contributor. The rest was not compared: the library's site refused the review's script.
- 27 Dec 2026: the contributor's merged key gives the contributor's 57 lines again, without a difference, and all its quotations of K8 are
  right. Words were divided here (`words_k8.txt`) and counted by rule (`decode_k8.py`): 287 of 363 sure, 79.1% (290, 79.9%, since 30 Dec 2026). The contributor counts
  313 of 369 (84.8%), with the values that the first key calls probable, and without the words cut by the inner margin as holes.
- With the first key 264 of 364 words had no mark (72.5%), but many of them made no sense.

No person has checked the signs or the text.

## Prior work

No reading found by the contributor in a brief web search. Simancas and printed editions were not checked.

## Remaining gaps

- 26 signs without a value, 27 places (`I` twice, the others once) - blocker: workable; more letters in this key
- 21 signs with a doubtful value (grade C or B-, or "probable" in the first key) - blocker: workable
- line ends in the inner margin of f. 235v - blocker: illegible

From the sense only, not used: `_60_` *sospecha* ("[_60_]rse de la malicia") and `yul` *hijo* ("su [yul] y privado"), both proposed by Stuart Hind (issue #5314) and not found in the other letters; `t+` *i* ("no quiera Dios");
`I` *e* ("el que acomete"); `228` *persona* as in K8 ("aun entre personas iguales").

## Escalation

- [ ] siblings: the letters of `santacruz1624` are in this key; other letters of Coloma of 1623-24 not searched
- [x] clear-pages: the clear part of the letter does not repeat the cipher
- [x] known-keys: K8 of `santacruz1624` fits (issue #4449); coloma1622 does not
- [ ] print: not searched
- [ ] key-rebuild: the 28 open signs in the other pairs of the Santa Cruz papers, below K8's filter of two attestations
- [x] retry: read again with K8 on 27 Dec 2026
- [ ] retry: the doubtful shapes (`fuz`, `y`/`v`, `4`/`4+`, `37^`, `9^`, `78^`) on the image

## Provenance and licence

Transcription, key, decoded text and translation: Carlos Ortega (coforfe) with Claude Code, issue #3963, CC BY 4.0 (https://github.com/coforfe/carta-londres-1624).
Identification of the key, merged key and new reading: Andrew Sabo (lessoteric) with Claude, issue #4449, CC BY 4.0. K8: Brice Dudout. Two values: Craig Vander Galien.

## Two more values, 30 December 2026

Stuart Hind (issue #5314, with Claude) proposed four values from the order of the word signs in K8: `275` *rey*, `gos:` *buena*, `_60_` *sospecha*,
`yul` *hijo*. Brice Dudout looked for them in the letters with a decipherment of the time from which K8 was built. `275` stands once over *rey* (D.125/D.127),
`gos` in 17 places over *buen-*, *buena* or *bueno*. The other two do not occur there. So the first two are used now (grade B) and the last two are not.
In this letter `gos` is written with two dots after it; it is taken for the same sign. The count goes from 287 to 290 words of 363.

He also names four signs at the inner margin of f. 235v that the binding may cut (`h` line 19, `pa` line 20, `2` line 21, `21` line 30). They stay as they are.
The review did not see the image or the pairs of the other letters.
