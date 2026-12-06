#!/bin/sh
# Regenerate decryption/*.txt: key v3 (key.tsv; key v2 until 3 Dec 2026) applied unchanged to the blind transcriptions of the bare letters.
# Run from the target folder: sh scripts/decode_all.sh   (first reader first; one-reader letters have one file)
R=transcription/raw
d() { python3 -I scripts/decode.py key.tsv decryption/$1.txt $2 $3; }
d 0505        transcription/0505_cipher_settled.tsv
d 0509        $R/0509_160R_R1.tsv $R/0509_160R_R4.tsv
d 0629        $R/0629_192R_R1.tsv $R/0629_192R_R4.tsv
d 04xx        $R/0427_340R_R2.tsv $R/04xx_340R_R5.tsv
d 0916_f174   $R/0916_178R_R1.tsv $R/0916_178R_R4.tsv
d 0916_f176   $R/0916_181R_R4.tsv $R/0916_180R_R1.tsv
d 09xx_f247   $R/0918_251R_R2.tsv $R/0918_251R_R5.tsv
d 0923_copy1  $R/0923_264R_R3.tsv
d 0923_copy2  $R/0923_266R_R3.tsv
d undated_343R $R/undated_343R_R2.tsv
d 0901        transcription/0901_cipher_settled.tsv
d 0927_heldout verification/h2_readings/R_B_0927_277R.tsv verification/h2_readings/R_A_0927_277R.tsv
