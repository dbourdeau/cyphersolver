# Japanese legation, Peking 1900: no telegram to the consul in Tientsin matched with a clear copy sent to Tokyo

Status: tested, negative. No values, no reading.

**Credit.** George Lasry, The WWI Cipher Repository: transcriptions, dates, addressees, and the finding that the telegrams to the consuls share no code word with those to Tokyo ([the code](https://www.ww1ciphers.com/code/japanese-legation-1900)). The clear copies are held by the Diplomatic Archives of the Ministry of Foreign Affairs of Japan and are online at JACAR (B02031920900, B02031926400, B02031941800, B08090179500).

## Test

Nishi, the Japanese minister, wrote to Tokyo in English, and many of those texts survive in clear. His telegrams to the consul in Tientsin use another part of the code, with no known value. If one of them carried the same text as a telegram sent to Tokyo that day or shortly before, it would open that part of the code.

Eight telegrams to Tientsin were chosen by date alone: images [583](https://www.ww1ciphers.com/message/paaa-rz201-18497-img583), [585](https://www.ww1ciphers.com/message/paaa-rz201-18497-img585), [592](https://www.ww1ciphers.com/message/paaa-rz201-18497-img592), [593](https://www.ww1ciphers.com/message/paaa-rz201-18497-img593), [608](https://www.ww1ciphers.com/message/paaa-rz201-18497-img608), [610](https://www.ww1ciphers.com/message/paaa-rz201-18497-img610), [612](https://www.ww1ciphers.com/message/paaa-rz201-18497-img612), [613](https://www.ww1ciphers.com/message/paaa-rz201-18497-img613). Each was paired with the clear copies of about the same date (Nos. 31-35, 43-47).

The test needs no known value. It assumes a one-part English book, in normal or reversed order, and asks whether the alphabetical order of the code words follows that of the words in the clear copy. Pairs, program and criteria were hashed before any of the eight pages was opened, and the program ran once.

## Result

| | Result |
|---|---|
| Long enough to test (12 code words or more) | 5 of 8: images 585, 593, 610, 612, 613 (12 to 21 code words) |
| Best pair | image 612 with No. 43, z = 1.80 |
| Shuffled code words reaching that score | 143 of 200 (none allowed) |
| Other English texts of the same length reaching it | 3 of 200 (none allowed) |

**Negative: no pair passes, and no value is proposed.**

## Reservations

- **The test is weak at these lengths.** In a simulation, a word-for-word copy of 12 to 21 words reached z = 3 in 22 to 64 % of cases, and in 2 to 36 % once 30 % of the words were changed. This simulation at the real lengths was run after the result.
- So the result does not rule out a shared text that was reworded, a text in Japanese, or a two-part book.
- As a check, the same program, given no value, ranked No. 44 first of 14 clear copies for image 611, a match already known (#4086); its score there was only z = 3.2.
- Six other telegrams to the consuls (images 590, 591, 595, 596, 609, 614) were not opened.
- The clear copies were transcribed once, by eye, by an AI agent. The hashes were kept locally, not published.

**What would help:** the copies kept by the consulate in Tientsin, or any clear text of a telegram from Nishi to that consul.
