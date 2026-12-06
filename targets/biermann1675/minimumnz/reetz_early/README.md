# Reetz letters of February to May 1675 and the building of the Reetz key (minimumnz, issue #1303)

Filed at the maintainer review of round 14 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a person), from the
follow-up comment of minimumnz on issue #1303 (5 Dec 2026, 20:09 UTC), which supplied the earlier working tables, the
transcriptions of the cipher passages of three letters to Reetz and the concordance of three groups, as requested after
the 24 June reading was integrated (`../1675-06-24_reetz_*`). The contributor worked with OpenAI Codex (transcription,
source comparison, drafting, independent AI checks; a fresh Codex session checked the February and March passages and
the June file matches). Credit for the source package: minimumnz; for the independently deciphered Høeg text of 13
February: Brice Dudout (`../dudout/texts/1675-02-13_hoeg_*`). **No person has checked any of these transcriptions
against the scans**, and the image-first transcription of the first June reading that the contributor mentions is not
supplied. Scans: Rigsarkivet TKUA S-1418 (Daisy 2130515), Arkivalieronline image ids 48574009 (13 Feb, image 58),
48574013 and 48574014 (20 Feb, images 62-63), 48574042 to 48574044 (13 Mar, frames 91-93), 48574123 to 48574125 (8 May),
48574150 and 48574151 (25 May); not committed (Rigsarkivet research-download terms).

## What is here

| file | what |
|---|---|
| `feb13-transcription.tsv`, `feb20-transcription.tsv`, `march-transcription.tsv` | the cipher passages of 13 Feb, 20 Feb and 13 Mar 1675 (clear words in angle brackets, `?` a doubtful glyph) |
| `feb13-literal.tsv`, `feb20-literal.tsv`, `march-literal.tsv` | the literal output of the table of that date, as supplied |
| `1675-02-13_reetz_reading_contributor.md` and the 20 Feb and 13 Mar files | the contributor's partial French readings and English translations, kept as theirs, not measured, not in `outcome.texts` |
| `key-development.tsv` (83), `march-increments.tsv` (24 rows: 23 new, 616 changed `qui` to `qua`), `june-increments.tsv` (18) | the three steps of the table: February 83, March 106, June 124 |
| `key-blind.tsv` (73), `crib-first.tsv` (20) | the first table from the 13 and 20 Feb only, and the first guesses from the Høeg parallel (with the rejected 547 `tres`) |
| `may08_transcription.tsv`, `may25_transcription.tsv`, `*_literal_contributor_tentative.tsv` | 8 and 25 May 1675, supplied as comparison texts for 201, 435, 547; the literals use values that are in no table supplied |
| `concordance.tsv` | 201, 435 and 547 in the six transcriptions |
| `decode_contributor.py` | the contributor's decoder, as supplied (the replay uses `../decode_reetz.py`) |
| `replay_reetz_early.py`, `replay_results.txt` | this project's replay and its output |
| `proposed_values.tsv` | the proposed meanings for 201, 435, 547 and 205, with what supports and what stops each: **not adopted** |

## Replay (`python replay_reetz_early.py`)

- The 83 + 24 + 18 rows build a 106-entry March table and a 124-entry June table; **the June table equals the integrated
  key `../1675-06-24_reetz_key.tsv` entry for entry**. The only replacement is 616 (`qui` to `qua`), as the comment says.
- Decoding with the project's `decode_reetz.py`, the 13 Feb (22 lines), 20 Feb (17) and 13 Mar (44) literal outputs are
  **reproduced exactly** (an unvalued doubtful group prints `[637?]` in theirs and `[637]` here). The 8 May and 25 May
  literals are **not** reproducible from the tables: 34 of 80 and 14 of 65 lines differ, because they use about twenty
  values that no supplied table gives (502 `guerre`, 205 `Suède`, 435 `flotte`, T_BAR and CROSS_LOOP `m`, M_HOOK `d`,
  SHORT9 `p`, HASH4 `i`, 633 `ru`, 7 `g`, 351 `ci`, 445 `gi`, 443 `ga`, 481 `jo`, 315 `bu`, TOPCAP and SQUARE). They
  are the contributor's tentative values and are filed as such.
- The concordance of the comment agrees with the transcriptions: **201** five times (8 May 1, 25 May 3, 24 Jun 1),
  **435** six times (8 May 4, 25 May 1, 24 Jun 1), **547** seven times in four dispatches (13 Feb 1, 13 Mar 1, 8 May 3,
  25 May 2).
- Coverage, not sense (groups with a value and no `?`): the March table values 0.867 of 8 May, 0.911 of 25 May and 0.904
  of the integrated June transcription (619 of 685; 628 with the doubtful glyphs, against "624 of 685" in the comment and
  in `NOTES.md` before this review: the first June transcription that figure was taken on is not supplied); the 124-entry
  table 0.974 of June, 0.892 of 8 May and 0.946 of 25 May. The February table alone values 0.847 of March. This is a
  retrospective check on letters the contributor had already read with the key, not a frozen test, and it measures
  coverage, not how many of the decoded words are right.

## What the comment shows, and what it does not

- The key is not a June-only fit: the 83 values come from the 13 and 20 February letters (13 Feb with the Høeg
  parallel), 23 more from 13 March, and the same 83-entry table values 0.83 to 0.95 of every other letter supplied (0.847 of March, 0.829 and 0.873 of the two May letters, 0.860 of June). The decodes
  of 13 Feb, 20 Feb and 13 Mar read as French in the contributor's literal output. That supports the family key being
  one table across Feb to Jun; it is still the contributor's working key (no archive sheet), and the readings of the
  three early letters are partial and uncounted.
- **201 (Espagne), 435 (flotte), 547 (ministre)** are better attested than at the 24 June review (five, six and seven
  places, in sentences that all take the proposed meaning), but the rule of 19 Nov 2026 asks for the key or the plain
  text beside the word, and a whole-word value taken from sense in the same contributor's transcriptions is neither. They
  stay out of the key and out of the count: the 24 June letter keeps **203 of 237 cipher words sure (0.857), read in
  part**. Had 201 and 435 been taken as sure the figure would be 205 of 237 (0.865), the class unchanged. What would move
  them: a person's check of the 8 May, 25 May and 24 June images at those places, or a clear word beside one of the groups
  in a letter not yet read, or a prediction registered before the next Reetz letter is read.
- 547: the 13 February place sits where Dudout's independent Høeg decipherment of the same day reads "de plusieurs de nos
  ministres", which is the best support any of the three has; but 13 Feb shows no separate plural `s` after it where
  8 May and 25 May do, and the early trial value `tres` was dropped. 547 is not in the June letter.

## Still open

A person's check of the transcriptions against the scans; the first June transcription and the contributor's image-first
notes; a held-out test of the key frozen before a letter is read (the supplied letters were all read with the key);
the 8 May and 25 May letters in full (only comparison texts are filed, with the tentative values above); the other
Reetz letters of February to June; 206, 241, 54, 658 18 and 137 of the June letter; 205 and the other name codes
(184, 203, 172, 50, 297 in the March letter).
