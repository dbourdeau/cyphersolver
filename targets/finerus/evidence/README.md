# What the search found before collation

The first page reading is in [first.txt](first.txt). This pass contained many errors. On those letters the 12-word requirement in [the exploratory plan](PLAN.md) **failed**. The first solver output includes fragments such as *sin hand och*, *hielp herre at iag med* and *salighetens*. The top fit scored −815.944. The best of 99 shuffled refits scored −930.831. Each refit kept all word lengths and shuffled the letters. This comparison measures language structure on the same text. The key was subsequently edited with reference to the image and the language. The scores do not validate those edits.

The scorer uses overlapping character sequences up to length four, with spaces retained and shorter sequences mixed in. The search tries affine substitutions and then 64 runs of simulated annealing with 15,000 proposed swaps per run. The first run starts at the best affine choice. The training text is the three Benedictsson volumes in the [Swedish Diachronic Corpus diary download](https://sprakbanken-clarin.lingfil.uu.se/svediakorp/). For the C++ program, lowercase a through z are followed by the three ASCII signs left brace, vertical bar and right brace for å, ö and ä. The [saved rows](trials.tsv) give the run number, fitted score, best affine score, 29 key outputs in that order and the resulting text. Row zero is the photographed message. Compiler and standard library versions can affect the random search.

To reproduce the historical run locally, compile in this folder and supply your own path to the downloaded diary ZIP. Use a new output directory outside this folder. The script writes a local training file and a new copy of the 100 results.

```sh
clang++ -O3 -std=c++17 search.cpp -o /tmp/finerus-search
python3 -IB experiment.py /path/to/svediakorp-informal-diaries-txt.zip /tmp/finerus-search /tmp/finerus-results
```

The [additional trial file](other-output.txt) records the same solver applied to the first choices of A, B and a simple vote over the three inputs, in that order. These diagnostic fits were made after the proposed interpretation and are separate from the blind image passes.

The project also tried secondary word-frequency corpora in Swedish, Danish, English, French and German. These use separate scores. They were exploratory runs and are outside the recorded control comparison. The Swedish frequency run supports parts of the same prayer. None supplies a complete automatic reading.

[A](A.txt) and [B](B.txt) transcribed the same image independently, without seeing the proposed key. [Reader A’s direct output](trial-reading.txt) uses [a separate Swedish fit](trial-key.tsv) trained on other historical Swedish texts. It gives *Hielp Herre at iag med denna* unchanged. The [third-party image source](https://www.victoriabenedictsson.se/VB_chiffer/Chiffer_02.jpg) and the working alphabet are sufficient for checking the manuscript. The [word table](../word-table.tsv) shows how the successive readings differ. These are repeated readings of one witness. There is no separate test letter here.
