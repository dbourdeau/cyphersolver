# Checks, for charles1922, mina1922/junta_minutes_1921 and servin1923/letters_1922

**Order, 27 Dec 2026.** The five pages 3.272.2, 3.320.1, 3.324.2, 4.370.1 and 6.593.2 were copied; [PROTOCOL.md](PROTOCOL.md) and the copy ([transcription_frozen.tsv](transcription_frozen.tsv)) were hashed; then the key files were opened and [test.py](test.py) was run. **This is not a blind test**: the copyist had recognised Spanish words, and seen notes of the time, while copying. The hashes ([MANIFEST.sha256](MANIFEST.sha256)) were made on our own machine; there is no outside timestamp.

**Criterion 1, every DCXXI key of `targets/`** ([result_all_keys.txt](result_all_keys.txt)). 3.272.2 passes with the key of mina1922/ariza_letters. 4.370.1 and 6.593.2 fail with Clave E, although every sign has a value: the shuffled control is flawed for a key that holds whole words. 3.320.1 and 3.324.2 pass with none of them. The held key of `research/hunt_2026-12-23/mexico5` was not in this set; we had not found it yet.

**Criterion 2** ([PROTOCOL-2.md](PROTOCOL-2.md), [test2.py](test2.py), [result_criterion2_clave_e.txt](result_criterion2_clave_e.txt)) was written after the failure. It is post hoc.

**The Charles letters.** [key_charles.tsv](key_charles.tsv) was built from 3.320.1 and tried on 3.324.2 ([result_own_table.txt](result_own_table.txt)). Then the held key was found and applied unchanged ([key_berber_held.tsv](key_berber_held.tsv), [result_held_key_charles.txt](result_held_key_charles.txt)). 3.304.1 was added last: a rough machine reading had already matched it to the held key, and its clear stands on the page ([result_held_key_3.304.1.txt](result_held_key_3.304.1.txt)).

The word list is `targets/ballesteros1908/verification/lexicon_es_v1.txt`, unchanged. The manifest also names the key files tried, which are those of `targets/` at 55ad7a9c7ca. In the frozen copy, R and G in 3.272.2 stand for blurred signs, later read as E and 8.
