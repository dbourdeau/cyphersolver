# Pre-registration: held-out test of key H1 (Hong 洪 code book), 9 Dec 2026, round 2

Written and hashed before any Hong telegram other than 7150 was decoded.

Key: frozen/H1_hong_key.tsv (218 entries; 72 grade A), built only from catalogue 7150 (agent B's blind transcription)
aligned with Sheng Xuanhuai's printed text (data/sheng7150_printed.txt; 愚齋存稿 卷23 附 電奏補遺, Internet Archive
02106510.cn image pp. 87-89). Only the top character per code is used (collisions dropped).

Held-out set: catalogue 7144 (part 04 p. 40), 7145 (part 04 p. 42), 7148 (part 06 pp. 22-23), 7153 (part 07 pp. 7-8),
all marked 洪 (3163) after the address per the catalogue. None decoded before this freeze. Input: agent B's blind
transcriptions (helper_B/), primary reading only; body = groups after 3163.

Measures: coverage; coherence = share of adjacent decoded pairs forming a bigram found in a reference text set made
of sources independent of the Hong targets: Sheng's printed text, the 267 clear copy (data/T267_clear.txt), the
taotai's telegram (data/item8_taotai_clear.txt) and Duanfang's clear item 121 (data/ref_item121_clear.txt).
Null: 1000 permutations of H1's code-to-character assignment.
Pass mark per telegram: coherence >= null max and >= 3 x null mean; fewer than 15 decoded pairs = undecided.
Overall pass: at least 3 of 4. Secondary (reported, not part of the pass): closing names vs docketed senders.
