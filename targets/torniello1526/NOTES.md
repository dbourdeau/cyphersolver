# Catalogue 4145: Filippo Torniello to Francesco Guicciardini, Casale, 26 September 1526

Status: read (1 of 1 cipher words; 11 of 11 signs).

## What it is

A letter in clear Italian from Filippo Torniello, at Casale Monferrato, to Francesco Guicciardini, the Pope's lieutenant-general with the army of the League of Cognac in Lombardy (Archivio Guicciardini, Carte di F. Guicciardini XXI.11, f. 578r; edition no. 3249). On line 5 one word, a place name of 11 signs, is written in made-up signs. The 2025 critical edition says it is not deciphered between the lines and that its code is not known (PRIOR_ART.md).

Torniello writes that a captain will have 300 or 400 foot soldiers ready in three days and that he will raise 300 more; with them he will go into the Novarese and set himself up in the hidden place, where he will gather as many men as he can, and in the meantime stop the supplies of the Novarese ("fra sto mezo obviaro le victualie del novarexe"). The only thing he hid is where he would base himself.

## The system

Simple substitution, one sign per letter, used for one word. The word is ABCDBEFGHCB in sign names (key.tsv): sign 2 = 5 = 11, sign 3 = 10, six signs once each.

## Reading

ABCDBEFGHCB = BORGOMANERO, a market town in the province of Novara, north of Novara on the road to Lake Orta. It fits the sentence ("andare in Novarexe et meterme in ...").

Method: with 11 signs there are no letter counts to use, but the repeats give the word a fixed shape. The shape was tested against every Italian municipality name of 11 letters (control.py, comuni_11.tsv, 463 names): Borgomanero is the only match, and it lies in the district the letter names. If any one repeat were misread, the looser shapes give no Novarese place (control.py).

## Transcription doubts

- Sign 11 - read: the same sign as signs 2 and 5 (upright stroke on a foot); checked: image, decode, blind sheet TN item 2; read as sign B the word decodes to borgomanero, and with sign 11 different control.py finds no 11-letter municipality at all; it has a small flick at the top and a longer foot that runs under sign 10. Reader 1 judged it the same sign.
- Sign 10 - read: the same sign as sign 3 (hook like a 9); checked: image, decode, blind sheet TN item 3; read as sign C the word decodes to borgomanero, and with sign 10 different control.py finds 3 names, none in the Novarese; its tail joins the foot of sign 11. Reader 1 judged it the same sign.
- Sign 1 - read: a triangle with a tail; checked: image, decode; it gives the b of borgomanero, and it occurs once, so its shape does not affect the pattern.

## Checks

- `python3 replay.py --write`: the key gives borgomanero; decryption.txt written.
- `python3 control.py`: pattern as written, 1 of 463 eleven-letter Italian municipality names (Borgomanero, Novara); with sign 11 different, 0; with sign 5 different, 0; with sign 10 different, 3, none in the Novarese.
- Blind sheet TN (williams_blindcheck_20261217): the answer key was written and its SHA-256 stored on Drive before the sheet was built. Reader 1 answered all five items as the key expects, including the check item (sign 4, a T, is not the same as sign 2).

## Who

William L. L. Williams V (williamsv) directed the work and read sheet TN blind. Anthropic Claude (Duet agent) proposed the reading from the repeat pattern; Anthropic Claude Opus 5.5 checked the signs on the Museo Galileo image, ran the gazetteer test, built the blind sheet and this folder.
