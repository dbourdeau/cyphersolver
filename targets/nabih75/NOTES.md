# An undated letter about money and Ibn Saud · Exeter EUL MS 215/12/11, no. 75

Cyphersolver 4507 (Exeter EUL MS 215/12/11, no. 75, pp. 136–137; undated letter, writer and addressee unidentified). The nine enciphered runs follow a fixed rule: odd two-digit numbers from 23 = ا, rising by two in abjad order, with 12 as the word divider. 106 of 107 pairs are read. One sign (81) is unread. The runs name Ṣiyāḥ Bey, "the troublemaker ʿAql[…]", "His Highness", "Barjas and his relatives" and "a French spy". They also give the aim "to sow discord between us and Ibn Saud". The odd numbers and the repeated divider in runs A–H gave the rule. The surrounding Arabic was visible throughout and served only to confirm the reading.

**Status: read in part.** The writer makes allegations. The letter does not establish that anyone acted as a spy. Ṣiyāḥ Bey, ʿAql[…], Barjas and “His Highness” remain unidentified. The [opening leaf](https://humanities-collections.exeter.ac.uk/dame/files/original/461ee6c71427a7d2073f6bb7d8cb2852a6ac3cce.pdf#page=136) bears no. 75. The [next leaf](https://humanities-collections.exeter.ac.uk/dame/files/original/461ee6c71427a7d2073f6bb7d8cb2852a6ac3cce.pdf#page=137) contains the nine runs. Its close may read ١٤ ذي الحجة, 14 Dhū al-Ḥijja, with no certain year. The catalogue uses 1939 only to sort the record.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Comparing the rules

An unconstrained substitution search gave no convincing result. On A–H, the reader then tried the modern Arabic alphabet and traditional eastern abjad in both directions and all 28 rotations. The original trial forced 12 to take each of the 28 letters in turn and wrapped 81 round the alphabet. This gave 1,568 trials per alphabet. Scores sum weighted log frequencies for sequences of one to four letters in al-Jāḥiẓ. Higher is better.

The best modern-order trial scored 529.68. Forward abjad with no rotation scored 688.36, putting an intrusive ل between صاحب and السمو and between جاسوس and فرنساوي. The next two trials had the same order and replaced the intrusion with ا and م. All three point to the same boundary. Treating 12 as a space works throughout. There is no reason to wrap 81 in the actual key, so its value stays open.

Read the pairs from the right, preserving the usual numeral order inside each pair. Use ابجد هوز حطي كلمن سعفص قرشت ثخذ ضظغ. The pair at zero-based index *i* is 23 + 2 × *i*. No individual letter was fitted. The [table](KEY.tsv) lists attested values only. I denotes inference by rule and M an unresolved value. The 16 dividers include the doubtful last 12 of G.

A later comparison used the same two orders, directions and rotations, with 12 fixed as a space and 81 always left out. The rule ranks first of 112 on A–H (399.91 against 270.68), on I alone (144.21 against 95.23) and on all nine runs (544.12 against 365.10). Compare scores within each trial only. This comparison was made after reading the text. [Trial outputs](evidence.txt)

## Method label

Decided 13 December 2026 from the profile's solution steps: key recovered from ciphertext-only, not from adjacent plaintext. The progression (odd numbers from 23 in abjad order, 12 as divider) was found by scoring the digit runs A-H with a language model over every order, direction and rotation, after an unconstrained search failed. The clear Arabic around the runs was not matched to any cipher group and supplied no letter values; it only confirmed the result afterwards (the bridge words, the last row). Two cautions stay on the record: the reader had copied the whole page and could see the clear prose, and the 112-rule comparison was made after reading the text, so the label rests on that reader's record, with no public freeze.

## The last row and the limits of scoring

The reader had copied the whole page and could see the plain Arabic. The order of work rests on that reader's record, with no public freeze. All ten different letters of I occur above it. Applying the unchanged rule to all 26 pairs gives 22 letters and four spaces. Plain ايقاع leads directly into الفساد بينناو بين ابن سعود. With modern word division this is إيقاع الفساد بيننا وبين ابن سعود. The reading preserves the conjunction attached to بيننا.

The within-reader bigram shuffle gave **547/10,000** permutations at least as good on the 21 links in I, and 513/10,000 on the 17 links within words. It shuffles ten letters freely. That is the wrong test for a key whose values all follow from one order, a start, a step and a divider. It cannot measure the chance of finding this rule in the tested family.

The [whole-text validation](validation.tsv) includes all 107 pairs. Eight CLEAR rows prevent scoring across intervening handwriting. The validator reports nine gaps including these breaks, with only 81 unread in the cipher. It treats 12 as zero letters for scoring. There are 63 usable four-letter windows, under the minimum of 80. The verdict is **too short**. An initial test that joined the runs across intervening prose gave **weak** on both ar-jahiz and ar-mamluk. That input scores artificial joins. Neither run supplies a statistical pass.

## Context and count

The bridge متفق مع links A to B. C can also mean “the two coveted money”. In G the unvocalised verb allows “the two promised” or “the two were promised”. The connections around C, F–H and the referent of “a French spy” remain uncertain. The letter also mentions the bank in Amman, Jerusalem and Adib Efendi.

Count the written divisions, including the free-standing conjunctions. Of 23 words, **20** are secure. A and G match the key but depend on damaged figures. B ends with an unknown sign. All three count as holes. No short-text allowance is used.

## Transcription doubts

The angular figure like a less-than sign is 2. The hooked figure with an extra flag is 3. Compare ١٢ and ٢٣ in A. The ring is 5. To see the two forms together, save [Exeter's PDF](https://humanities-collections.exeter.ac.uk/dame/files/original/461ee6c71427a7d2073f6bb7d8cb2852a6ac3cce.pdf) as `nabih.pdf` and use Poppler to crop the first run locally. From the right, after the edge of 41, come 23, 37, 12, 25, 43, 12, 31, 33, 12.

```sh
pdftoppm -singlefile -f 137 -scale-to 4650 -x 600 -y 1275 -W 1010 -H 190 -png nabih.pdf figures
```

- 57 (A1) - read: 57?; checked: image, decode, transcription; ink touches the 5. The proposed name remains bracketed.
- 81 (B11) - read: 81; checked: image, decode, transcription; the angled 8 is visible beside a cancellation. The doubt concerns the value.
- 39 (C1) - read: 39; checked: image, decode, transcription; the extra flag distinguishes it from 29. This gives طمعا.
- 33 (D1) - read: 33; checked: image, decode, transcription; two flagged forms give و before the divider.
- 25, 31, 12 (G6–8) - read: 25? 31? 12?; checked: image, decode; the strokes run into a smear. The last word به remains doubtful.
- 2 and 3 (I) - read: angular 2, flagged 3; checked: image, decode, transcription; the same distinction holds across all 26 pairs.
- Date (closing line) - read: possibly 14 Dhū al-Ḥijja; checked: image, decode; separate from the figures. No secure year.

## Remaining gaps

- A, [صياح] - blocker: illegible. Ink obscures the opening figure.
- B, عقل[…] - blocker: too-short. The only 81 lies beyond 77. The spelling on the opening leaf is too doubtful to establish a final ة.
- G, [به] - blocker: illegible. The copy does not separate the strokes from the damage.

## Escalation

- [x] siblings. Checked the two leaves, nearby material and both catalogue suggestions. [Box 12 (viii), no. 522](https://humanities-collections.exeter.ac.uk/dame/files/original/207723fb730f3f522b43a4c1b0f0e4bd88a80730.pdf#page=2) is a donation list from Córdoba, Mexico. [Box 12 (xiii), index](https://humanities-collections.exeter.ac.uk/dame/files/original/e3c5d42a88e1bcada89b953a6df1b41140f09a7e.pdf#page=4) gives its no. 75 a different subject, an exhibition and Iraqi politics.
- [x] clear-pages. Compared the names on p. 136 and the connecting prose on p. 137. The following clipping supplies no decipherment.
- [x] known-keys. No key listed in [Box 12 (xi)](https://humanities-collections.exeter.ac.uk/dame/s/en/item/2633) or located in DECODE. The Latakia table has a different order and lacks 12 and 23.
- [x] print. See [Prior art](#prior-art) and the [search record](PRIOR_ART.md#editions).
- [x] key-rebuild. Tested both orders and directions. No extension for 81 follows from the 28-letter rule.
- [x] retry. Rechecked the flagged figures on the enlarged copy and applied the same rule to the full page.

## Prior art

Khayriyah Qasimiyah’s *Al-Raʾīl al-ʿarabī al-awwal, ḥayāt wa-awrāq Nabīh wa-ʿĀdil al-ʿAẓmah* (London, 1991), pp. 189–190, is a printed source for the ciphertext. The transcription here follows the Exeter scans.

On 12 December 2026, Craig Vander Galien checked the edition on Google Books with access limited to snippets. On p. 189 the Ibn Saud letter retains the numerical cipher groups within the Arabic prose. Page 190 reproduces part of the handwritten original. Craig found no decipherment of the groups in the available excerpts. Whether anyone deciphered them earlier remains unknown.

## Files and reproduction

In the [Arabic](reading.md) and [English](translation.md), double brackets enclose the cipher passages in order. Outside them the handwriting is a tentative transcription, with square brackets for doubtful or missing text. The word count covers only the cipher. [Transcription](TRANSCRIPTION.txt) preserves the figures. [Decryption](decryption.tsv) gives the unedited [key](KEY.tsv) output by run and pair number. A question mark in the output means no value. The replay compares the Arabic directly. For the repository's ASCII comparison it also assigns each letter a distinct prefix-free code.

Run from the repository root with Python 3.11 or newer. The [evidence script](evidence.py) uses the project's `ar-jahiz` source, al-Jāḥiẓ, *Rasāʾil* (Hindawi selection via [OpenITI](https://github.com/OpenITI/0275AH/blob/bcd338b0a4d98cfda90ff189320ddc4142e0f992/data/0255Jahiz/0255Jahiz.Rasail/0255Jahiz.Rasail.Hindawi047090584-ara1)). It is an early literary comparison corpus. It predates the letter by centuries. Only the language tests need the corpus, fetched on first use.

```sh
python3 targets/nabih75/replay.py
python3 docs/_replay.py nabih75 --check
python3 targets/nabih75/evidence.py
python3 docs/_validate.py nabih75
(cd targets/nabih75 && shasum -a 256 -c SHA256SUMS.txt)
```

## Images and AI assistance

These are public University of Exeter Digital Archive of the Middle East scans. No one agreed to order terms or a separate licence. The item record and [takedown policy](https://dame.exeter.ac.uk/en/takedown-policy/) give no explicit reuse grant for the photographs. The images remain at Exeter.

Craig Vander Galien directed the work. OpenAI Codex transcribed the figures, tested the two alphabet orders and prepared the Arabic, English and replay. Anthropic Claude Opus 5.5 checked A–D and I against the scan and wrote a separate decoder. Both models could see the surrounding prose. No human sign check or outside verification is claimed.
