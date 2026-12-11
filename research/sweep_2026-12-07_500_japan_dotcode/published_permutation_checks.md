# Published July 1936 permutation checks

I applied all seven published July permutations in their printed column order and the inverse order to each proposed transcript. The July grid holds 90 transmitted symbols, including six nulls. The first 90 symbols of the 120-sign telegram were processed separately from its 30-sign continuation. The 57-sign transcript cannot fill complete four-sign groups under the template. I tried one unknown symbol in each of the 58 insertion positions and kept the strongest checksum score for each permutation and orientation. [Exact grid and kana ordering](https://github.com/joostrijneveld/blue-code-permutations/blob/master/findpermutations.py), [published permutations](https://www.cs.ru.nl/bachelors-theses/2013/Joost_Rijneveld___4048911___How_the_Dutch_broke_the_Japanese_Blue_Code_in_the_late_1930s.pdf#page=41).

The checksum and 901 distinct valid four-sign groups from 64 companion files supplied independent checks. With their published day order, 20 comparison transcripts on July 1, 2, 3, 5, 8 and 9 yielded 10–21 valid checksums and 2–14 vocabulary matches each. The inverse order gave at most one valid checksum and zero vocabulary matches in each. The corpus has no July 14 control. [Published test corpus](https://github.com/joostrijneveld/blue-code-permutations).

| Serial | Code groups in tested layout | Most valid checksums, printed order | Most in companion vocabulary, printed order |
| --- | ---: | ---: | ---: |
| 071004195 | 11 | 1 | 0 |
| 247006175 | 27 | 2 | 0 |
| 366006174 | 8 | 1 | 0 |
| 074006200 | 13 | 3 | 0 |
| 018006141 | 12 | 1 | 0 |
| 002006252 | 9 | 0 | 0 |
| 001007153 | 15 | 2 | 0 |

The best inverse trial had at most two valid checksums for any one permutation. The only vocabulary match across inverse trials was isolated in 074006200 under the inverse July 14 order after trying all unknown-symbol positions. The scored beginning, middle and end samples and all printed-order groups appear in [published_permutation_checks.json](published_permutation_checks.json). This test gives no connected reading and does not test unpublished daily permutations or the full underlying naval code.
