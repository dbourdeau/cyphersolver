# toimoi1901journal: Le Journal personal notices headed Toi. and signed Moi., March-August 1901 (three notices)

Status: **read**
Key state: recovered

Not in the catalogue. Previously held as unsolved in `research/audit_2026-12-13_french_shifts/review.tsv` (original IDs `9893`, `9878`, `10303`). *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 2 March 1901, p. 8, [bpt6k7628730f](https://gallica.bnf.fr/ark:/12148/bpt6k7628730f/f8.item): 26 of 26 cipher words exact, read
- 20 June 1901, p. 6, [bpt6k76288405](https://gallica.bnf.fr/ark:/12148/bpt6k76288405/f6.item): 21 of 22 cipher words exact (1 extraneous-letter slip *ébqui* -> *écrui* for *écris*), read
- 14 August 1901, p. 6, [bpt6k7624159m](https://gallica.bnf.fr/ark:/12148/bpt6k7624159m/f6.item): 16 of 16 cipher words exact, read

63 of 64 cipher words read verbatim from the recovered key (98.4%; 262 of 263 exact units, 0 unmarked diffs). Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, in open GitHub issues/PRs, or on the web. All three notices failed the December 2026 simple-shift audit in `research/audit_2026-12-13_french_shifts/review.tsv` because the cipher is not a Caesar shift: it leaves all vowels fixed while shifting only consonants.

## The key

Systematic non-shift monoalphabetic substitution (`key.json`): all six French vowels (`a, e, i, o, u, y`) remain unchanged (including acute and grave accents on `é`, `à`), while the 20 consonants (`b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, t, v, w, x, z`) shift one consonant backward on encryption and one consonant forward on decryption (`b->c, c->d, d->f, ..., t->v, v->w, w->x, x->z, z->b`).

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v w x y z
Cipher: a z b c e d f g i h j k l m o n p q r s u t v w y x
```

22 of 26 ciphertext letters occur across the three notices (`j, v, w, y` do not occur). A fourth sibling notice in the same series (`1901-03-14`, `bpt6k7628742n`, f6, original ID `10003`) confirms `y -> y` in *amomyl* -> *anonym(e)*, though its right margin is slightly clipped at the column rule.

## Why the key is right

- **Joint systematic rule across three issues:** One fixed-vowel / consonant-shift rule decodes 263 ciphertext letters across three separate issues of *Le Journal* (March, June, and August 1901) into connected French personal correspondence (including the Paris address *44 rue des Moines* and recurring *télépho(ne)*), with 63 of 64 cipher words verbatim (98.4%) and 0 unmarked diffs.
- **Control 1 (2,000 random bijections over the 22 occurring ciphertext letters on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-2.5173`, `z = +8.22`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.2562`, `z = +10.86`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by the same SA optimizer on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-2.2562`, synthetic SA mean = `-5.8335 ± 0.0943` (max `-5.6390`), `z = +37.95`, `0/25` beats.

## Scan verification and transcription corrections

All three notices were visually verified at 2x zoom against native BnF Gallica IIIF crops (`bpt6k7628730f/f8`, `bpt6k76288405/f6`, `bpt6k7624159m/f6`), restoring exact headings (`Toi.`), signatures (`Moi.`), accents (`sékengo`, `célémafé`, `onéqasiom`, `à`), apostrophes (`c'esqe`, `S'ail`, `s'aile`), and figures (`4`, `9`, `44`) lost in the normalized OCR of `review.tsv`.

## Remaining gaps

- *ébqui* (*écrui* for *écris*) in 20 June 1901 — extraneous `u` printed in the notice.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity (Gemini Neon): 2x BnF scan verification, ciphertext-only key recovery, readings, translations, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts).
