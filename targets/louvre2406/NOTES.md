# Louvre N 2406, fragments A-D: writing in unknown signs on Coptic papyri

Status: in progress (30 Dec 2026). Key found by Tarruck Wheeler (issue #5354): Sahidic Coptic, decoded, not read. Needs a Coptologist and a photograph. No write-up page yet.

Four small papyrus fragments with writing in unknown signs, on the backs of pieces of the correspondence of Pesynthios, bishop of Coptos (7th century), Louvre, then inventory no. 2406.
Published by P. Pierret, "Sur quelques signes inconnus tracés sur des fragments de papyrus coptes du musée du Louvre", *Comptes rendus de l'Académie des Inscriptions* 15 (1871) 185-187 with pl. II, a drawn facsimile
([Persée](https://www.persee.fr/doc/crai_0065-0536_1871_num_15_1_67777)); G. Maspero, same volume, 189-193.

## Decoded in part, 30 December 2026

Contributed by Tarruck Wheeler (issue #5354), with Claude, Gemini and GPT as he states. This section replaces the older result "a letter cipher in Sahidic is made less likely" below; the older runs had the text backwards.

- **The plate of 1871 is upside down** for fragments A, C and D. Turned by 180 degrees the text runs from left to right.
- **It is Sahidic Coptic in a simple substitution**, close to one sign for one letter, with plain and altered Coptic letters. The sign L of our copy is two signs, ⲩ (short tick) and ⲕ (tall stem). Key: [key_coptic.tsv](key_coptic.tsv).
- Text: [reading.md](reading.md), [transcription_upright.txt](transcription_upright.txt), [decryption_upright.txt](decryption_upright.txt), checked by [decode_upright.py](decode_upright.py).
- **Class: decoded, not read.** The contributor's strict count is 12 of about 49 words exact (24%); 28 whole when weaker ones are let in. The word division is his own.
- It seems to be a letter about a man who is arrogant and becomes a layman, with a request to send for him. That is an inference from broken lines.

**Checked in the review (AI agent, 30 Dec 2026).** The key was applied to this project's own copy of 27 December, read backwards. It gives the same words without any help from the contributor's copy, among them ⲕⲟⲥⲙⲓⲕⲟⲛ ⲁⲣⲓ ⲧⲁ[ⲅⲁⲡⲏ] (D2), ⲡϫⲁⲥⲓϩⲏⲧ (D1) and ⲡⲣϫⲟⲟⲥ ⲇⲉ ⲉⲣⲟⲓ (B1).
Script output: 180 signs, 169 with a value; 174 of 180 signs are the same as in the project's own copy, read backwards (B too: our copy had it turned).

**Not checked.** The contributor's controls (20 of 20 texts solved; 0 of 5,000 shuffles on unseen fragments), the joins of the fragments, the parallels on papyri.info (O.Mon.Epiph. 213, O.Frangé 155, 349, 585) and the shape test were not repeated. The plate was not opened again. No Coptologist has checked the reading.

**Leads he gives.** Crum, *Epiphanius* II (1926), p. 294, no. 555 n. 1, calls the source the "alleged 'Pesenthius' papyri", so the origin is not certain. Pierret says in the Louvre catalogue of 1872 (p. 230 n. 1) that the pieces are among N 2406, nos. 9 to 13.

## What has been said

- Pierret: the signs may be Nubian or a secret Coptic writing; he recognises some Coptic letters among them. Fragment A has them on both sides, except for one Coptic line.
- Maspero: probably a Coptic text written with a key. He gives no reading.
- W. E. Crum, *The Monastery of Epiphanius* II (1926), no. 555 n. 1, compares the signs of that ostracon with these and with "BP. 1042 vo." (Berlin).

## Transcription

From the plate only, as page images in the Persée viewer. The papyri were not seen.

- `signs_reader1.txt`: 183 signs, 31 kinds. `signs_reader2.txt`: a separate model session, blind, from the same images.
- `compare.py`, `compare.txt`: 178 of 183 places agree (97%). The labels of the second reader were matched to the first by hand afterwards, and a few small marks that it took for traces were left out, so the true figure may be a little lower.
- `signs_merged.txt`: 179 signs, 29 kinds, with the merges on which both readers lean.
- This measures the copying from the plate. How faithful the drawing of 1871 is to the papyrus cannot be said.

## What the signs show

- **They are not random.** Nine repeats of three-sign groups, against 1.4 on average when the signs are shuffled, and as many in 0.015% of 20,000 shuffles (`repeats.py`, `repeats.txt`). Z - caret - ring - ring stands in A3 and D5; caret - ring - ring also ends A1.
- **They are not one sign for one letter.** Stretches of the same length from the Sahidic New Testament use 23 different letters on average, Greek 21; 4,000 samples of each had none with 29. The frequencies are flatter than in 99% of the Sahidic samples.
  So some letters have two signs, or the signs are not all letters, or the drawing splits signs, or the language is another one.
- Several signs look like the vowel strokes of Greek shorthand. But shorthand needs far more signs than 29.

## Solver runs

`run.js` (with `solve.js`): simulated annealing on a five-letter model, two or more signs allowed for one letter. Languages: Sahidic, Bohairic (New Testament), Greek. Best scores, higher is better:

| Test | Sahidic | Bohairic | Greek |
|---|---|---|---|
| First transcription, real | -400.5 | -429.8 | -415.4 |
| same, ten shuffles | -409 to -434 | -431 to -457 | -427 to -440 |
| Merged transcription, real | -410.5 | -433.0 | -416.1 |
| same, ten shuffles | -408 to -429 | -442 to -459 | -424 to -434 |

Controls: true text of the same layout is solved in 5 to 9 cases of 10, at about -260 to -330 when it is Sahidic; with 5% wrong signs about half; with 10% or more mostly not.
Controls with two signs for the commonest two or four letters (`hom.js`, looser penalty): 5 of 10 solved in Sahidic, 5 or 6 in Greek, at -278 to -310 (Sahidic). At that setting the real text gets -379.3 in Sahidic (best shuffle -377.9), -405.3 in Bohairic (-410.4) and -390.5 in Greek (-384.7).
With the lines reversed: -381.8, -409.7 and -381.0. The program that allows for wrong signs (`rob.js`) gives nothing either. None of the output is text.

**Turned letters** (`anc.js`). Some Coptic scribes hid letters by turning them (O. Frangé 484). Here Z could be a turned ⲛ and the upright with a bar a turned ⲧ or an ⲉ, the ring ⲟ, the open curve ⲥ, the crossed sign ⲩ; then Z - caret - ring - ring would begin ⲛϩⲟⲟⲩ, "days".
Fixing these signs in nine combinations gives -427 to -469 for Sahidic, except Z = ⲛ alone (-410.5, the free result), and no text. This way of reading fails on the present transcription.

**So a letter cipher in Sahidic or Greek is made less likely, not ruled out:** the solver misses about half of such controls. The small advantage over the shuffles in the first runs comes from the repeats, which any structured text has.

Not tested: Old Nubian and other dialects (no text collection at hand), signs for syllables, a text that mixes shorthand and letters.

## The papyri today

The Louvre's online collection was searched on 27 Dec 2026 for Pesynthios, for N 2406 with its sub-numbers and for words such as cryptographique, tachygraphie and écriture inconnue: 51 records, about 140 photographs, seen as small images.
The unknown signs were not recognised on any of them, and no record mentions them. Small, faint writing could have been missed.

## Remaining gaps

- the words at the breaks and the damaged signs - blocker: needs-physical-access; the drawing of 1871 is the only image
- the division and sense of about half the words - blocker: no-key-material; needs a Coptologist
- better images - blocker: needs-physical-access; not recognised among the Louvre's online photographs

## Escalation

- [x] siblings: Epiphanius 555 (no plate) and Berlin P. 1042 verso (not found online) are named by Crum; not seen
- [n/a] clear-pages: the Coptic line on A is not copied in the facsimile
- [x] known-keys: the usual numeral cipher uses ordinary letters; the invented alphabets of Saqqara 331 and of O. Frangé 484 (deformed letters, Delattre 2023, fig. 5) were compared by eye: a few simple shapes recur, not the set
- [ ] print: J. van der Vliet, F. Calament, R. Dekker, *Les archives de Pesynthios I. Les papyrus du Louvre* (Leuven, in press 2026), with contributions by A. Delattre, may publish or explain the signs; A. Delattre, "La cryptographie dans l'Égypte byzantine et médiévale. À propos d'un ostracon copte inédit", *Acta Orientalia Belgica* 36 (2023) 185-204 ([open access, ULB](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/360924/Holdings)) does not mention them
- [x] key-rebuild: see Solver runs
- [ ] retry: with photographs, or with an Old Nubian text collection
