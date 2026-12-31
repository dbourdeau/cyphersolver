# François d'Aerssen to Jacques Valcke, Paris, 11 May 1601 (catalogue 11924)

Status: read in part; key recovered based on adjacent plaintext. 121 of 153 cipher signs read (96 of them were already translated in print, 25 are new), 9 doubtful, 23 open.

## What it is

A letter of François d'Aerssen, agent of the States General in Paris, to Jacques Valcke. It is in clear French with 13 passages in cipher. An old translation in the margin or between the lines covers most of them. The editor, J. Nouaillac, had no key and left three stretches and the code 76 unread. This work rebuilds the key from the translated passages and reads two of the three stretches and part of the third (issue #5184).

## Sources

- Text and numbers: J. Nouaillac, *Un envoyé hollandais à la cour de Henri IV* (1908), pp. 107-110, https://archive.org/details/unenvoyhollanda00nouagoog . Read from the OCR and the page images.
- Original: Nationaal Archief 1.11.01.01 inv. 58. Not scanned online and not seen.

## Reading

`reading.md` has the whole letter as one text with an English translation. `words.tsv` lists every cipher word with its signs.

| Cipher words | Read | Doubtful | Open |
|---|---|---|---|
| in the old translation | 40 | - | - |
| new | 9 | 4 | - |
| no reading | - | - | 3 places |

A code for several words (*le Roy*, *ceux de la Religion*) counts as one. How many words the three open places hold is not known: 17 signs, 5 signs, and the single code 76. In `runs.tsv` 6 of the 17 signs have a guessed value; they do not make words, so the whole place is marked open.

- **Read:** *et les occasions* (p. 109), *à Naples* (p. 110), *pour se soulager de* (p. 108). The third is less sure than the other two.
- **Doubtful:** *si qu'il laisse* (p. 108), and *ce* in "à ce Roy": the sign has the value *se*, and the old translation has "Au Roy".
- The old translation has three words for which the print has no sign: *le* in "tout le conseil le suporte", *d'affaires*, and an *à* after "En sa charge". The first two are in braces in `reading.md`. The *à* leaves a small doubt on *et les occasions*, which stands there instead.
- *Suporte* and *que* ("n'a d'affaires que") come from the old translation; the values of their signs are not sure.

## System and key

