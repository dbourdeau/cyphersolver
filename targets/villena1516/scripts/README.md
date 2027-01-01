# Scripts of villena1516

Python 3.11 with numpy and numba. `../decode.py` needs neither. The two language-model services need a GPU and are only needed to repeat the ranking of the rare words; their results are here as tables.

## Tests on the finished work (a few seconds)

| script | data | what it shows |
|---|---|---|
| `marks.py` | `../reading.txt`, `../key.json`, `../forms.tsv` | The count: 4333 of 4675 cipher words, the 342 holes by kind, and the share if other words were holes too. |
| `copies.py` | `../transcription.txt`, `../key.json` | The two copies of 2R.26 - 3L.29 agree in 844 signs, 95.0 % of the first and 97.9 % of the second. `copies.py list` prints the 30 places that differ. |
| `rule_test.py` | `values_before_rule.tsv`, `probable_before_rule.tsv`, `../key.json` | The first letter of a cover tells the first letter of the plain word. 162 of the 207 values fixed before this was noticed have the commonest initial of their class, against 47 ± 3 at random. Of 97 values that were only probable then, and had no part in the table, 54 fit it, against 7 ± 3. |
| `blind_test.py` | `blind_test.tsv` | 474 places hidden from two language models that were not told the cover, the order of the list or the value. |
| | `joint_test.tsv` | 85 weak covers tested on all their places together. For 65 of them the value of the key comes first. The covers kept against the models are explained in [NOTES.md](../NOTES.md). |

## The solver (about a minute on six cores)

A code of whole words cannot be solved with the letter models of `lang/`, so a model of word trigrams is built from printed letters and chronicles of about 1450-1560.

```
set CORPUS_DIR to a folder outside the repository (about 1 GB)
python get_corpus.py       the texts, from the Internet Archive and Zenodo
python prep_corpus.py      drops the prose of the editors, brings the spellings of a word together
python build_lm.py         word trigrams, 5,000 words
python control.py secre split 4900 .08 6 150
python blind_run.py 12 200
python blind_run.py 12 200 shuffle
```

- `wsolve.py` deals out plain words to the covers by simulated annealing. One step scores all 5,000 words for one cover at once. A cost for every homophone keeps two common covers from taking the same word.
- `control.py` enciphers held-out letters of the time in the same system and solves them blind. Letters of the secretaries of Cisneros: 72, 72, 74, 72, 60 and 20 % of the tokens in six chains. Letters of Fuensalida: 79, 79, 75, 44, 35 and 33 %. The chains with the best scores are the right ones.
- `blind_run.py` solves this letter from `../transcription.txt` with no crib. On the present transcription the best of twelve chains has 72.7 % of the tokens as in the key and 32 of its 40 commonest covers; the three chains with the lowest scores have 15 to 39 %. The first run, on 31 December at 08:43 with the transcription of that hour, had 67.5 %. With `shuffle` the same cover words are dealt out at random over their places: the best score of six random orders is −30,950, and the order of the page gives −26,630.

What the solver cannot do is the rare words: 218 of the 519 covers stand on one place. They were ranked from the sentence with language models.

`../validation.tsv` is not for these scripts. It is the input of the project's `docs/_validate.py`, a test on letters (NOTES.md, Checks).

## The language models

| script | model |
|---|---|
| `lm_service_small.py` | BSC-LT/salamandra-7b, ranks a whole vocabulary in a gap |
| `lm_service_large.py` | ALIA-40b (agustim/ALIA-40b-GPTQ-INT4) and Llama-3.3-70B-Instruct (casperhansen/llama-3.3-70b-instruct-awq), score the best candidates again |

The text around the gap is the running reading in modern spelling: up to 320 tokens before it and 14 words after it. The weight of a word is the softmax, over all candidates, of the mean log-probability of the models, with the forms of one word added together.
