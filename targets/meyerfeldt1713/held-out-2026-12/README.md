# Held-out measurements of the published key, December 2026

Four measurements of the key published in `../key.tsv` on portions of Pommeranica vol. 149 that were not used to
build or correct it. The key is frozen: its SHA-256 is `756b750d2d489d6d59ad9035966d23a7b22f4e6654af4b02985a6854b5947e00`
(the file in this repository, checked on 21 Dec 2026), and `../decode.py`, `../decryption.txt` and `../reading.md` are
unchanged. Nothing was corrected after any measurement.

Source of the pages: Riksarkivet (Sweden), Pommeranica vol. 149 (a PDF of 52 pages, RA-FF 2026/093920). The images are
private and **none is in this repository**; everything here is text (sign codes, protocols, scripts, scores). The
transcriptions of the modern clear copies are **not published** either, see below and `clear-text-fingerprints.md`.
See `inventory.md` for the pieces A to N.

## What was measured

Each portion is a page (or two leaves) of cipher in joined signs, read **blind** by one or two readers (agents given
only a list of shape codes without values, `signs/forms_given_to_readers.tsv`, and the image; no key, no values, no clear
copy). The sign codes are those of `../key.tsv`. The frozen key then decodes the readings by a script, and the decoded
string is compared with the **modern clear copy** that accompanies the piece in the volume (German, a modern hand,
copied by us as text; the transcription is not published). Metric: similarity = 1 - d / length of the decoded string, d = Levenshtein distance
with free ends on the clear copy (semi-global alignment). Controls: 200 tables with the key's letter values permuted at
random and 200 shuffles of the decoded string (fixed seeds in `tools/mesure_I.py`); the best control is W. Criterion,
per reader, fixed before the first held-out measurement: **S >= 0.65 and S >= W + 0.30**. One measurement per reader
and portion; any other computation is labelled post hoc and cannot change the verdict.

| Step | Portion | Readers | Signs read | Result |
|---|---|---|---|---|
| 1. Calibration | piece I (1 Jul 1713), page 27 right leaf and page 28 left leaf | A | 618 (13 jokers) | S = **0.7267**, best control 0.3071, rank 1 of 201. Not a validation: it fixes the threshold X = 0.65 (rule in `protocol/PREREG-I.md`). |
| 2. Held-out, first attempt | piece N (16 Dec 1713), page 52 | A, B | 450 / 457 | A S = **0.4592** (W 0.2804), B S = **0.5541** (W 0.2922). **Criterion not met** for either reader. Rank 1 of 201 for both. The readers agree on 53% of the codes. |
| 3. Held-out, **second attempt**, declared after the failure of step 2 | piece K (28 Nov / 8 Dec 1712, "Douplet"), page 33 right leaf | A, B | 476 / 478 | A S = **0.7975** (W 0.2810), B S = **0.8678** (W 0.2789). **Criterion met for both readers.** Rank 1 of 201 for both. The readers agree on 90.0% of the codes (430 of 478 aligned positions). |
| 4. Held-out, **replication** on the next page of K, declared after the success of step 3 (a replication, not a new attempt after a failure) | piece K, page 34 left leaf (direct continuation of page 33) | A, B | 447 / 451 | A S = **0.8891** (W 0.2971), B S = **0.8559** (W 0.2969). **Criterion met for both readers**: the held-out prediction criterion is met on one more page. Rank 1 of 201 for both. The readers agree on 93.5% of the decoded characters (92.3% of the codes). The clear text aligned is positions 499-952 of 1,349, directly after page 33 (0-498). Pre-registration `K-34g/PREREG-K3.md`. |

Full figures: the scores above and `clear-text-fingerprints.md`; the summaries of K are `results/K_RESULTAT-K2.md` and
`K-34g/RESULTAT-K3.md` (in French). The raw outputs of the seven measurements reproduce the clear text and are withheld (listed with their hashes in
`clear-text-fingerprints.md`). The decoded string of K aligns on the first 498 characters of a clear copy of 1,349 (the
cipher of the page is the first half of the letter).

