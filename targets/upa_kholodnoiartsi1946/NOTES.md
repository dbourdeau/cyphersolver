# UPA Kholodnoiartsi-1 and Kholodnoiartsi-2 Casualty Cards (1946)

- **Status**: in progress
- **Catalogue ID**: `#13069`
- **Shelfmark**: Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-11-028` to `-048` (Kholodnoiartsi-2) and `acdvr-31-11-124` to `-132` (Kholodnoiartsi-1)
- **Online scans**: `avr.org.ua` records `28406–28426` (21 cards, of which `28414` "Київ" has blank name/birthplace) and `28502–28510` (9 cards, of which `28507`, `28509`, `28510` have blank names and clear birthplaces) — **26 ciphered casualty cards** in total.
- **Date**: March–May 1946 (reporting casualties from Oct 1945 – May 1946)
- **Plaintext language**: Ukrainian (Zhovkva / Yaniv / Lviv area)

## Prior Work

`catalogue.json` `#13069` (`vetting.key_held`) records that **Daniel Bourdeau** (with Claude Opus 5.6) recovered the period-7 key (`1-0-2-1-9-4-6`, two trailing nulls per word) on **22 December 2026** and held an unpublished draft reading of sample cards ("Михайло Вагицкий, Дубровиця"; "Ферко Андрій, Поляни"; "Михайло Сосновський", noting that three of the 25 March cards gave only doubtful names). The present folder is an independent transcription and key-verification pass building on that key structure; it is not a first break.

## Cipher System

Both companies (Підвідділ "Х1" and Підвідділ "Х2") use the same cipher:

- **Alphabet** (33 letters, including `ґ` at index 4 and soft sign `ь` at index 32):
  `а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`
- **Key**: Period-7 additive shift **`1 - 0 - 2 - 1 - 9 - 4 - 6`** (the date **10.2.1946**), running **continuously across all cipher words on each card** (surname/given name → second name → birthplace).
- **Nulls**: Two random null letters are appended to the end of every cipher word and do **not** advance the key index (e.g., on `28423` "Хома": `хетлчок` = `Ферко` + `ок`, `ґуерїкут` = `Андрій` + `ут`, `штсьнїмо` = `Поляни` + `мо`).

## Summary of Contents

The 26 ciphered casualty notifications ("Повідомлення IX про смерть повстанця") record fallen soldiers of UPA companies Kholodnoiartsi-1 and Kholodnoiartsi-2. Because these entries name real historical individuals, `reading.txt` and `translation.txt` retain **only** exact mechanical outputs (`16/72` cipher words: e.g., `Поляни`, `Михайло`, `Вагицкий`, `Іван`, `Яцко`, `Ферко`, `Андрій`, `Дружбляк`) plus two `i/y` spellings of a name (`Андр[і]й`, key output `андрий`) and one village name with one supplied letter (`Дубро[в]иця`, twice). A person's name with any other supplied letter is a hole. All `52` other personal and village names are marked `[...]` pending full re-transcription from the archival card scans.

## Verification

- **Statistical control** (`control.py`): Scores the continuous period-7 shift `[1, 0, 2, 1, 9, 4, 6]` (after stripping the 2 trailing nulls per word) against 2,000 random period-7 keys on all 26 cards (72 cipher words, 474 core letters).
- **Key replay** (`replay.py` / `replay.json`): `16` of `72` cipher words (`22.2%`) match the key output exactly (`1` additional `i/y` word `Андр[і]й`, `3` bracket-marked words, `52` unread `[...]` holes; `56` holes total; **0.0% unmarked word differences**).

## Remaining gaps

- **52 unread cipher words (`[...]`) and 4 bracket-marked/`i/y` cipher words across the 26 cards** (`blocker: workable`): Handwritten Cyrillic cursive transcription errors—including dropped or inserted letters that shift the continuous period-7 key phase on subsequent words of the same card (for instance on `28425`, where `штсьнїзв` decodes to `Поляни` only at a shifted key phase)—corrupt 56 of 72 cipher words. Full letter-by-letter re-transcription from high-resolution crops of all 26 card scans is required before these personal and village names can be published as read.

Maintainer note, 28 December 2026: cards `28406` and `28504` were compared with the scans. On `28504` the second letter of the first word is `к` (`Пкйс.ів`; the transcription has `пюйсоів`). On `28406` the third word begins `мп` (the transcription has `мн`). The other 24 cards were not compared.

## Escalation

1. Re-transcribe every handwritten cipher word on all 26 cards (`avr.org.ua` records `28406–28426` and `28502–28508`) from high-resolution image crops, checking for dropped or merged cursive letters that break the continuous period-7 key phase.
2. Verify whether the 6 Kholodnoiartsi-1 cards of 25 March 1946 (`28502–28508`) use a shifted starting phase or a different key/null convention, as noted in `catalogue.json` `#13069`.
3. Re-run `replay.py`, `docs/_replay.py`, and `control.py` once re-transcription is complete, and keep every unverified personal or village name marked `[...]` until exact key replay holds.
