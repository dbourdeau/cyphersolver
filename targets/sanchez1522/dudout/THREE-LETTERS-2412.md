# The last three letters copied again by sign form: R9638, R9643, R9655 (24 December 2026)

`ELEVEN-LETTERS-2412.md` left these three unconverted, because we held no image of them. The images were taken later the same day. The letters are now copied and read like the other eight, with `../sign_table_forms.tsv` and `../key_codes.tsv`. **No sign or code value was changed.**

**`fraction_read` stays at 0.904** (20,596 of 22,775). Two of the three are second copies of letters already counted. The third, R9638, was taken out of the count by the reading review of PR #2838, and we do not put it back ourselves.

## Results
| letter (1522) | count until now | new copy, old table | new copy, adopted table | the same without names | state |
|---|---|---|---|---|---|
| R9638, cipher letter of 11 October, ff. 107r-108r | 441 of 722, 61.1 % | 476 of 726, 65.6 % | 639 of 726, **88.0 %** | 629 of 710, 88.6 % | decoded, not read (unchanged) |
| R9643, 23 October, second copy of R9640 | 703 of 1,186, 59.3 % | 762 of 1,190, 64.0 % | 1,071 of 1,190, **90.0 %** | 1,040 of 1,151, 90.4 % | read in part, counted by R9640 |
| R9655, 13 November, same text as R9651's postscript | 91 of 146, 62.3 % | 99 of 149, 66.4 % | 131 of 149, **87.9 %** | 125 of 143, 87.4 % | read in part, counted by R9651 |

A word is sure if the key spells it exactly, with no code marked "?", no doubtful sign, and both blind readers giving the same word. No letter reaches 95 %.

## R9638 is left out of the count
The review of PR #2838 graded R9638 C: 61 % of its words were sure and the sense depended on the probable ones. The new figure is 88.0 %. The protocol, written before the copies, keeps the reviewer's state whatever the new figure, as was done for R9616. With R9638 counted, `fraction_read` would be 21,235 of 23,501, also 0.904. The maintainers decide.

## Duplicates
Each new decode was compared with the decode of every letter copied by form, and with the other two (`protocol/three-letters-2412/DOUBLONS.txt`). The bar, set before the copies, was 80 % of the letters aligned.
- **R9643 and R9640: 97.9 %.** One letter, counted once, by R9640. This was already on record.
- **R9655 and R9651's postscript: 95.2 %.** One text, counted once, by R9651. This was already on record.
- **R9638 has no duplicate among them** (highest 21.2 %, the level of unrelated letters here). It was not compared with the letters that have no copy by form.

## Check announced before the copies: same letter, other sign
The two copies of a text often write a letter with different signs. They are aligned on the sign labels alone; where one single sign faces a different single sign, does the table give the same letter?

| pair | places | same letter | pairs of signs |
|---|---|---|---|
| R9640 / R9643 | 199 | **198** | 16 |
| R9651 postscript / R9655 | 20 | **19** | 9 |

This shows that the signs are equivalent, not which letter they stand for. No word was made sure by its other copy.

## Method
As for the eight letters (`protocol/three-letters-2412/PROTOCOL.md`, in French, hashed before the copies): two AI agents copied every line by sign form, blind to the key, the repository, the earlier transcription and each other. They agree on 99.2 % (R9638), 99.3 % (R9643) and 99.7 % (R9655) of the signs. A third agent settled 57 places on the image, 31 of them still doubtful. The signs were hashed, then decoded by `../decode_forms.py`. Two blind readers divided the text into words; their readings were hashed before the count.

## Limits
- Copyists, arbiter and readers are AI agents of one model family. **No person has checked the signs.**
- The author of the protocol had seen the earlier counts, the clear passages and the beginnings of the older English translations. The agents had not.
- The hashes were not published beforehand, so they have no outside witness.
- The code values were not tested again.
- Line ends of R9638 f. 107v and R9643 f. 190v run into the binding; R9643 ff. 190r, 190v, 191r and R9655 are torn in places. These signs are lost or doubtful.
- One copyist of R9643 changed a doubtful `lal` to `lul` at 190v.03 after seeing `lul` elsewhere. The arbiter then read `lul` from the image.
- At R9638 108r.11 the arbiter saw `&` in a blot where both copyists had `A`. It is marked doubtful and counts as a gap.
- `docs/_check_reading.py` gives the new Spanish texts a clean share of 0.54 (R9643, "marginal"), 0.45 (R9638, "marginal") and 0.32 (R9655, "not a reading"). 13 to 16 % of each text is still a gap for that program.
- The English translations (`../R96xx_en.md`) were not redone. They follow the older readings.

## Files
`Rxxxx_forms_signs.txt`, `_forms_decode.txt`, `_forms_reading.txt` and `_forms_text_es.md`. The older files are unchanged. Copies, settled places, both readers' texts, counts, programs and hashes are in `protocol/three-letters-2412/`; local paths were taken out of the programs and of `CONSIGNE-ARBITRE.md`. Line numbers count the written lines, clear ones included.

Images: eight DECODE files, taken on 24 December 2026 at about 13:15 in Brice Dudout's browser with his DECODE account, by an AI agent at his request, one at a time. No image is in the folder.

## Credits
Key and drawn alphabet: S. Tomokiyo (2025). Code pairings first tried by minimumnz. Calendar: G. A. Bergenroth (1866). The cipher was already known; nothing here is a new cipher.

## Hashes (SHA-256) of the files of record
- `R9638_forms_reading.txt` `9c7ccb99f4249de8ba9d0ea7fef39533e50c494fefa5887d477ef03fee4077ae`
- `R9638_forms_signs.txt` `ad83228d87869f55bf8089fb2bed2159126f1cf256e0cf63d88d843cee19a1fb`
- `R9643_forms_reading.txt` `96a9957eeebbdb0c736bce94be2fcc237e981a1d79f4cd5caa72baee600b59f3`
- `R9643_forms_signs.txt` `bdf750d1cc4c992454cf9784b2bcb0adc0519a73ae7dbe3760d68b65f465663f`
- `R9655_forms_reading.txt` `6b595cb24e2f11417015094649b163906676da98bcf077d39c763185335c568e`
- `R9655_forms_signs.txt` `438ece0e2f0edb2957c145ed017cae6054a34320dbb5a1c9fba13de083a592de`
