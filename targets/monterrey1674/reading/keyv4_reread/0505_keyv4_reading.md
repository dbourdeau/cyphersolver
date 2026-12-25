# Monterrey to Villahermosa, Brussels, May 1674: reading with key v4

Reader W4 (Claude Opus 5.5, AI agent), 20 Dec 2026. Input: `helper/w4/0505_keyv4_decode.txt`, made by `scripts/decode.py` with `verification/key_v4.tsv` (frozen 20 Dec 2026; passed held-out test H5, 0.8464) applied unchanged to `transcription/0505_cipher_settled.tsv`, the input of `decryption/0505.txt`. Started from the key v3 reading `reading/0505_reading.md` and changed only what key v4 changes. No image opened for this re-reading.

Changes from the key v3 reading: two words are respelled as key v4 decodes them, and both stay strict: *inperial* for *imperial* (code 28 is now "in"; the same writer spells *enplearse* in this sentence) and *mouimientos* for *mobimientos* (~75 is now "mouimiento"). No word changed status, and the decode counts are unchanged (66 decoded, 2 nulls, 1 code not in key). Key v4 gives no value here that fits nowhere. This file is in prose like the key v3 one, so `reading/W3/count_words.py` finds no labelled lines and returns 0 / 0 / 0; the word counts below come from the 30 word spans, as in the key v3 file.

The manuscript dates the letter to May 1674. The day is obscured. The Biblioteca Nacional de España gives 5 May in its *Inventario general de manuscritos*, VII, p. 270, item 138. The letter occupies Mss/2408, ff. 331r–332v. Its five cipher lines occupy f. 332r (viewer image 335, right).

**Spanish, with the two restorations in brackets**

> que el exercito inperial se [arrime] a la [parte] de Treueris y el nuestro con el de holandeses enplearse en obrar lo que comuenga segun los mouimientos de los enemigos

The clear sentence before the cipher says the Prince of Orange will send the Count of Waldeck in his place and introduces what their conference should address. The cipher ends after *enemigos*. The prose that follows begins *segun los ultimos avisos*.

| groups | decoded non-null | nulls | unkeyed | outstanding disagreements | illegible | strict words | words with a departure | unread stretches |
|---|---|---|---|---|---|---|---|---|
| 69 | 66 | 2 | 1 | 0 | 0 | 28 | 2 | 0 |

The 30 word spans are recorded in `helper/w4/0505_keyv4_words.tsv` (a copy of `transcription/settling/0505_words.tsv` with the two respellings described above). Key v4, like key v3, gives *arrita*. Reading *arrime* uses the previously observed alternate *me* for ~g. The parallel at f. 174v supports *parte* after the two readers initially labelled its outer signs l and ~r. Both restorations count as holes. The other words follow the unchanged key with spaces inserted. The spelling *comuenga* is retained.
