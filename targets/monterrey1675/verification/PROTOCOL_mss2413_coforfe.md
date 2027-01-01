# Protocol, written before the cipher was copied (1 January 2027)

## The letters
Two letters of the Count of Monterrey to the Duke of Villahermosa, BNE Mss/2413 (volume 6 of the letters to Villahermosa; BNE Digital viewer id 8031b9ef-a852-409e-a9be-e8a85a62a894, licence CC BY 4.0 on the record):
- **Salamanca, 6 April 1676**, f. 147r-v (image 153 right, and the next image): opening in clear, then cipher. Inventario VII, Mss/2413 no. 40. Its translation of the time is looked for in the folios before it.
- **Loeches, 18 November 1676**, f. 252r-v (images 257 right and 258 left): opening in clear, then cipher. Inventario VII, Mss/2413 no. 70; its translation is no. 68, f. 248r-v (image 253 right and the next).

## What was seen before this protocol
- The first lines of the cipher of both letters, enough to see that they are in the cipher of Cyphersolver's `monterrey1675` (z = que, on, te, em, im, bez, 194, 46, 68), and not in an all-number cipher.
- The first twelve lines of the translation of 18 November (f. 248r), down to «por dos razones llega». Nothing of the translation of 6 April.

## The key under test
Cyphersolver `targets/monterrey1675/verification/key_v6.tsv` (288 entries; the key of the folder's counted readings), read with `gh api` from branch main at 7fd167d on 1 January 2027. SHA-256 c1727bff8969c8996180839a73a5863f057e015a7d764952662ffb89802a082a. It was built by Daniel Bourdeau's agents from letters of 1675 in Mss/2408, 2410 and 2414, with Andrew Beling's witnesses and Brice Dudout's lead. **Neither of these two letters was used to build it** (the folder says no held-out pair of this system was found after 1675). It is not changed before the test.

## Plan
1. Copy the cipher of both letters by shape (`transcripcion/cifra_0406.txt`, `cifra_1118.txt`) and commit them before reading the translations' cipher part.
2. Copy the translations (`transcripcion/traduccion_0406.txt`, `traduccion_1118.txt`) and commit them.
3. **Held-out test of key v6** on each letter, as it stands.
4. Then read each letter whole: key v6 plus the values the translations give, each with its place and reason, in a table apart (`analisis/valores_nuevos.tsv`).

## Held-out test
- Only the cipher part of each letter, against the matching part of its translation.
- Both texts normalised as in github.com/coforfe/carta-briceno-1647: lower case, no accents; u=v, i=j=y; h dropped; ç=z; double letters made single; spaces and punctuation dropped. A sign with no value in key v6, or a null, gives nothing.
- Measure: letters of the translation's cipher part matched in order by the key's output (`difflib.SequenceMatcher`, autojunk off, sum of matching blocks), divided by the letters of the translation's cipher part.
- **Control:** the values of key v6 shuffled among its signs, 200 times, seed 1676.
- **Pass:** at least 0.80 and above every shuffled key. **Refuted:** under 0.60, or not above the best shuffled key. **In between:** weak. Each letter is scored apart; neither score is changed afterwards.

## Change of order (1 January 2027, before any translation's cipher part was read)
The cipher of 6 April 1676 runs to about 54 lines (f. 147r-v), more than was seen at first. The letter of 18 November is done first and whole (copy, translation, test, reading), and 6 April after it. Key v6 is not ours and is not changed, so reading one translation cannot bias the copy of the other letter's cipher. Everything else stays as written.

## Names of signs and the key's own rules (1 January 2027, written before the test is run)
- Key v6 is applied with the rules of its folder's `scripts/prepare_keyv6.py` and `judge.py`: the repeat sign N stands for the group before it (not after a named sign); a code word that has a primed stem in the key (bex', 133' …) is read as the stem when a vowel sign follows (+ = i, #dcross = o, #wave = a, T = e); a named sign #x is looked up as sg_x; a doubt mark ? is dropped; a group the key lacks gives nothing.
- Committed copy (`cifra_1118_antes.txt`): f- is looked up as sg_fbar (no value in key v6) and λ as sg_lambda. Corrected copy (`cifra_1118.txt`): as written there (see `transcripcion/correcciones.md`).
- The translation's cipher part runs from «le repito» to «obligacion» (`transcripcion/traduccion_1118.txt`). The closing signs of f. 252v (N #fbar x) are decoded with the rest; the measure counts only letters of the translation, so output beyond it cannot raise the score.

## Seen by chance before the copy of 6 April (1 January 2027)
Looking for the translation of 6 April, image 151 right (f. 145r) turned out to be another letter of Monterrey in clear («Rindo a V.E. muy singulares gracias…»). A low-zoom view of images 150 and 152 then showed, on image 150 left, a page in clear headed «[Sala]manca a 6 de Abril 1676», about ten lines: «mal semblante de nuestros negocios assi esto como Italia y sobre todo la poca aplicacion que ay en Madrid para remediarlo…». It is probably part of the translation of 6 April. It was seen before the cipher of 6 April was copied; the copy is made by shape all the same, and this is said in the results.
