# scotlords1587: memoir on Scottish lords declaring for the King, BnF fr. 15972, ff. 40r-41r (catalogue 13079)

Status: decoded, not read (the period decipherment covers the whole memoir; 83 of the 98 words decoded here are sure, 84.7%)

## Earlier work
- **Key: Satoshi Tomokiyo**, Cryptiana, "Ciphers of Henry III", section "A Cipher used in Memoires concerning Scotland (Undated)" (henryiii.htm, table henryiii_Scotland.png). He rebuilt the key from the period decipherment of this memoir. We used his table unchanged. It is his work and is not copied here: see it at http://cryptiana.web.fc2.com/code/henryiii.htm
- **Decipherment: contemporary**, written between the cipher rows by a clerk of the time.
- **Catalogue 13079** (Daniel Bourdeau's vetting of 27 Dec 2026) found the cipher, the key and the "about eleven lines" at the foot of ff. 40r and 41r with no decipherment.

## What this folder adds
1. **Catalogue correction.** The rows at the foot of ff. 40r, 40v and 41r carry no interlinear text, but their clear is not missing. The clerk wrote the decipherment in a smaller hand than the cipher, so it runs ahead of the cipher rows: on f. 40r the last French line ("…quatre ou cinq mille hommes payez") is the clear of the last cipher row, and the same holds on f. 40v (last French line "…m'a fait entendre de sa" = end of the last cipher row) and on f. 41r (last French word "regagner" = end of the last cipher row). We checked this by decoding the six bottom rows of f. 40r and the four bottom rows of f. 41r with Tomokiyo's key. They give, word for word, the French written above the earlier rows. On f. 40v we checked rows 11 and 15 by eye only. As far as we can see, the memoir is deciphered in full in the manuscript.
2. **Transcription** of the ten cipher rows (frozen/transcription.tsv), with shape labels (frozen/LABELS.md).
3. **Six code numbers** not in Tomokiyo's table, with values from the gloss (key.tsv, which holds only these six): 11 hommes, 16 jour, 25 leur, 59̄ avec (probable), 82̄ Espagnols, 96 fin.

## Measurement (one, under frozen/PROTOCOL.md, hashed before any computation)
- Key: Tomokiyo's table only. Measured rows: f. 40r rows 11-16 and f. 41r rows 18-21. Reference: our copy of the period gloss for the same text (frozen/ref_gloss.txt).
- Character agreement **0.849**. Best of 200 shuffled keys: 0.291 (mean 0.205). Bar fixed in advance: 0.85 and the best control + 0.30.
- **The bar is missed by 0.001**, so the test does not pass as written. The margin over the controls (+0.56) is large. Most of the shortfall comes from the six code numbers missing from the published table and from about six signs we misread (see the second copy below).
- Deviations: (a) we looked at the measured rows while sorting the sign shapes, so the test is not blind; (b) the frozen files did not leave the machine before the measurement (they are published in this pull request); (c) our reference copy of the gloss differs from the second reader's copy in places where the cipher agrees with the second reader ("peuvent" not "pourront", "qu'en luy" not "quils luy", "a porté" not "pris", "ses autres" not "les autres", "de le faire" not "de se faire"). The frozen reference was not changed.

- **The measurement can no longer be replayed from this folder alone.** Its input `frozen/key_tomokiyo.tsv` was a copy of Tomokiyo's table under our shape labels. We removed it, and the same rows of `key.tsv`, on 28 Dec 2026, because the table is his work: this folder should link to it, not copy it. `frozen/SHA256SUMS` and `frozen/PROTOCOL.md` are unchanged and still name the file, so `shasum -c` reports it as missing. To replay: rebuild the file from his page (one line per sign: our label from `frozen/LABELS.md`, a tab, his value), then run `python measure.py frozen`. Only a file with the same bytes will match the recorded hash. The result is in `MEASURE.json`.

## Second readers (Claude agents with no key and no sight of our copy)
- Cipher signs, f. 40r rows 11-16 (second_reading/signs_copy.tsv): 225 tokens. Besides label names (their h = our J; + and t are both g), we found 6 real disagreements: three hooks (our c, their L; theirs gives "qualité", "mille"), and three signs at "ports", "cinq" and "payez". They are recorded in reading.md.
- Period gloss, f. 40r last five lines and f. 41r lines 13-17 (second_reading/gloss_copy.txt), with 4 uncertain words.

## Reading
98 words in the decoded rows: 83 sure (84.7%), 14 probable, 1 restored, 0 gaps. Probable and restored words are not counted as read. State: decoded, not read. No one outside the project has reviewed it.

## Printed?
One web search (28 Dec 2026) for the title and for phrases of the memoir found no printed text. Teulet's *Relations politiques* and the *Calendars of State Papers, Scotland* were not checked page by page.

## Images
Gallica, ark:/12148/btv1b10721410g, views 89-91, full size (2346 × 3200), fetched 28 Dec 2026 from openapi.bnf.fr, 10 s apart. Source gallica.bnf.fr / BnF. No image is stored here.
