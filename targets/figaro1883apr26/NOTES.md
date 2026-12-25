# P. 37. B. cipher notice in Le Figaro, 1883-04-26 (Catalogue #5794)

Status: read in part (4 of 7 words = 57.1% supported purely by repeated symbols, 25 of 30 units; 3 words containing the 5 singleton inferred signs 38, 37, 120, 14, 12 counted as holes; first published reading on the dates found, 21 Dec 2026, see PRIOR_ART.md).

## Source & Facsimile
- **Publication**: *Le Figaro*, personal notices (*Petite Correspondance*), 1883-04-26, BnF Gallica `ark:/12148/cb34355551z/date18830426`.
- **Facsimile crop**: `https://www.apprendre-en-ligne.net/crypto/Figaro/1883/18830426-P37.jpg` (SHA-256 `fb1e731efe509171779526d75ad711ddbe41576f365096b123a1fde0f6869b05`, linked in `sources.tsv`; shown on the write-up page as `docs/figaro1883apr26_notice.jpg`; the terms of use of the crop itself were not checked).
- **Cleartext framing**: `P. 37. B. — Huit francs la ligne, 13. —` (*Eight francs a line*, referring to *Le Figaro*'s classified line rate, followed by passage selector `13.`).
- **Cipher length**: `N = 30` numeric tokens, `V = 12` distinct (`IC = 0.0805`, `H = 3.3362` bits).

## Transcription & Mechanical Decryption
- **Ciphertext**: `38 37 7 / 6 3 7 2 9 6 120 2 4 14 10 4 7 6 3 7 7 / 10 3 12 2 9 3 10 4 4 10`
- **Mechanical decode**: `jys / uisaluganoensuiss / eitalienne`
- **Reading**: `{J'y} suis, à {Lugano}, en Suisse {italienne}.`
- **Translation**: I am there, in Lugano, in Italian Switzerland.

- **Word count (22 Dec 2026)**: the sentence has 7 words (*J'y* counted as one): *suis*, *à*, *en*, *Suisse* rest on repeated signs only; *J'y*, *Lugano*, *italienne* are holes. The earlier figure, 6 of 9, counted *suis* and *Suisse* twice each, because the printed lines break inside them (`s / uis`, `suiss / e`). The replay adapter now joins the three printed lines before counting.

## Paleographical & Cryptanalytic Notes
The three April 1883 `P. 37. B.` notices (`#5793` on 21 April prefixed `53-`, `#5794` on 26 April prefixed `13. —`, and `#5796` on 30 April prefixed `51 —`) may use a keyed-passage first-occurrence character-position cipher (hypothesis only — sibling notices `#5793` and `#5796` do not read under `#5794`'s table): the leading integer (`53`, `13`, `51`) selects a numbered passage in an agreed text, and each subsequent integer encodes a plaintext letter by the 1-based character index of its first occurrence in that passage. Within a single notice, this reduces to a strict 1-to-1 monoalphabetic substitution where common French letters carry small indices (`2=a, 3=i, 4=n, 6=u, 7=s, 9=l, 10=e, 12=t, 14=o`), medium-frequency letters carry mid-range indices (`37=y, 38=j`), and rare letters carry large indices (`120=g`, paralleling outliers `109, 138` in sibling `#5793`).

All seven repeated symbols (`2, 3, 4, 6, 7, 9, 10`, covering 25 of 30 tokens) are strictly invariant. Within the body, `12=t` is locked by `i[t]alienne` and `120=g, 14=o` are locked geographically by `Lu[g]an[o] en Suisse italienne` (Lugano being the principal city of Italian-speaking Switzerland). Statistical control (`control.py`, 5,000 random key permutations against `lang/lexicons/fr.json.gz`) passes with `0/5,000` exceedances (`z = 3.79`).

## Transcription doubts
- **Passage selector prefix (`13. —`)**: read: unenciphered passage/line key selector (paralleling `53-` in `#5793` and `51 —` in `#5796`), excluded from the 30-token cipher stream; checked: image, decode.
- **Opening two singletons (`38, 37`)**: read: `{J'y}` (`38=j, 37=y` strict 1-to-1 reading, marked `inferred` in `key.tsv`; alternative `Je` if `37` were an unreduced second homophone for `e` yields the same sense; Navarro Leiva leaves both numbers unresolved, mentions *Ch[ère]* as possible, and notes that they may belong with the *13* before them); checked: image, decode.

## Remaining gaps
- Five singleton inferred signs (`38=j, 37=y` in `{J'y}`, `120=g, 14=o` in `{Lugano}`, and `12=t` in `{italienne}`; 3 words / 5 of 30 units) - blocker: too-short; each occurs only once in this notice and cannot be independently confirmed without locating a second witness in the same table.

## Escalation
- [x] siblings: Analyzed sibling `P. 37. B.` notices `#5793` (`53-`, `N=16`, outliers `109, 138`) and `#5796` (`51 —`, `N=12`, all distinct), which switch passage selectors and therefore use distinct per-passage tables too short for standalone uniqueness. Daniel Navarro Leiva tested the same on 22 Dec 2026 with the same result (Round 4 notes, Finding 18): his key of the 26 April notice does not read either sibling.
- [x] clear-pages: Read clear French framing `P. 37. B. — Huit francs la ligne, 13. —` directly on the crop.
- [x] known-keys: Checked `catalogue.json`, `Dani-Navarr0/Ciphers`, `aureleindicia/figaro-cryptogrammes`, and Didier Müller's *Non décryptées* (1883); no earlier solution found (a parallel reading by Navarro Leiva followed on 22 Dec 2026, PRIOR_ART.md).
- [x] print: Verified directly against Didier Müller's Gallica crop `18830426-P37.jpg` (SHA-256 `fb1e731efe509171779526d75ad711ddbe41576f365096b123a1fde0f6869b05`).
- [x] key-rebuild: If the passage-key hypothesis is right, first-occurrence positions constrain the opening of passage 13 to `_ a i n _ u s _ l e _ t _ o ...` (e.g. *Vaincus...*); 5,000-trial control passes (`0/5,000` exceedances, `z = 3.79`).
- [x] retry: Verified full 30/30 token alignment in `docs/_replay.py --check` (`0%` unmarked). Write-up pass of 22 Dec 2026: the three `P. 37. B.` crops were opened and compared with the figures; the table puts no word into 5793 or 5796, so the five signs keep a single witness each.
- [ ] physical: Printed newspaper available on BnF Gallica; no manuscript archive exists.
