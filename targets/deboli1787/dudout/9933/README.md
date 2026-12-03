# deboli1787 / dudout / 9933: table 9933, despatches Z3-48 (30 Nov 1787) and Z3-53 (18 Dec 1787), read in part

Brice Dudout, 3 Dec 2026. Catalogue 416 (AGAD Zbiór Popielów 3), the pieces in table 9933. This folder sits beside the older-code
reading of `targets/deboli1787` and changes none of its files. Table 3865 is in `targets/deboli1786` (PR #372, then #381).

**Status: read in part.** Sure words 1,553 of 2,183 = 71.1 %, the read share under the 19 Nov 2026 rule (only sure words
count); sure + probable 85.4 % and 96.2 % with restored words, given for comparison only. The key is PARTIAL, not validated.

## The documents
| piece | AGAD ZbPop 3 | date | groups | words of the clear of the time |
|---|---|---|---|---|
| Z3-48 | scans 152 right - 153 right | St Petersburg, 30 Nov 1787 | 736 (695 non-null) | 618 |
| Z3-53 | scans 168 right - 171 right | St Petersburg, 18 Dec 1787 | 2,316 (2,199 non-null) | 1,565 (the clear covers a prefix; 386 cipher groups at the end have no clear) |

Contents (from the decryption):
- **Z3-48**: Deboli acknowledges two despatches from the King. He then reports a talk with the Vice-Chancellor (Ostermann) at
  the Hermitage on the Turkish war: Field Marshal Rumyantsev's corps and Prince Potemkin's command, near Khotyn (Choczim), are not
  yet in reach to cover the Polish frontier against Turkish incursions. Then a conversation with the Prince of Nassau(-Siegen).
- **Z3-53**: a talk with the Vice-Chancellor about questions put to the Palatine of Russia by a Russian general, and about the
  dispositions of the Russian court on the proposed treaty. It also covers Stackelberg's part, Ostermann's wish to keep the
  negotiation secret, and what the Prussian minister at Warsaw learns.

## Files
- `transcription/z3_48.txt`, `transcription/z3_53.txt`: the cipher groups, one line per manuscript line. They were transcribed on 5 Nov 2026,
  before the clear of the time was opened. Z3-53 includes Brice's corrections. The data lines are identical to our frozen files,
  whose SHA-256 values are in the headers.
- `key/key9933_fable_lot5.tsv`: **the measured key**. Fable (Anthropic API) proposed it on 11 Nov 2026 from six learning despatches aligned
  with their clears in AGAD AKP 269. It has 1,513 entries: 350 sure, 539 probable and 624 restored by the subscript rule (a = value minus its last
  letter), plus a closed list of nulls. Its SHA-256 is bbe59468…3b73, and it is frozen as Fable wrote it, with French headers.
- `key/key9933_fable_lot5_large.tsv`: Fable's extended key, which adds 247 low-support or restored entries. Fable gave it "for
  reading, not for measuring".
- `decryption/z3_48.txt`, `decryption/z3_53.txt`: the unedited key output, group by group, made by `tools/decode9933.py`. Values
  that come only from the extended key are marked `+`; the five extended values set aside are marked `!`.
- `reading/`:
  - `PREREG-FABLE-LOT5.md`: written before the measurement and frozen at 11 Nov 2026 17:57:54 CET
    (SHA-256 522d9483…a89ff7);
  - the measurement outputs (`MESURE-*.out`);
  - the first count (`LECTURE-FABLE-LOT5-*.out`) and the 3 Dec count (`LECTURE-v2-*.out`), which gives the justification for each word
    that changes class.
  These are our working files, in French.
- `tools/`:
  - `mesure9933_v3.py` is Fable's measuring tool;
  - `lecture_fable_lot5.py` is our word-class count, frozen with the preregistration;
  - `integ_fable_0312.py` is the 3 Dec recount (its local numpy path line is removed);
  - `decode9933.py` writes the decryption.

## The measurement (one only, 11 Nov 2026)
Z3-48 and Z3-53 were held out from Fable and were not sent to it. The measurement used the frozen key and tool, against the clears of the
time, with 200 shuffled keys for each piece:

| piece | words read strictly (S) | characters | best shuffled S | margin |
|---|---|---|---|---|
| Z3-48 | 0.725 | 0.666 | 0.013 | +0.71 |
| Z3-53 | 0.706 | 0.656 | 0.013 | +0.69 |
| both | 0.711 | 0.659 | | about +0.70 |

**Verdict PARTIAL**: VALIDATED needed S ≥ 0.85. Honesty note: both pieces had served to train an earlier Opus key, GEL9933. That key was
not measured on them, and they were new to Fable only. Both pieces are now consumed. Any key derived from this one needs other
held-out 9933 despatches, frozen under the holdout convention (freeze pushed before measuring).

## The reading (words of the clear of the time, mechanical classes)
- **Sure**: every character lies under a key value identical to the clear.
- **Probable**: every character lies under an identical value or a neighbouring one (one letter off, or the same stem with another ending).
- **Restored**: no character lies under a wrong value; the rest comes from groups with no value, read by the clear only.
- **Unresolved**: anything else.

On 3 Dec, Brice decided to integrate Fable's extended key for the reading. Its values lie outside the measured key, so a word they
gain counts as probable at most. It is an independent reading by Fable (Anthropic API), not checked by a person.

| piece | words | sure | probable | restored | unresolved | sure + probable | + restored |
|---|---|---|---|---|---|---|---|
| Z3-48 | 618 | 448 | 86 | 67 | 17 | 86.4 % | 97.2 % |
| Z3-53 | 1,565 | 1,105 | 225 | 169 | 66 | 85.0 % | 95.8 % |
| both | 2,183 | 1,553 | 311 | 236 | 83 | **85.4 %** (11 Nov: 83.6 %) | 96.2 % |

The 39 new probable words include *resultat*, *poursuivit*, *requisition*, *executer*, *penetre*, *integrite* and *subordonné*. The full
list with groups and values is in `reading/LECTURE-v2-*.out`.

**Set aside:**
- Five extended values give a wrong letter under the clear: 1241 = cather, 1671 = ej, 828 = ans, 2749 = non and 483 = uent.
  The six words they touch stay restored.
- Fable also suggested that tables 3865 and 9933 are one table. Our 3865 key K3 (`targets/deboli1786/key/key3865_K3.tsv`) agrees with Fable's 9933
  values on 0 of 263 shared groups. Used to fill gaps, K3 gives 0 right and 35 wrong occurrences.

The clear of the time (AGAD, Archiwum Królestwa Polskiego 1/11/0/-/269) is quoted here only as isolated words. The running
text of the reading against it is not included.

## Credits
- Key and measuring tool: independent reading by Fable (Anthropic API, lot 5, 11 Nov 2026).
- Transcription, preregistration, measurement and count: Claude Opus (AI agents) for Brice Dudout. Transcription corrections: Brice Dudout.
- Clear texts of the time: AGAD, AKP 269. Cipher despatches: AGAD, Zbiór Popielów 3. No image is included.
