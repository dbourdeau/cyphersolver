# Otto von Passau's *Alphabetum Kaldeorum* ownership inscription in Basel, UB, F II 25, f. 121r (c. 1362–1385)

Status: already solved (7 of 7 Latin words, 34 of 34 cipher signs = 100.0% exact mechanical replay in the scribe's own orthography *Iste liber est fratrs Ottonis de Pateuia*). Prior reading by Basel chief librarian Ludwig Sieber (autograph note on front flyleaf `V1v`, late 19th century) and the e-codices catalogue of Universitätsbibliothek Basel.

Open digital facsimile via e-codices (Virtual Manuscript Library of Switzerland): `https://www.e-codices.unifr.ch/en/list/one/ubb/F-II-0025` (f. 121r, image `ubb-F-II-0025_0121r.jp2`, and flyleaf `V1v`, image `ubb-F-II-0025_0000_0001v.jp2`).

## How the cipher works

The two-line ownership inscription at the foot of folio 121r uses the 14th-century ***Alphabetum Kaldeorum*** — the invented monoalphabetic substitution script associated with Duke Rudolf IV of Austria (1339–1365; Bernhard Bischoff, *Mittelalterliche Studien* III, 1981, Type 62), where Latin letters are replaced by reassigned or modified Gothic letterforms and graphic signs (`a = n`, `b = 4/y`, `d = L`, `e = u`, `f = A`, `i = o` with capital barred oval `O_BAR`, `l = 8/γ`, `n = m`, `o = í`, `p = c`, `r = g`, `s = T`, `t = H` [short left cross joined to tall right stem], `u/v = z`). Fourteen base Latin letters (15 distinct sign tokens including capital `O_BAR` for `I`) are attested across the 34 signs of the inscription with zero contradictions.

Worked line (first five words, 25 signs):

```
Cipher:  O_BAR T H U / X8 O Y U G / U T H / A G N H G T / I H H I M O T
Plain:   I     s t e   l  i b e r   e s t   f r a t r s   o t t o n i s
```

Second line (two words, 9 signs):

```
Cipher:  L U / C N H U Z O N
Plain:   d e   p a t e u i a
```

## Statistical evidence

In `control.py`, capital `O_BAR` and lowercase `O` are collapsed to one base class (`14` distinct base classes across `34` signs) and tested against **2,000 random 14-letter monoalphabetic bijections** into the 23-letter medieval Latin alphabet (deterministic seed = 1365):

- **`repo lang/lm (la)`:** spaced score `-2.4506` vs random mean `-6.2454`, sd `0.8294`, **`z = +4.58, p = 0.0005`** (`0/2,000` random keys beat it); continuous score `-5.2207` vs random mean `-6.9832`, sd `0.9042`, `z = +1.95, p = 0.0310` (`61/2,000`).
- **Standalone disjoint classical Latin bigram fallback:** spaced `z = +3.44, p = 0.0005` (`0/2,000`); continuous `z = +3.20, p = 0.0005` (`0/2,000`).

## What was happening

Basel, Universitätsbibliothek, **Codex F II 25** is a 14th-century parchment copy of William of Ockham's *Summa logicae*, explicitly dated 1 February 1342 (copied in Oxford) and later housed in the library of the Basel Franciscans (*Barfüsserkloster*, passing to Basel University Library in 1559). On the closing leaf (f. 121r), directly beneath the table of chapters (*Expliciunt capitula Loyce Okam benedictus deus*), the Franciscan lector and mystical writer **Otto von Passau** (active in Basel c. 1362–1386, author of the widely copied vernacular devotional treatise *Die vierundzwanzig Alten*, completed in 1386) entered his ownership inscription in the *Alphabetum Kaldeorum* cipher popularized in the German-speaking lands during the reign of Duke Rudolf IV of Austria.

## Files

- `transcription.txt`: sign-level diplomatic transcription of f. 121r (34 signs, 7 words).
- `key.tsv`: 15-sign *Alphabetum Kaldeorum* key table (14 base Latin letters plus capital `O_BAR`).
- `decode.py`: standard-library decoder (`--check` regenerates `decryption.txt` and verifies `reading.md`).
- `decryption.txt`: unedited mechanical output of `key.tsv` on `transcription.txt`.
- `reading.md`: diplomatic Latin reading reproducing the scribe's exact orthography (`Iste liber est fratrs Ottonis de Pateuia`).
- `translation.md`: normalized Latin and English translation.
- `replay.py`: adapter for `docs/_replay.py`.
- `control.py`: 2,000-random-key monoalphabetic statistical control.
- `profile.json`: machine-readable target profile.

## Transcription doubts

- `A G N H G T` (Word 4) - read: `fratrs` (for *fratris*); checked: 5x enlarged crop of `ubb-F-II-0025_0121r.jp2`, decode. Six cipher signs stand between the spaces; the second `G` (`r`) is followed directly by `T` (`s`) without `O` (`i`), matching the `[i]` omission noted in the e-codices catalogue.
- `C N H U Z O N` (Word 7) - read: `pateuia` (for *Patauia* / *Patavia*); checked: 5x enlarged crop of `ubb-F-II-0025_0121r.jp2`, decode. While Ludwig Sieber's flyleaf note and the e-codices catalogue normalize the place name to *Patavia*, the fourth cipher sign on the parchment is unmistakably open-topped `U` (`e`, matching `U` in `Iste`, `liber`, `est`, and `de` immediately to its left), not arch-topped `N` (`a`, as in positions 2 and 7 of the same word), recording a minor scribal slip *Pateuia* for *Patauia*.

## Remaining gaps

None; all 7 words (34 of 34 cipher signs) reproduce mechanically at 100.0%.

## Prior art

- Deciphered in the late 19th century by Basel chief librarian **Ludwig Sieber** (1833–1891) in an autograph note on front flyleaf `V1v` of Codex F II 25: *"Die am Ende der vorliegenden Handschrift in Geheimschrift geschriebenen 7 Worte lauten: Iste liber est fratrs Ottonis de Patavia."*
- Recorded in the Universitätsbibliothek Basel / e-codices catalogue description (`ubb-F-II-0025`, citing Sieber and printing `Iste liber est fratr[i]s Ottonis / de Patavia`).
- Searched upstream `targets/`, `catalogue.json`, `results.json`, open pull requests, and medieval-cryptography literature (Bischoff 1981 Type 62); no earlier repository entry found. We welcome corrections or earlier citations.

## Images checked

High-resolution open e-codices facsimiles `ubb-F-II-0025_0121r.jp2` (f. 121r, 2000 x 2938 px, inspected via 3x and 5x grayscale crops) and `ubb-F-II-0025_0000_0001v.jp2` (flyleaf `V1v`, Ludwig Sieber's note) from Universitätsbibliothek Basel / e-codices.

## Provenance and licence

Sign-level transcription, *Alphabetum Kaldeorum* key table, scripts, statistical control, reading, notes, and translation by Andrew Beling (`ajbeling`), with AI agents, released under CC BY 4.0. Source facsimiles viewed via e-codices / Universitätsbibliothek Basel (no images committed).
