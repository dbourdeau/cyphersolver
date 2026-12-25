# Protocol, AGS EST,LEG,1430,169 and 1430,170 (Count of Binasco to Philip III, Genoa, 11 Feb 1600), written 23 Dec 2026
Seen before this file was written: the two PARES records; browser screenshots, at reduced size, of image 1 and image 4 of each piece (upper half). They show three-digit groups with dots, as in EST,LEG,1432,169. No group has been decoded. No decipherment of either letter is known to us: neither record says "Descifrada", and no other Binasco piece of 11 Feb 1600 appears in the PARES list (858 results for "Binasco").
Hypothesis: the cipher is Cp.39, the same as Vivas 1603.
1. Key: key.tsv, 295 values (vivas1603 key.tsv + key_added_after_test.tsv), frozen now. Not changed before the measure.
2. Transcription: images 1 and 2 of each piece, all groups, signs written as in vivas1603 (":" two dots; "_" underline; "^" curl; Z, Q, K, r, a, f, ff; 6t, 2t). Made without decoding, then frozen (hash). Clear words are typed between braces.
3. Second transcription by another agent, given the images and the notation only: no key, no first transcription, no decoded text. Agreement is reported (share of groups equal after alignment).
4. Measure, run once per letter on the first transcription as frozen: measure.py. Marks "_" and "^" ignored. A letter passes if coverage >= 0.70 AND score >= -3.20 AND score > the best of 200 shuffled keys (seed 20261223, values shuffled inside three classes: signs, dotted, undotted) AND score >= shuffled mean + 0.35.
   Bars chosen from vivas1603 decoded with its learning key only: pages 3 and 4 gave -2.93 and -3.03, shuffled mean -3.49 and -3.55, best -3.12; the clear itself -3.16.
5. If either letter fails, no reading of it is published.
6. After the measure: differences between the two transcriptions are settled on the image. New values may be proposed from context, listed apart with their basis; they never enter the measure. Words are counted: sure = every group read from the frozen key and a Spanish word fits; everything else (proposed value, doubtful group, unread group) counts as a gap.
Known weakness: the transcriber also made the key and knows the usual groups. The hashes stay on this machine.
