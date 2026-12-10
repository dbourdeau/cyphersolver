# Protocol, Brent LSM 8932.1.95 and .96 (Maury to Taylor), frozen 9 Dec 2026

Written before any scripted decoding. Hash and RFC 3161 stamp in `freeze/`.

## Disclosure on order
While transcribing item 95 (four short cipher groups) the lead reader tried COMPLETE VICTORY on it by eye before this file existed, because the key is fixed by the brief and the groups are short. That eye trial used the key to suggest the letter under the hole in group 3 and the reading of the Z in that group. Those two letters are therefore marked "key-informed" in the transcription and are scored separately. The blind second transcription (blind2/, made by a helper who saw only the images) is untouched by this. Item 96 had not been decoded by anyone in this session when this file was written; its settled transcription is hashed before decoding (`freeze/settled96.sha256`).

## Cipher rule (fixed)
Vigenere, A=0, plain = cipher - key (mod 26). Key letters advance only on enciphered letters; the key runs on continuously from group to group within one telegram, starting at key position 0 at the first cipher letter of the telegram. Clear words do not consume key. (This is the rule that read maury1864, Maury to Beauregard, 13 Nov 1864.)

## Keys, in this order (first that passes is reported; all are scored)
1. COMPLETEVICTORY
2. MANCHESTERBLUFF
3. COMERETRIBUTION
No other Confederate Vigenere key is documented in our files; none is tried.

## Measures
- Item 96 (a period decoded copy exists: the Rosenbach AMs 434/16 blue decipherment as printed on the museum exhibit): letter agreement between our decode of the settled Brent cipher text and the period clear text, aligned group by group (the period clear word that the group stands for). Pass: at least 75% of all letters, and above the maximum of 1,000 nulls.
- Item 95 (no period decipherment known): fraction of decoded letters covered by a segmentation into English words of length 3 or more from a fixed list (number words 1-20, tens, HUNDRED, THOUSAND, AND, plus /usr/share/dict/words length 3-10). Pass: at least 0.75 and above the maximum of 1,000 nulls.
- Nulls: (a) 1,000 random permutations of the 15 key positions, same text; (b) 1,000 shuffles of the cipher letters of the telegram under the true key. Seed 20261209.

## Reporting
Every disagreement between the decode and the period text is listed and classed: cipher letter error on the sheet (dropped, doubled, wrong letter), transcription doubt, or the period decoder's own guess/emendation. Image-checked readings are marked separately from inferred ones. A miss is reported as a miss.
