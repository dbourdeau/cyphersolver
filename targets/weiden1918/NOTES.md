# weiden1918: postcard to Betty Kögner, Weiden to Mitterteich, 20 May 1918

Status: read. 11 of 12 words in cipher (one sign at the edge of the envelope is open; the floor for short texts is used).
Method: key recovered from ciphertext-only, with the clear words around the groups as a guide.
Catalogue: 5474.

[HCPortal record 1064](https://crypto.hcportal.eu/dashboard/cryptograms/1064), postcard collection of Tobias Schrödel. The scans are linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [German](reading.md) · [English](translation.md) · [check](verify.py)

## What it says
The card is in plain German ("Liebe Babet") except nine groups. The groups hide little: "mit ihrer besseren Hälfte", "Grüße an sie", the name Anton, and "Mitterteig und Weiden hogleben", a cheer for the two towns of the postmark and the address.

## The cipher
One sign for each letter: figures, + for i, - for n, and a few drawn signs. The root sign v stands for t (6 times), h (3 times) and l (once). On the scan these are drawn a little differently, so the writer may have used three signs; ten examples are too few to say. ä and ü are the signs for a and u with two strokes above.

## Test
`python verify.py`: 63 signs, every letter of the reading is a value of the key. There are few signs for the number of values: six signs of the key occur once, and v stands for l once. What supports it is the clear text. The groups fit after *Viele*, after *Von* and before *habe ich auch eine Karte bekomen*, and *und* joins the two towns that stand on the postmark and in the address. No name or word was put in from outside. No statistical test was made: the text is too short.

## Transcription doubts
- C3, last sign - read: 2; checked: image, decode (it would be e, and no word follows from it); on the clover leaf at the edge of the envelope, not clear
- C3, fifth sign - read: 5; checked: image, decode; clear, gives the s in *Hälfste*
- mark before C8 - read: no sign of its own, only the dot that ends *Weiden*; checked: image, decode; the contributor reads `!` there

## Limits
- All readers are AI models. No person has compared the signs with the scan.

## Remaining gaps
- last sign of C3 - blocker: illegible; at the edge of the glued envelope

## Escalation
- [x] siblings - no other card to Betty Kögner known
- [x] clear-pages - both sides read
- [x] known-keys - not needed
- [x] print - see Prior work
- [x] key-rebuild - every sign has a value
- [x] retry - every group looked at again on the scan

## Prior work
hcsolve (JOPPA5) has a [partial attempt](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-1064/SOLUTION.md) of 3 November 2026: seven groups, e for 2, no reading. No solution was found on HCPortal or in its AI register (24 December 2026).

## Credit
Vincent Johansson (OrjanLax345), issue #3463, 23 December 2026: transcription, key and reading, made with Google Gemini, MIT licence. Lead: catalogue 5474.
