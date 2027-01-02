# trud1920no88: Field Staff of the 1st Cavalry Army (PRIMA, Novograd-Volynsky) to South-Western Front Staff (KWINTA), 2 July 1920: TRUD Radiogram Nr 88 (CAW-WBH I.301.8.667/2 pp. 35-36; catalogue 6964)

Status: decoded, not read (`12 / 29 = 41.4%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; below the 45% read-in-part threshold; 5,000-trial random permutation controls `z = 10.57` key-table and `z = 8.98` pair-shuffle, `0 / 5,000` exceedances; shift `99` beats all other 99 shifts).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.667 part 2, PDF pp. 35-36 (ff. 173-174, ink 874-875, L.dz. 2515)`
- **Source URL:** https://web.archive.org/web/20200703191912id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_667_2.pdf#page=35
- **Cipher family:** Soviet South-Western Front `TRUD` 2-digit Russian homophonic letter substitution (`targets/trud1920`, reconstructed directly from the Polish Cipher Bureau's pencil decipherment on `CAW I.301.8.671/1` pp. 45, 47 [catalogue `6986`]), applied at **shift 99** (`(written_pair + 99) mod 100`), restarting pair boundaries after clear words/figures and zero padding. Note that `targets/trud1920/NOTES.md` observed that `6964` reads at shift 99 (`kawyćki trud kawyćki`) but excluded it from that multi-document package.
- **Measured length:** `62` five-digit cipher groups (`62` distinct; together with the two clear 6-digit reference groups `127581` and `412621`, this matches the Polish header count `64 gr.`), yielding `153` digit pairs (`140` valued under the confirmed 35-pair odd-numbered TRUD table).
- **Structural parity property & historical context:** Because all 35 confirmed pairs in the base TRUD table are odd two-digit numbers (`07..87`), valid shift-99 ciphertext pairs (`table + 1 mod 100`) are strictly even two-digit numbers; every odd written pair in `#6964` pinpoints either a ±1 wireless reception slip by operator Fabia or open code `19` (`20 -> 19` in `воен[к]ом`, independently corroborating the tentative `19 = к` noted in `trud1920/NOTES.md`). Sent on 2 July 1920 at 23:00 from `Novograd-[Volynsky]` (captured by Semyon Budyonny's 1st Cavalry Army on 27 June 1920, matching sibling PRIMA → KWINTA dispatch `6965` of 3 July on the preceding leaf pp. 33–34), dispatch No. `1886` (radio `88`) acknowledges receipt of South-Western Front secret directive (`д[и]рективу вашу з[а] нр ... сем[ь] д[р]обь [чет]ыре д[е]вять шесть дробь сек получил`) and is signed by Chief of Field Staff of the 1st Cavalry Army (`начполештарм оди[н] к[он]н[арм]и`) Stepan Andreyevich `З[о]то[в]`, Military Commissar `Пон[у]ковск[ии]`, and for Chief of Army Operations Directorate (`за нач оп[ер] упр арм`) `Шаповал[ов]`.

### Mechanical Output (`decryption.txt`)

`новоградвол[16]никд[18]рективувашуз[70]нр[76]рич[14]т[44]т[6?]ю[19]сем[48]дщобьшчюоыред[11]вятьшестьдробьсекполучилначполештармодичк[35]нн[35]излтоивоен[19]омпончковск[46]ьзаначопцнупрармшаповалги`

### Edited Reading (`reading.md`)

> Новоград [Волынск] д[и]рективу вашу з[а] нр [т]ри ч[е]т[ыре] [и]ю[ля] сем[ь] д[р]обь [чет]ыре д[е]вять шесть дробь сек получил начполештарм оди[н] к[он]н[арм]и З[о]то[в] воен[к]ом Пон[у]ковск[ии] за нач оп[ер] упр арм Шаповал[ов]

### English Translation (`translation.md`)

> Novograd-[Volynsky] *(2 July 1920, 10-verst map, ref. 412621)*: Your d[i]rective u[nder] no. [3]4 ... *(140 ...)* [of July?], 7/[4]96/sec, received. *(period, no. 1886)* Chief of Field Army Staff of the 1[st] Cav[alry Army] Z[o]to[v], Military [C]ommissar Pon[u]kovsk[y], for Chief of [Operations] Directorate of the Army Shapoval[ov].

## 2. Quantitative Controls (`control.py`)

Evaluated with zero newly inferred key cells (strictly using the 35 confirmed odd-numbered pairs from `6986` and `trud1920`) against a strictly disjoint historical Russian Cyrillic 3-gram corpus (`8297` words, `45252` characters; `15` lexicons in `lang/lexicons/` checked):
1. **5,000-trial key-table permutation:** real score `-3.006501` vs null mean `-4.380009` (`sd = 0.129926`), **`z = 10.57`**, **`0 / 5,000` exceedances**.
2. **5,000-trial valued-pair shuffle:** real score `-3.006501` vs null mean `-4.185357` (`sd = 0.131316`), **`z = 8.98`**, **`0 / 5,000` exceedances**.
3. **100-shift sweep (`0..99`):** shift `99` scores `-3.006501` (`140 / 153 = 91.5%` valued pairs) vs best other shift `39` at `-4.12468`.

## Transcription doubts

- `86175 04830` (p. 35 body row 4 groups 1–2) - read: `86175 04830`; checked: image, decode, transcription; `17->16` (odd written pair, ±1 for `18->17=ы`) and `48->47=и` (±10 for `38->37=с`) yield `Новоград [Волынск]`.
- `140 moerd 67420` (p. 35 body row 6 groups 4–5) - read: clear `140 moerd` followed by `67420`; checked: image, decode, transcription; after `140 moerd`, pairing aligns at offset 1 (leaving leading `6` unmatched and ending with single `0` pad in `48860` before `tók, nr 1886 r`), giving unbroken even written pairs across `шесть дробь сек получил`.
- `50202` (p. 36 body row 3 group 4) - read: `50202`; checked: image, decode, transcription; 3x enlargement confirms open-top `0` as second digit (matching `07682` directly above), supplying `50->49=н` and `20->19` (open code `[к]`) in `воен[к]ом`.
- `64800` (p. 36 body row 5 group 2) - read: `64800`; checked: image, decode, transcription; final `00` is two-zero padding at the close before clear `18r 18r á prima`.

- `03026` (p. 36 body row 3 group 7, after `26504`) - read: `03026`; checked: image, decode, transcription; open-top initial `0` (matching `40303` on row 1) gives `40->39=ч` rather than `44->43=у` in `Пон[у]ковск[ии]` (`Pon[u]kovsk[y]`), bracketed as a copying/transmission slip.
- `40742` (p. 35 body row 7 group 2) - read: `40742` (final digit may alternatively be `7`, i.e., `40747`); checked: image, decode, transcription; retained as `40742`.

## Remaining gaps

- Directive reference digits across runs 2–3 (`[т]ри ч[е]т[ыре] ... сем[ь] д[р]обь [чет]ыре д[е]вять шесть дробь сек`) and single-pair slips in `З[о]то[в]`, `Пон[у]ковск[ии]`, `оп[ер]`, `Шаповал[ов]` - blocker: illegible; single reception copy by operator Fabia with no duplicate witness in `I.301.8.667/2`.

## Escalation

- [x] siblings — Reconstructed and verified against `CAW I.301.8.671/1` pp. 45, 47 (`6986`) and sibling shift-99 PRIMA → KWINTA dispatch `6965` on `I.301.8.667/2` pp. 33–34 (`targets/trud1920`).
- [x] clear-pages — Preserved and cross-checked all interleaved clear service markers (`nachtangraw fronta`, `kawyćki trud kawyćki 127581`, `2r 7r 20 goda karta 10 werst putlon 412621 wdyjki`, `140 moerd`, `tók, nr 1886 r`).
- [x] known-keys — Confirmed shift-99 `TRUD` match across all 100 shifts (`0..99`); tested Batch 79 neighbors `#6966`, `#6967`, and `#6984` against all 100 TRUD shifts (all negative).
- [n/a] print — Checked `targets/trud1920/NOTES.md` and `catalogue.json`; printed Polish-Soviet military histories (Nowik 2004, *Bitwa o Ukrainę*) were not searched page-by-page offline for radiogram 88.
- [x] key-rebuild — Re-verified the 35 confirmed odd-numbered pairs directly from the archival scans of `6986` (`I.301.8.671/1` pp. 45, 47) without adding any self-supporting inferred pairs.
- [x] retry — Re-inspected 3x zoom crops of `pp. 35–36`, correcting `57202` to `50202` (`воен[к]ом`) and merging post-`1886` lines into a single unbroken offset-0 segment.
- [x] parallels — Checked neighboring folios of `I.301.8.667/2`; no duplicate reception of radiogram 88 survives in the bundle.
- [ ] physical — Outgoing 1st Cavalry Army Field Staff archive copies (RGVA) and any unfilmed Polish Cipher Bureau working sheets remain unconsulted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station PRIMA to Station KWINTA, 2 July 1920](https://www.ww1ciphers.com/m/2992). 41% of the words of his text stand without brackets. Our own key on our own transcription gives 41% letter for letter. State kept: no more sure words than ours.
