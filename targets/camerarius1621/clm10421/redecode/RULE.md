# Rule for the second decode of the three letters of Clm 10421, scans 73-77 (23 Dec 2026)

Written and hashed before the key is applied by script and before the images are opened again.

**Not blind.** The operator (Claude Opus 5.6, for Brice Dudout) had read the numbers, the first decode, both key files, the glosses and the maintainer's comment on
pull request #3066, and had already recognised many words and guessed several codes while reading them. The rule fixes how things are counted; it does not make this a prediction.
The first letter key was taken from glosses in the same volume (scans 497-503). That its 36 numbers shared with camerarius1621 have the same values was found by the maintainer, not by us; a script checks it here.

**Numbers.** The adjudicated numbers of the first work (transcriptions A and B, third reading C), unchanged. Pass 1 uses them as they are.
Pass 2 uses them with the corrections of `corrections.tsv`: one line per number, re-read on the full-size image, with the reason. The hashed transcriptions are not edited.
A correction is allowed only for a number on which a word depends, and only if the sign on the image supports it. The operator knows the expected word when correcting, so every word that needs a correction is at most probable, unless one of the readings A, B or C already had the corrected number.

**Key.**
1. letters: `../../n59-60/key_extension.tsv`, layer "letter" (49 numbers), sha256 b6d6343aeb355bc1831b9bec123c81d6d355c39501493c340d1e9c482c188dbf;
2. codes: `../../key.tsv` (sha256 c74e38e71011ff699e511474e8629cfb6b3a144fb3dad43ce2576a25cc111135), then layer "code" of the same extension;
3. glosses of scans 497-503 of this volume (`../B-mesure-cle/cle-etendue.json`): the numbers that 1 and 2 lack.
A number of the letter table inside a spelled run is a letter.

**Spelled words.** One word = one word of the text.
- sure: every number is read without doubt and the key gives the word with no change (u = v, i = j = y, spelling of the time, any of the languages of the letters, or a name).
- probable: the word needs one named fault: a doubtful number, a number not in the key, one wrong sign, or signs lost at the edge.
- open: everything else.

**Codes.** One code = one word.
- sure: the number is read without doubt, the key gives a value without a doubt mark, and the value fits the sentence.
- probable: the key value is marked doubtful, or the number is doubtful, or the value is guessed from the sentence and from its place in the alphabetical order of the code list. A guessed value is never sure.
- open: no value, or several that fit equally well.
- contradicted: the key has a value and the sentence refuses it. Counted as open unless a guessed value fits (then probable). Each one is reported.

**Share.** (sure) and (sure + probable) over all cipher words, codes included, for each letter. Clear words are not counted.

**Controls** (seed 1622, 5,000 draws).
- C1: at the positions whose number was missing from the first key and is in the new one, the letter given by the two blind text readers of the first work (`../C-lecture/L1.txt`, `L2.txt`; they never saw this key) against the new key. Passed if agreement >= 0.80 and above every key with the values of those numbers shuffled.
- C2: four-letter score in Italian of the runs decoded with the whole letter key, against keys with shuffled values. Same model, texts and bar as test T2 of the first work, which failed: above all shuffled keys and z >= 5. Pass 1 numbers.

**What is not claimed.** No review of the reading is recorded by us. Until someone else reviews it, the state is "decoded, not read".
