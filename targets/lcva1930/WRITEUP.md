# Five telegrams under two Lithuanian legation keys

Sidzikauskas’s Berlin telegrams to Baltrušaitis in Moscow survive as typed copies. The file preserves anonymous period decipherments, some marked incomplete. The Lithuanian Central State Archives preserves the cipher copies, keys and clerk’s sheets together under fonds 671, inventory 1, file 88, already catalogue 4953. The five examples show how the filed tables reproduce the clerk’s work. [Archive file](https://eais.archyvai.lt/repo-ext/view/265205891) · [Period readings and exact scan references](evidence/period.md).

Number the two panels of the 1928 circular in order from 1 to 10. The start row advances by one at each typed group, and the row advances at each letter inside that group. The 30 October 1930 sheet uses the same rule with its own row order. It postdates the two 9 October messages. The clerk cites it when recording the partial readings, and the table used to send those messages remains undetermined. In the clerk’s “reverse” mode, take the entry below the ciphertext column. In the normal mode, look for the ciphertext letter in the row and take the heading over it. Count typed groups across physical lines. [Key tables](keys.tsv) · [Scan index](sources.tsv).

| Telegram | Table and direction | Literal evidence | Exact word slots |
| --- | --- | --- | ---: |
| [6](cipher/6-literal.txt) | 1928, inverse | The replay gives sirit where the clerk has šįryt. The other 21 of 22 letters agree after accents are folded. | 3/4 |
| [8](cipher/8-literal.txt) | 1928, direct | The replay has zcjeriu where the supplemented reading has kurjeriu. The copy carries 301 beside the cipher, the supplement 201. | 3/4 |
| [14](cipher/14-literal.txt) | 1928, direct | The literal matches the clerk’s 26 letters, including kitj. The clerk wrote an a above the j. | 4/5 |
| [98](cipher/98-literal.txt) | 1930, direct | The paper-factory question reads. The terminal vgvuk i also appears in the clerk’s partly deciphered text. | 9/11 |
| [99](cipher/99-literal.txt) | 1930, direct | The travel plan reads. The literal toomet, stvf and gaproaingo differ from the clerk’s tuomet, stff and gaproaingi. | 13/19 |

The count treats every word supplied from the clerk or inferred from context as a hole. It totals 32 exact forms in 43 minimum word slots. In No. 98, the final type could be l or 1. The separate-letter, joined-letter and noncipher alternatives are retained. No. 110, dated 22 October, uses the same question wording. The comparison leaves the verb and any destination in No. 98 open. In No. 99 a second STOP would require two unsupported cipher-letter changes. The literal replays preserve the residue. [Word spans](evidence/word-spans.tsv) · [Exact disputed positions](evidence/witness-positions.tsv) · [Alternative replays](evidence/comparisons.txt).

The clerk also recorded failures for three 1931 telegrams. The shipped script tries both directions of the fixed group schedule with each of the three tables. All six comparisons per message leave the text unread. The October 1931 B grid postdates these spring telegrams. The ciphertexts and outputs are comparison evidence outside the five-text word count. [1931 witness](https://eais.archyvai.lt/iiif/file265205891/book279151644/canvas/p29) · [Failed comparisons](evidence/comparisons.txt).

Run `python3 -I -B replay.py` from this folder to reproduce the literal readings and check the word spans using the Python standard library.
