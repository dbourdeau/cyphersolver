# lee1813, 1 and 2 February 1813: rule for settling numeral disagreements (written 20 Dec 2026, before any comparison)

Written by an AI agent (Claude Opus 5.5) for Andrew Beling's shore-up task, output/shoreup_2026-12-20/.
This file is hashed (sha256) and the hash is timestamped by FreeTSA (RFC 3161) before the blind second
transcription is compared with the filed one.

## Inputs
- T1: the filed transcriptions `targets/lee1813/transcription_1813-02-01.txt` and `transcription_1813-02-02.txt`
  at upstream main 66e1fec1d66 (one reader each, 10 Nov and 6/11 Nov 2026).
- T2: a blind second transcription by an independent AI reader of ours, made from NARA T164 roll 3 frames 0099-0101
  and 0106-0107 only (local copies in sources/raw/nara_t164_bordeaux_2026-10-19/, checksums verified), without T1,
  the key, the decryptions, the readings or the 1813 clerk's decipherment (frames 0104-0105 are not given).
  T2 is frozen by sha256 before it is opened by the comparing agent.

## Alignment
1. Stretches are aligned by the clear words that precede them (and by order).
2. Inside a stretch, numerals are aligned by a minimum-edit alignment (substitution, insertion, deletion).
3. Every position where T1 and T2 differ, and every place either reader marks doubtful, is a "place".

## Settlement, on the image only
4. Each place is judged on an enlarged crop of the frame (at least 3x the native pixels, contrast stretched),
   beside an exemplar sheet of Lee's own numerals cut from the same frame where T1 and T2 agree (at least three
   examples of each numeral concerned where available).
5. The call is made and written down, with its image reason (shape of loop, stem, dot, overwriting, stroke absent),
   BEFORE either variant is decoded. All calls are written to a calls file, which is hashed before any decoding.
6. Allowed outcomes: T1 KEPT; T2 TAKEN; THIRD (both wrong, a different numeral seen); IMAGE-LIMITED (the stroke
   that would decide is absent or illegible on the film: gutter, blot, cut edge, bitonal loss); PERSON-WORTHY
   (evidence present but ambiguous to a machine; a reason must be stated).
7. The sense of the text, the decode, the clerk's decipherment and the edition may NOT be used to decide a place.
   One structural fact may be used and must be labelled when used: the cipher table has 25 rows, so a numeral above
   25 cannot be a single numeral (it is two run together or a misreading).
8. Division of figures (for example "17" against "1 7"): decided only by visible dots, spacing or a pen-lift on the
   image; if neither is visible the place is IMAGE-LIMITED and both divisions are reported.

## Re-decoding and re-counting
9. After the calls are frozen, the settled transcription is decoded with the WINCHESTER key by our own script,
   using the offset paths filed in decryption_*.txt (Lee's slips), unchanged.
10. Counting follows the filed rule (NOTES section 6): a word counts as read when the key gives every letter;
    a word with a supplied or dropped letter is a hole. A place left IMAGE-LIMITED or PERSON-WORTHY that changes
    a letter of a word makes that word a hole unless both variants give the same word.
11. Before and after numbers are reported for numerals, words read, and holes, for each letter.
