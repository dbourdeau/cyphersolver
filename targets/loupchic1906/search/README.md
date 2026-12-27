# Search over real names for the "Ka" key

This is the program that found LOUIS FOREST, RUE DE LA BIENFAISANCE (issue #4307), with the controls reported there.
Licence: MIT. Credit: chikchikchak. The programs were written by Claude Code (Anthropic) for chikchikchak.

## What it does

The notice of 1 February 1906 gives the rule: write first name, surname and street name, number the letters. So the key
is `first name + surname + street`, 30 or more letters, of which numbers 1-30 are used. `search.c` tries every
combination of 183 first names, the N commonest French surnames and 6,965 spellings of street names whose total length
is 30-34. A key is kept only if group (7), the seven numbers after "Ton", decodes to a seven-letter French word from
`w7.lst` (a Bloom filter). Each kept key is scored by decoding all groups and summing a French 5-gram log-probability
over every five-letter window that touches a decoded letter (the clear words around the groups are part of the windows),
plus 0.7 times the log frequency of the surname.

## Rebuilding and running

```
sh fetch_sources.sh          # Gutenberg texts, name lists, Paris streets (public sources; not committed)
python prep.py               # p5.bin, the 5-gram model (47 MB, not committed), and hold.txt, a held-out text for the controls
python lists.py              # fn.lst and st.lst (a first, smaller name and street list)
python lists2.py             # fn2.lst (183 first names), st2.lst (6,965 street spellings), sn.lst (surnames with log frequency)
cp inputs/n2.txt . && python mk.py   # w7.lst (seven-letter words) and made-up control notices like those in inputs/
gcc -O3 -march=native -o x.exe search.c -lm
./x.exe inputs/n2.txt 0 10 5000 6 > out_0.txt     # text, part, number of parts, surnames, results kept
```

The search is split into parts by surname (part p takes every 10th surname from p): run parts 0-9 and merge the outputs
by score. `search.c` reads `p5.bin`, `fn2.lst`, `st2.lst`, `sn.lst` and
`w7.lst` from the current folder. It prints the score, the key as first+surname+street and the decoded groups.

Street names keep only streets of the Paris list not named after 1906 (where the list gives a date) and not of the 21st century, plus about 100
common provincial street names written into `lists2.py`.

## Inputs

- `inputs/n2.txt`: the two notices as one letter stream, clear text in lower case, number groups in brackets, as
  transcribed, except that group (6) has one "3 8" (the second "3, 8" in the print may be a repetition).
- `inputs/n1.txt`: the same with both "3, 8" as printed.
- `inputs/e0.txt`, `e2.txt`, `e3.txt`: made-up notices with the same layout, clear text from a held-out Gutenberg book,
  numbers from a random real-name key (`.key` files: key, and the word group (7) gives). Group (7) was made to decode
  to a word in `w7.lst` so that the filter does not decide the test.
- `inputs/s0.txt`-`s2.txt`: `n2.txt` with the key numbers 1-30 shuffled (random.seed(3)), group (7) left as printed.

## Results (`results/`)

| Input | keys tested | pass the word test | best key | score |
|---|---|---|---|---|
| n2 (the notices) | 632,488,911 | 12,742 | louis+forest+ruedelabienfaisance | **-146.9** |
| n2, best other street | | | denis+forest+ruedelabienfaisance is next; best other street -188.2 | |
| n1 (both "3, 8") | 632,488,911 | 12,742 | louis+forest+ruedelabienfaisance | -152.4 |
| s0, s1, s2 (shuffled) | 632,488,911 each | 12,742 each | nonsense | -182.7, -180.1, -183.2 |
| e0 (key baptiste+dang+ruehonorechevalier) | | | the true key; dano 0.1 behind | -124.5 |
| e2 (key theodore+cailleau+delaplanchette) | | | the true key | -174.4 |
| e3 (key leandre+soriano+fermesaintlazare) | | | the true key | -146.0 |

The runs on n2 and s0-s2 were repeated on 27 Dec 2026 with every part's log kept, and gave the same numbers. Scores of
different inputs are not comparable with each other (different texts), only within one input.

## Limits

- The word test on group (7) assumes it is a seven-letter word. It is ("docteur"), but a key that fails it is never scored.
- The lists decide what can be found: a name or street not in them cannot be. The F of FOREST (number 6) is never used
  in the notices, so the surname is tested only on its other letters.
- The 5-gram model is built from 19 of the 20 Gutenberg books; the clear text of the made-up controls comes from the 20th, held out (`hold.txt`). The control notices committed here were made once; `mk.py` will not give the same ones again unless the downloaded sources are byte for byte the same.
