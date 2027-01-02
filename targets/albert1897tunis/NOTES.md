# albert1897tunis: 15 AOUT, (signed Albert) in La Dépêche tunisienne, 13 July 1897

Status: **read**
Key state: recovered

Not in the catalogue. Previously listed as an unread OCR row (`original_id = 10494`) in `research/audit_2026-12-13_french_shifts/review.tsv`. *La Dépêche tunisienne* (Tunis), *Petite Correspondance*, BnF Gallica. No archival scan is redistributed here.

- Tuesday 13 July 1897 (Numéro 2580), p. 4, headed `15 AOUT,`, [bpt6k579358v](https://gallica.bnf.fr/ark:/12148/bpt6k579358v/f4.item): 236 ciphertext letters (21 distinct symbols), 43 of 43 cipher words exact (100.0%, 0 holes), read.

43 of 43 cipher words read verbatim from the recovered key (100.0%), 0 holes, 0 unmarked diffs. Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, in open GitHub issues/PRs, or on the web. The notice appeared as an unread Caesar-shift audit row (`original_id = 10494`) in `research/audit_2026-12-13_french_shifts/review.tsv` because the cipher is a non-Caesar monoalphabetic substitution rather than a simple shift.

## The key

Strict 21-letter 1-to-1 monoalphabetic substitution (`key.json`):

```
Plain:  a b c d e f g h i j l m n o p r s t u v z
Cipher: q p s r u t w v y x z b c d f k n g e h l
```

Five plaintext letters (`k, q, w, x, y`) do not occur in the notice.

## Why the key is right

- **Exact 1-to-1 bijection over 236 letters:** One 21-letter monoalphabetic bijection decodes all 43 cipher words (236 ciphertext letters, 11.24 tokens per symbol type) verbatim into connected, idiomatic standard French with zero spelling errors, zero holes, and natural historical context (the reference to meeting "today or tomorrow in the crowd" matches the 14 July Bastille Day celebrations announced on page 1 of the same Tuesday 13 July 1897 issue of *La Dépêche tunisienne*).
- **Control 1 (2,000 random 21-letter bijections on frozen repo French LMs via `control.py`):**
  - `fr-modern.o4.ns`: real = `-1.8438`, random = `-8.0958 ± 0.6762`, `z = +9.25`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-1.4482`, random = `-9.4579 ± 0.6256`, `z = +12.80`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by the same SA optimizer on `fr-modern.o5.sp` via `control.py`):**
  - `fr-modern.o5.sp`: real = `-1.4482`, synthetic SA mean = `-6.0863 ± 0.1351` (max `-5.8520`), `z = +34.33`, `0/25` beats.

## Scan verification

Every printed character was verified at 4x zoom against the native BnF Gallica page 4 scan (`bpt6k579358v/f4.item`), and the exact publication date (`Mardi 13 Juillet 1897`, `Neuvième année`, `Numéro 2580`) was verified against the page 1 masthead scan (`bpt6k579358v/f1.item`). Five line-end hyphens (`sdkkunfdcr-qcsu`, `rukcy-uk`, `Us-kyhul`, `rub-qyc`, `ybfqgyubb-ucg`) were rejoined in `transcription.txt`.

## Transcription doubts

- none: all 236 ciphertext letters are crisp and unambiguous on the 4x scan (`sdkkunfdcrqcsu`, `Qexdekrvey`, `svqcwu`, `Qzpukg` all checked explicitly; a tiny ink speck sits above the `d` in `sdkkunfdcr-`, which is clearly `d`).

## Remaining gaps

- none: every cipher word (43 of 43) is given verbatim by `key.json`.

## Related notices (same key in earlier July 1897 issues)

Applying this key to neighboring *La Dépêche tunisienne* rows in `research/audit_2026-12-13_french_shifts/review.tsv` shows that at least four earlier July 1897 notices headed `15 AOUT` use this exact same substitution key (readable fragments appear immediately even through the raw OCR):

- 1 July 1897 (`bpt6k579348h`, `original_id = 10482`) — decodes fragments including *pourquoi me torturer ... vous ai[me]*
- 3 July 1897 (`bpt6k579350t`, `original_id = 10498`) — decodes fragments including *fete ... adoree ... vous souh...*
- 6 July 1897 (`bpt6k579353z`, `original_id = 10490`) — decodes fragments including *dimanche ... supplis*
- 10 July 1897 (`bpt6k5793563`, `original_id = 10476`) — decodes fragments including *adorable amie avez ...* (the "last Saturday" notice referenced by Albert on Tuesday 13 July)

These four earlier issues are not included in this target because their page scans have not yet been downloaded and verified; they remain ready for a follow-up scan-verified expansion.

## Escalation

- [x] siblings: checked neighboring *La Dépêche tunisienne* rows in `research/audit_2026-12-13_french_shifts/review.tsv`; four earlier July 1897 issues using this same key are listed above for future scan verification. The review of 2 January 2027 checked that all four read with this key in the machine text.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all `key.json` files in `targets/` (0 overlaps >= 7/21).
- [x] print: checked `targets/`, `research/`, Müller's *Le Figaro* list, and open GitHub PRs/issues (0 collisions).
- [x] key-rebuild: all 21 occurring ciphertext letters are bijectively determined.
- [n/a] retry: nothing is open (43 of 43 cipher words exact, 0 holes).

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: 4x BnF scan verification, ciphertext-only key recovery, reading, translation, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6049.
