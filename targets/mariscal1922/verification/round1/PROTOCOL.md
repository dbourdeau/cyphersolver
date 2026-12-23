# Protocol, round 1 (Félix Díaz papers, CEHM-Carso DCXXI) : written before any page 2 was requested
Keys: `keys.py` (frozen here). ESP is the published key of `targets/mina1922` (agp1p7) plus five values (B=D, C=C, D=B, 3-digit none, 12..22 in full O..Z) seen on page 1 of the Espinosa letters.
DUH was read off the run RZTCLMSISLZ (UNA COMISION) and its neighbours in DCXXI.14.1412.2, page 1. The others are rotated alphabets.
Page 1 of every letter has been seen and decoded by eye by the same agent: it is TRAINING.
HELD OUT: the later pages of 8.781.1, 10.1026.2, 10.951.1, 10.994.1 (ESP), 14.1412.2 (DUH), 8.824.2 (PER_APR), 10.1020.2 (MAR_APR), 10.1008.1 (SEA). They are not on this machine at the time of the hash.
Procedure: fetch, transcribe every cipher run from the image, hash the transcription, then decode ONCE with the frozen key.
Measure: mean log10 trigram score of the decoded runs (model: the clear CEHM summaries, letters only) against 1,000 keys with the same letters shuffled among the same signs.
Pass, per key: true key above all 1,000 controls AND at least 0.80 of the cipher words are Spanish words or names as decoded (strict: any altered, missing or doubtful letter is a hole).
Fewer than 30 held-out signs: "not measurable", no pass claimed.
Margin glosses (10.1026.2 page 1, 9.919.1) are reported apart: they are a check against a period plain text, but were seen before the key was written down.
