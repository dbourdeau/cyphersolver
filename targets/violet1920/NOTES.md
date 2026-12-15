# VIOLET telegram from Viktor Kopp in Berlin to Moscow, 21 December 1920

Status: read in part.

A pencil copy of Kopp's no. 812 (repeat) in a Polish intercept reads as Russian under single columnar transposition of width 18 with the indicator VIOLET 70679. The Berlin bureau of the Comintern was told to give one million but has nothing to give; Babinskaya leaves on the 24th via Reval on the steamer *Oberbürgermeister Haken*; and the sender lays down rules for enciphering. This is the only VIOLET telegram in the group, so it has its own folder; Kopp's SALAMBO telegrams of the same weeks are in [kopp1920](../kopp1920/NOTES.md) and the Moscow–Copenhagen ROSSIA telegrams in [rossia1920](../rossia1920/NOTES.md).

| Catalogue | Date (1920) | Dispatch · indicator | Correspondents | Cipher words read |
|---|---|---|---|---:|
| [6714](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=7) | 12-21 | 812 (repeat) · VIOLET 70679 | Viktor Kopp → Georgy Chicherin (body for the Polish Bureau, signed Brodowski) | 66 of 114 |

A word counts as read only when the received letters give it with nothing supplied or corrected; the transmitted abbreviation стп (stop) counts as a word. Unread stretches count as one hole per L letters, rounded, where L is the mean length of the read words. `replay.py` measures these figures and checks them against profile.json. Brackets mark supplied or corrected letters and words in both languages.

## Document

- **6714** · [Russian](6714/reading_ru.md) · [English](6714/translation_en.md) · [witness](6714/witness.md). For the Polish Bureau: the Berlin bureau of the Comintern received an order to give "ours" one million but cannot, as it has nothing itself. Babinskaya leaves on the 24th via Reval on the steamer *Oberbürgermeister Haken*. Telegrams are to be addressed to the sender without additions; the Foreign Department will answer no. 107; it is criminal to telegraph […] in "our legal organ". In future: break numbers into groups of six figures, filling the last group with zeros, and encipher the whole telegram, signature included, leaving no words in clear in the middle or at the end. Signed [Brodowski].

## Key and verification

[keys.json](keys.json) gives the zero-based column readout order (width 18). It was fitted on the first transcription with the Stomoniakov solver, without plaintext cribs. Run `python3 targets/violet1920/replay.py` from the repository root with NumPy installed; it uses the shared engine of [rossia1920](../rossia1920/replay.py).

| Slots | z, 2,000 keys | z, 200 keys | Edition z, 200 keys | Shuffled fit z | Blind sample, first transcription | Blind sample, collated |
|---:|---:|---:|---:|---:|---:|---:|
| 679 | 16.84 | 16.58 | 18.11 | 5.76 | 22/31 groups (144/155 letters) | 26/31 groups (148/155 letters) |

The saved matched-length plant recovers its generating order. The blind sample is an independent transcription of part of the sheet, made before the collation. The saved results have no external timestamp.

## Collation against the scan

Every line of the pencil copy was compared with the scan on 11 December 2026. 29 of 136 groups were misread in the first transcription; each change is listed in `6714/collation.tsv`, and the first transcription is kept in `6714/first/` because the key and the controls were fitted on it. Where the hand allows two readings and the scan reading gives no better Russian, the first transcription is kept (NVTEG, SAOTN, NVYVH, NQOLG, and the fourth letter of NGEEH). Two groups the first transcription read as four and six letters, BTSA and IXUDOS, are five letters on the scan (BSTSA, IXUDO); the key puts their letters into words (без, ваш, ответит, телеграфировать, три), so only YOESBI stays masked.

## Transcription doubts

- BTSA (p. 7, line 1, group 4) - read: bstsa; checked: image, decode, transcription; five letters on the scan; four of the five fall into words.
- IXUDOS (p. 8, line 7, group 3) - read: ixudo; checked: image, decode, transcription; five letters on the scan.
- YOESBI (p. 7, line 2, group 1) - read: masked; checked: image, decode; six letters on the scan, so one is extra.
- NVTEG, SAOTN, NVYVH, NQOLG (pp. 7–9) - read: as first transcribed; checked: image, decode; the pencil letters g/q, n/m and h/k cannot be told apart at full resolution.
- HLVR (p. 9, line 7, group 6) - read: hlvr; checked: image, decode, transcription; the short final group is kept.

## Prior readings

No earlier reading of no. 812 was located ([searches](PRIOR_ART.md)). British decrypts in GC&CS HW 12 at The National Archives and the Comintern files are unchecked, so `prior_solution.exists` stays "unknown".

## Remaining gaps

- Letters wrong in the received text (for example стоп written stp, Ко[м]инте[р]на, полу[ч]или, ши[ф]ро[в]ана) - blocker: needs-physical-access; each line was compared with the scan and the clerk's letters are as transcribed or cannot be told apart; the transmitted letters can come only from another witness (the Soviet file copy, or a British intercept in TNA HW 12).
- The opening serials (r, sodin, go, ?nimer), the passage after телеграфировать (kleromokovyehk), the clause after органе (nooinyxhovychki), the letter u after пароходом and the letters before три шесть (vanin?n) - blocker: needs-physical-access; checked on the scan; no Russian reading fits the letters without several changes.
- YOESBI - blocker: illegible; six letters in a five-letter position on the only copy.

## Escalation

- [x] siblings — Kopp's SALAMBO telegrams of November–December 1920 (kopp1920) have their own orders; none reads this one. The first message on the same sheet, a repeat of no. 658 of 6 December under VIOLET 96215, is another document of this indicator; it was not transcribed or read here. Trying the 6714 order on it is a task for that document; it would not change the reading of 6714.
- [x] clear-pages — Checked the clear headings, the repeat note, the indicator VIOLET 70679, the closing check and the continuation numbering on pp. 7–9.
- [x] known-keys — Compared the recovered 1921 orders of the Stomoniakov, Voikov and Lejava targets; none reads this telegram.
- [x] print — Searched DVP III, *Sovetsko-germanskie otnosheniia* II and Google Books (PRIOR_ART.md); HW 12 needs an archive order.
- [x] key-rebuild — Fitted the order, ran a plant of the same geometry and an optimised shuffle.
- [x] retry — Collated every line with the scan (11 December 2026); the independent sample agrees better with the collated groups, and the edition score rises.

## Sources and credit

The intercept is held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, Division II records I.301.8.660/7, PDF pp. 7–9. The link leads to the public archived WBH PDF; no scan reproductions are included. [Scan reference](sources.tsv).

Daniel Bourdeau and the Cyphersolver project catalogued the intercept. The columnar solver, Russian corpus and controls come from the 1921 Stomoniakov study by tttzqw with Gemini 4 Carbon; the order here was fitted separately. [Stomoniakov study](../stomoniakov1921/NOTES.md).

AI tools (Codex, Claude, Gemini) were used under Craig Vander Galien's direction: Codex transcribed and fitted the telegram, Gemini made the independent sample and review, and Claude collated the transcription with the scan and read it again. Responsibility for this submission rests with Craig Vander Galien. Please credit him for this reading.
