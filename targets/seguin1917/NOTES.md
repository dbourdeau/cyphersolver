# seguin1917: Consul General G. M. Seguín, El Paso, to General F. Murguía, 8 November 1917, in a letter cipher of pairs

Status: read. 11 of 13 cipher words (84.6%).

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, part 4. Not a catalogue entry. The scans are linked, not copied.

The Mexican consul general at El Paso passes on a telegram of the vice-consul at Presidio, Texas. ([seguin1922](../seguin1922/NOTES.md) is another matter.)

| | Telegram | Signs | Cipher words | Sure | Restored or not read | Texts |
|---|---|---|---|---|---|---|
| 76_4-p353 | 8 November 1917, no. 6, G. M. Seguín, Consul General, El Paso, to Gen. F. Murguía, XI/481.5/76, part 4, PDF p. 353 | 81 | 13 | 11 | 2 | [reading](texts/76_4-p353_reading.md), [English](texts/76_4-p353_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_76_4.pdf#page=353) |

**76_4-p353.** 8 November 1917, no. 6, G. M. Seguín, Consul General, El Paso, to Gen. F. Murguía; XI/481.5/76, part 4, PDF p. 353. The vice-consul at Presidio, Texas, reports that the enemy went off to the north this morning, and that Colonel Figueroa will go out to fight them. No clear text is known: the contributor looked at the sheet and at p. 354, not at the rest of the volume. Open: mañana, norte.

A word is *sure* only when every sign gives its letter with the key. Spelling as sent.

## Key
One letter for one letter, sent in groups of five. Full list in [key.tsv](key.tsv).

| cipher | a | b | f | g | j | k | m | o | p | q | r | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | t | r | o | m | i | h | g | f | d | c | b | a | y | s | e | n | u | l |

The letters go in pairs: a-t, b-r, f-o, g-m and u-y are each seen both ways. The others (c-q, d-p, e-w, h-k, i-j, l-z, n-x, s-v) are seen one way only. [dieguez1919](../dieguez1919/NOTES.md) is of the same kind, with other pairs.

No other key file of this repository has the same table (compared by program).

## How it was found
tox5tox5 solved it from the cipher alone, by a hill climb on Spanish four-letter sequences. The program first gave *p* for cipher o (*pigueroa*); the pair f-o and the sense both ask for *f* (*Figueroa*).

## Test
- The best score of the climb was -4.30. Twenty-one shuffled copies of the same text, with the same search, gave -4.88 at best. These are the contributor’s figures; we did not repeat the test.
- The program was not told to look for pairs, and the key has them.

## Transcription doubts
- none: the contributor marked no sign as doubtful. The sheet was not opened here, so no sign was checked against the image.

The slips are marked as holes in the reading:

| Telegram | Word | The key gives |
|---|---|---|
| 76_4-p353 | *mañana* | canana |
| 76_4-p353 | *norte* | morte |

## Limits
- The signs, the readings and the English are tox5tox5’s, made with an AI model ([issue #6124](https://github.com/dbourdeau/cyphersolver/issues/6124)). Here the key was applied again by program and every word was counted again (`verification/words_6124.tsv`). A word is *sure* only when every sign gives its letter with the key; a clear text of the time does not fill a hole here. No person has checked these texts.
- The sheet was not opened here.
- Printed works were not searched.

## Remaining gaps
- mañana, norte (76_4-p353) - blocker: no-key-material; the signs as copied do not give the word

## Escalation
- [x] siblings - no other telegram in this key is known to us
- [x] clear-pages - the sheet and PDF p. 354 have no clear text (the contributor’s statement); the rest of the volume was not looked through
- [x] known-keys - compared by program with every key file under targets/: none is the same
- [ ] print - not searched
- [x] key-rebuild - every letter of the text has a value
- [ ] retry - the two words were not looked at again on the scan

## Prior work
No earlier reading of these sheets was found in this repository. The contributor did not find them in Bernardo Montalvo’s general index (Zenodo) either. DECODE, Cryptiana and printed works were not searched. We make no claim of a first reading.

## Credit
The telegram: tox5tox5, [issue #6124](https://github.com/dbourdeau/cyphersolver/issues/6124), with Claude (Anthropic): transcription, readings and translations. The key is tox5tox5’s too.
