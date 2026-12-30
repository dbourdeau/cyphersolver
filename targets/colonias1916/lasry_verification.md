# Verification of George Lasry's readings (30 December 2026)

George Lasry's list of 30 December 2026 gives fuller readings on ww1ciphers.com of eight telegrams of the 59 of issue
#4577 (`ww1ciphers_lasry.md`). Each code group he reads that this target leaves open or counts as a hole was checked
here, one row per group in `lasry_verification.tsv`.

## How

- Our transcription (`transcriptions/<no>.txt`) and the rule of `decode.py` (labels, line turned round after July 1916,
  plain line on 14 July 1916, old labels before) give the page and line of each group. His group list was aligned on
  ours group by group.
- **Key:** none of his new values is given by `key_extended.tsv` (the key held here) for that page and line.
- **Consistency:** every group was looked up in all 91 transcriptions, the old labels mapped to the new ones by the key
  rows that carry both. The target's own counting rule needs two telegrams (or a clear copy) for a sure word, and the
  brief needs a second occurrence or an outside source. None of his new values stands in a second telegram: four groups
  repeat, but only inside the same telegram (36511 twice, 34189 three times, 19052 twice, 12719 twice). None of the eight
  telegrams has a clear or pencilled copy here or on his pages.
- **Clear text:** none.
- Values he gives that agree with our `key_one_telegram.tsv` (brigada, reforçar, carabina, saque, fogueiros, indicado,
  engenharia, ferro, inspector, engenheiro, construção, encarregado, caminho, secretário, Relação, processo, ministério
  público, juiz, balas, -x) do not add a second witness: they are the same one-telegram reading.

Two of his values clash with the key: 45155 *marinha* (our key: *marinhagem*, two telegrams; *marinha* is lines 38-39
of the page), and 36511 *pagar*, which would give page 365 a second *pagar* (line 08 is *pagar*, two telegrams). 45182
*ferro* would put *ferro* on two lines of the page (45192 is *ferro*, sure). These are noted, not counted.

Transcription differences (ours used): 11663 group 5 is 18220 here, 28220[?] on his page; 11701 groups 2 and 3 are
60139 and 2509 here, 60137[?] and 2[?]309 there; 11705 groups 5 and 6 are 42719 and 8534 here, illegible there. None
of them changes a count: both sides read these groups the same.

## Counts (sure groups, the target's unit)

| No. | ww1ciphers | Groups | Ours before | His claim | Verified | Ours after |
|---|---|---|---|---|---|---|
| 11680 | m/7251 | 10 | 5 | 10 | 0 | 5 |
| 11663 | m/7292 | 9 | 5 | 9 | 0 | 5 |
| 11729 | m/7362 | 9 | 4 | 9 | 0 | 4 |
| 11701 | m/7407 | 17 | 10 | 16 | 0 | 10 |
| 11724 | m/7409 | 5 | 2 | 4 | 0 | 2 |
| 11746 | m/14952 | 22 | 6 | 21 | 0 | 6 |
| 11705 | m/7421 | 7 | 5 | 7 | 0 | 5 |
| 11745 | m/14953 | 10 | 1 | 8 | 0 | 1 |

His "Cyphersolver" counts include our one-telegram words, which this target counts as holes. 48 of his units were
checked: 46 plausible, 2 rejected, 0 verified. fraction_read stays 0.897 (948 of 1,057); no text changes state.
His values are good leads: a second telegram with the same group would make each of them sure.
