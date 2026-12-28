# phill1577: love, enmity and bonds, a line in invented signs in the hours of Apollonius (Berlin, SBB, Ms. Phill. 1577, f. 73v)

Status: in progress. Decoded, not read: no outside reader has graded the text. By our count 7 of 7 cipher words come out, 6 sure and 1 probable.
Key state: recovered. Every sign has a value, but five of the values are used once and rest on the sense.

Lead 12892. Staatsbibliothek zu Berlin, Ms. Phill. 1577 (gr. 173), 15th century, an astrological book in Greek. On f. 73v, in the list of what each hour of the night is good for (*Apotelesmata* of Apollonius of Tyana),
the scribe wrote part of the fourth hour in signs: 23 signs, then 13. The vowel cipher of f. 137v in the same book is another key: `targets/phill1577b`.

[signs](cipher.txt) · [key](key.tsv) · [output](decrypt.txt) · [reading](reading.txt) · [English](translation.txt) · [counts](controls.py) · [second copy](second_copy.txt)

## The sense was already in print

- **Franz Boll**, *Catalogus codicum astrologorum Graecorum* VII (1908), p. 178, prints the hour with the number of signs. He says that he found the method nowhere. He notes the scribe's two glosses, proposes that the end is
  καὶ εἰς πᾶν ... πρᾶγμα (with γοητικόν or ἐναντίον), and quotes the clear text of Paris gr. 2316 after Nau: love, enmity, bonds and hostile matter.
- **François Nau**, *Patrologia Syriaca* I.2 (1907), prints the parallels. In Paris gr. 2419 the same words are hidden in Hebrew letters, and he proposed genitives there: "ἀγάπης κὲ ἐχθρᾶς?". He counted 37 signs in Paris suppl. gr. 1148 and did not read them.
- **Daniel Bourdeau** made the lead (12892). His sweep note of 27 December 2026 (`research/sweep_2026-12-27_unread_in_print/README.md`) sets the words of gr. 2316 against the number of signs. Using that text as the crib is his idea.

A. Alcock's English version (2017) has "love, enmity, bonds" from the clear copies.

What we did not find in print is the reading sign by sign and the values of the signs.

**Not opened:** CCAG VIII.1 (which describes Paris gr. 2419), IX, X, XI and XII; CCAG I was not searched. Marathakis, *The Magical Treatise of Solomon* (2011); Marathakis and Ayash, *Apotelesmata* (2020); Torijano (2002); Greenfield (1988).
Articles on this book by Cataldi Palau, Caballero Sánchez, Caudano, Farina, Baumgartner and Gysembergh. The other CCAG volumes, Gardthausen and Delatte were searched through scanned text, which often garbles Greek.
Google Books gave no answer. **DECODE was not queried.**

## Reading

> ἡ δ' αὐτὴ ὥρα ἐπιτελεῖ· ἐπί τε **ἀγάπης καὶ ἔχθρας καὶ {δεσμὰ}** καὶ εἰς πᾶν **ἐναντίον πρᾶμα**.

"The same hour is effective for **love and enmity and {bonds}**, and for every **hostile matter**." Bold = in cipher, braces = probable.

- Sure (6): ἀγάπης, καὶ, ἔχθρας, καὶ, ἐναντίον, πρᾶμα.
- Probable (1): δεσμὰ. The last sign has the shape of α, but a genitive (δεσμῶν) is expected after ἐπί, and the parallels have other forms of the word.
- πρᾶμα, without γ, is what is written. It is a usual popular spelling of πρᾶγμα.

It is one sign for one letter: 36 signs, 16 values. It is not the reversed alphabet that Boll read on f. 126v, and none of the scribe's tables on ff. 84v-85r (`verification/tables-84v-85r.txt`; parts of those tables are unclear).

**The scribe's glosses.** Over the second group he wrote ἐναντίον in clear; it fits its eight signs one by one. Over signs 5 to 10 of the first group he wrote μιχαιλ. That is a slip, as Boll thought: the signs give η σ κ α ι ε, from the end of ἀγάπης, καὶ and the start of ἔχθρας.

**Parallels** (seen on Gallica): gr. 2316, f. 325r, in clear, with accusatives; gr. 2419, f. 247v, in Hebrew letters; suppl. gr. 1148, f. 38v, with the same signs. CCAG VIII.3 (1912) already says that suppl. gr. 1148 was copied from the Berlin book, so it is no independent witness.

## Counts and limits

| | Reading | Best of 200 shuffled alphabets |
|---|---|---|
| The 6 values of the gloss ἐναντίον, carried to the first group: signs that fit, of the 10 they cover | 10 | 8 |
| Letter score of the whole text | -2.21 | -3.60 |

