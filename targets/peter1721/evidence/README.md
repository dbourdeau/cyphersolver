# Two image readings and their statistical checks

RGADA holds the letter. The Museum of Cryptography supplied the digital copy published by Pavel Kanaev in Bastion’s Habr article. [Exact facsimile](https://habrastorage.org/r/w1560/getpro/habr/upload_files/817/112/55d/81711255d24424d9aba87aafa07f5728.png) · [Source publication](https://habr.com/ru/companies/bastion/articles/812587/)

## Replay from the deposited text

Run these commands from the target folder. Python 3 supplies every dependency for the text replay. The programme at the target root checks the original Cyrillic letters, the literal transcription, the reading’s uncertainty placement and the profile counts. The DB repo’s shared replay currently folds Latin text and drops Cyrillic letters.

```sh
python3 -IB replay.py
python3 -IB replay.py --literal
python3 -IB evidence/first/replay_berlin.py
python3 -IB evidence/blind/read_fit.py
python3 -IB evidence/blind/compare_frozen.py
```

The latter three outputs reproduce [the first replay and both historical table projections](first/BERLIN_REPLAY.txt), [the raw blind fit](blind/BLIND_FIT.txt) and [the positional comparison](blind/position-comparison.tsv). The first recorded transcription is in [the first subfolder](first/berlin-transcription.tsv). The independent reader’s [frozen signs](blind/cipher-frozen.txt), [shape notes](blind/IMAGE_NOTES.md), [test plan](blind/BLIND_TEST.md) and [pre-comparison interpretation](blind/BLIND_READING.md) preserve the order of decisions. The recorded freezes and scores were kept locally. The two shape transcripts share the photographed witness.

## Rerun both searches in a scratch copy

The tab-separated results in this package record the observed fits and controls. A compiler with C++17 and Python 3 can regenerate them from the sources below. The builders take explicit source paths and write their derived binaries and companion text into the directory that contains the script. The commands assume a copy of the target so the frozen files remain available for comparison. SHA-256 digests of the four source files are in [source-digests.tsv](source-digests.tsv).

For the first model, extract the text from the 1789 Golikov volume using Poppler’s `pdftotext`. Supply that text and the unmodified Solovyov HTML. Both concern the period. The solver was passed the integer cipher stream and character model. The verifying 1794 summary and 1838 edition were outside this input. [1789 training volume](https://imwerden.de/pdf/golikov_deyaniya_petra_veklikogo_chast08_1789__ocr.pdf) · [Solovyov chapter](https://militera.lib.ru/common/solovyev1/17_03.html)

```sh
cd evidence/first
pdftotext /path/to/golikov-1789-ch8-ocr.pdf /path/to/training-golikov.txt
python3 -IB make_model.py modern-clean /path/to/training-golikov.txt /path/to/solovyov-public-domain.html
clang++ -std=c++17 -O3 try_substitution.cpp -o try_substitution
./try_substitution model-modern-clean.bin trial-cipher.txt 45 23000 20261213
./try_substitution model-modern-clean.bin opening-cipher.txt 120 32000 17210601
python3 -IB run_nulls.py
```

The corrected fit and the 12 shuffled refits are in [BERLIN_NULLS.tsv](first/BERLIN_NULLS.tsv). The preserved [historical-spelling trial](first/trial-old.tsv) yielded incoherent language. The model-builder modes `old` and `modern` preserve the early UTF-8 decoding mistake, and `modern-clean` fixes it. [BERLIN_NULLS_SWAPPED_ARGS.tsv](first/BERLIN_NULLS_SWAPPED_ARGS.tsv) is a failed control run with the restarts and steps exchanged. It carries no evidentiary weight. The opening-only key is also distinct from a true new-witness test. It is scored against a later collation of the same page.

For the blind fit, use the generic Russian SynTagRus development file from Universal Dependencies, with the digest listed below. The builder simulates older hard signs and some iotas. It builds no vocabulary list for this document. [SynTagRus project](https://github.com/UniversalDependencies/UD_Russian-SynTagRus) · [Exact corpus file](https://raw.githubusercontent.com/UniversalDependencies/UD_Russian-SynTagRus/master/ru_syntagrus-ud-dev.conllu)

```sh
cd evidence/blind
python3 -IB make_model.py /path/to/ru-syntagrus-dev.conllu
clang++ -std=c++17 -O3 refit.cpp -o refit
./refit model.bin cipher-frozen.txt
```

The [frozen results](blind/refits.tsv) include one fit of the observed order and 19 refits after shuffling the observed signs. The overwrite stayed fixed. The table includes every key. The best shuffle score is −2714.17840123 and the real score is −2227.64352608. With 20 arrangements total the empirical upper-tail rank is 1 of 20. The raw blind output’s 314 matches use the reconciled comparison as their denominator of 333 legible baseline slots. Four image-shape decisions differ. Six plaintext errors come from the model’s distinct assignments to the oval variants. This benchmark measures recovery on one leaf.
