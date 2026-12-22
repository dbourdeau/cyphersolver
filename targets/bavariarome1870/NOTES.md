# Bavarian legation in Rome, July 1870: the Paris two-figure table tested on drafts with clear text (BayHStA, Gesandtschaft Päpstlicher Stuhl 816)

Status: **not read; test not met.** Four sheets with figures over their clear text were set against the 42-cell table of
`bavariaparis1870` (PR #3090, `verification/measure1/cle-base.tsv`), which is used here unchanged. **The criterion, at the fixed shift +19,
was not met.** No text without a clear text is read here, and no key is claimed.

Transcribed and tested by models (Claude Opus 5.6). **No person has checked the figures, the clear texts or the test.** Contributed by Brice Dudout,
with Claude agents.

## Documents

Bayerisches Hauptstaatsarchiv, München (BayHStA), Gesandtschaft Päpstlicher Stuhl 816, political correspondence, 1870. No image or crop is in this
folder: use the shelfmark and the image numbers. The sheets measured are undated; image 016 also carries a text dated Rome, 25 July 1870.

| Image | Clear text as read by one model | Groups measured |
|---|---|---|
| 016, lower part | (Expédiez dépêche suivante) napolitaine à Chev. Ruiz Feldaffing; signature read Tauffkirchen | 25 |
| 017 | Preussen eröffnet Arnim Credit zu Reparirung hier dienender [last word not legible] ("Arnim" and "Credit" doubtful) | 40 |
| 019 | Zwei päpstliche Bataillone sollen morgen nach Viterbo und Civita marschiren (...) Instruktion über Parlamentiren | 65 |
| 020 | Österreichischer Geschäftsträger versichert mir bestimmt daß Banneville heute Abzug aller französischen Truppen aus Kirchenstaat angekündigt hat | 91 |
| 018 (exploratory only) | Papst hat gestern in eigenhändigen Briefen Napoleon und Wilhelm seine Mediation angeboten | 28 chosen pairs |

The upper part of image 016 and image 188 (15 October 1870) are in another cipher, with numbers from 11 to 230 and no clear text; the legation only
forwarded them to Ruiz de Ballesteros. They are not treated here.

## Tests

1. **Image 018, exploratory, not preregistered.** 28 of 28 pairs (14 different) fit the table at shift +19. The pairs were chosen by hand as clearly
   legible, by an agent who knew the table. This gave the shift for the next test (`verification/exploratory_018/`).
2. **Images 016, 017, 019, 020, one run** (`verification/measure3/`). Protocol, shift, table, bar, script and transcriptions were hashed before the
   run. **The hashes are local: no outside timestamp.** The figures come from a reader who did not know the table. Statistic: the most groups that agree with the
   clear text, in order; 2000 keys with shuffled values as controls; bar 70% of the covered groups and above every control.

| Criterion | Agree / covered | Share | Best control | Controls at least as good (share) | Verdict |
|---|---|---|---|---|---|
| **Primary: +19 for all four** | 28 / 115 | 24.3% | 38.9% | 1388 of 2000 | **not met** |
| Secondary: shift free for each sheet | 77 / 133 | 57.9% | 55.7% | 0 of 2000 | **not met** (above every control, below the 70% bar) |

By sheet, with a free shift for key and controls (descriptive):

| Image | Best shift | Agree / covered | Share | Controls at least as good (agreements; share) |
|---|---|---|---|---|
| 016 | 27 | 8 / 13 | 61.5% | 4; 101 |
| 017 | 30 | 9 / 14 | 64.3% | 364; 100 |
| 019 | 22 | 19 / 43 | 44.2% | 0; 269 |
| 020 | 30 | 41 / 63 | 65.1% | 0; 0 |

Known before the freeze, and written in the protocol: PR #3090 says that the shift changes from one dispatch to the next, so a fixed +19 was not expected to hold
everywhere; and the author of the protocol had noticed that "und" = 10 70 on image 019 would fit +22.

**What this supports.** A single shift +19 is refuted for these four sheets. That the Rome legation used the same table with a shift per sheet
is likely for image 020, which is above all controls on both counts, but the bar fixed in advance was not reached, so it is not claimed as
shown. The scans are 900 pixels wide and many pairs are doubtful; whether that explains the low share was not tested.

**Seen after the fact, not measured:** on images 016, 018 and 020 the second group is the null of the table (base 16) at the shift found (79, 87, 76).
In Paris the null is usually the 7th group.

To run again: in `verification/measure3/`, `cc -O2 -o dp dp.c`, then `python -B mesure3.py ./dp 2000`. `dp.c` is that of PR #3090.

## Prior art (22 Dec 2026)

- **Repository** (main af3a072de33) searched for "Ballesteros", "Feldafing" and "Stuhl 816": nothing on this volume. All pull requests searched for the same
  words, and the open ones by title for Bavaria and Rome: only #3053, #3078, #3090 and #3125, other volumes.
- **DECODE**: not searched live for this piece; the harvest files kept in the repository have no hit for "Ballesteros", "Feldafing" or "Bavarian legation".
- **Cryptiana** (S. Tomokiyo): the page crypto.htm has no entry on Bavaria or Naples; the pages it links to were not opened.
- **HCPortal**: not checked (the address tried gave an error).
- **Web**: two searches on Ruiz de Ballesteros, Feldafing and 1870: nothing on these sheets.
- **Not consulted**: printed editions of the Bavarian correspondence of 1870. We do not say that these texts are unpublished.

## Remaining gaps

- Better scans of images 016, 017, 019 and 020, and a second reader: blocker `illegible` at this size.
- A new sheet, not yet looked at, for a test with a shift fixed by rule: blocker `workable`.

## Escalation

- siblings: only images 016-020 of the volume used; its other drafts with clear text not tried.
- clear-pages: the clear text is on the sheets.
- known-keys: the Paris table, this test.
- print: open.
