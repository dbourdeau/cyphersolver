# 10645 · A book cipher in a September 1928 letter

Keep out of the open calendar. The page 20 vessel pattern fits JEANNE D’ARC, giving RENE J??RDA?N in the preceding name. Tentative partial reading only. The book is unknown and the page 15 block remains unresolved.

Compared the letter ending, both numbered address blocks and the explanation of the book cipher in three OCR witnesses. The newspaper identifies the leading number as the page and each pair as line and letter. Carré calls this a sample letter, dates it Paris, 5 September 1928 and discusses the cipher later in the article. The newspaper printed it on 31 December. The text mentions suppression of a regiment number. The original letter has not been authenticated independently.

## Source comparison

Use zero-based rows and Python slices of complete_text in the [pinned corpus](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204). Hash the UTF-8 slice before normalization. The method column gives the character offset of the heading within each issue.

| Scan | File | Row | Address slice | Method | SHA-256 |
|---|---|---:|---|---:|---|
| [bpt6k498018j](https://gallica.bnf.fr/ark:/12148/bpt6k498018j) | gallica_presse_144.parquet | 4251 | 22819:23077 | 28444 | 23f632b6426d368957aa7b789d69d38b62082fb14202a58d687ec56cc263ef04 |
| [bpt6k612554s](https://gallica.bnf.fr/ark:/12148/bpt6k612554s) | gallica_presse_91.parquet | 1163 | 22772:23027 | 28375 | 9e79869010ce81c13333a41655dad3a2450f5bf3147682860ff4c49429aa58ca |
| [bpt6k6576833](https://gallica.bnf.fr/ark:/12148/bpt6k6576833) | gallica_presse_99.parquet | 3252 | 22984:23183 | 28539 | 016fc1294f816d7dcf20313b37cb8d2b7d877c99da333ee73ed5da61cec603cc |

## Reading test

The Brest context describes a sailor aboard a vessel. Align the following page 20 positions with a proposed ship name. The middle witness has 2:7 where the third has 2,7 and the first omits the pair. The final C is absent from the third OCR.

    1/31 1/2 2/2 4/1 4/1 1/2 1/1 2/2 2/7 2/14
    J    E   A   N   N   E   D   A   R   C

Reuse only those coordinates in the preceding block of the first witness.

    2/7 1/2 4/1 1/2 1/31 3/2 1/11 2/7 1/1 2/2 2/3 4/1
    R   E   N   E   J    ?   ?    R   D   A   ?   N

The middle transcription loses 3/2. The third retains it but drops other positions. The pattern is consistent with a French name, insufficient to establish anyone’s identity. The repeated letters constrain the hypothesis but supply no independent key. Do not apply the same coordinates to the Nantes address on page 15.
