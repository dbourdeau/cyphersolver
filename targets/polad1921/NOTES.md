# Telegram "To Polad O Dublin" from Limerick, copied by I.R.A. intelligence, December 1921 (`polad1921`)

Status: read in part. 16 of 23 cipher words (70%) by the key alone. Six more words have one wrong letter each in the typed copy and are clear by sense; the last two letters, YE, are not explained. Only the telegram itself could settle them, and none is known.
Key state: complete.

[Cipher](transcription.txt) · [key](key.txt) · [script](decode.py) · [key output](decryption.txt) · [reading](reading.md)

## Document

Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE/MA/CP/5/2/1 (xciv), [PDF p. 94](https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_01.pdf#page=94): Headquarters, 2nd Southern Division, I.R.A., Intelligence, No. L 50, 6 December 1921, stamped 9 December 1921. Para. 6, "Following messages have been received", has two: (a) a police message, H.C. Mitchelstown to the sergeant at Galbally (another cipher; see `targets/aerial1921`), and (b) this one: "To Polad O Dublin. FK80 C292 groups twenty one [105 letters] Forker Limerick."

The message has no date of its own. "Polad" and "Forker" are not identified; that Polad is the Police Adviser's office is a guess of the contributor. No image is copied here.

## What it says

"Most damning evidence found on both, and sent you yesterday. Harrison's papers to be sent today. Hehir proved Brigade I.O." I.O. is taken as intelligence officer. Who "both", Harrison and Hehir are, and which brigade is meant, is not known.

## Key

Single columnar transposition with 16 columns, keyword IRISHPARLIAMENTS (Irish Parliaments). 105 = 6 x 16 + 9, so the first nine columns have seven letters and the others six. No substitution.

## How it was read

Andrew Sabo, with Claude, issue #4302 (26 December 2026). Letter counts fit plain English with the letters moved. A search over column widths 2 to 30 gave readable English at width 16 only. The keyword was found afterwards: among phrases of one to three words with 16 letters, one has exactly the recovered order.

The score of the search alone does not single out the reading: 20 shuffles of the message did as well or better, because six letters are wrong (contributor). An earlier single-columnar test of ours missed it (`targets/aerial1921`).

## What was checked

The review of 26 December 2026 (an AI agent):

- compared all 105 letters with the page: no difference;
- ran the key: 99 of 105 letters; 17 of 23 words, of which YE has no meaning and is not counted; of seven words looked for, all are there, against at most two in 20,000 random orders of the columns (`python decode.py --check`).

The contributor's search over widths and phrases was not run again. No person has checked the reading.

## Transcription doubts

- none in the reading of the page: clear typing. Six letters of the typed copy are wrong (place in the cipher, typed, needed): 14 U for V; 55 D for O; 59 Y for V; 62 P for R; 82 N for U; 83 Q for R. That the copy was typed from a handwritten form is the contributor's inference.

## Remaining gaps

- one letter each in *evidence*, *both*, *you*, *yesterday*, *Harrisons*, *proved* - blocker: needs-physical-access (wrong in the I.R.A. copy, the only one known)
- YE at the end - blocker: too-short (perhaps filling to make 21 groups; a guess)

## Escalation

- [x] siblings: no other message with this key is known; the other intercepts of these papers are police alphabets and army Playfair (aerial1921, cahir1921, oxfords1921, mullinahone1921)
- [x] clear-pages: the rest of the page is in clear and does not speak of this message
- [x] known-keys: not needed
- [x] print: web searches found no earlier reading (contributor). Not checked: Mahon and Gillogly, *Decoding the IRA*; the witness statements of the Bureau of Military History
- [x] key-rebuild: complete
- [x] retry: whole text decoded with the keyword

## Provenance and licence

Transcription, key and reading: Andrew Sabo, with Claude, issue #4302, CC BY 4.0. `decode.py` was written by the review.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- ["Forker", Limerick, to "Polad", Dublin, December 1921](https://www.ww1ciphers.com/m/15282). 74% of the words of his text stand without brackets. Our own key on our own transcription gives 74% letter for letter. State kept: no higher state by our count.
