# Two telegrams from Itō Miyoji to Itō Hirobumi

On 20 November 1894, Itō Miyoji, secretary-general (書記官長), asked Prime Minister Itō Hirobumi to press the Army Ministry to submit a draft ordinance on the costs of civil administration. On 14 February 1895 he asked for an answer, because Lieutenant General Kawakami had asked him to obtain the prime minister’s view of an ordinance for occupied territory. The National Diet Library holds both in folder 344 of the Itō Hirobumi Papers. [Catalogue 4651, 344-5](https://dl.ndl.go.jp/pid/11031780) · [Catalogue 4637, 344-7](https://dl.ndl.go.jp/pid/11031782).

| Catalogue | Manuscript columns with literal kana | Japanese reading | English |
|---|---|---|---|
| 4651 | [Two rectos](4651/decryption.tsv) | [Japanese](4651/reading.md) | [English](4651/translation.md) |
| 4637 | [One recto](4637/decryption.tsv) | [Japanese](4637/reading.md) | [English](4637/translation.md) |

The key comes from two copies of Sameshima Takenosuke’s telegram of 23 August 1896. One has clear Japanese and the other has cipher kana. The 39 cipher bases used there account for 43 entries by reciprocity. The remaining フ and ミ give 民政費用 and 副官 in 4651 when exchanged. Leaving both fixed fails at those words. Voice marks stay with the substituted base, and ヲ maps to itself. Takashi Sasaki documented Meiji government ciphers in 1995. Satoshi Tomokiyo associates Sasaki’s Table 13 with this period. Its printed entries still need to be compared with the manuscript reconstruction. [Clear copy](https://dl.ndl.go.jp/pid/11031789) · [Cipher copy](https://dl.ndl.go.jp/pid/11031790) · [Reconstructed table](key.tsv) · [Tomokiyo’s Cabinet section](https://cryptiana.web.fc2.com/code/meijijapan.htm#SEC4).

## Transcription doubts

- ヒ (4651, column 1, fifth sign) - read: cipher マ, giving ヒ in 民政費用; checked: image, decode, transcription; the independent transcription first read タ here, which would give チ and break the word. Left unresolved on the image: at this scale the stroke can be read either way; the decode and the word decide.
- テイシツ (4651, column 7) - read: 提出 (テイシユツ), literal kana テイシツ; checked: image, decode, transcription; the NDL scan of 344-5 (frame 1, enlarged) shows the end of column 7 as キ ム ケ ホ ス with nothing between ケ (シ) and ホ (ツ), so there is no cipher エ for ユ and the transcription テイシツ is right as written. 提出 therefore needs a ユ that the telegram omits (a slip or telegraphic shortening), and read as written テイシツ would be 帝室. Segment 13 stays withheld.
- マナベ (4651, end of column 3 into column 4 of the first sheet, and p3 column 4) - read: マナベ; checked: image, decode, transcription; the first occurrence (ヒハ then ゾミセ) was seen on the scan in the write-up pass and the p3 occurrence was not re-read; the sound is secure, the characters of the surname and the adjutant's given name are not recoverable here. Left unresolved.
- ヲ (4637, column 4) - read: ヲ joined to テモト, giving 御手元; checked: image, decode, transcription; column 4 of 344-7 was seen on the scan in the write-up pass (リヲキヤレ); the segment audit withholds the original boundary. Left unresolved: voicing in two honorifics in this message and one in 4651 is supplied in the Japanese edition and marked with square brackets.

Both messages read continuously. The strict check of the original segmentation admitted 17 of 21 segments in 4637 and 26 of 30 in 4651 without qualification. These are editorial segments of different lengths. The counts reflect the reservations above. Run `python3 verify.py` here to apply the table to every column and reproduce them. [4637 segment decisions](4637/segments.tsv) · [4651 segment decisions](4651/segments.tsv).

## Other catalogue entries in the folder

Intake of issues #2168 (shimakaze-maker) and #2181 (y22t19053, Jason Yao), 13 Dec 2026. Each folder holds transcription.tsv, and
for the two ciphers decryption.tsv (the key's output, kana only), reading.md and translation.md. `python3 closedform.py` replays all of it.

- **4641, 12 February 1895 (`4641/`).** The clear signature identifies Minister Inoue Kaoru. His account of the Korean loan appears in
  *Hisho ruisan*, 1936, p. 531 (printed text not compared here). The table in key.tsv decodes the 278 cipher kana of the bracketed
  span (the stream has a clear opening and a clear signature) to continuous Japanese: the loan of 130,000 yen at the turn of the year,
  70,000 of it in silver, and Inoue's insistence on specie. Transcription by y22t19053 as one stream, no column or frame breaks;
  only the clear opening (frame 1, right-hand two columns) was compared with the scan here. One sign doubtful: stream unit 208 is ニ and
  decodes ネ, while the reading 一途ニ needs ネ in the cipher (the cursive 子). [Telegram](https://dl.ndl.go.jp/pid/11031791) · [Printed Japanese, scan 272](https://dl.ndl.go.jp/pid/1246719/1/272).
- **4652, 13 February 1896 (`4652/`).** Saionji's report from Wonsan: Major Nakagawa's telegram to Imperial General Headquarters about
  attacks by insurgents (Captain Tamai's party, Sergeants Takahisa and Imai). The 343 cipher kana of y22t19053's stream decode
  to continuous Japanese. It has a contemporary clear Foreign Ministry draft and a published Korean translation; neither was compared
  here, so the readings are not yet cross-checked with them. The scan was not opened. One sign doubtful: ノメコウ for 一行 in the
  Imai passage. The kanji and the place-name romanisations are the contributor's. [Telegram](https://dl.ndl.go.jp/pid/11031793) · [JACAR B08090170800, frame 2](https://www.jacar.archives.go.jp/das/image/B08090170800) · [Korean edition, p. 73](https://books.google.com/books?id=LaU2AQAAIAAJ&pg=PA73).
- **4650, 14 November 1894 (`4650/`).** The telegram is in plain katakana (Craig Vander Galien, PR #1862). A parallel message to Foreign
  Minister Mutsu explicitly gives Meiji 27 and 14 November. The NDL inventory brackets 1895. shimakaze-maker (issue #2168) added the column
  transcription (188 signs in 20 columns on two sheets, one insertion, one cancelled sign), the Japanese reading and the English
  translation: Major General Fukuhara's report from Bachishin that the Second Army advances on Port Arthur on 15 November. The Army
  record JACAR C06061852400 (frame 0318) is a second witness; the parallels differ on the hour of the report (6 or 6:30 p.m.), and the
  numeral on the Itō copy is doubtful. Compared here with the scan: sheet 1, first two columns; sheet 3, first three columns. The JACAR
  frames were not opened (403). y22t19053 (issue #2181) also read this telegram; it adds nothing to the reading in #2168, posted earlier.
  [Telegram](https://dl.ndl.go.jp/pid/11031779) · [JACAR B07090597700, frame 2](https://www.jacar.archives.go.jp/das/image/B07090597700).

## The key as one formula

y22t19053 (issue #2181) found that key.tsv is a Beaufort-type involution over the iroha order. With the 45 kana I =
イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセスン (the classical 47 without ヰ, オ and ヱ, with ン
at the end), the cipher kana for I[i] is I[(22 - i) mod 45]. `closedform.py` reproduces all 45 cells of key.tsv; ヲ (index 11) is the fixed
point and イ and ム exchange. This explains the table and does not recover it: the table was in this folder from the Sameshima pair before
his run, so the readings of 4641 and 4652 are made with a known key, not from the ciphertext alone. Whether the iroha order is the
organising principle of Sasaki's Table 13 is not compared.

## Earlier readings

Searches of JACAR, NDL Lab OCR, the Ministry of Foreign Affairs volume indexes and Google Books used 占領地処分令, 小官意見書, 川上中将, 民政費用, 勅令案 and 真鍋副官. They found related legislation and correspondence, but no matching text of either Miyoji telegram. The Itō Miyoji correspondence in Hanawa volume 2 and the examples in Sasaki’s paper have yet to be checked in full. [Related February consultation](https://www.jacar.archives.go.jp/das/meta/C06061296400) · [NDL collection guide](https://ndlsearch.ndl.go.jp/rnavi/kensei/itouhirobumi1) · [Journal contents](https://www.yumani.co.jp/np/inner/111111119).

Drew Carlson's Zenodo note ([10.5281/zenodo.25096001](https://doi.org/10.5281/zenodo.25096001), v1.0 created 11 Dec 2026 15:52 UTC; current v1.3 [10.5281/zenodo.25199166](https://doi.org/10.5281/zenodo.25199166)) reads all five enciphered telegrams of folder 344 (344-5, 344-7, 344-15, 344-16, 344-18) with the fold i <-> 22 - i (mod 45), the closed form later proposed in issue #2181. For 4651 and 4637 it is independent and of the same day as PR #1862 (opened about 12:08 UTC, merged 17:26 UTC); for 4641 and 4652 it is two days before #2181. Found afterwards and not used for the readings here; credited in the profile (PR #2504).

## Write-up pass, 11 Dec 2026

- The NDL record of 344-5 (4651) labels the sender Privy Council secretary-general, and that of 344-7 (4637) Cabinet secretary-general. This folder gives the title as secretary-general (書記官長) without choosing between the two labels; which body he served by each date was not checked against a biography here.
- NDL's IIIF records give both items the public domain mark (PDM). The page shows a crop of 344-7.
- Key against Sasaki's (1995) Table 13, which Tomokiyo associates with this period: not compared. Applying a table rebuilt from an 1896 telegram pair to 1894 and 1895 telegrams worked on both, which is the evidence that the system was in use by 1894 (this background reading is the write-up's, not a separate source).


## Intake, 13 Dec 2026

- Issues #2168 and #2181 filed as above. Credit: Craig Vander Galien (key, 4650 plain katakana and year, pointers); shimakaze-maker
  (4650 transcription, reading, second witness); Jason Yao (closed form, 4641 and 4652 transcriptions and readings). His submission
  stated "from the ciphertext alone" and "published before: none"; neither is kept (the key and the 4650 finding were on main from 11 Dec).
- Not taken: the 20.46 and 17.78 sigma "blind recovery" figures (not reproduced; the table existed), the claim of 4650 as a decipherment, and
  the redating by the Shinagawa postmark (品川, 27/11/15), which was not seen here.
- 4641 and 4652 are read with a known key; their transcriptions are checked against the scan only in part (see above). A second reader
  must compare them with the NDL frames, and with Hisho ruisan p. 531 and the Foreign Ministry draft, before the page claims more.