### What this establishes, and what it does not

- The published key, applied without any change to a page it was not built from, predicts the modern clear copy of that
  page (piece K, page 33, about 480 signs) well above the controls, for two readers who did not see each other's work, and
  the same holds on the next page (K page 34 left leaf, about 450 signs; measurement 4, a replication). The criterion fixed
  in advance is met on both K pages and was not met on N. All four measurements are reported; none is removed.
- It is **not a reading of the letters**: two adjacent pages of one piece, about 930 signs. It is not a 95% result on words. The pieces other than
  K, N and I are not read.
- The reference is a **modern copy** of a decipherment of unknown origin: not a text of the time, not guaranteed free of
  errors, and its maker presumably had a key, so the agreement shows consistency with that decipherment. It does not show that
  the copy is right where both disagree.
- K is the second attempt, made after N failed, on a piece chosen after that failure, with a change declared before the
  reading (crops enlarged to 300 dpi, about 55 px per manuscript line instead of about 30, because reading the signs was the
  weak point of the first attempt). The failure on N is part of the record and is not removed. N page 52 and K page 33 are now used up. Page 34 left leaf was
  measured afterwards as a replication, declared after the success on page 33 and before any of its signs was read;
  it uses the same clear copy, key and tool, and is used up too.
- The clear copies are not published (modern hand, unidentified author, possibly still protected). Without them the
  measurements cannot be replayed from this repository alone and a reader cannot recheck the scores; the scores, the
  hashes of the clear texts and of the raw outputs are published, and the files can be supplied on request.
- The controls (permuted tables, shuffled strings) are the weak kind: no control against the clear copy of another
  page or piece was run.
- With the key frozen, the failure of N cannot be split between reading errors and key errors (the two readers agree on
  53% of codes on that page against 90% on K).

### Departures and choices to know about

- The commas of the "Douplet" (K) that the protocol expected: neither reader saw a separate comma. Both coded every small
  oblique stroke under the line as BS. One rule, hashed **before** the freeze and before anyone opened the clear copy,
  keeps all BS as read (`protocol/AVENANT-K2-1-REGLE-BS.md`). Post hoc, removing all BS gives S = 0.5898 (A) and 0.6626 (B),
  which would not meet the criterion for A; this is post hoc and descriptive only (the output is among the withheld
files listed in `clear-text-fingerprints.md`).
- Page 34 left leaf (measurement 4): removing all BS post hoc gives S = 0.6913 (A) and 0.6710 (B), which stay above
  the criterion, unlike page 33 where A fell to 0.5898. Descriptive only, no effect on the verdict (that output is
  withheld). Post hoc too, the sign the key reads as h (RS) aligns on t 26 times and on h 21 times for both readers, as on
  page 33 (25-26 t, 31-32 h). This is a **hypothesis** that RS is ambiguous between t and h, to be checked on the images;
  the key is not changed and the verdict does not depend on it.
- The final formula ("... Untertan") of N was excluded as a formula by the protocol's rule; it is visibly enciphered
  on page 52. Including it gives S = 0.5188 (A) and 0.6364 (B), still under the criterion (post hoc; output withheld).
- Reader A of K says its second pass was not independent of its first (it remembered it); the two readers are independent
  of each other, not of the protocol. Likewise for page 34 left leaf: reader A states in `K-34g/readings/lecteurA/NOTES-LECTEUR-A.md`
  that its second pass was **not independent** of its first (same session, first pass remembered), so the agreement
  between passes overestimates the reliability of the reading.
- The clear copies were transcribed by an agent (the measuring agent), after the readings were frozen and hashed, with
  doubtful words marked `?`: Fenrich, wotten, Coniungtur, gemehs, gewis in N; Fridenshandel, Attenau, Pusansen,
  Guarnison in K (all outside the aligned zone); anmuten, versiren, Estrema, aussert in I.