A syllable key: single letters, consonant + vowel, and a few names. `key.tsv` is made from `runs.tsv` by `scripts/check.py`. Of the 49 numbers in the translated runs, 35 have one value and 14 more than one. Marks on the numbers, lost in print, probably told these apart (tox5tox5, #3349).

## Checks

- **Alignment:** a program cut the old translations by itself, without the key. 37 of 78 signs keep their value in different places; the best of 200 shuffled orders reached 24.
- ***à Naples*:** four of the five values come from other passages. The same day d'Aerssen wrote to Oldenbarnevelt "pour avoir pension a Naples" (`targets/aerssen1601`, passage M11u). The signs alone are too few to prove it.
- ***et les occasions*:** eight of the ten values come from the translated runs. None of 2,000 shuffled keys gave as good a text.
- ***pour se soulager de*:** eight of the ten signs have values from the translated runs. 27 of 2,000 shuffled keys scored as well.
- ***si qu'il laisse*:** 2 of 108 shuffled keys scored as well. In the known-answer test for this half 130 of 163 words came out right.

## Remaining gaps

- 17 signs on p. 108, `23 6 28 10 35 41 28 24 37 p 37 29 ff 22 h 1 27`: blocker needs-physical-access. The original is not scanned, and the print lost the marks. Five of these signs (6, 41, ff, 22, h) occur nowhere else in the letter.
- 5 signs on p. 108, `51 36 16 60 1`: blocker needs-physical-access, for the same reason.
- Code 76 on p. 109: blocker no-key-material. It occurs once and has no translation.
- The doubtful words *si qu'il laisse* and *ce*: blocker needs-physical-access.

## Escalation

- siblings: none in print. Nouaillac says (p. 3) that this is the only letter of his edition with cipher. Whether inv. 58 holds others is not known.
- clear-pages: done. The old translations are all used, and so is the letter to Oldenbarnevelt of the same day.
- known-keys: done. The keys in `targets/aerssen1601`, `targets/aerssen1598` and `targets/aerssens1607` do not fit: 3 of 41, 2 of 44 and 1 of 29 shared numbers have the same value, no more than by chance.
- print: done. Nouaillac 1908 is the only edition found.
- key-rebuild: done as far as the print allows.
- next step: a photograph of the original, Nationaal Archief 1.11.01.01 inv. 58, letter of 11 May 1601.

## Files

- `runs.tsv`: every number with its value (`?` = not sure, `.` = unread) and the translation Nouaillac prints. `key.tsv`: the key.
- `words.tsv`, `decode.txt`, `reading.md`: the words, the plain output of the key, and the text with translation.
- `results/`: outputs of the scripts.

| Script | What it does | Output |
|---|---|---|
| `check.py` | counts, key table | `check.txt` |
| `words.py` | checks the words against the numbers and `reading.md`, writes `decode.txt`, counts read, doubtful and open words | `words.txt` |
| `align_test.py` | lets a program cut the printed translations itself, then does the same with shuffled numbers | `align_test.txt` |
| `lm.py`, `table.py`, `beam.py` | letter model, value sets, letter-level search | `beam_P2_4.txt` |
| `control.py`, `last.py` | shuffled keys, letter model | `control_shuffled_key.txt`, `last.txt` |
| `wlm.py`, `wbeam.py`, `post.py` | word model, word-level search, share of each reading | `words_first18.txt`, `words_last13.txt` |
| `wcontrol.py` | shuffled keys, word model | `word_control_shuffled_key.txt` |
| `blind.py` | known-answer test on real sentences | `known_answer_test.txt` |
| `variants.py` | the last 13 signs under other assumptions | `variants_last13.txt` |

In the scripts, `P1a` is the first 18 signs of the long run after *a ce Roy* (including *il*), `S` is *pour se soulager de*, `P1b` the last 13 signs, `P2` *et les occasions*.

## Commands

`check.py`, `words.py` and `align_test.py` need only Python 3. The others need a model made from period texts, which are not included. They are the archive.org plain texts of `lettresetngoci00choa` (Buzanval), `mmoiresetcorre04morn` to `mmoiresetcorre11morn` without 07 (Duplessis-Mornay), `recueildeslettre04henr` and `recueildeslettre05henr` (Henri IV), and d'Aerssen's letters from Nouaillac saved as `aerssen_valcke.txt`. `lettresdemonsieu00bong` is used only for the known-answer test; `lm.py` and `wlm.py` skip it. Put them in one folder as `<name>.txt`, then from `scripts/`:

```
python -X utf8 check.py
python -X utf8 words.py
python -X utf8 align_test.py 200
python -X utf8 lm.py CORPUS lm.pkl
python -X utf8 wlm.py CORPUS wlm.pkl
python -X utf8 beam.py lm.pkl P2 4000
python -X utf8 control.py lm.pkl 2000
python -X utf8 last.py lm.pkl
python -X utf8 post.py wlm.pkl P1a 5000 2.5 1
python -X utf8 post.py wlm.pkl P1b 5000 2.5 1
python -X utf8 variants.py wlm.pkl charge 2500
python -X utf8 wcontrol.py wlm.pkl P1b 250 2.5 400 11
python -X utf8 blind.py wlm.pkl CORPUS/lettresdemonsieu00bong.txt P1b 400 2.5 65 5
```

`wcontrol.py` and `blind.py` stop after a set time, so the number of trials depends on the computer. The files in `results/` join several runs: seeds 1-2 and 11-18 for `wcontrol.py`, 1-8 for `blind.py`.

## Limits

- `table.py` holds the values of the translated runs plus some I added while working (for example 44 = qui, 36 = ce, 51 = ie, 60 = a). The shuffled keys get the same sets.
- In the known-answer test 130 of 163 words came out right for the last 13 signs, but only 63 of 135 for the first 18. So the best line in `words_first18.txt` is not a reading. The test sentences have no code words for names, so the real letter is probably harder.
- *Pour se soucier de* comes close to *pour se soulager de* in the word search, but needs two values that no translated run shows; see the issue.

## Credit

chikchikchak for the key and the readings; J. Nouaillac for the text and the translations he printed; tox5tox5 (#3349) for showing that marks were lost in print; Feyseel Nur for the transcription of the Oldenbarnevelt letter.

Work of 29 and 30 December 2026 by an AI agent, Claude Code (Claude Opus 5.6), for chikchikchak. No person has checked it. Text CC BY 4.0, code MIT.
