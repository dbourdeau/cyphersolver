# Amendment, written after the first sweep and before the second

First sweep (widths 5 to 30, passes A and B, fixed 4-gram model): no Russian text seen in the best outputs.
The second look foreseen in PROTOCOL.md, step 2, is made with two changes:

1. A second model, Latin-letter 5-grams, built from Russian texts external to both messages: the readings in
   `targets/swet1921*/`, `targets/kopp*/`, `targets/chicherin*/` and the like (`ru.txt`), and
   `targets/stomoniakov1921/ru_wiki_corpus.txt.gz`, put into Latin letters by the habits seen in the
   other RAION messages (j, q, z or ts, ch or kh, sch, tsch, iu, ia; numbers and "stop" in words).
2. The search may place up to two edits in the ciphertext: one letter lost (shown as ?) or one letter too many.

Controls: 20 shufflings of each message with the same search and the same model, best over all widths.
Positive controls: 12111 (93 letters), 12104 (378), krasin-16may (157), each also with one letter removed.
None of these three texts is in the model's corpus.
The decision rule of PROTOCOL.md is unchanged. The same search is made with French, German, English and
Italian models only if Russian gives nothing; that would be a third look and is reported as such.