- The abbreviation "Ew. Majt." of the clear copies has almost no counterpart in the decoded text of I (three
  occurrences, about 14 insertions); in K the 3 jokers of each reader all sit at that abbreviation. It costs insertions or
  errors and probably is a sign of its own in the cipher (a hypothesis).

### Hypothesis to check, not a correction

Post hoc, in I and K the sign the key reads as **h (RS)** aligns on **t** about as often as on h (I: t 16, h 10;
K: t 25-26, h 31-32 for both readers; in N it aligns mostly on h; K in `descriptive-post-hoc/K_CONFUSION-posthoc.txt`,
I and N in `descriptive-post-hoc/N_DIAGNOSTIC-descriptif.txt`). Other values of the key that disagree with the clear
copies in I and N are GH (z), SB (d), WW (q) and HO (w or v). This is a hypothesis about the key, to be checked on the
images of the key pages; `../key.tsv` is not changed here.

## Files

| Folder | Content |
|---|---|
| `inventory.md` | the 52 pages grouped in pieces A to N: date, pages, size, clear copy, use here |
| `signs/` | the frozen readings (sign codes): I reader A; N readers A and B; K readers A and B with their two passes; `forms_given_to_readers.tsv` |
| `clear-text-fingerprints.md` | SHA-256, length, source, scores and one pair of alignment lines for each of the three clear copies; the list, with hashes and sizes, of the files withheld because they reproduce the clear text |
| `K-34g/` | measurement 4 (K page 34 left leaf): `PREREG-K3.md`, freeze record, `gel/` (frozen readings and the unmodified script), `readings/` (both readers' passes and their notes), `INPUTS.sha256`, `LOG.md`, `run_K3.sh`, `RESULTAT-K3.md` (summary, French), post hoc scripts; the raw outputs and the post hoc description are withheld |
| `protocol/` | pre-registrations `PREREG-I.md`, `PREREG-N.md`, `PREREG-K2.md`, the amendment on BS, and the two freeze records |
| `tools/` | `mesure_I.py` (the measure, unmodified), `variantes_K.py`, `ab_N.py`, `conf_N.py` (post hoc) |
| `results/` | `K_RESULTAT-K2.md`, the summary of the K measurement (French); the other summaries and the raw outputs are withheld (see below) |
| `descriptive-post-hoc/` | post hoc descriptions that do not reproduce the clear text (confusions code by code for K; code-by-code diagnostic for I and N); no effect on any verdict |
| `logs/` | the measuring agents' logs (French) with UTC times |
| `SHA256SUMS` | hashes of every file of this folder as committed |

The protocols, results and logs are in French, as written; the figures in them are the ones quoted here.

**Not in this folder: the clear-text files named in the protocols** (`plaintext/clair_I.txt`, `clair_N.txt`,
`clair_K.txt`), the seven raw outputs of the measure, two result summaries and five post hoc files. The clear copies are
in a modern hand, by an unidentified author, and may still be protected; the files that reproduce them at length are
withheld. The protocols, freeze records and logs still quote the hashes of the clear-text files; those hashes, and the
hashes and sizes of every withheld file, are listed in `clear-text-fingerprints.md`. The complete texts are available
on request, with the shelfmark and the view.

## Order of events

1. The calibration (I) and its protocol were written first; the threshold rule is in `protocol/PREREG-I.md`.
2. `protocol/PREREG-N.md` (written after the calibration, before anyone loaded the clear copy of N) fixed the criterion.
3. The two readings of N page 52 were frozen (`protocol/FREEZE-N-before-plaintext.txt`), then the clear copy was read
   and hashed, then one measurement per reader (`logs/N_LOG.md`). Failure.
4. `protocol/PREREG-K2.md` and its amendment were written and hashed before any sign of page 33 was read and before the
   clear copy of K was opened; the readings were frozen (`protocol/FREEZE-K-before-plaintext.txt`); then the clear copy
   was read and hashed, then one measurement per reader (`logs/K_LOG.md`).
5. `K-34g/PREREG-K3.md` (replication on page 34 left leaf) was written and hashed before any sign of that page was read;
   two new blind readers; the readings were frozen (`K-34g/GEL-LECTURES-AVANT-CLAIR.txt`); then one measurement per
   reader (`K-34g/LOG.md`). The clear copy of K was not reopened or changed.

## Rerun

**The measurements cannot be rerun from this repository alone**: the script needs the clear-text files, which are not
published. What is published is the script (`tools/mesure_I.py`, unmodified), the frozen readings, the key, the scores
and the SHA-256 of the clear texts and of the raw outputs. With the clear texts, supplied on request and placed in
`plaintext/`, the command for each measurement, from this folder and with Python 3 and no other package, is:

```
python3 -I -B tools/mesure_I.py ../key.tsv plaintext/clair_I.txt signs/I/readerA/I_27d.txt signs/I/readerA/I_28g.txt
python3 -I -B tools/mesure_I.py ../key.tsv plaintext/clair_N.txt signs/N/readerA/N_52.txt
python3 -I -B tools/mesure_I.py ../key.tsv plaintext/clair_N.txt signs/N/readerB/N_52.txt
python3 -I -B tools/mesure_I.py ../key.tsv plaintext/clair_K.txt signs/K/readerA/K_33d.txt
python3 -I -B tools/mesure_I.py ../key.tsv plaintext/clair_K.txt signs/K/readerB/K_33d.txt
python3 -I -B tools/mesure_I.py ../key.tsv plaintext/clair_K.txt K-34g/gel/pretraite/K_34g_lecteurA.pretraite.txt
python3 -I -B tools/mesure_I.py ../key.tsv plaintext/clair_K.txt K-34g/gel/pretraite/K_34g_lecteurB.pretraite.txt
```

The clear-text files can be checked against the hashes in `clear-text-fingerprints.md` before use. The outputs of the
original run were compared with the five raw outputs of steps 1 to 3 byte for byte, except that for K the script prints the file name of
the reading (`K_33d.txt` here, `K_33d_lecteurA.pretraite.txt` in the original run; the two are the same bytes); those
raw outputs are among the withheld files, with their hashes listed. The hashes of the frozen readings can be checked
against the freeze records without any clear text.

## Hashes

Every file of this folder is a copy of the working file, byte for byte, with no edit, except `README.md`,
`inventory.md`, `clear-text-fingerprints.md` and `SHA256SUMS`, which were written for this folder, and
`signs/forms_given_to_readers.tsv` (the list of shape codes and descriptions given to the readers). The two freeze
records and the three logs are published as they were written, including the local working paths they contain. The hashes
recorded before the measurements are those of the files here: `tools/mesure_I.py` d73c9d45..., `protocol/PREREG-I.md`
3fbc4dfd..., `protocol/PREREG-N.md` 0c819fb5.... The hashes of the three clear-text files (`clair_I.txt` 07149792...,
`clair_N.txt` b905051c..., `clair_K.txt` 2b6219a4...), recorded in the protocols and freeze records, are those of the
unpublished files, see `clear-text-fingerprints.md`. `SHA256SUMS` lists every other file of this folder as committed
(`shasum -a 256 -c SHA256SUMS` from this folder).
The files of `K-34g/` are the original working files too; `K-34g/SHA256SUMS-K3`, `K-34g/INPUTS.sha256` and
`K-34g/GEL-LECTURES-AVANT-CLAIR.sha256` were written in the working layout (paths of the working folders, including
the clear text and the two raw outputs that are not published), so they cannot be checked against this folder as they
stand; the readings and the script they list are here, with the same hashes.

## Credit

Images: Riksarkivet (Sweden), Pommeranica vol. 149, supplied by the archive in Dec 2026 (RA-FF 2026/093920); none
committed. Reading of the signs, transcription of the clear copies, measurement and write-up: Claude agents, for
the contributor of this target (see `../NOTES.md`).
