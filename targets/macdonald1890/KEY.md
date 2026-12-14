# Key: Slater's Telegraphic Code with the private number 300

**Codebook.** Robert Slater, *Telegraphic Code, to ensure secrecy in the transmission of telegrams*; the London
printing of 1888, University of Toronto copy, archive.org `telegraphiccodet00slatuoft`. 25,000 numbered words:
00001-24000 the vocabulary, 24001-25000 names and places. `targets/hill1893` uses the New York printing of 1890 of the
same book ("printed from identical plates").

**Private number.** Code number = plain number + 300 (mod 25000); to read, subtract 300. The whole key of this
telegram is `key.tsv`:

| code word | number | minus 300 | plain word |
|---|---|---|---|
| rammed (doubtful) | 18275 | 17975 | [?put] |
| Moluccas | 24521 | 24221 | Elliot |
| oxygenated | 15797 | 15497 | on |
| capitulated | 03520 | 03220 | bureau |
| sufficed | 21868 | 21568 | statistics |
| subjugate | 21803 | 21503 | staff |

Each of the twelve rows was read on the page images of the 1888 printing (leaves in `key.tsv`). "Elliot" stands in
the book's list of surnames, which is how a name could be sent as a code word.

**Where 300 comes from.**

1. *The code words.* Trying all 25,000 numbers on the code words and reading the outputs, 300 gave connected English among the candidates inspected. For five words this is weak as a statistic: `sweep.py` prints the ranks (2nd of the
   67 numbers of Matthew Brown's list that have a word for all five; 351st of some 20,000 by lexicon counts alone,
   because one word is a surname and the others are not common).
2. *Macdonald to Langevin.* Two contemporary worksheets show this addition. Prabal Gupta documented and verified
   them in separate entries on Undeciphered.ca.
   - [25 June 1879](https://undeciphered.ca/ciphers/macdonald-langevin-1879-jun25-lac531604/), LAC MG 26 A, vol. 226, reel C-1656,
     p. 97020 ([e008486968](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008486968)). In “in full on receipt”,
     *oxygenated* stands above *on*. The difference is 15797 − 15497 = 300, the same pair as in the Bowell wire.
   - [4 September 1880](https://undeciphered.ca/ciphers/macdonald-langevin-1880-sep04-lac531612/), LAC MG 26 A, vol. 127, reel C-1557,
     p. 52490 ([e007946196-v8](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e007946196-v8)) and
     p. 52491 ([e007946197-v8](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e007946197-v8)). Gupta records the
     arithmetic, including *cash* 03656 + 300 = 03956 *charity*.
3. *Limit.* The instruction “Use McGee['s] cypher” does not state a number. It might concern a reply. The 1895 McGee cable uses another offset.

**Files.** `key.tsv` (the six rows, with the archive.org leaves); `sweep.py` and `sweep_out.txt` (the ranks);
`replay.py` (self-check). `sweep.py` uses the Slater index of `targets/hill1893` with the rows of `key.tsv` laid over
it; that index has no word at 03220 (Bureau).