- **The test was not blind.** One model read the page. It knew the parallel and recognised the words while it copied the signs. The protocol (`verification/PREREG.md`) says so. The hashes fix only the signs and the key before the counts; they are local, with no outside time stamp.
- 36 signs with 16 values do not prove a key alone. The case rests on the parallels, the gloss and the sense.
- **Second copy.** Another AI agent, a Claude Opus model, copied the signs by shape without seeing our reading. It did see the scribe's gloss ἐναντίον on the page. It also has 23 and 13 signs. Of the pairs of places with the same sign, it has 47, the reading has 52, and 45 are in both; the best of 20,000 shuffles has 22 (`compare.py`).
  The comparison was thought of after both were known. The copy splits ε into three shapes, π, κ and ν into two each, and gives η and μ one shape.
- **No person has checked anything.**

The review of PR #4600 (AI agent, 28 Dec 2026) graded the text B. A person who reads late Greek is still wanted.

## Other places in the book

- f. 126v (reversed alphabet) and f. 44v (the usual Greek cipher) were recognised by Boll in 1908, and he read f. 126v. They are not our result.
- f. 140v, foot: a later hand, cut by the binder. Only the tops of about 18 letters are left. Not read.

## Transcription doubts

- fifth sign of the first group (MT) - read: η; checked: image, decode, transcription; used once, close to the sign for μ, and the second copy gives both one shape. Open as a shape.
- the three signs for ε (E3, E3~) - read: ε; checked: image, decode, transcription; the second copy sees three shapes. The one in δεσμὰ (sign 20) is the least like the others. ε is the value least supported by shape.
- last sign of the first group - read: α; checked: image, decode, transcription; both copies have α, against the grammar.
- signs for π, κ and ν - read: one shape each; checked: image, decode, transcription; the second copy sees two shapes for each, and is not sure that the π of ἀγάπης is one sign.
- the sign with a grave accent after the first group - read: the ordinary short form of καὶ, not cipher; checked: image, decode; so Boll's count of 23 holds.

## Remaining gaps

- δεσμὰ, the ending - blocker: too-short; the sign is α, the grammar wants another ending, and the signs occur nowhere else.
- γ, η, χ, θ, δ - blocker: too-short; used once each, fixed by the sense and the parallels.
- a reader's grade for the text - blocker: workable; a person who reads Greek, with ff. 73v and gr. 2316.

## Escalation

- [x] siblings: Paris suppl. gr. 1148, f. 38v, has the same signs and is a copy.
- [x] clear-pages: the scribe's glosses; Paris gr. 2316 and gr. 2419.
- [x] known-keys: the reversed alphabet and the tables of ff. 84v-85r do not fit.
- [ ] print: see "Not opened".
- [x] key-rebuild: `key.tsv`.
- [x] retry: second copy of the signs.

## Files

`verification/` holds the sign copy, the key, the tables and the protocol as they were fixed (`FREEZE.sha256`); they cover f. 137v too. `cipher.txt` and `key.tsv` have the same signs and values in a simpler layout. `controls.py` and `compare.py` run from this folder and print `controls_output.txt` and `compare_output.txt`. `second_copy.txt` is as the second agent wrote it and covers f. 137v too.

## Sources

- The manuscript: [viewer of the SBB](https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=PPN68424277X), PPN68424277X, scans 149, 150, 172 and 173. Free viewer, looked at page by page in a browser, by an AI agent, on 28 December 2026. Nothing was downloaded, and no image is in this folder.
- [Boll 1908](https://archive.org/details/cataloguscodicu00bassgoog), pp. 48-60, 177-178, 200. [Nau 1907](https://archive.org/details/gtu_32400002832867_2). [CCAG VIII.3](https://archive.org/details/CatalogusCodicumAstrologorumGraec8p3).
- BnF, Gallica: [grec 2316](https://gallica.bnf.fr/ark:/12148/btv1b10510183c), view 667; [grec 2419](https://gallica.bnf.fr/ark:/12148/btv1b10723580f), view 100; [suppl. grec 1148](https://gallica.bnf.fr/ark:/12148/btv1b110043760), view 40.
- Letter counts: Matthew, Luke and Acts in Greek, PerseusDL canonical-greekLit, tlg0031.
- [Alcock 2017](https://www.roger-pearse.com/weblog/wp-content/uploads/2017/12/Alcock-Apotelesmata-of-Apollonius-of-Tyana_2017.pdf), English after Nau.

## Credits

Lead and crib: Daniel Bourdeau. The sense and the parallels: Boll and Nau. Signs, values and reading sign by sign: Brice Dudout, with Claude agents.
