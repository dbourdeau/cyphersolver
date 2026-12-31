# Notes — `kommunist1920no15` (CAW I.301.8.664/5, p. 97, f. 656)

Status: **read in part** (**20 of 32 word-slots sure exact, 62.5%**: 12 holes = `n[a]`, `oper[a]tivnaya`, `predlagae[m]`/`0058`, `ezhe[d]nevny[e]`/`73`, `sostoya[..]`, stray digit runs `6`, `66`, `6`, and the four isolated single-letter fragments `д, д, ч, п`; counting those four fragments gives **24/32 = 75.0%**; groups 70–275 absent from CAW I.301.8.664/5).

Scan: [CAW I.301.8.664/5 via Wayback Machine](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf), p. 97 (f. 656). The catalogue leaves the year open (**1920 or 1921**), and the indicator header reads `1 čast = kommunist tok` ("part 1"; handwritten `1 čast` resembles `10ast`).

## Cipher system

`kommunist1920no15` uses the exact same Polish Cipher Bureau 29-letter column-transposition substitution family as `krasnyj1920`, `pechatkino1920`, and `klub1920`:

- **Alphabet (29 letters, omitting `ё й ъ э`):** `абвгдежзиклмнопрстуфхцчшщьыюя`
- **Indicator:** `коммунист` (deduplicated `комунист`, width **8**; the exploratory 3,836-keyword screen script used to find it is not bundled in this folder, while `control.py` checks the table non-circularly against general Russian unigram/bigram frequencies), written row-by-row into a 4×8 grid:

```
к(01) о(08) м(15) у(22) н(29) и(21) с(14) т(07)
а(02) б(09) в(16) г(23) д(28) е(20) ж(13) з(06)
л(03) п(10) р(17) ф(24) х(27) ц(19) ч(12) ш(05)
щ(04) ь(11) ы(18) ю(25) я(26)
```

- **Column read order (outside-in, alternating down/up):** col 0 down (`01–04`), col 7 up (`05–07`), col 1 down (`08–11`), col 6 up (`12–14`), col 2 down (`15–18`), col 5 up (`19–21`), col 3 down (`22–25`), col 4 up (`26–29`).
- **Starts:** `[1, 8, 15, 22, 29, 21, 14, 7]` (exact match to the `krasnyj1920` / `pechatkino1920` / `klub1920` rule).
- **Framing:** continuous stream of `XXN` triplets across five-digit telegraph groups, where `XX` ∈ `[01..29]` is the letter code and `N` (`0–9`) is a variable null digit.
- **69 five-digit groups (67 distinct), 22 distinct two-digit codes attested** (`key.tsv` counts: `19` confirmed [2+×], `3` probable [1×], `7` inferred [0×]).

## Framing anomalies in groups 47–69

The first 46 groups (**77 consecutive triplets**, 231 digits) decode cleanly with zero errors (`p < 10^-41` for `[01..29]` concentration alone). In the final 23 groups (verified at 4× zoom on p. 97), there are **5 open unframed/corrupted digit runs** (matching `decode.py`, `replay.tsv`, and `profile.json`):

1. **`g47+1` (`86287`)**: stray single digit `6` after `018` (`к`) before `287` (`д`).
2. **`g52+1` (`96621`)**: stray pair `66` after `129` (`ч`) before `214` (`и`).
3. **`g53+1` (`46075`)**: stray single digit `6` after `214` (`и`) before `075` (`т`).
4. **`g60+2..g61+0` (`00005 82041`)**: after `200` (`е`, spanning `g59+4..g60+1`), unframed run `0058` (`00` filler plus possible truncated `158` = `м`, completing `предлагае[м]`).
5. **`g63+0` (`73297`)**: `73` stands where context requires `д` (`28`) for `еже[д]невны[е]`.

There is also **1 non-loss framing drop** (decoded cleanly with no hole): **`g54+0` (`12101`)**, where `12` (`ч`) lacks its third null digit `N` before `101` (`п`).

## Unrelated/sibling `komunist` telegrams in the same dossier (`I.301.8.664/5`, pp. 96, 99–108)

`I.301.8.664/5` also contains April 1921 telegrams carrying the indicator `komunist` (single `m`), which use **different** ciphers and already bear Polish Cipher Bureau interlinear Cyrillic readings on the sheets:

- **Telegram 3981 (pp. 96, 99–101, clean copies pp. 103–106; 27 April 1921, Obdorsk/Berezov)**: uses **even two-digit codes `02..56`** (`= 2 × [01..28]`), with no null digit:
  `02:с 04:а 06:и 08:ц 10:я 12:ю 14:х 16:з 18:о 20:е 22:б 24:л 26:ч 28:ь 30:ф 32:ж 34:н 36:к 38:в 40:м 42:ш 44:ы 46:у 48:д 50:т 52:р 54:г 56:п` (`58:щ` inferred).
  Arranged in 4 rows of 8 (`саицяюхз / оеблчьфж / нквмшыуд / тргпщ`), showing strong column grouping (`бвг`, `лмп`, `чшщ`, `ьы`, `хфу`, `зжд`).
- **Telegram 3989 (pp. 102, 107–108; 27 April 1921)**: uses a separate non-even two-digit system (e.g. `59739 45411 79626 03063 46620` glossed `радиотелегра`).

Because these April 1921 messages use distinct cipher systems and carry Bureau readings, they are documented here for reference rather than mixed into `key.tsv` for `kommunist1920no15`.

## Transcription doubts

The checks are the contributor's (agp1p7), on the scan of p. 97 at four times size. The five digit runs are described above under "Framing anomalies".

- Groups 47, 52 and 53 - read: a stray 6, 66 and 6; checked: image, decode; the digits stand on the sheet and do not fit the frame of three
- Groups 60-61 - read: 0058; checked: image, decode; perhaps a cut 158 (м)
- Group 63 - read: 73; checked: image, decode; the sense needs 28 (д)

## Remaining gaps

- **5 open digit runs in `g47–g63`**: stray `6`, `66`, `6`, `0058` (possibly truncated `158 = м` for `предлагае[м]`), and `73` (context `28 = д` for `еже[д]невны[е]`) - blocker: illegible (digits lost or added in reception).
- **Missing groups `70–275`**: header states 275 five-digit groups, but only part 1 (`g01–g69`) survives on p. 97 of `I.301.8.664/5` - blocker: needs-physical-access.

## Escalation

- [x] siblings - the other `komunist` telegrams of the file (pp. 96, 99-108) use other ciphers
- [x] known-keys - the table follows the rule of krasnyj1920, pechatkino1920 and klub1920
- [n/a] key-rebuild - the table is complete: it follows from the keyword and all its values are known
- [x] retry - groups 47-69 read again at 4x zoom
- [x] clear-pages - in part: pages 96 and 99-108 of the same file were read; they hold other telegrams, no clear copy of this one
- [x] print - in part: Two more web searches on 31 December 2026 (Polish) found the general studies (Nowik; Ostanek; HistoCrypt 2020, Documents of the Polish-Soviet War) and nothing on this system. The books themselves were not opened.
- [ ] physical - `CAW I.301.8.664/4` is the next file to look in for groups 70-275 and for a second copy that settles groups 47-63
