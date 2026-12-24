# Protocol, AGS PTR,LEG,2,86,2 (PARES 12990026), key reconstruction
Written 2026-12-24 01:41 CET, before any transcription of the cipher.

What was already known: the plaintext (Danvila III, pp. 537-538) and a low-resolution capture (5-6 px per sign) of view 4 had been seen by the analyst. High-definition strips of views 2 and 3 were opened to list the sign shapes; those of view 4 were not opened.

1. Two copyists (separate agents), who see neither the plaintext nor each other's copy, transcribe the cipher of views 2, 3 and 4 by shape with SIGNS.md. Copies are hashed on arrival.
2. Training: views 2 and 3. Disagreements there are settled by the analyst on the image; this may be informed by the plaintext and is counted.
3. Held out: the cipher of view 4 (all its cipher lines). The analyst does not open its strips or copies before the key is frozen. Text used for the measurement: copy A as delivered, no correction. Copy B is scored too, reported, not decisive.
4. Plaintext: Danvila's passage, OCR corrected against the scan. A separate agent copies the period clear text (views 5-6) without seeing the cipher or Danvila; the two are compared. The held-out plaintext is what follows the point reached at the end of view 3, up to "suelen", fixed and hashed with the key.
5. Normalisation, both sides: lower case, no accents, no spaces or punctuation; v=u, j=y=i, ç=c; editor's expansions kept.
6. Key: one value per sign (letter, group, word or null) from views 2-3 only. Signs seen only in view 4 decode to "?" . No correction of the decoded text.
7. Measure, once: accuracy = 1 - edit distance / longer length. Pass if >= 0.85 AND >= best of 200 keys with values shuffled among signs (seed 1521) + 0.30.
8. Fail: "decoded, not read", key "proposed, not validated". Pass: key validated; the text stays "already known in clear".
