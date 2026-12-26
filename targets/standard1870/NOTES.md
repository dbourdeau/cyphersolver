# Three personal notices in The Standard, London, 4, 12 and 16 February 1870 (`standard1870`)

Status: read. Three texts with one key: 21 of 23, 8 of 10 and 15 of 16 cipher words by the key alone; the floor for short texts is used for each.
Key state: complete (26 letters, thirteen swaps).

The Standard (London), p. 1, col. 2: Friday 4 February 1870 (third notice of the personal column), Saturday 12 February 1870, no. 14206 (second notice), Wednesday 16 February 1870 (first notice). Charles Babbage copied the notice of 12 February: British Library, Add MS 37205 f. 227. Satoshi Tomokiyo published that copy as unsolved ([article](https://cryptiana.web.fc2.com/code/babbage2.htm), item 11, where the paper is called the Evening Standard).

[Cipher](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [reading](reading.md)

## What they say

Two people use one alphabet in three notices, all headed "E."; those of 4 and 16 February end "V.". One gives thanks for a letter and will send a ring on Valentine's day, or for the birthday; one answers "How kind of you darling to send a ring"; the last says "Am not going to sell. Trust my good reason for having sent ring. Best love, darling." Who they were is not known.

The heads and ends are printed as initials. With the key E. would be A. and V. would be R.; nothing shows which is meant, so they are left as printed and not counted.

## Key

Simple substitution, reciprocal:

    plain   a b c d e f g h i j k l m n o p q r s t u v w x y z
    cipher  e j y p a n k t s b g w x f q d o v i h z r l m c u

21 letters occur in the messages. C, J, Q, X and Z do not; they follow from the swaps and are in Tomokiyo's complete alphabet.

## How it was read

Andrew Sabo, with Claude, issue #4203 (26 December 2026; solved by 23 December). Searches on Babbage's copy gave nonsense: against the print the copy has three slips in the message and lacks the signature. The notice in the newspaper itself reads as a simple substitution. The key from its 30 letters was then applied to two more notices found in the same column; four further letters followed from their words and keep the alphabet reciprocal.

Tomokiyo's article of 24 December 2026 gives the solution with Sabo's name, the two other notices and the complete alphabet.

## What was checked

The review of 26 December 2026 (an AI agent) ran the key: 44 of the 48 words of the messages and 193 of 197 letters (`python decode.py --check`), opened Tomokiyo's article and compared the texts with it. The newspaper pages are behind a library login and were not seen. No person has checked the letters for this folder.

## Transcription doubts

- *a* in "send a ring" (4 February) - read: [a], not in the cipher; checked: image (contributor), decode, transcription (article); the article has "iafp e vsfk" (*send a ring*). In the contributor's crops line 1 ends "iafp", line 2 begins "vsfk", and no "e" is seen; an "e" lost at the line end is not ruled out. It changes no other word.
- fourth letter of *thousand* (4 February) - read: g; checked: image (contributor), decode; g is read where the key needs q (Htgziefp: the key gives thkusand).
- last letter of *your* before *birthday* (4 February) - read: f; checked: image (contributor), decode; f is read where the key needs v.
- *of* (12 February) - read: "qu"; checked: image (contributor), decode; the key needs "qn"; n and u can hardly be told apart in the scan.
- *sell* (16 February) - read: "ieww"; checked: image (contributor), decode; the key needs "iaww". SAIL ("iesw") is also one letter away and is not excluded until a sharper copy is seen.
- the capital of *Going* and *Good* (16 February) - read: K; checked: image (contributor), decode; it looks more like R than K. It is taken as K, the only letter that gives words, and is counted as read.

## Remaining gaps

- the signature *Tqkwep* of 12 February - blocker: too-short (the key gives HOGLAD; "so glad" would need another first letter)
- four letters in *thousand*, *your*, *of* and *sell* - blocker: illegible (small type; printer's slips or look-alike letters, not to be told apart on the scan)

## Escalation

- [x] siblings: page 1 of The Standard searched by machine-read text for the commonest cipher words, 1 July 1869 to about late September 1870 (18 issues without text): only these three (contributor)
- [x] clear-pages: none
- [x] known-keys: not needed
- [x] print: only Tomokiyo's article. Not checked: J. Palmer, *The Agony Column Codes & Ciphers* (2005)
- [x] key-rebuild: complete
- [x] retry: all three decoded with the full key

## Provenance and licence

Text, key and reading: Andrew Sabo, with Claude, issue #4203, CC BY 4.0. `decode.py` was written by the review. The Gale page images are not reproduced.
