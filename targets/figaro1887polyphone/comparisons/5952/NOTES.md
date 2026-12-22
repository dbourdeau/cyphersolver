# Le Figaro reversed polyphonic digit notice, 1887-08-14 (catalogue 5952)

## Source & Facsimile
- **Publication**: *Le Figaro*, personal notices (*Petite Correspondance*), 1887-08-14
- **Facsimile crop**: `https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870814.jpg` (SHA-256 `de5fe5cbca83cffc7452cca95017e10eb909b588fe8b490083f52c62cf238fce`, linked in `sources.tsv`; not redistributed)
- **Cleartext framing**: `(none)`
- **Cipher length**: `N = 33` symbols, `V = 9` distinct (`IC = 0.1345`, `H = 2.8269` bits)

## Transcription & Mechanical Decryption
- **Ciphertext**: `28368 2631159 68201 68868 220801 62761`
- **Mechanical decode**: `cehci bfjjhei jaice cecce jacaii jedie`
- **Reading**: Merci lettres, t'aime comme jamais, {Tonie}.
- **Translation**: Thank you for the letters, I love you more than ever, Tonie.

## Paleographical & Cryptanalytic Notes
33-digit six-group notice ('28368. 2631159. 68201. 68868. 220801. 62761.'). Reversing each group individually in left-to-right word order gives 86382=merci, 9511362=l[e]ttres (5 printed for 6 in the second letter, compare 631169->961136=lettre in #5598), 10286=t'aime, 86886=comme, 108022=jamais, and closing signature 16726=Tonie. Cross-referencing #5667 ('62761 6402 12037162...' = 'Tonie sage voudrait...', where '62761' stands in grammatical subject position modified by 'sage') resolves the open 62761 signature noted in targets/figaro1887polyphone.

## Prior art
- Prior reading by Reinhard (`aureleindicia/figaro-cryptogrammes`, `CATALOGUE.md` lines 240–250, Nov 2026); checked in `research/figaro_1887_1888_polyphone/README.md`.
