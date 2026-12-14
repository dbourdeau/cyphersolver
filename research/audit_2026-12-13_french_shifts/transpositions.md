# Rearranged letters in Le Journal, 1897–1902

The nine entries in [the table](transpositions.tsv) remain outside the unsolved count. Three are largely readable with a single block permutation. Three others share a turning grille. Two have clear passages on alternating letters. The 17 July item needs another look.

## ME, 1897

The [24 July notice](https://gallica.bnf.fr/ark:/12148/bpt6k7618350j) gave a 99-letter sequence between the salutation and the final clear words. A search over 10 by 10 turning grilles, allowing one missing character, produced a departure from Paris on Friday, Sevenoaks and a hotel. The mechanical output has IONDON and ROVAL. London and Royal are plausible corrections, not transcribed letters.

Write the letters in row order and read the 25 open cells of MASK in increasing order. Turn the mask clockwise and repeat three times. Each cell is read exactly once. The search chose one cell per rotational orbit and scored candidate permutations by four-letter frequencies. The position of the missing character and the initial orientation are inferred.

The same mask also gives coherent passages in two other issues after adjusting the length. These checks used the July mask unchanged, but the locations of the transcription repairs were selected by French text scores.

* [26 June](https://gallica.bnf.fr/ark:/12148/bpt6k7617776v) gives HEURE FINIE SI LOIN MAINTENANT and MAIS OU SEREZ VOUS HELAS. Drop position 55 of the normalized string, counting from zero.
* [21 August](https://gallica.bnf.fr/ark:/12148/bpt6k7618378m) gives TRISTE N AVOIR PAS PLUS SOUVENT LETTRES and VOUS EMBRASSE DE TOUT MON COEUR. Omit the isolated II and insert unknowns before positions 9 and 32 in the remaining input.
* [17 July](https://gallica.bnf.fr/ark:/12148/bpt6k7618343d) gives scattered fragments after dropping position 67. The result is weak and remains inconclusive. A common heading alone cannot establish the key.

## Ba, Love, D. 22, 1899

Separating alternating letters of the [27 May](https://gallica.bnf.fr/ark:/12148/bpt6k7619200m) and [21 June](https://gallica.bnf.fr/ark:/12148/bpt6k7619225f) messages exposes ALBERT A PRIS DANS and MECHANTE PARESSEUSE. The latter continues with other French phrases including MES LEV following JE COLLE. The table leaves OCR noise intact and separates the two streams with a slash. Lost letters can move the continuation into the other stream.

## B. L. 244, 1902

Removing the apparent line-opening artifacts gives lengths 136, 102 and 102. These share factors 17 and 34. Fitting a shared permutation by swapping positions and scoring four-letter windows across the three texts gave a consistent reading at width 17. Each block is read independently, taking position 9 first, then 3, then 13 and so on as specified in BLOCK.

* [4 October](https://gallica.bnf.fr/ark:/12148/bpt6k7626094b) opens C EST VOTRE COEUR AMIE AIMEE.
* [11 October](https://gallica.bnf.fr/ark:/12148/bpt6k76261011) has the OCR heading O. L. 244 and mentions Monday exams and writing to Berthe. Preserve the uncertain first initial.
* [1 November](https://gallica.bnf.fr/ark:/12148/bpt6k76261226) mentions an imminent visit and sadness. The recovered passage ends AIME EPERDUMENT.

## Reproduction

Run python transpositions.py from this directory to check the readings, or give it the directory of the [pinned Parquet files](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204) to check the identifiers, zero-based complete_text slices, SHA-256 hashes and normalization as well. The latter needs PyArrow. The script replays the recovered keys, without repeating the optimization. The original IDs link to review.tsv. No claim of historical priority is made.
