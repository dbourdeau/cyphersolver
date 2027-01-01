# Foreign currency during the Tijuana races

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part, 191 secure words in an estimated 250.** General Abelardo L. Rodríguez, governor of the Northern District, asks President Álvaro Obregón to allow foreign currency to circulate during the races. Visitors change money twice within hours. Rodríguez says local trade and public revenue depend on tourism. The text names the United States of North America. The denomination is inferred.

[UNM 6701 pp. 36–38](https://econtent.unm.edu/digital/api/collection/fapecft/id/6701/download#page=36) · Tijuana no. 12 · 20–21 November 1923 · FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 786 (6), ff. 282–284, stamps 385–387.

[Spanish](reading.md) · [English](translation.md) · [Transcription](transcription.txt) · [Literal output by line](decryption.tsv) · [Word positions](words.tsv) · [Table](key.tsv) · [Prior work](PRIOR_ART.md)

## The earlier attempt

Daniel Bourdeau with Codex [flagged the three sheets, trial writing and follow-up](https://github.com/dbourdeau/cyphersolver/blob/b07093da44/research/sweep_2026-12-12_obregon_november/README.md). The unidentified pencil hand on p. 36 reaches *actividad*. Ticks continue beside later lines. I found no continuing interlinear decipherment.

The heading dates the telegram to the 21st. The note on p. 38 says *del día 20*. In [the exchange on pp. 39–41](https://econtent.unm.edu/digital/api/collection/fapecft/id/6701/download#page=39), Rodríguez identifies the key given to Lucas **B.** Rodríguez. On 24 November L. G. Zepeda calls the message “mal cifrado” and asks for correction. Page 41 reports an answer in clear. It gives no text and does not establish what was resent. Neither the cause of the errors nor permanent abandonment is known.

## Key recovered from ciphertext-only

An initial substitution fit used the 385 letters on p. 36, lines 4–10. The 160 letters under the pencil writing and all 868 letters on pp. 37–38 were excluded. The split follows the lines of type. An early description understated the latter count by 30. The search used 25 simulated annealing starts of 12,000 steps each followed by improving pair swaps. Its 23 observed values appear under `initial_fit`. The fit had V→z twice and Y→g once in training.

Of those 23 values, 21 agree with a reciprocal substitution. Reversing G→v and J→y suggests V→g and Y→j. Reversing Z→n, K→s and W→u fills N, S and U. This **inferred completion** gives the following pairs.

    AP BF CO DH EX GV IL JY KS MT NZ QR UW

N gives *fronterizas* and *razones*. S never occurs. Both instances of U give w inside damaged words. The missing directions have unequal support. The table is a reconstruction, with no surviving key sheet located.

Using the original fit gives 175 secure words overall and 117 of 162 estimated slots wholly on pp. 37–38. The completed pairs give 191 and 131 respectively. Both words crossing the original section boundaries need repairs. On the last two pages the initial fit scores −2.26018 per letter under the Larra model. The best of five shuffled refits scores −3.59664. The later completion scores −2.18899. Only the initial map was fixed locally before the recorded evaluation. There was no public freeze. These are retrospective diagnostics and the five shuffles give little tail precision.

## Reading and count

The Spanish keeps the telegraphic syntax. Capitalization, accents, punctuation and word division are editorial. ⟦ ⟧ enclose cipher text. Brackets mark conjectures, including every letter supplied or changed, and […] marks an unread word. *Touristas* and *tourismo* are literal. The English brackets follow the same uncertainties. The sense of *económicamente* is tentative.

The [ledger](words.tsv) indexes every cipher letter from one, including the pencil lines. Five damaged stretches each cost two slots (*de turistas*, *gastan en*, *de hipódromo*, *otras partes*, *muy respetuosamente*). Both words in *pasar [es a] circular* cost holes. The stray *grair* before *grandes ingresos* costs another. The generic replay aligns at the ledger boundaries so that a gap cannot move into an adjacent sound word. It counts some marked words as exact where letters coincide. The strict count excludes all 59 uncertain slots, including those coincidences.

## Transcription doubts

- QZKAZ MWOKH TZXML (p. 36, opening) - read: as typed, checked: image, decode. The pencil attempt also yields damaged text here. No clear opening was imposed on the key.
- XZMQH / ZKHOO HHLXQ (p. 36, lines 3–4) - read: as printed, checked: image, decode. The damaged word continues past the end of the annotated lines.
- PALCZ / PIRWX (pp. 36–37) - read: as printed, checked: image, decode. The join gives *napional* across the page, charged as a repair.
- PUJKP and WCUXK (p. 37, line 5 group 10 and line 11 group 11) - read: U both times, checked: image, decode. Enlargements show U. Neither has been changed to Q.
- XQPKD LACHQ CTC (p. 38, end) - read: CTC, checked: image, decode. The short last group completes *hipódromo* before the clear signature.

## Remaining gaps

- All 59 estimated holes, located by the rows with firm = 0 in [words.tsv](words.tsv) - blocker: needs-physical-access. The impressions give neither an alternative wording nor a way to assign the slips to a particular hand. A separate office copy or the Tijuana draft would be needed.
- The reciprocal completion, especially S and U - blocker: no-key-material. The correspondence names the key holder but no original sheet or further text demonstrably in this table was located.

## Escalation

- [x] siblings. Checked the adjoining November files, the exchanges following no. 12 and the other telegrams in 6701. The Pani material uses another alphabet.
- [x] clear-pages. Checked the interlinear writing, the answer reported on p. 41 and searched the surrounding corpus for the opening and phrases about exchange. No complete parallel surfaced.
- [x] known-keys. The November Serrano table for 6699 differs already at Q. No catalogue table tied to the key given to Lucas B. Rodríguez surfaced.
- [x] print. Checked Arriola, Plasencia de la Parra, selected issues of the FAPECFT bulletin and indexed books. Unindexed office papers remain inaccessible in those sources.
- [x] key-rebuild. Compared the initial unrestricted map against the reciprocal completion, retaining both columns for inspection.
- [x] retry. Rechecked both page breaks and the rare signs against the images. Counted the unresolved spans in full.

## Reproduction and sources

Run `python targets/tijuana1923/replay.py`, `python docs/_replay.py tijuana1923 --check` and `python docs/_validate.py tijuana1923`. The validator uses all 1,413 letters with the completed table. To repeat the original fit and the five diagnostic refits, run `python targets/tijuana1923/fit.py DIRECTORY --refit` with the UTF-8 text files of Mariano José de Larra, Project Gutenberg [67676](https://www.gutenberg.org/ebooks/67676) and [68444](https://www.gutenberg.org/ebooks/68444), named pg67676.txt and pg68444.txt in DIRECTORY. The program checks the four-gram digest.

[UNM record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/6701). The Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca holds the copyright. UNM Libraries and partners digitized the papers. UNM lists CC BY-NC-ND 4.0 for the surrogates. The scans are linked only. PDF SHA-256 `a7399247540cf7c1064e297ac62129dc2245710db971e3355d78b202fe6efbe6`.

Craig Vander Galien directed the work. Google Gemini transcribed the telegram, recovered the initial key and proposed the reading. OpenAI Codex checked the images, key, tests, word divisions and prior work and prepared the text, translation and replay. All model reviews were internal.
