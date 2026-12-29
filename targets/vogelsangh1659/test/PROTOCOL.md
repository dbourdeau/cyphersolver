# Protocol (written 28 Dec 2026, before any glossed letter was transcribed)

What has been seen so far. The three printed passages (vol. VI, 1723, pp. 175-176, 409) were copied from the page images and read.
The scans of NA 3.01.17 inv. 1555 (30-78) and 1556 were looked at as thumbnails only (1000 px, reduced). On them we saw that other letters
of September and October 1659 carry the same cipher with setting letters and words written over the numbers, and that scan 34 of inv. 1555
has a short decipherment of the letter of 13 September 1659. No number of the glossed letters has been compared with the rule below.
The original of the letter of 29 March 1660 has not been found or seen.

Rule, taken from the printed passages only:
- alphabet of 24 letters a b c d e f g h i k l m n o p q r s t v w x y z (v = u/v, i = i/j/ij in part);
- a setting letter K stands before a passage and holds until the next one;
- 90 stands for K, 89 for the next letter, 88 for the one after, and so on round the alphabet; numbers 24 apart mean the same letter.
  letter = alphabet[(index(K) + 90 - n) mod 24].

Predictions for the printed passages:
- P1 (13 Sept 1659): the setting letter printed G is S in the original; the three numbers printed 23 are 32 (e); 76 in the last word is 79 (f):
  "den heer montagu niet beter als een sweed selffs".
- P2: 76 is 79 (m): "niet rviim" = niet ruijm.
- P3 (setting A goes on): "over het beleidt van v wel ed geklaegt".
- P4 (29 March 1660): M "g[e]corrvmpeerde terlong"; A "heer sid[n]ei"; "geklaegt". The missing letters are missing in the print; the original may have
  a number for e (62-1=61, 37 or 85) after 71 and a number for n (53 or 77) after 87.

Test: numbers under glossed words in letters not used for the rule (inv. 1555, scans 31, 46, 48-50, 54, 61, 67, as many as can be copied).
The numbers are copied from the image together with the word written above; the rule is then applied unchanged with the setting letter as written.
Measure: share of signs whose letter by the rule equals the letter of the gloss (aligned by edit distance; u=v, i=j=y, c=k and s=z counted
separately, both figures given). Pass: at least 0.85 and at least 0.30 above the best of 200 controls (the 24 letters shuffled).
One run on the frozen copy. Later corrections of the copy are given apart.
