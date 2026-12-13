# The telegram stopped in Calcutta

When President Yuan Shikai died, China’s State Council sent a practical instruction to government offices. Lower the flags. Raise them when Vice President Li takes office. When the ceremony is over, lower them again.

A copy addressed to Lu Hsing Chi in Calcutta ended up with the censor. The British authorities did not recognize Lu’s official standing. Under censorship rules he could receive telegrams only in plain English or French. The message from Peking came in 53 groups of five digits.

## Two pages in Delhi, one in Shanghai

On the fourth scan in the [National Archives of India file](https://www.abhilekh-patal.in/Category/ItemDetails/ItemDetails?itemId=6146f750-3ed2-4e5f-9391-5ae2bfa44392), the address runs through Messrs Thinyik and Co., 5 Tiretta Bazar Street. The digits end above the word CABINET. On the next scan a handwritten English translation marks where the cipher starts and ends. A covering note dated 14 June 1916 credits Captain Jeffery with the translation and records the instruction to stop the telegram.

Across the world, the Shanghai newspaper *Shen Bao* had already printed the Chinese circular on 8 June. It is the second of three State Council wires under the date 6 June on [page 3 of issue 15560](https://archive.org/details/shenbao-1916.06-154). The Indian copy is dated 8 June. To connect this particular message to the newspaper, we needed the figures themselves.

## Finding the word for president

Join the numbered groups without spaces and divide them into fours. The first six give 辦事長官堂密 in ordinary Chinese telegraph code. The first four characters address the administrator. A note beside the English translation adds “of Tibet.” The next two characters, 堂密, appear to name the code.

In the printed Chinese, 總統 occurs three times, for President Yuan, Vice President Li and the office of president. At each spot the wire has the same eight digits, 3333 4430. The first occurrence is easy to miss. The telegraph form splits those digits between **33334** and **43086**.

| Digits 41–50 | Grouping |
| --- | --- |
| As filed | `33334 43086` |
| Read in fours | `3333 4430` (總統) followed by `86`, the start of the next group |

We tried all 26 places the 60 printed characters could fit in the stream, counting how often a repeated character had the same figures as before. Only a start at digit 25 matched all ten repeats. The next best matched six. This also leaves the final 印, the seal, in ordinary code as 0603. There is one spare zero, possibly padding.

## Reading a page of the codebook

The first two digits behave like page labels. On the page marked 92, the remaining digits give row and column, each numbered from 1 to 9 and then 0. The first row therefore starts with 11 and ends with 10. The tenth row starts with 01.

| Wire | Position | Standard code | Reading |
| --- | --- | --- | --- |
| 9213 | 3 | 0003 | 七 · seven |
| 9216 | 6 | 0006 | 上 · upper, here part of “morning” |
| 9217 | 7 | 0007 | 下 · lower |
| 9247 | 37 | 0037 | 之 · of |

Later pages also shift the entries. Take the two characters for “lower the flag”, 下旂. The second is 4372. On page 43, row 7 and column 2 give position 62. Subtracting one gives standard code 2461, the older form 旂. The same page shift takes 4391 to 2480, 日, “day”. The newspaper glyph could also be read as 旗. The instruction is clear either way.

## The hour matters

> 惟七日上午係黎副總統接受大總統職權之時，仍應升旂，禮畢再行下旂。

The Chinese says to raise the flags on the **morning of the seventh**, when Li assumes presidential powers, and lower them again after the ceremony. Jeffery’s English specifies **noon** and **half-mast**. The matched Chinese contains neither that precise hour nor an explicit flag height. Keeping the two versions separate preserves a detail the English alone would have obscured.

## How far the reconstruction reaches

Andrew Beling and AI agents matched all 59 enciphered characters to the circular. They give 49 distinct values on 35 observed pages. The earlier English translation led to the printed text, and that text supplied the values. A second telegram would let us test the table on material unseen during reconstruction. Nothing here establishes a complete codebook or a first decipherment.

[Second Indian catalogue entry for the same file](https://www.abhilekh-patal.in/Category/ItemDetails/ItemDetails?itemId=c75be05b-bab9-4264-8086-26543cb8c422) · [Chinese text used to locate the newspaper column](https://zh.wikisource.org/wiki/申報/1916/06/08#公電) · [Standard telegraph table](https://github.com/dbourdeau/cyphersolver/blob/main/targets/sunyatsen/tw.csv)
