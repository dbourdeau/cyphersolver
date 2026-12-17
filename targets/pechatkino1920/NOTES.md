# Pechatkino · Radio 239, 26 October 1920 · [9601](https://cyphersolver.com/solve/9601.html)

**Read in part.** A radio station reports moving. Korosten is a possible destination. The officer who signed the message remains unidentified.

> Рация снялас[ь] для следования [в] Корос[т]ен[ь]. Начрадио […].
>
> The radio station [has moved off] in order to proceed [to] [Korosten?]. Chief of radio […].

[Four copies](tape.txt) · [Collation](collation.tsv) · [Key](key.json) · [Unedited decryption](decode.tsv) · [Russian](ru.txt) · [English](en.txt)

The [Station 11 manuscript, form 322](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=67) gives 2lr de 8up and 14:00. The Równe and Lwów times differ. The basis of the clocks is uncertain. The header announces 32 groups. The body on p. 67 has 28 five-digit groups, between clear stops. The files use ⟨ ⟩ for clear matter, brackets for supplies, […] for one unread signature and ? for doubtful digits or unassigned pairs. Punctuation and word breaks are editorial.

**Four of eight estimated cipher words.** The unaltered manuscript gives рация, для, следования and начрадио. Each of the verb, the supplied preposition, the place and the name costs one hole. The literal text ends `коросенначрадиомер?л?н`. The spelling of the place and the direction of travel depend on the proposed repairs.

## Key and tests

**Read after matching with key from external sources.** The file label on [664/2 p. 62](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=62) says Kino. The writing on [664/2 p. 67](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=67) continues across the blue mark. The [Hughes relay](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=69) prints the whole word together. Read it as ПЕЧАТКИНО. The clipped КИНО ranked 1,717 of 3,149 four-letter heads in the initial layout search.

The Polish Cipher Bureau recorded the keyword construction in [CAW I.301.8.631/1 p. 47](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=47). The starts there are abbreviated. Compare [631/1 p. 11](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=11), [631/1 p. 76](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=76) and [631/1 p. 80](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=80). Page 80 completes the eight-column line and p. 76 resolves the doubled 20 on the six-column line. See also Maksym Sniezhko’s [Majkop example](../majkop1920/NOTES.md) and the third-digit instruction for another system on [631/2 p. 93](https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=93).

The nine-column extension is **inferred**. Write the distinct letters of the full indicator followed by the unused letters of the 29-letter alphabet, nine to a row. Read down the left column, up the right, then repeat inward, taking the centre down. This gives starts `1 8 15 21 27 26 20 14 7`. The route is deterministic and reproduces widths four to eight. Those examples do not prove its historical use at nine. Reversing a lone centre of odd height also fits those examples, starts the centre at 29 here and gives ратия for рация. No individual letter values were fitted.

Read the first pair of each triple across group boundaries. The opening `067 211 291 201 114` gives `06 21 29 20 11`, or рация. The final 00 is an incomplete triple, consistent with padding. The other three copies are replayed as written, without aligning their digits to improve the text.

The indicator ranked **1/584** against 583 corpus words of exactly nine distinct letters occurring at least three times. It ranked **1/3,231** in the larger comparison that also takes distinct letters in order from longer words. [heads.txt](heads.txt) lists the shorter test set first and the additional heads second. The samples come from Russian Wikipedia, *Документы внешней политики СССР* II–VI and the Berlin sample. For the larger set take Cyrillic runs of 9–22 letters occurring at least three times. Fold ё, й, ъ and э to е, и, ь and е and remove repetitions. The indicator was added to both sets.

The Wikipedia and diplomatic-document models agreed on both full-text ranks, even when each head could choose its best of 51 layouts. The Wikipedia test placed one sampled anagram, четакпино, higher. No random alphabet in 10,000 did better. The final 13 triples alone rank 63/3,231 on Wikipedia and 38/3,231 on the diplomatic documents. The layout search had seen all 28 groups. Triple 34 crosses the cut after group 20 and no counted word lies wholly beyond it.

