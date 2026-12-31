# Rule for counting words with the office decipherments (31 December 2026)

Written before `count_office.py` was run. The files of the folder, the holes and the office words were already known to the agent who wrote it, so it is not blind.

1. A cipher word that the key gives as it stands is read, as before (`words_*.tsv`, column *read*). Nothing in that column is changed.
2. A hole is counted from the office sheet when all four hold:
   a. the office sheet has the word, typed in 1915 as the decipherment of this telegram;
   b. it stands at that place: the words around it in the sheet are those around it in the telegram;
   c. it is the same word: spelling (*rechazados* / *rehasados*) is no obstacle, another form of the word (*entrada* / *entradas*) is;
   d. the cipher group is that word but for a slip: at most 2 letters changed, missing or extra, and at most half of the word. A number that is not legible on the page is not a contradiction and is allowed.
3. A word that the key gives but the office sheet has otherwise (*la* / *lo*) stays as the key gives it.
4. A word that only the sense gives is a hole.

Two more counts are shown beside it: without rule 2 (key alone), and with 2d dropped (any spoilt word that the office has).
