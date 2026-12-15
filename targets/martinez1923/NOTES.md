# An eight-day extension in a telegram from Chihuahua

**Decoded, not read.** General Eugenio Martínez to Álvaro Obregón, no. 2425, service no. 18, Chihuahua, 26–27 November 1923. Six of eleven cipher words are secure. Only *cuenta* is secure in the first run. The second gives *prórroga por ocho días más*. The figures leave the subject and beneficiary open.

[UNM 6705 pp. 16–18](https://econtent.unm.edu/digital/api/collection/fapecft/id/6705/download#page=16) · FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 786 (10), ff. 435–437.

[Spanish with damaged output](reading.md) · [English](translation.md) · [Transcription](transcription.txt) · [Literal output by line](decryption.tsv) · [Key](key.tsv) · [December witness](witness.tsv) · [Prior work](PRIOR_ART.md)

> … hoy diose ⟦cuenta [mongreso] [soliciued] [gwal] [unriquz]⟧ y mañana ⟦[concederbsele] prórroga por ocho días más⟧ …

Brackets preserve damaged output in Spanish. The corresponding words remain […] in English. Punctuation and accents are editorial. No impression gives a phrase about leave or a decision already made. *Congreso*, *solicitud*, *Gral.* and *Enríquez* all require repairs. Tomorrow’s action could be *conceder[á]sele* if 83 replaced the typed 84. The telegram does not establish that leave had already been granted.

## Key recovered from ciphertext-only

Prabal Gupta and impossiblebearclaw documented this family in earlier Mexican telegrams. Each band counts forward through A–Z, starting with Y at 01, U at 27, Q at 53 and W at 79. The conventional final cell is 00. Unused cells are inferred from the layout.

A search of the 456,976 standard settings on the first 34 groups alone selected YUQW. An earlier known-key screen had displayed both runs. The second run was outside the fit but visible, and there was no public freeze. On all 35 figures of the second run YUQW ranks **26th**. YUQZ wins. The only fourth-band group is the offending 84. All 25 substitutes for W score better with YUQ fixed. Masking that group makes YUQ first of 17,576 in a later diagnostic. Both runs together rank YUQW first. There is no separate clear copy against which to score November letters.

Under the standard layout, 99 shuffles permuted the runs separately. Each trial fitted the shuffled first run and predicted the shuffled second. None reached the actual second-run score of −2.45948 per group. The best shuffled prediction was −3.34296. Refitting on the second run itself gave −2.22805 against a best shuffled refit of −2.85698. These tests condition on the layout. They cannot resolve the five broken words.

## The fourth band in a different telegram

[UNM 6707 pp. 36–37](https://econtent.unm.edu/digital/api/collection/fapecft/id/6707/download#page=36) is a different wire in the reverse direction, 7 December 1923. The red draft has *complicación*, as does the related p. 39. The figures give *complicidad*. The [comparison](witness.tsv) preserves the draft. Excluding that entire word on both sides leaves **120/120** matching letters, 76, 36, 6 and 2 by band. In run 1, position 28 (91) is inside the variant. Position 32 (86) starts *del* and position 63 (91) is the second i of *iniciado*. Those last two positions fix W independently of the disputed word. This corroborates the key but cannot restore the November wording.

## Transcription doubts

- 95 and 11 19 27 82 (run 1) - read: 95 and the four groups as shown, checked: image, decode, transcription. All three impressions agree, including the following clear *y mañana*.
- 06-67 and 84 (run 2, groups 6–9) - read: 06 67 54 84, checked: image, decode, transcription. The ninth group gives b on every impression. No 99 occurs.
- Mark between 20 and 77 (run 2) - read: damaged separator, checked: image, decode, transcription. The three sheets repeat the same typing. The mark contributes no group.
- 14o9 (6707 p. 36, second line of figures) - read: 14 09, checked: image, decode, transcription. The crowded pair aligns with the red draft on p. 37.

## Remaining gaps

- Four damaged words after *cuenta* and the first word after *y mañana* - blocker: needs-physical-access. A separate draft or independently received copy of no. 2425 would be needed. The three impressions repeat all five defects.

## Escalation

- [x] siblings. Compared the December exchange with the same correspondent in 6707. It establishes W but supplies no November wording.
- [x] clear-pages. Collated all three impressions and searched the neighboring files. No matching office text surfaced.
- [x] known-keys. Earlier four-band tables, Clave Enrique, Gaxiola and Atoyac did not produce a coherent sentence.
- [x] print. Searched dated and fragment queries in Arriola, Plasencia de la Parra, the FAPECFT bulletin and book indexes. The original local office file and unindexed Chihuahua records remain unchecked.
- [x] key-rebuild. Ranked all standard settings on each run and both together. Tested the fourth band against the December draft.
- [x] retry. Rechecked the separators, 95 and 84 on every impression. Kept the literal errors and excluded each damaged word.

## Reproduction and sources

Run `python targets/martinez1923/replay.py`, `python docs/_replay.py martinez1923 --check` and `python docs/_validate.py martinez1923`. All 69 groups enter the last test. The validator returns `too short`. The December witness is checked separately. The generic replay matches even the five bracketed words because the Spanish shows the damaged letters verbatim.

For the exhaustive search and 99 refits, run `python targets/martinez1923/fit.py DIRECTORY --refit` with the UTF-8 texts of Mariano José de Larra, Project Gutenberg [67676](https://www.gutenberg.org/ebooks/67676) and [68444](https://www.gutenberg.org/ebooks/68444), named pg67676.txt and pg68444.txt. The script checks the four-gram digest.

UNM Libraries and partners digitized the papers. The [6705](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/6705) and [6707](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/6707) records name the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca as copyright holder and list CC BY-NC-ND 4.0 for the surrogates. No images are reproduced.

Craig Vander Galien directed the work. Google Gemini transcribed the figures, recovered YUQW and proposed a reading. OpenAI Codex reviewed the scans and key, corrected the clear passage and interpretation, compared the December draft and prepared the texts and replay. All model reviews were internal.
