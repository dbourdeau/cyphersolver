# UPA Kholodnoiartsi-1 and Kholodnoiartsi-2 Casualty Cards (1946)

- **Status**: in progress
- **Catalogue ID**: `#13069`
- **Shelfmark**: Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-11-028` to `-048` (Kholodnoiartsi-2) and `acdvr-31-11-124` to `-132` (Kholodnoiartsi-1)
- **Online scans**: `avr.org.ua` records `28406–28426` (21 cards, of which `28414` "Київ" has blank name/birthplace) and `28502–28510` (9 cards, of which `28507`, `28509`, `28510` have blank names and clear birthplaces) — **26 ciphered casualty cards** in total.
- **Date**: March–May 1946 (reporting casualties from Oct 1945 – May 1946)
- **Plaintext language**: Ukrainian (Zhovkva / Yaniv / Lviv area)

> **The names.** The cards name private people who died in 1945 and 1946, and whose families may be living. In every file
> of this folder their surnames and forenames are given by initials and their dates of birth by the year (maintainers,
> 31 December 2026). Cover names and villages are kept. The cipher letters are kept as they stand on the cards. The 16
> name words that count as read were exact outputs of the key before they were masked and are counted as before; the raw
> outputs of the unread name words are no longer shown. The key and the cipher signs are published as before, so a determined reader could still work the masked words out.

## Prior Work

`catalogue.json` `#13069` (`vetting.key_held`) records that **Daniel Bourdeau** (with Claude Opus 5.6) recovered the period-7 key (`1-0-2-1-9-4-6`, two trailing nulls per word) on **22 December 2026** and held an unpublished draft reading of three sample cards (`28411`, `28423`, `28409`), noting that three of the 25 March cards gave only doubtful names. The present folder is an independent transcription and key-verification pass building on that key structure; it is not a first break.

## Cipher System

Both companies (Підвідділ "Х1" and Підвідділ "Х2") use the same cipher:

- **Alphabet** (33 letters, including `ґ` at index 4 and soft sign `ь` at index 32):
  `а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я ь`
- **Key**: Period-7 additive shift **`1 - 0 - 2 - 1 - 9 - 4 - 6`** (the date **10.2.1946**), running **continuously across all cipher words on each card** (surname/given name → second name → birthplace).
- **Nulls**: Two random null letters are appended to the end of every cipher word and do **not** advance the key index (e.g., on `28423` "Хома": `хетлчок` and `ґуерйкут` are two name words of 5 and 6 letters + 2 nulls each, `штсьнїмо` = `Поляни` + `мо`).

## Scan Re-transcription Pass (`#4730` Follow-up, 29 December 2026)

All 26 card scans from `avr.org.ua` were re-inspected from 3x zoomed high-contrast crops, directly addressing the `#4730` review items:

1. **Exact readings recovered from scans (+8 exact words, `16/72` → `24/72` = `33.3%`)**:
   - `28408`: word 1 is `ттжхзсшм` (`тт`, not `тг`) → exact; word 2 is `юєрмпчв` (`п`, not `и`) → exact.
   - `28411` & `28417`: line 4 is `дхвщтжіцаан` / `дхвщтжіцано` (6th letter is `ж` with central stem, not `з`) → **`Дубровиця`** exact on both cards.
   - `28415` & `28423`: word 2 is `ґуерйкцз` / `ґуерйкут` (5th letter carries a curved breve `й`, not two-dot `ї`) → exact on both cards.
   - `28424`: word 1 is `ттжхзсшє` (`тт`, not `тг`) → exact.
   - `28505`: word 2 is `рмцалмчуь` (3rd letter has the descender of `ц`, not `у`) → exact.
