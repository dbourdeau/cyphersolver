# M. D. G. cipher notice in Le Figaro, 1878-11-09 (Catalogue #5713)

Status: read (61/61 tokens, 15/15 words; verified from prior Dani-Navarr0/Ciphers reading against the Gallica facsimile).

## Overview
- **Source**: *Le Figaro*, 9 November 1878, personal notices (`M. D. G.`), BnF Gallica `ark:/12148/cb34355551z/date18781109`, Didier Müller crop `18781109-MDG.jpg` (SHA-256 `9280a2a63d472ed8662d82d524b1fe9b88e3b05f70cec593a7d602a7abf3c2a5`, linked in `sources.tsv`; not redistributed).
- **Cipher**: Prefix-free decimal monoalphabetic substitution (`1–9` and `10, 30, 40, 50, 60, 80, 90`, where `0` always terminates a two-digit multiple of ten).
- **Prior art**: Prior reading published in `Dani-Navarr0/Ciphers`; this target records the verified visual transcription, explicit `key.tsv`, mechanical replay (`replay.py`), and 5,000-trial French lexicon control (`control.py`).

## Reading
- Mechanical output: `L01: mercipetiterosecherienavredete` / `L02: savoirmladenespereplustevoirici`
- Modernized French: *M. D. G. — Merci petite Rose chérie, navré de te savoir m[a]lade, n'espère plus te voir ici.*
- English: *M. D. G. — Thank you dear little Rose, sorry to hear you are ill, no longer hope to see you here.*

## Transcription doubts
- `40 8 6 30 10` (L02 w2, `mlade`) - read: `m[a]lade`; checked: image, decode (author or compositor omitted one `6` = `a` between `40` = `m` and `8` = `l`; image clearly shows `40863010`).

## Escalation
- **Same-key siblings**: Checked Didier Müller index and catalogue; no other M. D. G. notices with this prefix-free decimal key were found.
- **Original scan**: Checked Didier Müller Gallica crop `18781109-MDG.jpg`; all 61 tokens are sharp and unambiguous.
- **External solutions**: Checked `Dani-Navarr0/Ciphers` (prior reading credited in `profile.json`).
