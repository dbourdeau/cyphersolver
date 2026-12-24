# Protocol 3: the key on dispatch No 3, against its clear of the time

Written on 24 December 2026, before the clear "ad No 3" (Bü 710, view 9 right and view 10) was opened by the author of the protocol.
Correction: our notes said that No 3 has no clear. It has one. It was found after the key was completed.

Fixed inputs
- Key: `key_a6ad0401.tsv`, 370 entries, the key.tsv of commit a6ad0401, unchanged. It was completed on Nos 1, 4, 5 and 11 only; No 3 gave it no value.
- Cipher: `Nr3-chiffre.txt`, copied by an agent without key or clear, frozen since the second stage.
- Clear: `Nr3-clair.txt`, copied by a new agent who saw neither cipher nor key.

What is not blind: the author has already read the text the key gives for No 3 and the German in clear on views 7-8. Neither the key nor the copy of the cipher is changed, so this cannot raise the rate.

Measure: `measure3.py`, 1000 controls, seed 1801. No cutting by hand, no run left out. The decoded text is placed in order along the whole clear.
- A (numbers): PASS if at least 80 % of the letters given by the key agree, and at least 20 points above the best control.
- B (word codes): PASS if at least 70 % of the letters of the words agree, and above the best control.
Calibration on No 11 with the older key of 9307f2ae: A 0.928 (best of 100 controls 0.631), B 0.843 (0.672). On Nos 4 and 5, whose copied clears cover only a part of the cipher, the rate falls to about 0.52: the measure is severe when the clear is incomplete.

If the clear at hand ends before the cipher does, A and B are still reported as they are, and once more with the cipher cut after the line where the clear ends (line chosen by eye, given in the notes). The first figure keeps the verdict.

One run. The result is published whatever it is. The text is already known in clear: this is a check of the key, not a new reading.
