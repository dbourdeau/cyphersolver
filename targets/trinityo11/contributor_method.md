<!-- Contributed by Harumi-Matsuba (issue #1316), repository Harumi-Matsuba/trinity-o11-public, file docs/METHOD.en.md as read on 5 Dec 2026 (the repository commit id was not available to the project); text CC BY 4.0. Copied unchanged. -->

# Method

## 1. System
A one-to-one substitution: each Latin letter has one angular invented sign (20 letters; J, Q, W, X, Y
do not occur; U and V share a sign). Word breaks are kept. The recipes are in plain writing; only
the names of drugs, ingredients and operations are in the invented letters.

## 2. How the key was found
1. From f.60r. The heading of an eye recipe is "five signs + the sign for water", with "das auge" and
   "zun Augen" in plain below → AUGEN. The eleven signs after "Erstlich di preparatio" recur on the
   same page → CALAMINARIS (an ingredient of eye remedies). The page ends in plain "mit der Tutia",
   and five signs follow another "mit der" → TUCIA. That gives twelve signs.
2. With those twelve alone, the heading on f.56r reads ?ER?ERIS (BERBERIS) and f.52r reads KALTE
   ("kalte" stands in plain two lines above), SPIRITUS, ?ALNEO. The remaining values followed one at
   a time as new words appeared (evidence for each value in `data/key.tsv`).
3. After the key was fixed we found, on f.48r, plain letters "TARTARI" and "TARTARI CRUDI" written
   in another ink above the cipher. The nineteen signs read with the key and the nineteen letters of
   the gloss are identical (19/19).

## 3. Transcription
- The signs were transcribed from the images by name (`data/transcription.tsv`, 46 lines, 422 signs).
- Besides the six leaves the catalogue marks as cipher (159 signs) we went through all 79 images and
  found eight further pages (263 signs). Ten images were viewed at full size to 2,111 px across, 69
  at 1,055 px across (about 530 px per page). Ff. 74r–81r, written upside down, were turned and
  viewed again. **At that resolution a short cipher word inside running text can be missed**
  (`docs/OPEN.en.md`).

## 4. Checks
### 4.1 Control (shuffled key)
The values of the key were shuffled among the signs 1,000 times, and the decoded words (three
letters or more) found in German, English, Italian and Spanish word lists were counted
(`src/control.py`). The real key: 40 of 66 words. Shuffles: at most 17, mean 7.03; none of the 1,000
reached the real key. The lists contain no Latin, which lowers the real figure.

### 4.2 Plain gloss
The gloss on f.48r (2.3 above): 19/19. Too little text for the percentage to mean much.

### 4.3 Independent transcription by other readers
Each reader was given the line images, a description of the sign shapes and worked examples from
other leaves (line images with the sign names only), and was not given values, the key or the first
reading. At most eight lines per call, seven calls.

| reader | agreement (by sign name) | A (L01–15) | B (L16–32) | C (L33–46) |
|---|---|---|---|---|
| OpenAI Codex CLI (gpt-6-astra, reasoning effort high) | 421/423 = 99.5% | 99.4% | 99.2% | 100.0% |
| Anthropic Claude Sonnet | 400/426 = 93.9% | 95.0% | 90.8% | 95.6% |

Counting by value gives the same figures. The count is in `src/agreement.py` (sequences aligned per
line, the longer one as denominator). Answers are in `second/`, the prompt is `second/PROMPT_3.md`.
The Codex run logs show no command execution (7 of 7 calls).

### 4.4 Review of the first reading (before the runs above)
Two earlier comparison runs with Claude Sonnet preceded those runs
(`second/sonnet_before_review_run1.txt`, `run2.txt`). The line images were then cropped too tightly,
cutting the tops of tall signs in some lines. The images were re-cropped with margins, all 46 lines
were compared with the images again, and two places were corrected:

- last word of L34: GUAIAKO → **GAIAKO** (the slash of the diamond sign crossing the next sign had
  been counted as a sign of its own);
- third letter of L42: an ordinary Latin s, not a cipher sign (the reading FISATIO is unchanged).

Five doubtful places were given, enlarged, to two models (Claude Sonnet, Claude Haiku) without
values or readings (`second/spot_check.txt`). Both went the same way as the two corrections. For
L19 and L03 both agreed with the first reading. For L29 both read the first and fifth signs
differently, and the image does not settle it; nothing was changed and the two signs are listed as
uncertain.

Compared with the corrected transcription, the two earlier runs give 376/425 = 88.5% and
390/424 = 92.0%. They were used in making the corrections and are not counted as independent.

### 4.5 Share of signs in words that make sense
Of the 422 signs, 411 (97.4%) stand in words that make sense, leaving out the eleven conjectural or
uncertain signs (`docs/OPEN.en.md`).

## 5. Human checking and use of AI
- **No human has checked the transcription.** Agreement between AI readers does not replace that.
- Transcription, key, control, review and write-up were done by Anthropic's Claude. The independent
  transcriptions are by OpenAI's Codex and Claude Sonnet; the spot check by Claude Sonnet and Claude
  Haiku. The human part was the choice of subject and the decision to publish.

## 6. Reproduce
```
python3 src/decode.py                      # the reading
python3 src/agreement.py second/*.txt      # agreement (prompt and spot-check files count nothing)
python3 src/control.py                     # control (needs: pip install wordfreq)
python3 -m unittest discover -s tests
```
