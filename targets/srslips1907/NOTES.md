# srslips1907: slips of the Socialist Revolutionary Party, December 1907

IISG Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, inv. 743, images 92-97, 99-110, 130-139 (catalogue 11849). Scans: https://hdl.handle.net/10622/ARCH01038.743. No image is included here.

## Result
**Decoded, not read.** The key is recovered, but no share of the text is claimed as read. Strict agreement of two readings on a sample: 52.0 % (64 of 123 tokens). The first reader's own count, not confirmed: 85.6 % of the words sure (327 sure, 49 probable, 6 places not read, all slips). The slips list contacts by regiment, company and ship (Gaidamak, Vsadnik, Avrora, Rossiya, the yacht Shtandart), lodgings, and passwords with their answers.

## Cipher
Letters are swapped in pairs: а-я, б-в, г-х, д-т, е-о, ж-з, к-с, л-м, н-п, р-ф, ц-ч, ш-щ, ю-у. ы stands for и, і for ы. Greek letters γ, β, ζ, ω are nulls; β may also mark a final ъ. An apostrophe stands for й, a comma inside a word for ь. Full table: `key.tsv`.

## Test
The key was built on images 92, 93, 94 and 96 and frozen before the other slips were opened (`verification/`). On the 237 held-out words of four letters or more the mean trigram score is -2.916. The best of 2000 permuted keys gives -5.095.

## Second reading
The second reader is the same model as the first, working from the scans and `key.tsv` only (its notes quote about 15 plain words). The rule, with a random draw of images (seed 20261222), was hashed before any scan was opened. Images read: 107, 104, 131, 133, 101 (the repeat of 99), 92, 135.

| Second reading, sample | Value |
|---|---|
| Words sure and identical in both readings | 64 |
| Strict agreement, all 123 tokens (14 listed by reader 1 only) | 52.0 % |
| Same, on the 109 words both readers list | 58.7 % |
| Same, on the 72 words both call sure | 88.9 % |

This is far under the 95 % line, and the two readings support no share of the text as read: the slips are *decoded, not read*. Single names should not be quoted without a look at the scan. The 14 tokens are 13 one-letter labels, which reader 2 skipped, and one unread sign group.

Eight words are sure in both readings but differ (reader 1 / reader 2): печорин / печерин, шоссенной / шоссейной, чернышевск / чернишевск, гуревич / гурович (second place on image 131), команд / коман, бейков / бойков, активист / активисты, скатуден / скатудон. These were arbitrated after the comparison, by the second reader, on the scans. `decryption.txt` now gives the second form for these eight words and пятн. for a gap on image 104. (Чернышевский is the name meant; печерин may be Pecherin or Pechorin.) Forms still in dispute stay marked as doubtful, and count as gaps: {нет-ли} (first read петели, 104), {копысов} (копыков, 131), {заручевский} (скаручевский, 133), {тикумяки} (тискумеки) and {вержбицкий} (бержбицкий, 99). No rate or count was raised for any of this. `transcription.txt` is left as the first reader froze it. Word by word: `verification/second-reading-comparison.tsv`.

## Limits
- The freeze is local: a SHA-256 and a time on this machine, no outside time stamp.
- One reader (a model) made the full transcription and reading; the second reader, the same model, covered a sample. The transcription was made with the key known, so doubtful letters may lean towards the reading. No person has checked it.
- A first run of `decode.py` stopped on a missing corpus path before giving a score. One word on image 92, which is not held out, was then corrected in the transcription, and the measure was run once.
- After the measure: і = ы (frozen as и), comma = ь, N = null. у stands for ы in some words and for ю in others.
- The language model was trained on Wikisource texts that are not in the repository; `decode.py` takes their paths as arguments.
- The protocol's second count was not made as a separate held-out figure; the word counts above cover all slips.
- Surnames have no outside check. Ship names, streets and ordinary words carry the reading.

## Prior work
Catalogue entry 11849 had read two names. Nothing else found on 22 December 2026 (sources in `profile.json`). HCPortal cryptogram names (1,875) were searched too: nothing.

## Remaining gaps
- Probable names and the 6 open places: a reader on the scans, best a person who reads Russian hands (workable).
- Figures are copied as written. Company numbers 0 and 1 suggest that some may be enciphered (not attempted).
