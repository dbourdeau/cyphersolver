# Frozen protocol: Prideaux-Amherst 1759 letter cipher (written 3 Dec 2026, before decoding pages 410, 457, 458)

Rule (decode.py), inferred by the orchestrating agent from passage 1 only (Prideaux to Amherst, Little Falls, 8 June 1759, TNA WO 34/46B p. 253, LAC reel C-12845 image 409, glossed in the margin "in another hand"): a 25-sign alphabet (a-z without j and v, plus &); plaintext letter at index 5g+c goes to cipher index 5c+g+1+(i mod 5), i counting letters from the start of the passage. A five-alphabet periodic cipher; equivalently a columnar-transposed alphabet slid by 1,2,3,4,5.

Transcriptions: two blind readers (blind_A, blind_B, Opus helpers that saw only the images); consensus_*.txt keeps agreed signs and turns every disagreement into '?' (make_consensus.py). No settling on the image before the tests.

Test 1 (held-out, glossed): page 410 (passage 2, the 8 June letter's second cipher passage), decoded with phase 0 (restart at the passage start; primary) and phases 1-4 reported. Score = 1 - Levenshtein(decoded, gloss)/len(gloss), letters only, j->i, v->u, & -> "and". PASS if the phase-0 score >= 0.85 AND above the maximum of 1,000 shuffled-ciphertext decodes (each allowed its best phase).

Test 2 (unglossed): Amherst, Lake George, 29 June 1759, pages 457-458 (WO 34/46B pp. 309-310). Variants: V1 continuous count (5 phases), V2 count restarting at each word group (5 phases), V3 best phase per line. Score = share of decoded letters covered by words of 3+ letters from wordlist.txt (words seen 3+ times in Kimball's Pitt correspondence and Doughty vol. 6, 7,327 words), best variant. PASS if >= 0.75 AND above the maximum of 200 shuffled-ciphertext runs given the same choice of variants.

One run only (run_tests.py); output saved as RESULT.txt. A miss is reported as a miss.
