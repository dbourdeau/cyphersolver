# Two telegrams from Itō Miyoji to Itō Hirobumi

On 20 November 1894, Cabinet Secretary Itō Miyoji asked Prime Minister Itō Hirobumi to press the Army Ministry to submit a draft ordinance on the costs of civil administration. On 14 February 1895 he requested an answer for Lieutenant General Kawakami about an ordinance for occupied territory. The National Diet Library holds both in folder 344 of the Itō Hirobumi Papers. [Catalogue 4651, 344-5](https://dl.ndl.go.jp/pid/11031780) · [Catalogue 4637, 344-7](https://dl.ndl.go.jp/pid/11031782).

| Catalogue | Manuscript columns with literal kana | Japanese reading | English |
|---|---|---|---|
| 4651 | [Two rectos](4651/decryption.tsv) | [Japanese](4651/reading.md) | [English](4651/translation.md) |
| 4637 | [One recto](4637/decryption.tsv) | [Japanese](4637/reading.md) | [English](4637/translation.md) |

The key comes from two copies of Sameshima Takenosuke’s telegram of 23 August 1896. One has clear Japanese and the other has cipher kana. The 39 cipher bases used there account for 43 entries by reciprocity. The remaining フ and ミ give 民政費用 and 副官 in 4651 when exchanged. Leaving both fixed fails at those words. Voice marks stay with the substituted base, and ヲ maps to itself. Takashi Sasaki documented Meiji government ciphers in 1995. Satoshi Tomokiyo associates his Table 13 with this period. Its printed entries still need to be compared with the manuscript reconstruction. [Clear copy](https://dl.ndl.go.jp/pid/11031789) · [Cipher copy](https://dl.ndl.go.jp/pid/11031790) · [Reconstructed table](key.tsv) · [Tomokiyo’s Cabinet section](https://cryptiana.web.fc2.com/code/meijijapan.htm#SEC4).

## Transcription doubts

- ヒ in 民政費用 (4651, first column). The independent image transcription first gave チ at this position in the plaintext. The comparison reading gives ヒ, consistent with expenses.
- マナベ (4651, twice). The surname is legible phonetically. Its characters and the adjutant’s given name remain undetermined.
- ヲ (4637, fourth column). Joining it to the following テモト gives the honorific 御手元. The Japanese edition also supplies voicing in two honorifics in this message and one in 4651. Square brackets identify those interpretations.

Both messages read continuously. The strict check of the original segmentation admitted 17 of 21 segments in 4637 and 27 of 30 in 4651 without qualification. These are editorial segments of different lengths. The counts reflect the reservations above. Run `python3 verify.py` here to apply the table to every column and reproduce them. [4637 segment decisions](4637/segments.tsv) · [4651 segment decisions](4651/segments.tsv).

## Other catalogue entries in the folder

- **4641, 12 February 1895.** The clear signature identifies Minister Inoue Kaoru. His account of the Korean loan appears in *Hisho ruisan*, 1936, p. 531. The printed account distinguishes the 130,000-yen loan from the 70,000 yen paid in silver. [Telegram](https://dl.ndl.go.jp/pid/11031791) · [Printed Japanese, scan 272](https://dl.ndl.go.jp/pid/1246719/1/272).
- **4652, 13 February 1896.** Saionji’s report from Wonsan has a contemporary clear Foreign Ministry draft and a published Korean translation. [Telegram](https://dl.ndl.go.jp/pid/11031793) · [JACAR B08090170800, frame 2](https://www.jacar.archives.go.jp/das/image/B08090170800) · [Korean edition, p. 73](https://books.google.com/books?id=LaU2AQAAIAAJ&pg=PA73).
- **4650, 14 November 1894.** The telegram is in plain katakana. A parallel message to Foreign Minister Mutsu explicitly gives Meiji 27 and 14 November. The NDL inventory brackets 1895. The parallel differs on the hour of the embedded report. [Telegram](https://dl.ndl.go.jp/pid/11031779) · [JACAR B07090597700, frame 2](https://www.jacar.archives.go.jp/das/image/B07090597700).

## Earlier readings

Searches of JACAR, NDL Lab OCR, the Ministry of Foreign Affairs volume indexes and Google Books used 占領地処分令, 小官意見書, 川上中将, 民政費用, 勅令案 and 真鍋副官. They found related legislation and correspondence, but no matching text of either Miyoji telegram. The Itō Miyoji correspondence in Hanawa volume 2 and the examples in Sasaki’s paper have yet to be checked in full. [Related February consultation](https://www.jacar.archives.go.jp/das/meta/C06061296400) · [NDL collection guide](https://ndlsearch.ndl.go.jp/rnavi/kensei/itouhirobumi1) · [Journal contents](https://www.yumani.co.jp/np/inner/111111119).
