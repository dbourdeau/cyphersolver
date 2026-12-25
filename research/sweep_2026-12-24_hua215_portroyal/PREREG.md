# HUA 215 inv. 3051, small cipher of p. 133: protocol, frozen before measurement

Exposure: the measurer had seen the quick readings of the earlier scouting note. Not blind.

Key (stated by the writer on p. 133, not fitted): a e i o u = 1 2 3 4 5; 6 7 8 9 = e
(extra figures for e; the exact list is our reading of the machine text); a written letter
stands for the next letter of the alphabet (A for B, B for C). 26-letter alphabet.
Digit 0 is taken as the letter O. Punctuation and spaces dropped.

Copies (words.tsv): "image" = forms read on the page images by the scouting pass (with the key
in mind, so possibly biased; partial words kept partial); "htr" = raw machine transcription
(api.openarchieven.nl), made without any key. No correction of either copy. No new image is
consulted (none stored locally).

Primary statistic: mean log-probability per character of the decoded words under a character
trigram model (add-0.1) trained on the machine text of inv. 3051 without pp. 133, 139, 140.
Controls: 200 random keys (digits 1-5 -> random permutation of aeiou, 6-9 -> e kept,
letters -> random permutation of the alphabet; seed 3051), and the 25 other letter shifts.
Pass: real key above all 200 random keys, on each copy separately.
Secondary: number of decoded words equal to a capitalised word of the same volume (pp. 133,
139, 140 excluded), accents and the letter h ignored; same controls.
A word is reported as read only if the key applied mechanically gives a name; anything needing
a corrected character is labelled a conjecture.
