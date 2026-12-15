# mundic1912: the period key sheet (CEHM X-1.24.2918.1, sheet 3)

**What it is.** CEHM-Carso, Fondo X-1 (Francisco León de la Barra), X-1.24.2918.1, "Claves para comunicarse": four
typed sheets, each a simple substitution alphabet with ch, ll and rr as digits, headed for F. I. M[adero], Lic. Manuel
Calero, Ing. Ignacio L. de la Barra and Ernesto Madero. Found in Daniel Bourdeau's CEHM sweep hits (cehm_hits.json)
while working on catalogue 1463, 1 Dec 2026. The sheet headed "Sr/ Ing don Ingancio [sic] L/ de la Barra" (sheet 3)
is transcribed in `key_sheet3.tsv`. No image is included (CEHM material).

**Result.** `apply_sheet3.py` applies sheet 3 mechanically to `transcription_207.txt` and `transcription_239.txt` and
compares letter by letter with `decryption_207.txt` and `decryption_239.txt` (the key recovered from the ciphertext
alone by WAINUT, PR #466): **150 of 150 letters agree** (signature "mundic" left out). All 21 values of `key.tsv` are on
the sheet.

- The two-valued cipher n = t|u is explained: plain u is enciphered ñ, and the telegraph sends ñ without its tilde, as n.
- The two-valued cipher u = n|w: the sheet gives u = w (Wilson). "necesario" written with u stays an encipherer's slip.
- The marked repairs (embajad{i/o}r, vue{d/l}vas, resue{+l}vas) are not removed by the sheet: they are in the telegrams.
- None of the four alphabets, nor X-1.5.466.1, reads X-1.4.310.1 (delabarra1913), in either direction.

**What it adds.** An archival key source for mundic1912, independent of the ciphertext-only solve: suggested wording for
NOTES.md "Key source": "Confirmed by the period key sheet CEHM X-1.24.2918.1, sheet 3 (headed for Ing. Ignacio L. de la
Barra): applied mechanically it gives the same 150 letters (dudout/, Dec 2026)." The sheet's heading suggests that
"Mundic" is Ignacio León de la Barra; not verified. This is a confirmation by a key from the archive, not a held-out test.

Brice Dudout (with Claude Opus 5.5 agents), 1 Dec 2026.