The whole-text validator returns **too short** with 44 assigned pairs and 39 scored letters. Its artificial control is also too short. In a separate comparison the observed score was −2.579 and the best shuffled refit was −3.072.

## Transcription doubts

- Indicator and serial ([p. 65](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=65), [p. 66](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=66), pp. 67 and 69) - read: pećatkino and 239 on the primary copy, checked: image, decode, transcription. The faint p. 65 serial may read 293. The date, indicators 9175 6388, body and ending identify the same dispatch.
- Groups 2, 17–18, 22–24 (pp. 65–67) - read: 12912, 80780 34085, 21822 32090 78135 on p. 67, checked: image, decode, transcription. Page 65 has 12921, 80786, a faint 3408? and 32098. Page 66 has 80786 408 14714 and an altered 2?822. The short 408 stays short. Restoring two digits there would change the subsequent phase.
- Extra 81181 (p. 69) - read: retain after group 8, 21941, checked: image, decode, transcription. The relay repeats group 5. None of the manuscripts repeats it here. The extra group disrupts the alignment.
- Group 27 (p. 67) - read: 97307, checked: image, decode, transcription. Pages 65 and 69 support 97207. Substituting just that group gives мер?лин in place of мер?л?н. Neither version secures a surname.

## Remaining gaps

- Movement and destination - blocker: too-short. No intact parallel supplies the final soft sign of the verb, the preposition or both missing letters of the place.
- Signature - blocker: illegible. Pair 99 falls outside the 29-letter table (01–29), so the received digits are corrupt. The disputed digit changes 30 to 20 but leaves the other gap.

## Escalation

- [x] siblings — collated all four copies. Radio 642 in the same file uses Klub.
- [x] clear-pages — checked the nearby pages and Bureau translations. The calls recur on a different request for fuel.
- [x] known-keys — checked 631/1–5 and the shorter forms of the indicator.
- [x] print — compared Polish and Russian sources in [PRIOR_ART.md](PRIOR_ART.md). Some previews were incomplete.
- [x] key-rebuild — generated the full row and tested the alternative centre direction.
- [x] retry — replayed each witness and checked the two possible readings of group 27.

## Reproduction and credit

From the repository root run `python3 targets/pechatkino1920/replay.py` and `python3 docs/_replay.py pechatkino1920 --check`. The first checks the raw grid, every ledger span, the Russian and English files, the measured share and the SHA-256 list after removing CR. The common replay filters out Cyrillic. Its adapter uses reversible Latin digraphs and masks the observed letters of doubtful words. Only [words.tsv](words.tsv) counts words without source digits and estimates the sizes of long gaps.

Run `python3 targets/pechatkino1920/compare.py` with NumPy for the Wikipedia ranks. It sums log(1 + count) for Russian letter sequences of length two to four, rounding weights to thousandths. Windows containing a gap score zero. Run `python3 targets/pechatkino1920/ru_validate.py` for the whole-text test, again with `--control` for the artificial text and with `--refit` for the separate short-text comparison. The latter uses two starts for each of six shuffles and leaves gaps fixed. These are diagnostic comparisons. No registered holdout is claimed.

Daniel Bourdeau catalogued this intercept. Credit the Polish radio staff and Cipher Bureau for the records and key material, CAW-WBH and the Internet Archive for access, and Grzegorz Nowik for the historical comparisons. The tests use Wikipedia contributors’ text from the Stomoniakov sample prepared by tttzqw with Gemini 4 Carbon, and methods from the Rewolucja, NATISK, Karmen and Klub contributions.

Google Gemini transcribed the intercept and tested the key. OpenAI Codex rechecked the images, searched for earlier readings and prepared this edition and replay. All model reviews were internal. Craig Vander Galien reviewed this reading.