2. **Specific `#4730` review checks**:
   - `28504`: corrected word 1 to `пкйсоів` (`к`, not `ю`, confirmed on scan); it remains `[...]`.
   - `28406`: corrected word 3 to `мпцсмтьмблю` (`мп`, not `мн`, confirmed on scan) and word 2 to `шимсовя`; key output remains `[...]`.
   - `28425`: 3x crop confirms `бнєсрнку` (8 letters, 6 core, a clean name word), `зеввл` (5 letters, 3 core), and `штсьнїзв`. Because `штсьнї` is the `j ≡ 4 (mod 7)` encipherment of `Поляни` (as on `28408`, `28410`, `28423`, `28424`, where words 1+2 total 11 core letters), word 2 on `28425` is 2 core letters short of reaching `j ≡ 4` (either 2 letters were omitted by the clerk in word 2, or `штсьнї` was copied from the `j ≡ 4` Poliany cards). Words 2 and 3 remain `[...]`.
   - `28413`: 3x crop of word 2 (`іляуожтжомкбсь`) shows letter 4 has the curved down-left tail of `у` (`у - 1 = т`, not `х`), letter 5 is `о` (`о`), letter 6 is `ж` (or `з`, giving `е`/`є`, not `т` for `р`), and letter 12 has an extra `б` before the 2 trailing nulls `сь`; line 4 is `звтьпсожно`. Because the key does not yield an exact surname, words 2 and 3 remain `[...]`.
   - Additional scan-faithful transcription fixes: `28410` (`лосіучу`), `28412` (`изйсюгрійха`), `28416` (`цщешщбцкар`), `28418` (`хлчакйчлб`), `28421` (`їігуьї`), `28426` (`двіаффнк`), `28502` (`рліїонбон`), `28503` (`є?бичкі`, 2nd letter obscured by a rust stain), `28506` (`цимсоуф`, trailing mark is a hyphen, not `р`).

## Summary of Contents

The 26 ciphered casualty notifications ("Повідомлення IX про смерть повстанця") record fallen soldiers of UPA companies Kholodnoiartsi-1 and Kholodnoiartsi-2. Because these entries name real historical individuals, `reading.txt` and `translation.txt` retain **only** exact mechanical key outputs (`24/72` cipher words: every single letter produced directly by the key, zero supplied letters, zero `i/y` or bracketed emendations). All `48` other personal and village names (including the partly read surname on `28409`) remain `[...]`.

## Verification

- **Statistical control** (`control.py`): Scores the continuous period-7 shift `[1, 0, 2, 1, 9, 4, 6]` (after stripping the 2 trailing nulls per word) against 2,000 random period-7 keys on all 26 cards (72 cipher words, 473 core letters): real = `-3.5012`, null mean = `-4.1122` (sd = `0.0893`, max = `-3.7818`), `Z = +6.84`, `0/2000` exceedances, `p = 0.00050`.
- **Key replay** (`replay.py` / `replay.json`): `24` of `72` cipher words (`33.3%`) match the key output exactly (`0` `i/y`, `0` marked, `48` unread `[...]` holes; `48` holes total; **0.0% unmarked word differences** and **0.0% unmarked unit differences**).

## Remaining gaps

- **48 unread cipher words (`[...]`) across the 26 cards** (`blocker: workable`): Despite re-transcribing all 26 cards from 3x zoomed crops (raising exact matches from `16/72` to `24/72`), the remaining 48 words still do not decode to clean Ukrainian personal or village names under the continuous period-7 shift `1-0-2-1-9-4-6` due to cursive ambiguity, clerk encipherment/omission slips (such as the 2-letter phase deficit on `28425` and the extra letter `б` on `28413`), rust damage (`28503`), and possible key/phase differences on the 25 March 1946 Х1 cards (`28502–28508`). Every such name remains `[...]` until exact key replay holds.

## Escalation

1. Compare the remaining 48 unreadable words against higher-resolution archival scans from ЦДВР (Lviv) where `avr.org.ua` web images (`600px` wide) leave cursive strokes (`и/н/п/т`, `ж/з/в`, `г/ґ`) ambiguous.
2. Investigate whether the 6 Kholodnoiartsi-1 cards of 25 March 1946 (`28502–28508`, where `28505` word 2 now decodes exactly) use a different key/null convention on word 1 or clerk slips on `28502–28504`, `28506`, `28508`.
3. Keep every unverified personal or village name marked `[...]` until exact key replay holds for every letter.
