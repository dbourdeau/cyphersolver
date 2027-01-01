# despuig1460: Lluís Despuig, master of Montesa, to Francesco Sforza on Genoa, probably 1460 (ASMi cart. 1598 no. 108, lower slip; DECODE R5582; catalogue 2639)

Status: read in part, open avenues · 169 of 186 cipher words (90.9 %) · letter key recovered from ciphertext-only, then confirmed by the period key sheet

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Despuig reminds the Duke that he had advised an agreement with the late King (Alfonso) on Genoa, so that a person chosen by both would govern there. It was not done. Now a change of the government of Genoa would be the best help for King Ferrante. The bishop of Elna will tell the rest.

## Source

- Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Cancelleria segreta, Chiavi e cifrari, cart. 1598, no. 108, **lower slip** (stamp 164): [DECODE R5582](https://de-crypt.org/decrypt-web/RecordsView/5582). The upper slip is another cipher: `targets/genova1458`. No image is copied here (DECODE login).
- Key sheet: Cremona, Biblioteca Statale, ms. Albertoni 97, [DECODE R2853](https://de-crypt.org/decrypt-web/RecordsView/2853), image P106, left page, "Zifra cum R.do d. Ludovico de ampuig magistro Montesie", Cremona, October 1459 (the day is hard to read, perhaps 13).
- The slip has no name, place or date. Writer and reader come from the heading of the key sheet and fit the text.

## Date

After October 1459. The reading speaks of the King "de eterna memoria" (Alfonso died on 27 June 1458), of Perino de Campofregoso as dead, and of help for King Ferrante. 1460 is the contributor's inference.
The review found a support for it: on 10 August 1460 Despuig wrote to Sforza from Barcelona that "monsenyor de Enne", the bishop of Elna, would inform him (printed by A. Maggi, [*Revista Borja* 6, 2017-2018](https://www.elsborja.cat/borja/wp-content/uploads/2019/03/Maggi_Revista_Borja_6.pdf), appendix; ASMi, Sforzesco, Potenze estere, Aragona e Spagna, 652, no. 99). The slip also ends by sending the Duke to the bishop of Elna. It may be an enclosure to a letter of that summer; this is not shown.

## Files

- `transcription.txt`: the contributor's sign list, tx_v4, exactly as frozen (SHA-256 e16abac7cfd709b5a70a8fe89a8dddd58a7fd30192f31d30aff6dc0b02831571). The comments are in Swedish: this version was checked on the image at 300-500 % with the reading known, and the list at the end gives each place changed since v3 with the reason.
- `key_sheet_montesa_1459.tsv`: the key sheet as the contributor copied it, exactly as frozen (SHA-256 d4befa522afdbec918073ca8a2acb5d4c8de18f3e05417cdf96acee77cf5661b). *varde* = value, *tecken* = signs, *nollor* = nulls.
- `key.tsv`: the same table, one sign a line, plus `T^i`. `decode.py`: applies it, writes `decryption.txt` and `validation.tsv`, checks the reading and counts.
- `reading.md`, `translation.md`.

## The cipher

735 signs without the nulls, 67 different. Most letters have two to four signs; many are one base sign with a raised a, e, i, o or u. One sign each for *che, non, per, come*, the King, His Majesty, Your Lordship, *Rex Ferdinandus* and *Janua*. Nulls stand at the start and at the end.

- **`F` (a ring on a stem) has two values on the sheet, i and l.** The contributor tells them apart by shape and lists the places: l in 8 places, i in 5 (`decode.py`).
- **`T^i` (T with one stroke, 10 places) is not on the sheet**, which has T with two strokes. Its value n comes from the first key.
- 724 signs have a value on the sheet; 714 of them (97.1 % of 735) are what the reading has. Ten are the clerk's slips, eight of them one column off in the table.

## How it was read

Mikael Hammarlind, with Claude (Anthropic): issues #2845 and #5002, 26 to 29 December 2026, CC BY 4.0. The letter values were found from the signs alone with a 5-gram model of fifteenth-century Italian and simulated annealing, then by hand, and frozen on 28 December. The key sheet was matched after that. Two limits, stated by the contributor:

- the sheet had been noticed on 24 December for its sign for Janua; a trial on row 1 gave no Italian;
- 48 signs of rows 6 and 7 had values from key copies in a report passed on before the freeze.

A second copy by ChatGPT, made without the text, agrees in 98.2 % of the base signs (contributor's figure). BenHammersley had claimed the slip on 20 December but could not open the image.

**Earlier readings:** none found (DECODE, this repository, one web search). Not seen: A. Maggi, "Lettere diplomatiche in italiano di Lluís Despuig" (2020), and L. Cerioni (1970).

## Checks

- `python targets/despuig1460/decode.py --check`: the reading follows the key at every unmarked place; 169 of 186 cipher words have no mark.
- The review (an AI agent, 29 December 2026) wrote its own decoder from the issue and got the same letters. It did not open the images.
- `docs/_validate.py`: reading -2.199 a letter; random keys -4.300 (z 9.2); a key fitted to the shuffled signs -2.864 at best; the solver on the real text from a random start -2.521. Pass.
- No person has checked the reading.

**Count.** 17 words have a mark and count as holes. In ten the clerk wrote one wrong sign, or F has the shape of the i, and the rest of the word comes from the key; in *auisando* one raised mark is undecided. If the rule for one-sign slips under a period key is applied to these 11 words, 180 of 186 (96.8 %) are read. The rule asks that the slip be seen on the image. The contributor saw them with the text known; nobody else has looked. So the strict count stands for now.

## Remaining gaps

- The ten words with one sign off, and i or l for `F` - blocker: workable; a second reader who does not know the text looks at these places on the DECODE image.
- The raised mark in *auisando* (row 15, sign 41), and *pota*, *porà* or *potrà* (row 12) - blocker: workable; the same check.
- `ha` for *che* (row 4), and the letters left out in *sua, questo, suplico, cio* - blocker: illegible; by the sign list nothing more is on the leaf.

## Open avenues

- Compare the slip with Despuig's letters of 1459-1461 in ASMi, Sforzesco, Potenze estere, Aragona e Spagna, 652: one of them may be its covering letter.
- Maggi 2020 may name or print it.
- Try this key on the unread records of cart. 1597 and 1598 (`targets/sforza1597`, `targets/sforza1598`).

## Escalation

- [x] siblings: the upper slip on the same image has another key (`targets/genova1458`); no other record with this key is known. The other records of cart. 1597 and 1598 were not tried with it.
- [n/a] clear-pages: only the opening *Ill.mo S.re* is in clear.
- [x] known-keys: the period key sheet is found and applied.
- [x] print: Maggi 2017-2018 looked at; Maggi 2020 and Cerioni 1970 not seen.
- [x] key-rebuild: letter key found from the signs alone before the sheet.
- [x] retry: the contributor looked again at 32 places on the image.

## Transcription doubts

- `x^?` (row 15, sign 41, in *auisando*) - read: d; checked: image (contributor), decode; the raised mark runs into a stroke from the row above
- `t` (row 12, sign 21, in *pota*) - read: r; checked: image (contributor), decode; a clear t; *pota* may stand for *porà* or *potrà*
- `F` (row 15, sign 1, in *largius*) - read: l; checked: image (contributor), decode; by its shape the i of the sheet
