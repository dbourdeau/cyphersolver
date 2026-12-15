# Frozen test plan: Pietro Cotta's key (Cremona, Biblioteca Statale, ms. Albertoni 97 f. 48r, DECODE R9784) on the slip "per zifra petri cotte" (Milan State Archives, Carteggio Visconteo-Sforzesco cart. 1598 no. 21, DECODE R5495, catalogue 2631)

Written 14 Dec 2026 (about 06:25 UTC) by an AI agent (Claude Opus 5.5), BEFORE the slip was decoded with the key. Local only.

## Why this pair
The slip carries the clear heading "per zifra petri cotte"; the register's sheet f. 48r is headed "1453 die 8 ... marcii / Zifra cum spect.li petro cotta ducali consiliario". Same correspondent by name. Nobody has decoded the slip (upstream sforza1598 lists it under family D, untouched; Gupta's annex has no R5495).

## Material and readers
- Key: Albertoni 97 PDF page 61, right half (image 1754 x 1197, the DECODE rendering). The builder read the plaintext labels only: `VALUES.tsv` (position -> value; alphabet 23+19+6 signs, 11 word signs, 14 null items, 60 vowel-consonant syllables ab...ut, 28 names). Doubtful labels: A1.23 (read "et"), A3.15 (read q), B02 (de or che), B03 (not read, hole), B11 (la Signoria vostra).
- Two blind readers, B and C (each a separate AI agent, Claude Opus 5.5, high effort), each saw only label-free crops of the key's cipher signs and the six cipher lines of the slip, and produced ONE catalogue of shape tokens for key and slip together (`key_catalogue_B.tsv` + `letter_B.txt`; `key_catalogue_C.tsv` + `letter_C.txt`; briefs in `../blindB/BRIEF_B.md`, `../blindC/BRIEF_C.md`). Neither saw values; neither saw the other's work. The builder looked at B's output before C was started but did not change anything in it or in C's brief beyond correcting the crop-overlap figure.

## Decoder (`decode.py`)
Letter token -> the first catalogue position (file order) holding that token -> value. `x?|y` takes x; `?` dropped; `{...}` new shapes are holes; clear text is a break; word gaps are ignored; nulls are dropped; names break the run and are printed in brackets.

## Statistic and null (`measure2.py`, `score.py`, `measure.py`)
Mean character-trigram log-probability per spelled letter of the decode (model from the top 30,000 words of upstream `lang/lexicons/it.json.gz`, sqrt-frequency weights). Null: 1,000 keys made by permuting the spelled values among all alphabet, word and syllable positions (seeds 1-1000). p = share of the 1,000 shuffled keys scoring at or above the real key.

## Calibration (before the run, `calibration2.txt`, plants from upstream sforza1598 R5521 reading, 330 letters, enciphered with each reader's own catalogue)
- Clean plant: z 3.8 (B), 4.5 (C); 0 of 200 shuffled at or above.
- 15% damage (10% swapped, 5% unreadable): B p = 4/200, C p = 0/200.
- 30% damage: B p = 55/200, C p = 1/200.
- The real slip under shuffled keys only (null-only): mean -3.22 / -3.18, max -2.69 / -2.71 over 200.
The statistic has limited power on a slip of about 210 signs; the bar is set to pass the 15% plants and not the 30% ones.

## Pass mark (fixed now)
**PASS if p <= 0.05 in BOTH arms and p <= 0.01 in at least one.** Otherwise a registered MISS, reported first, whatever the decode looks like afterwards.
Secondary, after the run: whether the decodes read as Italian; strict word count by hand (words read in full from the decode without changing a sign, against all words); differences between arms settled on the image only after the run.
One run only: `python3 -I measure2.py it_lexicon_top30000.tsv 1000 VALUES.tsv key_catalogue_X.tsv letter_X.txt` for X = B, C, output to `RESULT.txt`.
