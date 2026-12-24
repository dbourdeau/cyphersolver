# The ciphertexts

They are not copied here: George Lasry's terms cap copied messages at 50. Each stands on its page of The WWI Cipher Repository, under "Transcript". To rerun `decrypt.py` and `verification/control.py`, copy them by hand into this folder (`.gitignore` keeps them out of commits):

| File to make | Page | Cipher letters | Clear words to mark |
|---|---|---|---|
| `transcription_627.txt` | [image 627](https://www.ww1ciphers.com/message/paaa-rz201-18497-img627) | 196 | at the end |
| `transcription_650.txt` | [image 650](https://www.ww1ciphers.com/message/paaa-rz201-18497-img650) | 258 | none |
| `transcription_669.txt` | [image 669](https://www.ww1ciphers.com/message/paaa-rz201-18497-img669) | 349 | at the start, and the word for "colon" |
| `transcription_675.txt` | [image 675](https://www.ww1ciphers.com/message/paaa-rz201-18497-img675) | 359 | at the start, and the word for "colon" |
| `transcription_684.txt` | [image 684](https://www.ww1ciphers.com/message/paaa-rz201-18497-img684) | 222 | at the start, three times the word for "full stop", and before the last three groups |

Format: plain text, UTF-8. Take the lines of the message itself, without heading, address, signature or note numbers. Keep the groups in small letters, separated by spaces; line breaks are free. Put clear words inside « ». Lines starting with # are ignored.

`decrypt.py` checks each copy before using it: number of letters, and SHA-256 of the letters run together with one | where clear words stand between them. The expected values are in `FINGERPRINTS` in that file.
