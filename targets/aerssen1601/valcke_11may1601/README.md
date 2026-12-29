# d'Aerssen to Valcke, Paris, 11 May 1601 (catalogue 11924)

Partial reading, reported in issue #5184. This letter uses a different key from the letters to Oldenbarnevelt in the folder above, but one built the same way. The text comes from the print (J. Nouaillac, *Un envoyé hollandais à la cour de Henri IV*, 1908, pp. 107-110, https://archive.org/details/unenvoyhollanda00nouagoog). I have not seen the original (Nationaal Archief 1.11.01.01 inv. 58).

| Stretch | Result |
|---|---|
| p. 109, after "En sa charge" | read: *et les occasions* |
| p. 110, after "pour avoir pension" | read: *à Naples* |
| p. 108, long run after "Au Roy. Il" (40 signs) | 10 read (*pour se soulager de*), 14 doubtful (8 of them probably *si qu'il laisse*), 16 open |
| code 76 | open |

## Files

- `runs.tsv`: every number of the letter with its value (`?` = not sure, `.` = unread) and the translation Nouaillac prints. `key.tsv` is made from it by `scripts/check.py`.
- `results/`: outputs of the scripts.

| Script | What it does | Output |
|---|---|---|
| `check.py` | counts, key table | `check.txt` |
| `align_test.py` | lets a program cut the printed translations itself, then does the same with shuffled numbers | `align_test.txt` |
| `lm.py`, `table.py`, `beam.py` | letter model, value sets, letter-level search | `beam_P2_4.txt` |
| `control.py`, `last.py` | shuffled keys, letter model | `control_shuffled_key.txt`, `last.txt` |
| `wlm.py`, `wbeam.py`, `post.py` | word model, word-level search, share of each reading | `words_first18.txt`, `words_last13.txt` |
| `wcontrol.py` | shuffled keys, word model | `word_control_shuffled_key.txt` |
| `blind.py` | known-answer test on real sentences | `known_answer_test.txt` |
| `variants.py` | the last 13 signs under other assumptions | `variants_last13.txt` |

In the scripts, `P1a` is the first 18 signs of the long run after *a ce Roy* (including *il*), `S` is *pour se soulager de*, `P1b` the last 13 signs, `P2` *et les occasions*.

## Run

`check.py` and `align_test.py` need only Python 3. The others need a model made from period texts, which are not included. They are the archive.org plain texts of `lettresetngoci00choa` (Buzanval), `mmoiresetcorre04morn` to `mmoiresetcorre11morn` without 07 (Duplessis-Mornay), `recueildeslettre04henr` and `recueildeslettre05henr` (Henri IV), and d'Aerssen's letters from Nouaillac saved as `aerssen_valcke.txt`. `lettresdemonsieu00bong` is used only for the known-answer test; `lm.py` and `wlm.py` skip it. Put them in one folder as `<name>.txt`, then from `scripts/`:

```
python -X utf8 check.py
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

chikchikchak for the key and the readings, with the work done by an AI agent, Claude Code (Claude Opus 5.6); no person has checked it. J. Nouaillac for the text and the translations he printed; tox5tox5 (#3349) for showing that marks were lost in print; Feyseel Nur for the transcription of the Oldenbarnevelt letter that has the parallel *pour avoir pension a Naples*. Text CC BY 4.0, code MIT.
