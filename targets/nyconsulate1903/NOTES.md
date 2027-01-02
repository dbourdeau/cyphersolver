# nyconsulate1903: letter No. 530 (St Petersburg to New York, 16 July 1903), in the Naval Ministry key No. 394

Status: no write-up (contemporary glosses; nothing new beyond the key identification; 20 Dec 2026). **Key identified and tested once, no new reading: the plaintext is the pencil gloss written on the letter at the time.** Class: not read (decoded, not read). Method: read with known key (the key book is filmed on the same roll; it is looked up, not rebuilt). No `reading_review` is recorded and none is claimed.

Credit: NARA, RG 64, *Records of Imperial Russian Consulates in the United States, 1862-1922*, microfilm M1486, roll 83, target 2, file unit [571170362](https://catalog.archives.gov/id/571170362), frame 0842 (the letter) and frames 0895-0951 (the key book). The pencil glosses and the Naval Ministry key book are the work of the time. Transcriptions, key book entries and measure: Brice Dudout with Claude agents (no person has checked them). **No image is in this folder:** NARA images are public domain, but only text, frame numbers and SHA-256 hashes are given (`frames.tsv`).

## The letter and the key

Frame 0842 is a letter of the Ministry of Foreign Affairs signed by the deputy minister, Prince Obolensky, to the consul general in New York, dated 16 July 1903, No. 530. Its body is 26 four-digit groups in 5 columns over 6 lines, with pencil glosses above and below many of them.

The system is the dictionary code of the Naval Ministry, Key No. 394 (in use from 1 June 1902, announced by the clear text of circular No. 206 on frame 0848). Each word has several four-digit values; the decoding book (*Razbornaya tetrad'*) is filmed on the same roll, 150 codes to a page, page p on frame 895 + p (copy No. 14 of the consulate). Page 1 (codes 0000-0149) is not on the film: frame 0895 is a blank verso and 0896 the title page.

Catalogue 756 describes frame 0842 as a four-digit codebook letter not identified. The identification as Key No. 394 and the files below are what this folder adds.

## Prior art

- The letter was read in 1903: the pencil glosses on frame 0842 are a partial decipherment of the time (credited `contemporary`).
- Repository (clone 87f0c4ba, 20 Dec 2026): `nyconsulate1891` (Key No. 375) mentions, as a claim from the maintainers' thread, that letter 530 is in the Navy key No. 394 with 16 of 18 glosses matched, and says it is not tested there; this folder holds the files behind that claim. `nyconsulate1895` and issue #1266 concern Keys 375 and 381. Pull requests and issues searched for "394", "nyconsulate", "Naval Ministry key", "NARA M1486", "530": nothing on this letter.
- Not searched: Russian-language publications on the Naval Ministry key.

## Measure (one, 4 Dec 2026)

- **Before the measure.** Two blind transcriptions of frame 0842 (`blind/T1_claude_0842.txt`, `blind/T2_opus_0842.txt`) agree on 26 of 26 groups. The 18 groups whose gloss both readers read with the same prefix are in `mesure530/reference_R.tsv` (excluded: g05, g11, g12, g19-g22, g26). The rule is in `mesure530/PREREG.md` (French working file, kept because its hash is the timestamped one). The hashes of these five files and of `score.py` are in `mesure530/PREREG.sha256`; its SHA-512 was timestamped by freetsa.org on **4 Dec 2026 at 17:02:09 GMT** (`PREREG.tsq`, `PREREG.tsr`), before any page of the key book was fetched (first key page downloaded at 17:02:27Z, see `frames.tsv`; frame 0895 at 17:02:17Z). So the freeze left the machine before the measure, as in #1014; the TSA signature itself was not re-verified here (`openssl ts -verify` needs the TSA certificate).
- **Timing.** T1's header puts its reading "vers 17:55 CET" (16:55 GMT), while `frames.tsv` records frame 0842 downloaded at 16:57:52Z. "vers" is approximate; both are before the 17:02:09 timestamp, so the order of freeze holds (review of PR #2757, 20 Dec 2026).
- **Key book entries.** 25 distinct codes of the letter were looked up by number in the key book pages after the timestamp and written as read in `mesure530/lookup.tsv` (code, frame, value, remark). An unreadable or absent entry counts as a miss. No entry was corrected after the score.
- **Rule.** A value (lower case, yat' to e, Cyrillic letters only) that starts with the gloss prefix counts as right. Pass: score >= 0.85 and >= best of 200 deranged witnesses + 0.30 (seed 20261204).
- **Result** (`mesure530/score_out.txt`): **16 of 18 = 0.889**; best witness 0.222, mean 0.052. Criterion met.
- **The two misses:** code 0145 (the key book page that holds it is not filmed) and 1147 (the key book gives a yat'-like capital where both readers read the gloss as P). Both are kept in the score.
- **What the measure shows and does not show.** It tests that the letter is in Key No. 394 and that the entries read from the film agree with the glosses of the time. It does not read anything the glosses did not already read.

## Descriptive text (outside the score)

With the glosses and the key book entries, the letter asks the First Department to return, by the first reliable occasion, the old Naval Ministry key No. 4-383:

> Благоволите возвратить въ первую экспедицію первымъ вѣрнымъ случаемъ старый ключъ Морского министерства Н. 4 — 383.

The old cipher "Shifr Morskago Ministerstva No. 4.383" appears on frame 0863. The text was not measured; groups g05, g11, g12, g19-g22 and g26 rest on the key book entries and the context alone.

## Replay

`python3 -I replay_nyconsulate1903.py` (standard library) checks the hashes of the files frozen before the measure and of the two result files, checks that the SHA-512 imprint of `PREREG.sha256` is inside the timestamp request and reply, re-runs the frozen `score.py` and confirms its output is identical to `score_out.txt` (score 0.889, best witness 0.222, PASSE). It replays the measure of 4 Dec 2026; it is not a new one.

## Reservations

- Model readers only (Claude Opus 5.5 for T1 and the key book entries, a second Claude Opus agent for T2); no human second reader, no `reading_review`.
- The T2 reading of several glosses is looser than T1; only gloss prefixes on which both agree are scored. The key book entries were read by one reader (T1).
- Only 25 entries of the key book are transcribed; this is not a transcription of the key.
- The measure is a single letter of 26 groups.

## Files

`profile.json`, `NOTES.md`, `frames.tsv` (frames used, SHA-256 of the TIFF, NARA URL, download time), `blind/` (two transcriptions of frame 0842 with pencil glosses), `mesure530/` (`PREREG.md`, `PREREG.sha256`, `PREREG.tsq`, `PREREG.tsr`, `reference_R.tsv`, `score.py`, `lookup.tsv` = key entries read, `score_out.txt`, `RESULT.sha256`), `replay_nyconsulate1903.py`, `SHA256SUMS`. Text only; nothing derived from an image.

## Remaining gaps

- 8 of the 26 groups have no gloss both readers agree on (g05, g11, g12, g19-g22, g26): their values are read but not scored - blocker: workable; a second human or model reader of the glosses on frame 0842.
- page 1 of the key book (codes 0000-0149), so code 0145 has no value - blocker: no-key-material; frame 0895 is a blank verso and 0896 the title page.
- entry 1147, gloss P against a yat'-like capital in the key book - blocker: workable; recheck of the key book entry at full resolution.
- the other systems of roll 83 (Keys 356, 400 and 389, the 5-digit circular No. 864) are not part of this folder - blocker: workable for 400 and 864 (a first test on circular 3637 gave no signal), no-key-material for 356.

## Escalation

- [x] siblings - the other letters of roll 83 were surveyed: letter 530 is the only one in Key No. 394; the rest are Keys 375, 381, 389, 400, 356 (see the gaps).
- [x] clear-pages - the pencil glosses of the letter are the reference; circular No. 206 (frame 0848) gives the clear text announcing Key No. 394.
- [x] known-keys - the key book is filmed; the table of the key is that book.
- [n/a] print - no edition of M1486 (catalogue 756 vetting); Russian-language publications on the Naval Ministry key not searched.
- [n/a] key-rebuild - the key is given by the key book; no value was learned from the letter.
- [n/a] retry - no second measure on these data, by the rule of the PREREG.

## Next

A human reader of frame 0842 for the eight groups without an agreed gloss; entry 1147 at full resolution; a copy of page 1 of the key book (codes 0000-0149); further letters of the consulates in Key No. 394.

Prepared with Claude agents.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Russian Ministry of Foreign Affairs, St Petersburg, to consul general, New York, 16 July 1903](https://www.ww1ciphers.com/m/4289). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 11% letter for letter. State kept.
