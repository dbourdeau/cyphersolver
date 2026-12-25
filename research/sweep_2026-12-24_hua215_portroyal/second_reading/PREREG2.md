# Second reading of pp. 139-140: protocol, frozen before measurement

Exposure: `blind_copy.md` (SHA-256 939c570c...) was written and hashed from the manuscript images before its reader
(another Claude agent) opened the key, the first copy or any note. The task had named three expected words (Paris,
Marie Claire, Theodore). This protocol was written after opening them and after decoding some words by eye, so only
the copy is blind, not the protocol.

Primary: `../measure.py` unchanged, same text model, same 200 random keys (seed 3051), same 25 shifts, same key as
`../PREREG.md`. In `words.tsv` the rows labelled "image" are now the blind copy, first choice for every sign, all 12
words; the "htr" rows are the old ones and must reproduce the old result. Splits: E at its dot and line break, I at the
capital B; nothing else. Pass: real key above all 200 random keys.

Secondary (`measure2.py`), same model, 200 random keys drawn the same way:
S1: key plus the rule of p. 133 missed in the first protocol, read on the image: a capital G stands for l
("loi" = G43). In the controls capital G gets a random letter.
S2: S1 plus the doubts listed in the blind copy only (A im|uin; E2 6|5 and f|s; F, none; G 1|l; H f|s; I2 q|g|d;
q|9 everywhere, as its convention says), best-scoring variant per word, same choice given to every control.

A word is "read" only if the primary or S1 gives the name mechanically; with a listed doubt it is "read with a doubt";
with any other changed sign it is a conjecture.
