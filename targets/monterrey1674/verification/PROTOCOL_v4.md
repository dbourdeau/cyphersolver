# Held-out tests H4 and H5, Monterrey's Brussels cipher of 1674: written before key v4 is built

Written 20 Dec 2026 about 19:55 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only.

## Finding that makes the test possible
The Inventario (vol. VII, Mss/2408 no. 77, fol. 174) lists the letter of about 16 Sep 1674 as "en cifra en parte con su
traducción". The translation was not identified on 2-6 Dec. It is on **f. 175r (viewer image 179 right)**, a page held
since 2 Dec (`sources/raw/monterrey1674_2026-12-02/`): it begins "Tambien a passado a Gante el thesorero General
Desmottes ..." and runs through "... el daño que causarian en tierras Alem.s y Holandeses". It renders the cipher of
f. 174r lines 19-21 and f. 174v (reading `0916_f174`) **and** the cipher end of the letter on ff. 176r/177r (reading
`0916_f176`, "hazer el detachement ... alemanes y holandeses"), which is therefore the same letter. The lead agent
looked at two crops of f. 175r today to identify it; it has not decoded anything against it.

## What is tested
- **H4:** `key_v3.tsv` (frozen and stamped 3 Dec 2026), unchanged.
- **H5:** `key_v4.tsv` = the same procedure as key v3 (`scripts/em_align.py`, LMAX 10, seeds `key_build/seed_v2.json`,
  30 iterations, each code's majority Viterbi segment) on the key v3 pairs (`key_build/pairs_v4.json`), plus the H3
  held-out (2 Apr 1674, second letter, burnt), plus the 23 Sep 1674 cipher copy 2 (f. 262; reader R3's transcription)
  against its clear on f. 281r-v (reader H, `transcription/raw/0923_clear_f281_H.tsv`), plus, **only if** the page proves
  to be its clear, the 1 Sep 1674 French memorandum (f. 291r-v, `transcription/0901_cipher_settled.tsv`) against the
  "Mémoire de ce que Monsieur le Duc de Villahermosa informera Monsieur le Prince d'Orange ..." listed by the Inventario
  at Mss/2408 fol. 166 (no. 72; viewer image about 170), to be fetched. Nothing from ff. 174-177 or f. 175r is used.

## Held-out passage (fixed now)
The cipher groups of the 16 Sep 1674 letter that f. 175r renders: f. 174r l19-21 and f. 174v as transcribed on 2-3 Dec by
blind reader R1 (`transcription/raw/0916_178R_R1.tsv`, pivot) with reader R4's groups only where R1 has none, then the
end of the letter from the fresh copy f. 177r (`transcription/raw/0916_181R_R4.tsv`, the reader who read it, pivot)
with the faded copy f. 176r (R1) only where R4 has none. No disputes are settled (pivot throughout; this can only lower
the score). The reference is f. 175r as transcribed by two readers: a helper AI agent that has never seen any key, decode
or reading of this cipher (pivot) and the lead agent; differences settled on the image by the lead agent.

## Metric and pass rule (as H1-H3)
- Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**; seeds 16740916 (H4) and
  16740917 (H5). A fail is reported first and kept.
