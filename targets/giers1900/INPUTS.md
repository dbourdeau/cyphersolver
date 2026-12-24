# The ciphertexts

The five transcriptions are George Lasry's, copied from his pages of The WWI Cipher Repository with his agreement of 24 December 2026. No image is copied.

| File | Page | Cipher letters | Clear words |
|---|---|---|---|
| `transcription_627.txt` | [image 627](https://www.ww1ciphers.com/message/paaa-rz201-18497-img627) | 196 | at the end |
| `transcription_650.txt` | [image 650](https://www.ww1ciphers.com/message/paaa-rz201-18497-img650) | 258 | none |
| `transcription_669.txt` | [image 669](https://www.ww1ciphers.com/message/paaa-rz201-18497-img669) | 349 | at the start, and the word for "colon" |
| `transcription_675.txt` | [image 675](https://www.ww1ciphers.com/message/paaa-rz201-18497-img675) | 359 | at the start, and the word for "colon" |
| `transcription_684.txt` | [image 684](https://www.ww1ciphers.com/message/paaa-rz201-18497-img684) | 222 | at the start, three times the word for "full stop", and before the last three groups |

Format: the lines of the message itself, groups separated by spaces, clear words inside « ». Lines starting with # are ours.

`decrypt.py` checks each file before using it: number of letters, and SHA-256 of the letters run together with one | where clear words stand between them (`FINGERPRINTS` in that file).
