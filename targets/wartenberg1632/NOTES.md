# wartenberg1632 (catalogue 601): Count Johann of Hohenzollern-Sigmaringen to Bishop Franz Wilhelm von Wartenberg, Munich, 26 February 1632

Status: read. 98 of 98 cipher words, in seven runs (25 lines), with no hole. Key rebuilt from the clerk's marginal decipherment and checked by leaving one run out. Nine doubtful signs read blind by a human reader.

## The document

Niedersächsisches Landesarchiv, Abteilung Osnabrück, Rep 100 Abschnitt 1 Nr. 43, fol. 493r-v (NLA image server, `aufn_0500` and `aufn_0501`; the Archivportal-D viewer shows only five sample images of the file, which is why an earlier frame check did not find the leaf). Images were viewed for study and are not included here.

fol. 493r opens in clear German and puts seven passages in cipher. Each passage starts with a mark (α β γ δ ε ξ H). The clerk who received the letter wrote the plaintext of each passage in the left margin, beside the same mark (`margin.txt`). fol. 493v is clear German and ends "München, den 26. Februarij Ao 1632", signed "[...] Graff zu Zollern". So the letter is **from** the Count of Zollern **to** Wartenberg. The forename and the Sigmaringen line come from the archive description (catalogue 601: "Wartenberg ↔ Johann of Hohenzollern-Sigmaringen"), and "Maximilian of Bavaria's leading minister" from the catalogue note, not from the leaf; not checked further. It answers Wartenberg's two letters from Brussels of 31 January and 6 February 1632, named in the clear opening.

## The cipher

There is one sign per letter, from 17 signs: digit shapes (6 d, 1 o, 3 m, 7 g, 8 i, and a 5 or 9 with a small hat for e and b), Greek-like shapes (Delta a, Lambda l, nabla k), a small circle (h), a z-shape (n), a tailed z (c), an m-shape (u), an omega (s) and a cross (r). Several signs serve two or three letters, which the reader resolves from the word:
- + is r and t
- w is s and f
- c is c and z
- m is u, v and w
- 8 is i, ü and y
- E is e and ö; 1 is o and ö

Word division is kept. No code words, nulls or nomenclator were seen. k is always followed by h (Durchleichtigkheit, vermerckht, Haubtwerckh, danckhen), an Upper German chancery spelling. The 4-shaped cross occurs once, for r in ihre.

`key.tsv` lists the first value of each sign, which is the key output in `decryption.tsv`, and the other values. `replay.py` declares the other values as polyphony for `docs/_replay.py`.

## How the key was found and checked

- **Alignment.** Each run was lined up with its margin note, letter by letter. Duet (an AI agent) did this first; Claude repeated it on the image and corrected seven words.
- **Leave one run out** (`heldout.py`). For each run, the values seen in the other six give 647 of its 648 letters. The one miss is the 4-shaped cross, seen once.
- **Control.** In 200 random pairings of cipher words with reading words of the same length, the same count averages 0.833 (sd 0.013, max 0.863), against 0.998 for the real pairing. Chance is high because several signs have two or three values; the margin over chance is the point.

## Clerk against cipher

The clerk read every word right. He normalised the spelling, and the reading here follows the cipher:
- Churfürsten for Churfürstens (three times)
- das for was (δ)
- auff for auf
- eine for aine
- dieser for diser
- werde for werden
- der for dero
- dancken for danckhen
- Brüssell for Brüssel
- Cöllen for Cölln
- notturfft for Notturft
- umbstenden for Umbstendten
- gemein.. (unclear) meinung for Gemüethsmainnung, one word

In β he wrote and struck a word after "zu"; there is no cipher word under it.

## Comparison with the 1633 Osnabrück cipher

`targets/osnabruck1633` (catalogue 2184) is a different system. It gives vowels single digits (1 a, 2 e, 3 i, 4 o, 5 u) and consonants tens or letters. Of the digit shapes both use, only 7 = g agrees; 1 and 3 differ (o and m here, a and i there). It is not the same key.

## Transcription doubts

These were settled on the image by Claude, or by the blind sheet HZ (`williams_blindcheck_20261216/`; answers hashed and stored before; both controls right). "decode" means the word was decoded with key.tsv and compared with the clerk's margin note (margin.txt), an independent reading of the same run.
- L02, the sign after the nabla in Durchleichtigkheit - read: h (closed circle); checked: image, decode, blind sheet HZ, margin; it looks more open than on L15 and L18; Claude had expected an open c-shape; the blind reader saw a closed circle, as on the other lines, and his answer is used; the word decodes as on L15 and L18.
- L02, first sign of Bayrn - read: b (a 9 with a hat, the ordinary b sign); checked: image, decode, blind sheet HZ, margin; Duet had read a separate sign; blind: 9 with a hat; the clerk has Bayrn.
- L08, danckhen - read: danckhen (small circle after the nabla, danck-h-en); checked: image, decode, margin; Duet had dancken, as the clerk writes; the image shows the circle.
- L09, first word - read: was (an m-shape); checked: image, decode, blind sheet HZ, margin; the clerk wrote das; blind: m-shape.
- L09, third word - read: auf (two signs after the Delta, not three); checked: image, decode, blind sheet HZ, margin; the clerk has auff; blind: 2.
- L09, last word - read: Brüssel (seven signs; no m-shape between the cross and the 8); checked: image, decode, margin; the clerk has Brüssell.
- L14, first word - read: haben (a small circle first, h-a-b-e-n); checked: image, decode, blind sheet HZ, margin; the clerk's margin has dahin[?]; blind: circle.
- L19, first word - read: Gemüethsmainnung, one word continuing "ge" from line 18; checked: image, decode, blind sheet HZ, margin; the clerk has gemein[..] meinung; blind: its second sign is an 8.
- L22, Notturft - read: Notturft (one wide loop sign before the last cross); checked: image, decode, blind sheet HZ, margin; blind: one sign; the reader noted that the m-shape "seems to have more than two humps": the wide m and the double-loop omega are close in this hand; the clerk has notturfft.
- L22, Umbstendten - read: Umbstendten (6 and + for d, t before the last e-n, as in endtliche); checked: image, decode, margin; the clerk has umbstenden.
- L04, vertrautte - read: vertrautte (ten signs, with a doubled t); checked: image, decode, margin; the clerk has vertrauter; kept as written.
- Cross shapes - read: r or t, from the word; checked: image, decode; the cross appears both plain and tall with a hook, and both are read r or t; a two-shape split was not tested.

## Remaining gaps

- **Clear German between the runs and the rest of fol. 493v.** Blocker: workable. Read for context, with a few uncertain words marked; not counted.

## Tools and models

- **Duet (Anthropic Claude, an AI agent working for the contributor):** first transcription, margin layer, alignment and checks.
- **Anthropic Claude:** image check (seven words corrected), clear text, reading, translation, `replay.py`, `heldout.py`, blind sheet.
- **Human:** William Williams read the blind sheet.
- **Python:** the scripts here.

No sign-in was used, and no images are included.
