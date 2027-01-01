# The enclosure forwarded by Giovanni Noceto, Bagnone, 2 May 1537

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

An unsigned informant writes that help for the Florentine exiles will come *freddamente*. The parties are reluctant to spend before they see *il Turcho in essere*. Which Ottoman undertaking was meant remains unclear. Noceto forwarded the enclosure to Francesco Campana. The date and place belong to Noceto’s covering letter.

**Read in part: 158 of 171 words (92.4%)**, measured by the README word rule. Of the 13 holes, six are the name codes 21, 22 and 35. The other seven are four letters the writer wrote wrong or left out, one group under a blot, one group with no secure value and one doubtful sign. [Reading](reading_it.md) · [English](translation_en.md)

## Key and reading

The cipher uses two-figure groups with no word division. Each letter has one group, and u and v share 95. Four groups stand for common words: 14 *che*, 16 *non*, 18 *in* and 91 *et*. Three are name codes: 21, 22 and 35. One more group, 96, occurs once. [key.json](key.json) gives every group with its count and lists each place where a word group, a name code or a rare letter stands. The word values fit all 22 places where those groups occur, 40 = q fits all 8, and 50 = z gives both *importanza* and *in questo mezo*.

[decryption.tsv](decryption.tsv) is the key applied to [transcription.txt](transcription.txt) with nothing edited: word values in ⟨ ⟩, name codes and 96 as {NN}, the blotted group as ?. `python docs/_replay.py noceto1537 --check` reproduces the reading with every difference marked. `python docs/_validate.py noceto1537` on the whole corrected text with this key passes: −1.939 per letter, against −3.985 for the best random key and −3.211 for the best key fitted to shuffled text. `python3 targets/noceto1537/verify.py` checks the decryption, the pairs, the occurrences in key.json, the collation and the read share.

## Blind test of the fitted key

The letter table was fitted on the first twelve lines of the first copy ([transcription_first.txt](transcription_first.txt)) and frozen ([frozen_fit_key.json](frozen_fit_key.json)). It reproduces connected Italian in the final eight lines, which contain 242 sign positions. An independent fit using the training lines alone reproduced the frozen table. Nineteen of 20 new seeds gave the same table; the other changed one sign. The held-out score was −2.044; the highest score from 200 refits to shuffled training signs was −3.189. The saved table of control runs gives the scores for all draws.

A second transcription of the reserve supports 35 words in grammatical runs (165 figure groups). A further five groups could spell *buono*, which would give 36. These figures belong to the blind test and use the frozen table on the first copy. The word groups, 40 = q, 50 = z and the corrected transcription came after the test.

## Transcription

[transcription.txt](transcription.txt) is the corrected copy; the first copy is kept as [transcription_first.txt](transcription_first.txt). [editorial_collation.tsv](editorial_collation.tsv) lists each line that differs, with both copies and the reason. Lines 1, 6 and 12 were re-read on the image after the fit. Nine groups in lines 2, 3, 7, 13, 15 and 18 were corrected on 11 December 2026 on the archive's full-size image (2,000 px), enlarged, at every place where the first copy, the key and the sense disagreed. In four places a faint 6 after 8 had been read as 0, 20 had been read as 30, and 46 had been read as 40. At 13.11, 15.3 and 18.25 the second independent transcription already had the corrected figure. In five other places the image confirms the first copy, and the reading marks the difference.

## Transcription doubts

- 13.11 — read: 70. Checked: image, decode, independent transcription; the image and the second transcription show 70, which gives *guono*. The sense wants 90 (*buono*), marked [b]uono and counted as a hole.
- 15.3 — read: 21. Checked: image, decode, independent transcription; the first copy had 22. The image and the second transcription show 21, without the underline of the 22 at 3.26. It is a name code either way.
- 16.11 — read: 30. Checked: image, decode, independent transcription; at higher magnification the second reader accepted the tailed 3 (*intendere*).
- 18.25 — read: 50. Checked: image, decode, independent transcription; the first copy had 30. The image and the second transcription show 50 (*mezo*).
- 9.5 — read: 96. Checked: image, decode; it occurs only here. The figure may be a misformed 90, and *im[b?]archarli* is read by sense.
- 10.30 — read: ??. Checked: image, decode; the group lies under an ink blot.
- 3.5, 5.22, 7.18 — read: 46, 42, 42. Checked: image, decode; the full-size image confirms the written figures. They give *siarene*, *piglieia* and *iniendere*, marked as the writer's slips.

## Remaining gaps

- Name codes 21 (9.27, 15.3), 22 (3.26, 12.35, 13.25) and 35 (15.19) - blocker: no-key-material; no key of this cipher is known, and the enclosure and Noceto's covering letter name no one who fits.
- Four letters the writer wrote wrong or left out: mancher[ò], sia[t]ene, piglie[r]à, in[t]endere - blocker: too-short; each figure is clear on the full-size image, and no second copy of the enclosure exists to show the writer's intent.
- [b]uono (13.11, written 70) - blocker: too-short; one place, perhaps a misformed 9, and nothing else in the text decides it.
- im[b?]archarli (9.5, group 96) - blocker: too-short; one occurrence, b by sense only.
- sta[…]to (10.30) - blocker: illegible; an ink blot covers the group on the full-size image, the largest the archive serves.

## Escalation

- [x] siblings — examined the covering letter c. 70r, the versos and the following, distinct letter c. 72r. None has a key or a clear copy.
- [x] clear-pages — no matching clear text on cc. 70r, 70v, 71v or 72r.
- [n/a] known-keys — no contemporary key of this cipher was located in the prior-art searches; the key here was fitted from the ciphertext.
- [x] print — the *Carteggio universale* inventory, Dini, Ferrai and searchable Florentine correspondence give references and historical background. No prior reading surfaced. The Simoncelli volume was not checked page by page.
- [x] key-rebuild — the word groups 14, 16, 18 and 91 were tested at all 22 places they occur, 40 = q at all 8, and 50 = z at both of its places. 96 and the name codes have too few places to fix a value.
- [x] retry — every place where key and sense disagreed was re-read on the full-size image (11 December 2026). That corrected nine groups of the transcription; five places are written as transcribed and stay marked.

The Archivio di Stato di Firenze holds the original, *Mediceo del Principato* 331, cc. 70–71. Its *Carteggio universale* inventory describes c. 71 as an enclosure to c. 70. [Enclosure, c. 71r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=472019&ua=373) · [Noceto’s covering letter, c. 70r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=472017&ua=373)
