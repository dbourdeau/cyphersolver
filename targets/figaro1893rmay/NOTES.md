# R. and May in Le Figaro, 11–15 May 1893

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Five numbered notices in the personal column of *Le Figaro* are written in F.-J. Sittler's *Dictionnaire abréviatif chiffré*, a printed telegraph code of 100 alphabetical tables with 100 rows each. The correspondents numbered the first table **26**. R. writes to May on 11–14 May. On 15 May M. answers in English and French: **"Dearest friend, votre correspondance de ce matin gave me much pleasure."** All 160 code groups land on printed entries. 137 of the 144 printed cipher words read as sense, and seven are kept as doubtful.

| Source gallica.bnf.fr / Bibliothèque nationale de France | Print and reading |
| --- | --- |
| [11 May, 6000](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18930511) · [Müller crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930511-R.jpg) | [Print](6000_transcription.txt) · [Key output](6000_decryption.txt) · [French](6000_reading.txt) · [English](6000_english.txt) |
| [12 May, 6001](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18930512) · [Müller crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930512-R.jpg) | [Print](6001_transcription.txt) · [Key output](6001_decryption.txt) · [French](6001_reading.txt) · [English](6001_english.txt) |
| [13 May, 6002](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18930513) · [Müller crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930513-R.jpg) | [Print](6002_transcription.txt) · [Key output](6002_decryption.txt) · [French](6002_reading.txt) · [English](6002_english.txt) |
| [14 May, 6003](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18930514) · [Müller crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930514-R.jpg) | [Print](6003_transcription.txt) · [Key output](6003_decryption.txt) · [French](6003_reading.txt) · [English](6003_english.txt) |
| [15 May, 6004](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18930515) · [Müller crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930515-R1.jpg) | [Print](6004_transcription.txt) · [Key output](6004_decryption.txt) · [French](6004_reading.txt) · [English](6004_english.txt) |

## The code and its setting

