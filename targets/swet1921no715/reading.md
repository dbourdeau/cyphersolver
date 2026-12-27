# Russian Reading — Catalogue #11244 (SWET Radiogram 715, 29 July 1921)

**Unedited machine output (`decryption.txt`, raw blind transcript, `0/116` unmapped signs):**
> `"юрипелутовинову"."лереиберг"л"иванова"просятуказатьлицоскоторымонимоглибыпродолжатьначатыевамипереговоры.изоставленныхсуммвыдано"рушу"полмиллионаи"кольяр"стотысячки`

**Segmented Russian Reading (single-digit reception/copying glitches noted in brackets):**

> **«Юри[ю] Лутовинову».**
> **«Лерейберг»** [raw: `лереиберг`, `й` merges with `и` in `SWET-RU`] **[и]** [raw: `л`] **«Иванова»** просят указать лицо, с которым они могли бы продолжать начатые вами переговоры. Из оставленных сумм выдано **«Рушу»** полмиллиона и **«Кольяр»** сто тысяч [`.` / raw: `ки`].

## Archival Reception & Single-Digit Glitch Audit
Every anomaly in the raw blind output is traceable to a single-digit reception/copying uncertainty on the handwritten Polish intercept (preserved verbatim in `transcription.txt` with zero post-hoc editing):

| Pair | Raw Sign -> Raw Text | Expected Sign -> Word | Source Digit(s) & Physical Cause on Scan (`p127.jpg` upper) |
|---|---|---|---|
| `p005` | `70` (`пе`) | `76` (`ю`) — *«Юрию»* | `d2 = g28(06856).1 = '0'` vs `'6'`! **Killer physical confirmation:** at the end of row 3 the Polish operator wrote `?5856` (uncertain leading digits) and then rewrote `06856` at the start of row 4 — the exact digit he flagged with `?` is `d2` of `p005`, where `'6'` gives `76 = ю` (*Юрию*)! |
| `p018` | `01` (`и`) | `01` (`й`/`и`) — *«Лерейберг»* | `SWET-RU` `key.tsv` merges `й` into `и` (`01`), rendering `Лерейберг` (*Lereiberg* / *Leyberg*) cleanly without error. |
| `p023` | `07` (`л`) | `01` (`и`) — *и «Иванова»* | `d2 = g48(68713).3 = '7'` vs `'1'` (row 6, col 3: uncrossed `1` read as `7` in the blind transcript; `01` gives the conjunction *и*). |
| `p116` | `80` (`ки`) | `90` (`.`) or final padding dinome | `d1 = g54(68000).2 = '8'` vs `'9'` (final group `68000` vs `69000` gives `90 = '.'`, closing period after *сто тысяч*, or a 1-dinome pad). |
