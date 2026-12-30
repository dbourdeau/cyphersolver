# sanchez1522: holes and rule, written before any image was opened (30 Dec 2026)
Inputs (origin/main 6de41b09b5b): dudout/R9618_signs.txt, R9655_forms_signs.txt, R9651_forms_signs.txt (postscript 278r.16-278v.04), key_codes.tsv, sign_table_forms.tsv.
Counts of record: R9618 267/288; R9655 own copy 131/149; R9651 postscript (same text, the copy counted) 127/138.

## Holes
R9618 (21): r.09 fac | r.12 tolerar (qp # bb hk gl Zt iT) | r.12 sud+deza | r.14 reduzirse | r.16 Rey, de, Inglaterra (hod) | r.17 sel+n | r.17 de | r.18 les (ql? ta) | r.20 lud+s | r.22 duce (tt m bb hk) | r.24 responderle | v.03 nal | v.03 geles | v.07 palabras (mug) | v.07 dixele | v.08 exercito (toc) | v.08 mejor (pif) | v.09 palabra (mug) | v.09 muchas (no)
R9655 (18): 02 lud, echo (vag), papa (mif) | 04 tab, papa, papa | 07 torn start, nosotros (qq | torn) | 08 torn start, la (rug?), negociacion (nid e9? ai #? &) | 09 torn start, yob | 11 na+gl, zub | 12 nada (nuc), esperole | 16 sostener (Y0 20 hk z cf gl)
R9651 ps (11): 16 lud, echo | 17 papa | 18 tab | 19 papa, leon (ql? dd # &) | 23 yob | 24 anqueuort | 25 na+gl, zub | 26 nada

## Rule
A hole becomes read only if all hold: (1) every group in it has a key value without "?", or a value that a clear text of the time gives (decipherment of the time, or clear words in another copy of the same letter) at a place where the same group stands; (2) the signs seen on the image are the signs of the transcription, or the image shows plainly another sign of the table; (3) these values, in order, spell the word, nothing supplied, changed or left over. A code or letter chosen because the sentence wants it stays a hole. The README rule of 14 Nov 2026 (one-digit slips) is not used: the key is rebuilt (Tomokiyo 2025), not the surviving key.
Clear texts found before the images were opened: nuc = nada (R9635 r.20 l.2-3 / decipherment f. 22r; R9614 209r.04 / R9613 decipherment l. 41; R9651 277v.27 / R9647 258v.17 in clear); zub = Adorno (R9651 277v.27 / R9647 258v.17 in clear); toc = exercito (6 May 1524 c2.03 / decipherment); no = mucha (R9614 209r.09 / R9613 l. 44). None for mif, vag, mug, pif, lud, tab, yob, na, fac, sud, sel, nal.
A sure word whose signs on the image prove wrong is taken out.
Witnesses: for each of the three texts, 45 single letter signs from sure words, drawn with random.Random(1522) from the transcription; each is compared with the image. Below 95 % agreement no hole is moved.
A margin under two words above 95 % calls for a blind reader before anything is claimed.
