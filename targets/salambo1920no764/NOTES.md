# Viktor Kopp (relaying Paweł Łapiński) to Georgy Chicherin, Berlin to Moscow, 16 December 1920: SALAMBO Radiogram No. 764 on Upper Silesian plebiscite tactics, Polish interpretation of the preliminary treaty, Sejm elections, Latvian recognition, and monitoring German-Russian-Lithuanian intrigue (CAW-WBH I.301.8.660/6 pp. 67–69, catalogue 12128)

Status: read in part (`40 / 113` exact words = `35.4%`, `530 / 761` exact letter cells = `69.6%`, `0.0%` unmarked differences).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json) · [Prior Art](PRIOR_ART.md)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 6, fols. 646–648 (pencil 767–769), Toruń docket 5225, PDF pp. 67–69 ([Archive PDF](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=67), Catalogue `#12128`).
- **Cipher System**: Soviet NKID **SALAMBO** single ragged 26-column transposition over Latin-transliterated Russian.
- **Frozen Sibling Key Match (`KKLLL`)**: The spoken header `salambo tri piat siem nul` (`35700`, omitting one repeated `siem` from `35770`; 154 five-letter groups = `770` cells across pp. 67–69) identifies **SALAMBO Key 35** (`targets/chicherin1920no7950/key.json`, width `26`). Applying it unchanged to all `770` cells immediately recovers a coherent diplomatic intelligence report from Paweł Łapiński relayed by Viktor Kopp to Chicherin.

## Historical Summary

A 770-letter continuation of Łapiński's Warsaw political intelligence reporting (16 December 1920): (1) Polish efforts to delay the final resolution of the Upper Silesian plebiscite through a broad campaign reaching London; (2) Polish emphasis on Soviet non-interference and interpretation of the Riga preliminary treaty as implying Soviet de facto renunciation of the Lithuanian-Russian treaty; (3) sharpening Polish constitutional conflict over the Senate and presidential election method, pointing to Sejm elections in March; (4) Polish diplomatic steps in Entente capitals to secure Allied recognition of Latvia (involving the Riga representative and Paderewski); and (5) a circular instruction to all Polish embassies to closely monitor German-Russian and Lithuanian intrigue.

## Verification and Statistical Controls

- **Replay (`docs/_replay.py --check`)**: `40 / 113` exact words (`35.4%`), `530 / 761` exact letter cells (`69.6%`), `0` unmarked differences (`0.0%`), `reproduces (every difference marked)`.
- **5,000-trial non-circular controls (`control.py`)**:
  - Random 26-column order permutation control: `z = +9.77` (`0 / 5,000` exceedances).
  - Random ciphertext stream shuffle control: `z = +10.03` (`0 / 5,000` exceedances).

## Transcription doubts

- Single-witness cursive intercept across three sheets (`I.301.8.660/6` pp. 67–69) contains 8 visibly short/damaged 4-letter groups (`dmdo?`, `ewet?`, `evig?`, `uxiw?`, `iwae?`, `sonm?`, `ohne?`, `e??si`) padded to 5 cells with `?`, plus routine single-letter Morse/cursive slips across the remaining 761 letters, all explicitly bracketed in `reading.md`.

## Remaining gaps

- 73 words carry bracketed single-letter reception repairs or brief unread spans (`[...]`) in `reading.md`; no second archival witness is available.

## Escalation

- [x] Archival witness (pp. 67–69) transcribed and SHA-256 recorded in `sources.tsv`
- [x] Unchanged sibling key (`targets/chicherin1920no7950/key.json`, SALAMBO Key 35) verified via `docs/_replay.py --check` (`0.0%` unmarked)
- [x] Non-circular 5,000-trial statistical controls passed (`z = +9.77` / `+10.03`, `0 / 5,000`)
- [ ] Optional: collate against an incoming Moscow NKID witness to resolve remaining single-letter Morse slips
