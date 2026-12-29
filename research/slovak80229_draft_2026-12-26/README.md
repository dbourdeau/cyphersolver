# Catalogue 11651: Slovak telegram 80229 (7 August 1944) and the draft filed with 80212

A pointer, not a decipherment, by minimumnz with Claude (issue #4112, 26 and 29 December 2026, CC BY 4.0). The cover
note on 80229 says it repeats the text of 80213 of 2 August 1944. The typed draft filed with 80212 (HCPortal 386,
headed "Sidorovi") seems to have gone out as two telegrams: its first half as 80212, its second half
("zajatci v listoch rodinam ...") as 80213 = 80229. No key is known; the four published keys of the office
(targets/polyak80263, 80264, 80267, 80268) do not read 80229, 80212 or 80214 (contributor).

`letter_count_80229.py` (standard library; run from the root of the repository) holds the ciphertexts of 80229 and 80212
and the contributor's transcription of the draft. A transposition keeps the letters, so the right plaintext should supply
nearly all the letters of the ciphertext. Output, checked in the review of 29 December 2026:

- 80229 (285 letters): 13 letters not supplied by the second half of the draft, 34 by the first half.
- 80212 (280 letters): 13 not supplied by the first half, 43 by the second.
- Controls, every 285-letter stretch (step 5) of the other telegrams of the office, against the second half: lowest 39
  (polyak80267); 47 (80263), 56 (80264), 64 (80268).

The key search of the contributor (a set of GPU scripts) found nothing and is not here. The exact wording sent is not
known. The draft transcriptions were not compared with the photographs in the review. No person has checked this.
