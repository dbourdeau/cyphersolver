# Rule for decoding f. 5r, written before the decoding was run
1. Input: f5_ciphertext.txt, key_f4.tsv, nomenclator_f4.tsv, as hashed below. None is changed afterwards.
2. Numbers 1-90 take the letter of the key. The six signs under "Otiosa" are dropped. SUN = König in Schweden, O = Reichs Cantzlar.
3. Three-digit numbers are not in the key. They are dropped as nulls, because on f. 8r the group 150 follows the glossed word
   "geistliche" and carries no gloss. This is an inference, not a line of the key.
4. Doubtful copies (38?/58, 510?/518): both values are decoded and shown. The first is the copy, the second the alternative.
5. Check of the key on f. 8r: the ten glossed groups must all agree.
6. Control: 5000 keys with the 90 letter values shuffled over the 90 numbers (seed 1672), score = mean log-probability per letter
   under a character trigram model trained on a German text of 1655 (Merian). Pass = true key above all 5000. Reported once.
7. Words are then divided by sense and graded sure / probable / unresolved. A word is sure only if every group gives it
   without a change; a word that needs a changed digit, an added letter or the alternative of rule 4 is at most probable.
   Two counts are given, with and without the names written by a single sign. 95 % sure = read; 60 % = read in part; less = decoded, not read.
8. f. 6 (a slip, view 004) may hold a clear text. It has been seen only as a thumbnail, not read. It is opened only after the output is hashed.
What was already seen when this was written: while the key was being copied, the first word of each of the first two groups
("Gott", "gebe") and the ending "-verrichtung" were recognised by eye. The test is therefore not blind for these.
