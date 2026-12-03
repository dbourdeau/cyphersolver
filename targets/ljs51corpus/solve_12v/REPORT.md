# 12v.8 and 12v.11: the two verses "each in a different pen", read (1 Dec 2026)

## The ciphers

f. 12v l.4-7 introduces them: Shaykh Shihāb al-Dīn al-Mutarjim brought them, saying he had written them for the
master al-ʿAlāʾī, "who solved it and wrote nothing on it; they are two verses, each verse in a different pen, to make it
harder". So the manuscript carries no plaintext. 12v.8 (l.8-10) is the first verse, 12v.11 (l.11-13, after والثاني)
the second.

Transcription re-read on the master TIFF (image 0084_0029; crops in `output/ljs51/crops/v12/`, git-ignored). It agrees
sign for sign with the earlier inventory (`keys_eye/12v.*.json`, labels kept), with two additions for 12v.11: a 34th
sign at the gutter end of l.12, a ring with a curl and a top stroke in greyer ink (the form of S1), which the earlier
inventory left out; and S16 (a stem with one dot) confirmed as a letter, not a divider.

- 12v.8: 41 signs, 17 sign classes (16 after the catalogue review merged S14 into S7), 9 groups of 6,5,4,5,4,5,2,4,6.
- 12v.11: 34 signs, 17 sign classes, 9 groups of 4,2,7,4,3,4,4,4,2 (two groups run over a line end).

## What failed

1. The f. 13r l.5-7 verses (the plaintext of 46v.11 + 13r.1, same theme, same addressee) as a second encipherment:
   word lengths and repeat pattern fit neither chain in either pairing.
2. Every Arabic passage in the chain records, the page pass and the translations (`search.py`; 3,929 passages,
   59,098 words): no run fits by group lengths within one letter per group.
3. Exact word-length plus isomorph search over the poetry corpus (`poetry_search.py`): nothing, because the
   corpus file drops many initial alifs and hamzas (ذلال for إذلال, ن for أن).

## What worked

`letter_isomorph.py` and `tolerant.py`: the sign sequence against the continuous letter stream (word boundaries
ignored), counting violated constraints (equal signs on different letters, different signs on equal letters) at every
position of the classical Arabic poetry corpus (`lang` model ar-classical-poetry: 788,143 verses, 30.1 million letters)
and four Mamluk corpora.

- Control: the 46v.11 + 13r.1 cipher (77 signs, known plaintext 13r l.5-7) planted in the stream comes out at 12
  violations; the next best position has 46.
- 12v.11: best position 5 violations, next 11: تقول سل المعروف يحيى بن أكثم فقلت سليه رب. The 5 violations are all in
  بن أكثم, where the 33-sign inventory lacked the gutter sign; with it (and ابن spelled with alif) every sign fits.
- 12v.8: no exact hit, but the corpus line before the 12v.11 verse is its first verse: تكلفني إذلال نفسي لعزها وهان
  عليها أن أهان لتكرما, word lengths 6,5,4,5,4,5,2,4,6, equal to the cipher's groups.

The piece is a two-verse epigram (ṭawīl) attributed to ʿAbd al-Ṣamad ibn al-Muʿadhdhal (Basra, d. c. 240/854–5), on aldiwan.net
(the Ashaar dataset's source), whose record links the Abu Dhabi diwan site (https://poetry.dctabudhabi.ae/diwan/poem/53826;
the site did not resolve on 1 Dec 2026). Death date: Arabic Wikipedia (c. 240/853). Not
checked against a printed edition. Exactly two verses, as the compiler says (وهما بيتان).

## Keys (`verify.py`, `write_keys.py` → `keys_eye/12v.8.json`, `keys_eye/12v.11.json`)

- 12v.8: 41 signs = 41 letters, 9 groups = 9 words. One key for 40 of 41 signs. S15 (a bowl with three dots) is alif in
  اهان and lam in لتكرما: one slip, or a second value. Alif has three signs (S7, S14, S15). Key: S1 ت, S2 ك, S3 ل, S4 ف,
  S5 ن, S6 ي, S7 ا, S8 ذ, S9 س, S10 ع, S11 ز, S12 ه, S13 و, S14 ا, S15 ا/ل, S16 ر, S17 م.
- 12v.11: 34 signs = 34 letters, 9 groups = 9 words. One letter per sign except S1, which writes ت twice and ث once
  (dots not distinguished); ي has two signs (S11, S13). Key: S1 ت/ث, S2 ق, S3 و, S4 ل, S5 س, S6 ا, S7 م, S8 ع, S9 ر, S10 ف,
  S11 ي, S12 ح, S13 ي, S14 ب, S15 ن, S16 ك, S17 ه. The cipher stops at رب: the end of the verse, يحيى بن أكثما, repeats
  the name of the first hemistich and is not enciphered.

Many 12v.11 signs are Arabic letter shapes used for other letters (ع-shape = و, ص-shape = ل, و-shape = م, ح-shape = ع,
ط-shape = ر, ب-shape = ف, ٨ = ح); the س comb keeps its own value. No system (shift or abjad rule) was found.

## Status

Both ciphers read in full from an external plaintext (outcome method: key recovered based on plaintext from external
sources). The plaintext is not in the manuscript and no modern reading of LJS 51 prints it.
