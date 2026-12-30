# seavell1922: M. Seavell to Félix Díaz, Mexico City, 5 November 1922 (CEHM-Carso DCXXI.7.652.2)

Status: no write-up

This letter was first read by George Lasry on The WWI Cipher Repository in December 2026 (his file of 30 Dec 2026,
`research/ww1ciphers_lasry_2026-12-30b`, message 15934; his credit line names the Seavell alphabet published by Brice
Dudout and Andrew Beling). Here it is re-read with the key this repository holds (`targets/seavell1923`), from our own
transcription of the scan, as a check and as a test of that key. Others read it first, so by the project rule (the
Perwich 1670 precedent, `targets/perwich`) there is no page.

Outcome: read from existing decipherment.

## Sources

- CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz), `DCXXI.7.652.2`, "M. Seavell" to "señor General", "México,
  noviembre 5 de 1922", one typed page (scan 0003), part in red ink. Scan 0001 is a period pencil decipherment on a
  Postal Telegraph form (Puebla, 16, fui aprehendido por orden de la jefatura de la guarnición ... tomar nota de mi
  nueva dirección: Mrs. Louise Noville, 1847 North Wilcox Ave., Hollywood, Cal. ...); 0002 is its printed verso.
  Scans: https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/652/2/DCXXI.7.652.2.0001.jpg ... `.0003.jpg`
  (0004 is 404). Saved in `scans/` (git-ignored), fetched 30 Dec 2026 by curl, 2 s apart.

## Key used

From `targets/seavell1923` (nothing there is edited):

- **T**, `seavell1923/key.tsv`: the number alphabet 04 = a ... 30 = z (with k, ñ, w), 2 = e, 6 = a. Proposed there,
  not validated (two short letters).
- **P**, `seavell1923/letters_1922/key.tsv`: 5 = b and the letter signs O, H, R, Y, Ñ, Q (proposed, from one word,
  *arzobispo*).
- **R**, the rule stated in `seavell1923/letters_1922/README.md` (28 Dec 2026, before his file): the alphabet turned
  round, figures 6 ... 0 = a ... g and letters Z ... H = h ... z, Ñ counted. Proposed there; it gives the figures
  0, 1, 3, 4 and the letters Z X V U T N M L K J that T and P lack.
- **X**, `key_extension.tsv` (ours): the letters a-g written for figures (FA = 16, b and B = 5, a = 6 in *nota*).
  His groups leave b unread; nothing in X is taken from his file.

## Does this letter validate the seavell1923 key?

**Yes, for its number alphabet, and it confirms the proposed letter layer.** The letter has 397 signs in 78 cipher
words (measured), against the 60 signs the seavell1923 test had. Every one of the 19 different numbers that occur
(04 to 26; 02 occurs only in the unread run) gives the letter the period slip and the sense require, except four typing slips listed below; 2 = e and
6 = a are used throughout. Five of the six proposed letter signs of letters_1922 (O = r, R = o, Y = i, Ñ = s, Q = p)
occur and fit (H = z does not occur), and so do the further letters and figures the stated rule gives (Z = h, X = j, V = l, U = m,
T = n, N = t, M = u, L = v, K = w, J = x; 0 = g, 1 = f, 3 = d, 4 = c, 5 = b). By the held key (T + P + R) alone 73
of 78 cipher words read (93.6%); with X, 77 of 78 (98.7%). The key is not altered by anything here.

Typing slips (the key is right and the typist wrong; the slip on scan 0001 has the word): `24` (t) for n in
*guarnición* and *consignándome*; `11` (h) for i in *aprehendido* and *prisionero*; `R` (o) for P (q) in
*Equitable*. Also left out: r in *aprehendido* and *Procurador*, *he* in the second *aprehendido*, y in *Hollywood*.

Caveat: the period slip gives the plaintext, so this is a known-plaintext check, not a blind one, and our
transcription was made with that slip in view (it was used to segment run-together signs and to tell O from 0).

## Results

| Letter | Cipher words | Read, held key | Read, with X | His units | Agree | Ours only | Key differs | Transcription differs |
|---|---|---|---|---|---|---|---|---|
| DCXXI.7.652.2 | 78 (397 signs) | 73 (93.6%) | 77 (98.7%) | 221 | 200 | 5 | 7 | 9 |

The one word unread: 38, `e 1 E o2` for "el 28" - no key here has a sign for 8.

## Differences with his groups

His units are often runs of several signs, ours single signs; `compare.py` aligns them on the typed characters
(O/0 and I/1 taken as one glyph). Every difference was re-checked at 2-5x; the verdicts are in `comparison.tsv`:

- Ours by the scan and the sense: unit 23 (an extra faint sign, X? = j, in *jefatura*, which his groups lack), 71
  (`2 4`, cateada; the small o is a stray mark between the lines), 101 (`M O 6`, jefatura; his `o6` = c), 114 and
  149 (`0` the figure = g in *consignando*; his O = r), 128 (`09` typed over `08`, defensor), 159 (`16` = m,
  Belem; his `l6`), 169 (`nru622 17rna`, tomar nota), 171 (`2 26 04`, nueva), 184 and 189 (`04` = a in Av. and
  Cal.; his O4 = rc), 186 (J with V typed under it, Hollywood).
- Unresolved: 32 (a stray 1 with a dot in "de la"), 47 (N without a visible tilde; his Ñ gives *después*), 90 (`2o`
  at the end of *llevado*; neither reading gives its o), 136 ("el 28", unread on both sides).
- Ours only (he leaves · where the held key reads): 108 and 163 (b, B = 5), 131 (5 = b in *libertad*, 3 = d), 153,
  162.

## Files

- `transcription.txt`: our transcription (word by word, as typed and as units).
- `decode.py`: decrypts it with the layers above; writes `decryption.txt` and `words_DCXXI.7.652.2.txt`; `--check`.
- `compare.py`: comparison with his groups; writes `comparison.tsv`.
- `reading.md`: the Spanish set in the clear sentences, and our English translation.

## Remaining gaps

- Word 38, "el 28" (`e 1 E o2`) - blocker: no-key-material (no sign for 8 in any key here; the period slip gives the
  words, his groups leave them unread).
- Units 32, 47, 90 - blocker: illegible (stray or overtyped marks; the words read either way from the slip).

## Escalation

- Siblings: every key layer of `targets/seavell1923` applied (main key, letters_1922, its stated rule).
- Clear pages: all three scans opened; the period slip used as plaintext to check the key.
- Re-checks: every difference with his groups re-read at 2-5x.
- Key rebuild: the letters-for-figures signs added from this letter (`key_extension.tsv`).