**Codebook.** F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4th edition, Paris 1879 ([Google Books lFZ9RQuvWCMC](https://books.google.com/books?id=lFZ9RQuvWCMC)). Words, phrases, syllables and letters run in one alphabetical order across 100 tables. Rows 00–49 are on the left of each table and 50–99 on the right. Sittler's instructions, bound in the same volume, tell correspondents to number the tables from 00 to 99 in any agreed way and to agree how the two page figures and the two row figures are mixed. For page 82, row 64 he prints four forms in this order: **8264, 6482, 8624, 6824**. The rows give an infinitive, which is read in the present unless a tense is marked. Where a row offers two related forms (*Cher, chèrement*), the sense chooses.

**Setting recovered here.**

- Page numbering: the first table (A *lettre*) is 26, the next 27, and so on round to 25. Page *PP* is table (*PP* − 26) mod 100, counted from 0.
- Digit order: 6002 is headed **4** and 6003–6004 are headed **1**. Read as Sittler's fourth form (6824), a printed group *abcd* gives page *bc* and row *ad*. Read as his first form, *abcd* is page *ab*, row *cd*. 6000 and 6001 carry no heading. They share groups with 6002, and only form 4 reads them.
- [key.tsv](key.tsv) gives, for every code used, the page, row, table number, the handwritten label in the 1879 copy (its owner numbered from 20), the printed entry, and the form the reading uses. The 13th edition (Paris 1893, [Google Books LDaaXzF-ce8C](https://books.google.com/books?id=LDaaXzF-ce8C&pg=PP5)) prints the same entry at the 16 rows compared (table *n* is page PA*n* in its viewer, e.g. [table 9](https://books.google.com/books?id=LDaaXzF-ce8C&pg=PA9) row 33 *Baisser*).

**What fixes the setting.**

1. **The repeated address.** On 12 May (form 4) R. opens `7796 0845 0422`. On 14 May (form 1) he opens `7976 8405 4202`. Under the two forms these are the same three codes, *Mai | de mon | cœur*.
2. **The headings.** The method numbers printed in 6002–6004 are Sittler's own numbering of his example forms.
3. **Spelled words.** Runs printed without separators decode to syllable and letter rows that spell words: *De+A+R+Est* DEAREST, *Fri+En+D* FRIEND, *Ga+Ve* GAVE, *Mu+Ch* MUCH, *Ple+A+Sur*+e PLEASURE (6004), *O+L+D* OLD, *Pa+L* PAL (6003), *Ki+S+S* KISS (6002).
4. **The offset control.** An OCR pass over all 100 tables flags 170 of 9,985 rows as *(syll.)* or *(lettre)*. Of the 23 groups in the spelled runs of 6003 and 6004 (the three groups of *KISS* in 6002 were left out of the count), 18 land on flagged rows with the first table numbered 26. OCR missed *Fri*, and *Est, En, A* and *Sur* are ordinary words used as syllables. Across the other 99 numberings the mean is 0.37 and the maximum 5.
5. **Clear endings agree with the entries.** *m'*+*écrire*, *m'*+*embrasser*, *paraître*+*ont* (*paraîtront*), *son*+T (*sont*), *penser*+z (*pensez*).

## The reading

Double brackets mark the code. Brackets mark letters or words the reading supplies, and `[?…]` marks a doubtful word, which is counted as a hole. One span in the reading corresponds to one printed cipher word, so a run that spells one word is one span.

- **6000, 11 May (R. to May).** *Chère, je vous aime de tout mon cœur parce que vous êtes jolie et intelligente, mais surtout parce que [?vous êtes]… douce et bonne… Gardez-moi toujours votre amitié.*
- **6001, 12 May.** *Petite Mai de mon cœur ! Avez-vous pu comprendre ? Je viendrai vous embrasser à deux heures.*
- **6002, 13 May.** *Chère petite Mai ! Je vous souhaite le bonjour avec un embrassement du cœur ! Avez-vous bien reposé la nuit dernière ? Pensez à la photographie si jolie [?Vive l'Empereur] je vous [?ai] demandée et que je suis si heureux d'avoir ! Mille kiss.*
- **6003, 14 May.** *Mai de mon cœur ! [?Dir] old pal ! Vous recevrez ou avez dû recevoir ce matin plusieurs photographies que [?Camu] [?m'a] apportées hier soir ! Elles sont presque aussi jolies* that *le modèle ! [?Vive l'Empereur] ! Sur le papier inclus, vous pourrez m'écrire quelques nombres qui paraîtront dans le Figaro demain matin si vous mettez à la poste après midi ! Je vous embrasse à grands bras.*
- **6004, 15 May (M. to R.).** *Dearest friend, votre correspondance de ce matin gave me much pleasure. Je reçois à l'instant les photographies ! Merci ! J'espère que vous viendrez m'embrasser demain et en attendant ce plaisir je vous envoie mille [baisers] !*

The notices tell one story over five days. R. writes a love note, then an appointment at two o'clock, then thanks for a photograph. Next he explains how May can answer in the paper with numbers. On the following day M. answers in the code.

**Measures.** [replay.py](replay.py) counts 144 printed cipher words, 7 of them holes: 137/144 = 0.951. By notice: 6000 23/24, 6001 13/13, 6002 30/32, 6003 44/48, 6004 27/27. 6002 and 6003 fall under the 95% bar, so the target is classed *read in part*. `python docs/_replay.py figaro1893rmay --check` reproduces every reading from the key with every difference marked. 112 of 144 words are exact and 32 marked. The marked words are endings and agreement that Sittler leaves to the reader, plus the doubtful words.

**Statistical validation.** `docs/_validate.py` (fr-modern, 160 tokens, 119 types, 1.34 tokens per type) gives **underdetermined**. A code of words and phrases with almost no repeated types gives the letter model nothing to separate from a fitted key. The evidence for the setting is the list above.

## How the work went

- The transcription was made from Müller's crops before any lookup. A second pass at 6–8× enlargement compared the doubtful figures with Eppie's independent pass.
- A Gemini 4 lane found that abcd → bcad maps 6000–6002 onto the frame of 6003–6004. It gave 16 exact repeats against 0.44 expected, and the next best of 480,000 transforms gave 6. That lane matched the headings 4 and 1 to Sittler's forms, excluded Brunswik 1869 and seven other codebooks, and proposed the first table 26 from `2600` and `2601` (*A* lettre, *A*) inside a spelled run.
- The 1879 edition was then retrieved from Google Books through Craig Vander Galien's browser.
- A Codex lane froze six anchors before reading the rest. Five fit: *m'5594, m'5704, 8972ont, 1357T* and the run *938126011584e*. **`3433s` failed the preregistered rule.** It gives *Baisser*, and reading *baisers* needs one s fewer. The 1879 tables have no *Baiser*: the B rows run *Bai, Baie, Bail, Bailleur, Bailleur de fonds, Baillonner, Baigner, Baïonnette, Baisser*. So *Baisser*+s is the nearest word the writer could take, and the reading marks *[baisers]* as a change. The freeze was local, with no public timestamp.
- A Claude review reread the clippings and all 119 table cells on the page images. It ran the offset control above and found the `0501` in 6000.

## Transcription doubts

- 0501 (6000, line 4, first group) - read: 0501; checked: image, decode, transcription; at 6× the second figure has the flat flag of the 5 in 5548, not the round head of the 6 in 0601 on line 2. Eppie reads 0501; Navarro Leiva and aureleindicia read 0601. 0501 gives *Dénigrer* (table 25, row 01), which is out of place. 0601 gives *vous être*, which repeats "parce que vous êtes" two words earlier. The reading uses *vous êtes* and counts the word as a hole: a group that is a whole word does not qualify for the one-figure rule.
- 8895 (6000, lines 2 and 3) - read: 8895 twice; checked: image, decode, transcription; both upper loops are closed at 6×. Eppie and aureleindicia read 8395 in one or both places. 8395 would give *A ceux*. 8895 gives *Parce que* both times.
- 8405 (6003, line 1) - read: 8405; checked: image, decode, transcription; an ink speck covers the second figure. 6001 prints the same address under form 4 (0845 → 8405).
- 7955 (6003, line 4) - read: 7955; checked: image, decode, transcription; the second figure is blotted. 9 gives *Ma*, read *m'a*. 2 would give *Indien*. Both Eppie and this reading have 7?955. The word stays doubtful.
- 3279 (6003, line 5) - read: 3279; checked: image, decode, transcription; the first figure is an open-sided 3 at 6×. Eppie has 8?279. 3279 gives *Aussi* in "presque aussi jolies".
- 6333 (6002, line 2) - read: 6333; checked: image, decode, transcription; the last figure is a 3 with a heavy foot. It gives *Avez-vous* (3363), after *Avoir-vous* on 12 May.
- 6358 (6003, line 7) - read: 6358; checked: image, decode, transcription; the last figure is 8. It gives *Figaro (le journal le)*.
- 655257514787 (6004, line 1) - read: twelve figures; checked: image, decode, transcription; Eppie's pass has an extra 9. The run gives FRIEND.
- 938126 / 011584e (6004, lines 2–3) - read: one run broken over the line, 9381 2601 1584 + e; checked: image, decode; 2601 and 1584 also stand alone on 14 May.
- 1357T, 6917z, 8972ont, m'5594, m'5704, 3433s, that - read: clear letters printed beside the code; checked: image, decode; each one agrees with the entry it follows.

## Remaining gaps

- 6000 group 16, printed 0501 - blocker: illegible. The crop shows 5 where the repeated phrase wants 6. A sharper scan of the 11 May issue could show whether the type is a damaged 6.
- 2401 *Vive l'Empereur* in 6002 and 6003, and *J'ai* in 6002 - blocker: too-short. The entries are certain. Two uses, each right after *joli*, do not settle whether 2401 is a private exclamation or a slip for *que* (0124, the same figures).
- DIR, CAMU and *Ma* (*m'a*) in 6003 - blocker: too-short. The spellings are mechanical. DIR as *Dear*, CAMU as a name and *Ma* as *m'a* are not confirmed by any other notice.

## Escalation

- [x] siblings: All five R. and M. notices were read together. The other May 1893 notices in Müller's index carry other signatures (Nic, MM, Chav). Chav uses a different system (figaro1893chav).
- [x] clear-pages: The clear headings, signatures, *that* and the printed endings were checked against the entries.
- [x] known-keys: The 1879 4th and 1893 13th editions were compared at 16 rows, with no displacement. The 1889 edition used by aureleindicia was not consulted.
- [x] print: The dated notices, solution lists and literature in PRIOR_ART.md were checked. No printed solution was found.
- [x] key-rebuild: All 100 first-table numbers were tested in the offset control. Both digit forms were checked against the headings.
- [x] retry: The doubtful figures were reread at 6× against Eppie's independent pass, and the crop was rechecked for 0501. Gallica's full-issue page images were not fetched (earlier requests got HTTP 403).

## Reproduce

    python targets/figaro1893rmay/replay.py           # decryptions, counts, validation pairs, SHA-256
    python docs/_replay.py figaro1893rmay --check     # key output against the readings
    python docs/_validate.py figaro1893rmay           # statistical validation (underdetermined)

The Sittler page images are not committed. They are public on Google Books under the two ids above.

## Credit and AI disclosure

Didier Müller cropped and indexed the notices, and his site reproduces Sittler's instructions. Daniel Navarro Leiva, Eppie (Andrew Epstein) and aureleindicia published comparison transcriptions. aureleindicia was the first to test Sittler 1879 and 1889 against these notices, on 26 November 2026, and left the key open. Craig Vander Galien directed the work; the 1879 dictionary was retrieved from Google Books through his browser. Google Gemini 4 found the digit permutation, matched the headings to Sittler's forms and proposed the first table 26. OpenAI GPT-6.3 Astra froze the anchors and read all five notices. Claude Opus 5.5 reread the clippings and every table cell, found the 0501, ran the offset control and prepared this folder. These model reviews are internal reviews, not independent verification. All image checks were made by models. Responsibility for the reading rests with Craig Vander Galien.
