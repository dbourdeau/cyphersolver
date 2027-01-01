# To the Duke of Milan in the cipher of Stefano de Forlivio, probably from Avignon, 1459 or later (DECODE R5442)

Status: read: 99 of 125 cipher words (79.2%); every gap is blocked. Page: `docs/forlivio1459.html`.
Key state: recovered from ciphertext-only by the contributor, then confirmed by the key sheet of the time.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 142 (pencil 135), one leaf, cipher and clear Italian mixed. Until 31 Dec 2026 a part of catalogue 2405; it has its own key.
Contributed by Mikael Hammarlind, with Claude (issue #5599, CC BY 4.0). The files follow his comment of 31 Dec 2026, 09:27 UTC, which replaces the figures of the issue text
("read", 43 of 47, 95.9%). His Zenodo record 25826992 holds the older state.

## Writer, place, date

The leaf has no signature, no address and no year. What follows is inference by the contributor:
- The key was made for Stefano de Forlivio, apostolic protonotary, in May 1459, so he is probably the writer, and the letter is later. He is probably Stefano Nardini of Forli.
- The Florentine merchants "stanno qui in Avignone": so it was written at Avignon. "la S. V." is the Duke of Milan, Francesco Sforza.
- Francis II became duke of Brittany in December 1458. This fits 1459-60; from memory, not checked.
- "conte Iacomo" is probably Jacopo Piccinino. "The Kingdom" is Naples.
Checked here in one source: the entry on Nardini in the *Dizionario Biografico degli Italiani* (Treccani online). It has him as nuncio in France in 1452 and in Germany under Pius II. It does not mention Avignon at this time.

## The key

`key.tsv`: `value` is the value on the sheet, `value_ciphertext` the one found before the sheet was seen. The sheet: Cremona, Biblioteca Statale, ms. Albertoni 97, DECODE R2853, image P107, left
side: "Mediolani xv(?) maii MCCCCLVIIII. Zifra cum R.do d. Stefano de Forlivio apostolico protonotario". We did not see it.
- 47 signs for letters, nulls and *non*, 11 other name and word signs. 42 of the 47 agree with the sheet. `OR`, `i^z` and `o^m` have another value there; `OVO` and `X2` have no sure counterpart.
- The reading goes against the sheet 24 times in words: 12 words with *m* for `a^m` or `a_` (*l* on the sheet), three with *e* for `4` (*d*), two with *b* for `//` (*f*), and single cases.

## Checks

- `python docs/_replay.py forlivio1459`: every difference between key and reading is marked. `python replay.py` writes the decryption and `counts.json`.
- `python docs/_validate.py forlivio1459`: -2.436 a letter, best random key -3.358, best key fitted to shuffled signs -2.746: pass.
- Brice Dudout tried this key on ten other Sforza letters under existing sign names: no agreement. This is not an exclusion, since the names come from different readers.
- Not checked: no image of the letter or of the sheet was opened. The solver was not run here. That the key was fixed before the sheet was opened rests on the contributor's record.

## Transcription doubts

- `a^m`, `a_` (12 words) - read: m against the sheet's l; checked: image (by the contributor and in the check of his package, not here), decode; the shapes do not separate; unresolved
- `Y` (row 17, *fiorentini*) - read: i; checked: image (by the contributor, not here), decode, transcription (his second reader has 8 = i); overwritten
- `X2` (row 05), `OVO` (row 11) - read: b, f from the sense; checked: image (by the contributor, not here), decode; no sure counterpart on the sheet
- `p-` (row 05) - read: Veneti; checked: image (by the contributor, not here), decode; the letter above is lost in a hole
- `//` (rows 07, 15) - read: b; checked: image (by the contributor, not here), decode; he notes that the sheet has two straight strokes for b

## Remaining gaps

- `a^m` and `a_` read *m* in 12 words - blocker: illegible; the hand does not tell *l* and *m* apart: in *millia* the same shape is both
- 12 other corrected words, each on one sign or a missing letter - blocker: illegible; the shape on the image decides, and slips of the writer are possible
- *Veneti* in row 05 - blocker: illegible; hole in the paper
- *usurs* in row 20 - blocker: open-codes; the signs have values, the word has no sure sense

## Escalation

- [x] siblings: the key reads none of ten other letters of the series under the existing sign names (Dudout, issue #5599)
- [x] clear-pages: no decipherment on the leaf or in the DECODE record, by the contributor
- [x] known-keys: matched: Albertoni 97, DECODE R2853 P107 left
- [x] print: contributor: *Dispacci sforzeschi da Napoli* I, II, V, VII by keyword and Kendall and Ilardi, *Dispatches* II in full text, no hit; one web search here, no hit. Not searched: Kendall and Ilardi I (Avignon on pp. 58, 120, 210). *Dispacci sforzeschi* III (1460) is unpublished and IV covers 1461, by the contributor (PR #5931); not checked here
- [x] key-rebuild: not needed, the sheet is known
- [x] retry: the contributor went back to the marked signs after the review; 26 holes stay
