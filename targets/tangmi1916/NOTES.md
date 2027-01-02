# The Chinese cabinet to Lu Hsing Chi in Calcutta, June 1916

Status: read by comparison with a contemporary printed text. Partial key. Captain Jeffery made the earlier English translation. The digit-to-Chinese comparison below used the whole published circular.

## Witnesses

The National Archives of India, Foreign and Political Department, Confidential B External B, 1916, file 24, has two seven-scan records for the same case. [PR_000004171514](https://www.abhilekh-patal.in/Category/ItemDetails/ItemDetails?itemId=6146f750-3ed2-4e5f-9391-5ae2bfa44392) and [PR_000006095844](https://www.abhilekh-patal.in/Category/ItemDetails/ItemDetails?itemId=c75be05b-bab9-4264-8086-26543cb8c422) are catalogued under Loo Hsing Chi. Count this as one telegram. On scan 3, the General Staff note of 14 June credits Captain Jeffery and explains that the censor was told to stop delivery. The typed copy on scan 4 is dated 8 June. Scan 5 marks the cipher boundaries, calls the addressee the Administrator and distinguishes the seal from the clear CABINET.

[Shen Bao, 8 June 1916, issue 15560](https://archive.org/details/shenbao-1916.06-154), printed page 3, 公電, 六日國務院通電, 電二, gives the Chinese circular of 6 June. The [OCR text](https://zh.wikisource.org/wiki/申報/1916/06/08#公電) located it. Two readers compared the printed scan. The printed heading and 電二 are outside the passage. The circular describes the ceremony on the morning of the seventh. The English on scan 5 says noon. It is unsafe to substitute that hour in the Chinese.

## The addressee in Calcutta

Lu Hsing Chi (Loo Hsing Chi in the catalogue) was probably **Lu Xingqi 陸興祺**. The name, city and office agree.
The [1 April 1916 issue of 稅務月刊, no. 28, p. 18](https://upload.wikimedia.org/wikipedia/commons/5/56/NLC404-01J001651-46591_稅務月刊_1916年28期.pdf#page=26)
names him as 護理駐藏辦事長官 (acting commissioner for Tibet) in two entries on office expenses.
[Xu Qixuan's report on Zhu Lishuang's paper, 國史研究通訊 3, PDF p. 2](https://www.drnh.gov.tw/var/file/3/1003/img/10/419081533.pdf#page=2)
gives the spelling Lu Xingqi and places him in Calcutta. This supports the identification of the intended
recipient. The file records an instruction to stop delivery.

## How the witnesses fit

Join the eight lines of transcription.txt (53 five-digit groups, 51 distinct). Reading in fours from the first digit gives 66 groups with a zero left over. In the standard Chinese telegraph code the first six read 辦事長官堂密. The last two characters look like a code designation. The terminal 0603 reads 印, corresponding to “Sealed” on scan 5. The 59 intervening groups run from 現 through 麻. No digit has been added, dropped inside the stream or reordered.

There are 26 ways to put the 60 printed characters, including 印, into complete consecutive four-digit blocks anywhere in the 265 digits. Score each repeat by asking if it has the same code as its first occurrence. Only a start at digit 25 gets all ten, against six for the runner-up. The pairs 3333 4430 and 9217 4372 fall on 總統 and 下旗 respectively. The match also accounts for the difference between the handwritten English and the printed Chinese. Blocks 29–32 correspond to 七日上午.

## What the figures tell us about the book

The comparison table is the repository's [Taiwan telegraph table](../sunyatsen/tw.csv), from Unihan. For each matched character, split its standard number into the hundreds prefix and the position within that hundred. The first two wire digits act like a new page label. The last two give row and column with the order 1 through 9 then 0 on both axes. Thus 13 is position 3, 20 is position 20 and 05 is position 95. For example, 七, 上, 下 and 之 occupy standard positions 3, 6, 7 and 37. All four appear under 92 as 9213, 9216, 9217 and 9247. The ordered pairs 92/29, 72/27 and 62/26 suggest a page sequence.

Later pages show small offsets. Standard 日 2480 and 旂 2461 give wire 4391 and 4372. Both have page label 43 and positions one higher, 81 and 62. Standard 統 4827 gives 4430, position 30, three higher. The offsets range from zero to seven over 35 observed pairs. The arrangement resembles the renumbered pages discussed by Satoshi Tomokiyo and Brice Dudout for other Chinese telegrams (see [Chenmi](../chenmi1916/NOTES.md)). We do not assume any of their keys here.

Run `python3 reconstruct.py` from this directory. It reads the two transcriptions and the standard table, rebuilds key.tsv (49 observed correspondences with positions), pages.tsv (prefixes and offsets), alignment.tsv and decryption.txt. The script derives the page labels from the match and reads back the 59 positions. Run `python3 decode.py` to check the saved page table against the reading without consulting the newspaper file. The repository’s general replay helper discards non-ASCII letters, so this comparison preserves Chinese characters. This is a reconstruction from known text. All positions informed the fit and none were held out. Agreement on the circular cannot establish what the unused pages contained.

## Transcription doubts

- 72439 (line 1, last group) and 43053 (line 4, last group) - read: 72439 and 43053; checked: image, decode, transcription; the final digits are darker, apparently supplied in pen. Both independent readings give 9 and 3, and each appears in a recurring sequence. Faint marks after 71337 do not resolve into a group.
- 29563 and 13372 (scan 4) - read: 20563 and 14372; checked: image, decode, transcription; the archive OCR loses much of scan 4 and gives 29563 and 13372, while both readers see 20563 and 14372. The image readings are kept.
- Flag glyph in the printed circular (blocks 23, 50, 56) - read: 旂 (standard 2461); checked: image, decode, transcription; the printed newspaper scan was compared by two readers, and the newspaper glyph is hard to tell from 旗, and the input normalizes to 旗. The fitted table uses 旂 in all three places. The meaning "flag" is secure and the three words count as read. Modern Taiwan 旗 (8501) does not give the observed position under the small offsets.
- Final 0 (end of line 8) - read: 0; checked: image, decode, transcription; the 0 is visible after the seal block 0603 and is left out of the decode as a residual digit. Its purpose is unverified and it is outside the count.

## Remaining gaps

A second message with the same heading or an original codebook is needed to test transfer. The exact historical book title, unused assignments and cause of the offsets remain open.

## Prior art searched

No earlier work on this telegram was found. Searched at review (13 Dec 2026): this repository (Calcutta, Hsing Chi, 堂密), the Wenmi index page (bdudout.github.io/wenmi/en/, no 堂密) and a web search. Tomokiyo's Chinese-code pages and ww1ciphers.com were not searched in depth, and DECODE was not checked.

## Credit

The State Council issued the circular. Shen Bao printed it in 1916. The General Staff credited Captain Jeffery with the contemporary translation. Andrew Beling with AI agents supplied the two transcriptions, pairing and partial table. OpenAI Codex and a separate GPT-6.2 Sol reader agreed on the ciphertext before comparison. Two GPT-6.2 Sol readers checked the printed witness, one of whom independently derived the alignment. No human image review is claimed. Source images stay with the archives.
