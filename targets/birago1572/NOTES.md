# birago1572: Lodovico Birago to the Duke of Nevers, Saluzzo, February-October 1572 (BnF fr. 3251, nine letters)

Status: read in part (30 Nov 2026). Nine cipher letters of 1572 read with S. Tomokiyo's published Nevers-Birago key, corrected here. By the README read bar (sure words only, 19 Nov 2026), measured with `research/reading_audit/v10_relabel.py`: no. 87 0.900 (it has a decipherment of the time, so this is the check of the key), no. 90 0.870, no. 86 0.834, no. 77 0.848, no. 71 0.760, no. 85 0.757; no. 82 read (no hole); f. 166 read by the short-text floor (6 cipher words, 2 holes); no. 73 decoded, not read. Whole target 711 of 831 measured words (0.856).

Contributed by Brice Dudout (L'Europe chiffrée), with Claude Opus 5.5 agents. **The key is Tomokiyo's**, not ours: Satoshi Tomokiyo, Cryptiana, `nevers.htm`, "Nevers-Birago Cipher (1572)", reconstructed from the decipherment attached to no. 87. What is ours: the transcription, the corrections to the key listed below, and the readings of the letters no one had read.

## Documents

BnF français 3251 (Nevers papers), Gallica `ark:/12148/btv1b9060248g`; Gallica view = folio + 3 for these leaves. Letter numbers are Tomokiyo's.

| doc | date | folios | cipher words | state | read share |
|---|---|---|---|---|---|
| no. 71 | 7 Feb 1572 | f. 139v | 45 | read in part | 0.760 |
| no. 73 | 27 Mar 1572 | f. 144r-v | 35 | decoded, not read | - |
| no. 77 | 9 Jun 1572 | f. 152r-v | 24 | read in part (5 holes, over the floor of 2) | 0.848 |
| no. 82 | 27 Jun 1572 | f. 160r | 4 | read | 1.0 |
| f. 166 | 2 Jul 1572 | f. 166r | 6 | read (floor: 2 holes) | 0.667 |
| no. 85 | 29 Jul 1572 | f. 168r-v | 31 | read in part | 0.757 |
| no. 86 | 27 Aug 1572 | ff. 174r-175v | 208 | read in part | 0.834 |
| no. 87 | 8 Sep 1572 | ff. 178r-179r | 217 | read in part; existing decipherment of the time | 0.900 |
| no. 90 | 2 Oct 1572 | ff. 184r-185v | 233 | read in part | 0.870 |

f. 166 is not in Tomokiyo's list; it is probably his no. 84.

Before the 19 Nov 2026 rule, counting probable words as read ("by sense"), no. 86 came to 201/208 (96.6%), no. 87 to 213/217 (98.2%) and no. 90 to 220/233 (94.4%). Those figures are kept in each reading's Count section. They no longer decide the class.

## Earlier work (anteriority)

- **No. 87:** a decipherment of the time, letter by letter, is on a slip pasted on f. 179r (Gallica view 182). Tomokiyo built the key from it. Our reading of no. 87 is therefore a **verification**, not a new reading.
- **Nos. 77 and 82:** anonymous modern slips loose in the volume (squared paper, Gallica views 154 and 164) decipher these passages in part.
  - The no. 77 slip leaves dots for the signs it did not identify; our reading fills those gaps.
  - The no. 82 slip reads "S. Andrea" where the cipher spells Sanfrè.
- **Nos. 71, 73, 85, 86, 90 and f. 166:** no reading found (Tomokiyo lists them as unsolved, checked 30 Nov 2026).
- **Siblings in the repository:**
  - `targets/birago`: f. 119, 13 Nov 1571, numeric, unsolved; a different system.
  - `targets/birago1571`: G. Lasry's reading of 5 Apr 1571, fr. 3252, with the Ceppo-Nevers key.
- The Ceppo-Nevers letters of 1570-71 in this volume (nos. 6, 11, 18, 45) were also worked and are **not** in this pull request: they are read in part, 40-81%, and need another pass. Tomokiyo's and Lasry's Ceppo keys agree on about 110 signs checked.

## System and key (`key.tsv`)

- **Writing:** Italian, symbol substitution, word division not kept.
- **Letters:** a few homophones (a, e) and signs for doubled letters (ll, ff, tt, bb).
- **Word signs:** che, per, quello, di, del, non, questo, questi, ancor, Sua Maestà.
- **Two-digit codes:**
  - from Tomokiyo: 85 Carmagnola, 86 Turino, 89 Ugonotti;
  - from the no. 87 slip: 8 Re, 47 M. di Bellegarde, 50 Francia, 88 cattolici;
  - no value: 53, 58, 67.
- **Marks:** signs at the edge of a passage are marks, not letters.
- **Source column:** `key.tsv` gives the source of every value: T = Tomokiyo; T* = Tomokiyo's sign with its value corrected here; 87s = the slip of no. 87; R = read here, with the number of occurrences.

Corrections and additions to Tomokiyo's table, each with its occurrences:
- The **o-sign (ɳ) is o, not i**: 10 cases in no. 87 (loro, tolto, sono, suo, può, comando, Ravello, di modo, esendo). The clerk who wrote the slip read i, and the key took that value from the slip.
- The **double cross has two forms** at full size on no. 87: thin with horizontal bars = e, thick with slanted bars = n (12 cases checked, no counter-example).
  - The transcriptions of the other letters do not separate the two forms. There every double cross is coded `#?` (e|n) and read by sense.
  - No. 90 was first coded with the split. The independent review found the reading taking the thick form as e, so no. 90 was recoded `#?`.
- **Barred b (б)** is the conjunction e when alone (8 cases: nos. 77, 82, 86, 90, f. 166) and p inside a word.
- The **= sign is f** (fratello, fastidio, Sanfrè; once s).
- The **4** is g or t (servigio / servitio): open.
- **Small o** = q/c; **looped cross** and **p with a loop** = a; **m with a tilde** = ll.

Signs the key gives two values (d|s, p|e, g|t, f|s, e|n) appear in the decryption as `(d|s)`. The reading picks one by sense, without a mark, since both values are the key's. Every letter the key does not give is marked in the reading, as `[x]` or `[?x]`.

## Files

- `texts/<doc>_signs.txt`: transcription codes, one manuscript line per line.
- `texts/<doc>_decryption.txt`: `python decode.py texts/<doc>_signs.txt`, the unedited output of `key.tsv`.
- `texts/<doc>_reading.md`: Italian reading, English translation, notes and counts.
  - Spelling of the cipher kept; clear text around the cipher in ⟨angle brackets⟩ (`clear_markup` in the profile).
  - `[?word]` = probable; `wor[d]` = letters supplied; `[...]` = unread word; `[47 = M. di Bellegarde]` = a code valued by `key.tsv`.

## Transcription doubts

- ◬ dotted delta (no. 86 f. 174v V16, before "nome"): read [...]; checked: image, decode. If it is the barred delta it is "questo"; if plain, g, which gives no word. Left on the review sheet.
- Looped cross (no. 86 V11 end, "po?uti"): read [...]; checked: image, decode. The sign is rubbed; if it is l, "polluti". On the review sheet.
- Cross (no. 86 V12 end, name "m?nin" after Costanzo Cordero): read [...]; checked: image, decode. On the review sheet.
- `y` open sign (no. 90 A11, "di lui ‹y› non anche buono"): read [...]; checked: image, decode. If ɩ, "e". On the review sheet.
- ψ (no. 90 B1, "Altramente ‹ψ› per conto"): read [...]; checked: image, decode. On the review sheet.
- Dotted delta (no. 90 B5, "che ‹Δ̇› del tutto"): read [...]; checked: image, decode. Barred delta = "questo" or a mark. On the review sheet.
- First sign of `Pk il N8 n9 A` (no. 90 B7, after "favorise"): read [...]; checked: image, decode. It holds code 8 = Re ("ai [Re] na"); the first sign is a or l. On the review sheet.
- Double cross, thin or thick (all letters except no. 87): read by sense as e|n; checked: image (no. 87 at 1:1), decode. Not separated in these transcriptions.
- `z3`, the word sign "non" (no. 90 A11 [?soggetto], s2:L2 [?Cengio]): read as letters in two words; checked: image, decode. This conflicts with the key; both words stay probable.
- 4 (no. 90 A11 "so4etto", B4 "servitio"): read g in one place and t in the other; checked: image, decode. Open.
- `t pi M~ L H` (no. 87 f. 178v l5): read "mollie" (*la moglie*); checked: image, decode, the slip of the time ("lamossi").
- Line ends of nos. 71 and 85: in the gutter; checked: image. Left as holes.

**Blind review sheet:**
- **Content:** the seven review-sheet signs above, plus 3 hidden controls (π, ∞, θ from f. 185r).
- **How it was built:** the rule was hashed before the thumbnails were made (sha256 `1f5fd409…afc31a`). Options are forms written by the same hand; neighbouring text is blurred.
- **Status:** prepared for Brice Dudout on 30 Nov 2026, not yet answered.
- **Scope:** it has fewer than 8 target signs, so it gives no `sign_check` record.
- **Scoring rule:** if 2 or more controls are missed, the sheet is not used. A call on a sign's shape can at most turn a `[?]` into a read word, and NOTES.md will then give the counts before and after.
- **Images:** Gallica images ("Source gallica.bnf.fr / BnF"); none is included here.

## Review

On 30 Nov 2026 an independent Claude agent, which had not written the readings, reviewed the texts against the decryptions (decode.py re-run, identical output).
- **Grades:** no. 87 A, no. 77 A, no. 82 A, f. 166 A; no. 86 B, no. 90 B, no. 71 B, no. 85 B; no. 73 confirmed "decoded, not read".
- **Corrected after the review:**
  - "la mollie" (his wife) in no. 87, where the reading had a hole;
  - spelling normalisations, now as ciphered (alteze, pasate, affetionatisimo, disimuli, baro[n]e);
  - o[?c]casione (no. 77) and contrapesarn[e] (no. 71);
  - the translation of no. 86 V4;
  - the double cross in no. 90 (see above).
- **Open:** z3 in no. 90, and "temeno" (perhaps "né meno") in no. 90 passage 5.

## Credits

- Key: Satoshi Tomokiyo, Cryptiana (https://cryptiana.web.fc2.com/code/nevers.htm).
- Decipherment of the time on no. 87 (BnF fr. 3251 f. 179r).
- George Lasry, for the 1571 sibling (fr. 3252, `targets/birago1571`).
- Transcription, key corrections, readings: Brice Dudout with Claude.
