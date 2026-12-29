# lbs2121steingrimsson1745: scribes' notes in a rune row and in the Yraletr table, Lbs 2121 4to (1741-45) and Lbs 1304 8vo (1821)

Status: in progress. Read in part: **from the image alone 5 of 21 cipher words (23.8%); with doubtful signs settled by context (26 Dec 2026 rule), 12 of 21 (57.1%).** This is under the 80% of the README's open-avenues tier and some gaps are still workable, so the folder stays in progress. By the README's 60% floor only f. 115v (8 of 12, 66.7%) is read in part; f. 65r (4 of 7, 57.1%) and Lbs 1304 f. 44r (0 of 2) are decoded, not read (state set in the review of #4922, 29 Dec 2026).

Three short notes, seen on handrit.is only:
- Reykjavík, Landsbókasafn Íslands, **Lbs 2121 4to**, "Sögubók", written 1741-45 by Jón Steingrímsson: f. 65r (image 128), a colophon of 15 November 1745 in two lines, one in the manuscript's own rune row and one in the Yraletr table; and f. 115v (image 231), an owner's note in the rune row.
- **Lbs 1304 8vo**, Eiríks saga víðförla, 1821, scribe Tómas Jónsson: f. 44r (image 86), the scribe's name in the Yraletr table.

The two manuscripts share one key, the reciprocal villuletur table "Yraletr" of Lbs 4858 8vo f. 15v (65r line B, Lbs 1304), so they stay in one folder.

[Transcription](transcription.tsv) · [keys](keys/) · [decryption](texts/decryption.txt) · readings and translations in [texts/](texts/) · [doubtful signs](doubts.tsv) · [words](words.tsv) · [checks](verification/README.md)

This folder is one of four split from pull request #4594, one folder per key. The others: `js61verse1849` (number alphabet), `lbs526rune1781` (runes, which also uses this folder's ring-foot s), `ib25sign1850` (Greek letters and runes).

## Readings

| Note | Reading (brackets: not counted) | Words: image / context |
|---|---|---|
| Lbs 2121 f. 65r | Byrjuð þann fimtanda [n]óvembe[r]. «Anno 1745» Jón Steing[rí]msson [####]. | 1 / 4 of 7 |
| Lbs 2121 f. 115v | Jón [S]teingrím[ss]on á þessa [sög]ubók með rjettu og hefur [ha]na sjá[l]fur skrifað. «[monogram JS]» | 4 / 8 of 12 |
| Lbs 1304 f. 44r | «Anno 1821.» Tóma[s] Jón[sson]. | 0 / 0 of 2 |
| **Total** | | **5 / 12 of 21** |

Translations:
- 65r: "Begun the fifteenth of November. Anno 1745. Jón Steingrímsson [a faint group, unread]."
- 115v: "Jón Steingrímsson owns this saga book by right and has written it himself."
- Lbs 1304: "Anno 1821. Tómas Jónsson."

## Per note

### Lbs 2121 4to ff. 65r and 115v
- **Record:** title "Sögubók"; scribe Jón Steingrímsson. His name stands in clear after the texts on 28r, 63v, 94r and 108r ("Jón Steingrímsson með eigin hendi"); the record expands a J.S. signature on 109r. **The cipher gives the same name: it served as a crib, not as an identification.** Whether he is the priest Jón Steingrímsson (1728-91), at the Hólar school from about 1744, is not established here.
- The Fraktur verse lines on both leaves are clear and not counted. The "four cipher numerals" read on 65r in an earlier survey of ours are the Fraktur capitals ANNO, with the year 1745 written small beneath.
- **65r line A** (26 signs, the rune row): **byrjuð þann fimtanda [n]óvembe[r]**. Row 18 of the transcription is the staff of the Л before it, not a sign: a fresh capture without the cursor and the blind copy both show this (`doubts.tsv`).
- **65r line B** (the Yraletr table): **Jón Steing[rí]msson**, then a faint group of about four signs. Sign 10 gives s where "grím" needs r, and sign 12 is an extra sign between í and m that gives r: probably the writer's slip with the reciprocal r-s pair. Sign 9 is read as T with a hooked foot (g), the only allowed shape that makes "Steing-"; the transcription's first choice was Z.
- **115v** (61 signs, the rune row): **Jón [S]teingrím[ss]on á þessa [sög]ubók með rjettu og hefur [ha]na sjá[l]fur skrifað**, then a monogram (JS). The word before "bók" is proposed as *sögubók*: the record's title is "Sögubók", and the 108v preface begins "Þessa sögubók hefi ég saman skrifað". It is a hole: 1.23 is a dotted ring-foot staff with no value, 1.24 is the ó-staff where ö is needed, and g is not written.

### The rune row (`keys/lbs2121_rune_row.tsv`)
Each value has a source, and the key file lists the words that fix it:
- **Standard runes** (count): ᛁ, ᚮ, ᚿ, T, R, B, Ψ, ᚠ, ᚼ (six-armed star), K.
- **Shape analogies** (count when two or more different words fix them): ringed staff = e (dotted i ᛂ); one-bar staff = ó (one-branch ᚮ); 7 with a bar = ð (dotted t); mirrored P = þ.
- **Recovered from the words of the two leaves** (count when two or more different words fix them): Л = a; arch-foot = u/v; 7 = ð; **ring-foot staff = s (þessa, sjálfur, skrifað)**; **dotted P = g (Steingrímsson, og)**.
- **Fixed by one word only** (holes): the diamond-foot s (Steingrímsson), the footed L = l (sjálfur), Λ = n (nóvember).

### Lbs 1304 8vo f. 44r
- **Record:** Eiríks saga víðförla, colophon "Anno 1821", keyword Villuletur. Scribe Tómas Jónsson.
- **Signs:** after "Anno 1821.": `G þ n x ṡ / l þ m r ℛ`. Yraletr gives **Tóma[s] Jón[sson]**: the table gives r for the final ṡ (a slip or a variant table), and ℛ is an abbreviation flourish with no value. Both words are holes.

## Counting

`python3 scripts/recount.py` reads every figure from the files (`transcription.tsv`, `doubts.tsv`, `words.tsv`, the readings and the key in `scripts/decode.py`), checks them against each other and against `profile.json` (`--check` exits 1 if they disagree), and `-v` lists each word. It also works out, from `words.tsv`, which recovered values count, and prints the words that fix each one.

- **The unit is the cipher word**, as the reading divides the text (the rune lines are not always divided by the scribe). Clear words are not counted.
- **A word is a hole** when the reading brackets a letter of it: lost or illegible signs, key output that makes no word, writer's slips, and values fixed by one word only. The script checks that every word whose key output differs from the reading, or that has a value that does not count, is bracketed.
- **Values recovered from the text** (and shape analogies) count when at least two different words of these notes fix them. This follows the maintainer's review of #4594: "If several different words of the text fix a value, as þessa, sjálfur and skrifað fix the ring-foot s, it is a normal key value and may count." Applied to every recovered value, it changes two from holes to counted: **the ring-foot s** (4 signs, in þessa twice, sjálfur, skrifað) and **the dotted-P g** (2 signs, in Steingrímsson and og). Words gained: þessa, og, skrifað on 115v. The diamond-foot s, the footed L and Λ stay holes. Every other recovered value was already fixed by several words.
- **From the image alone:** read words none of whose signs is doubtful in `doubts.tsv`.
- **With context:** doubtful signs settled by the 26 Dec 2026 rule: the image allows only a few shapes, listed before decoding (in the transcription, the blind copy or the checking agent's copy); the key is independent of the passage; and only one shape gives a word.

The README points both ways: "Doubtful signs are checked, not carried" (20 Nov 2026: image, decoded text in context, independent transcription) supports the context figure; "Only sure words count as read" (19 Nov 2026) and the sign-check entry point to the image figure. Both are given.

| Note | Words | Image alone | With context |
|---|---:|---:|---:|
| Lbs 2121 65r | 7 | 1 | 4 (57.1%) |
| Lbs 2121 115v | 12 | 4 | 8 (66.7%) |
| Lbs 1304 44r | 2 | 0 | 0 |
| **Total** | **21** | **5 (23.8%)** | **12 (57.1%)** |

Words read by context: byrjuð, þann, fimtanda (65r); Jón, rjettu, hefur, skrifað (115v). From the image alone: Jón (65r line B); á, þessa, með, og (115v).

## Doubtful signs
Each place, with its alternatives and where they were seen, is in `doubts.tsv`. In short:
- 65r A: dotted or plain staff (4); mirrored P, q or d (7); ᚿ or K (9, 15); ᚠ, P or dotted P (11); a small raised Ψ or an insertion mark (12a); the faint last sign (26); 18 is not a sign.
- 65r B: G or 9 (5); Z, or T with a hooked foot (9); R or K (10); S, ſ or a mirrored P (12); N or Z (13).
- 115v: the faint first staff (1.1); dotted P or P (1.9); plain or dotted staff, i or e (1.11, 2.9); the faint ó-staff (1.24); ᚠ or ᚴ (2.18, 3.8); P or ᚠ (3.15); ᚿ or K (3.2); K, or ᛁ + K (3.12); the faint sign at the torn edge (3.1).
- Lbs 1304: the abbreviation flourish.

## Remaining gaps
- Lbs 2121 115v, the diamond-foot s (3 signs in Steingrímsson) and the footed L (sjálfur), each fixed by one word only - blocker: workable; a second use of the shape would settle them: the 110r verse initials and the 115r alphabet of the same manuscript were not read for this.
- Lbs 2121 65r, Λ = n in nóvember, fixed by one word only - blocker: workable; as above.
- Lbs 2121 115v, the word before "bók" (proposed sögubók) - blocker: workable; the record title and the 108v preface support it; 1.23 has no value, 1.24 is the ó-staff where ö is needed, and g is not written.
- Lbs 2121 115v, the start of line 3 (hana) - blocker: illegible; torn edge of the leaf.
- Lbs 2121 65r, the last sign of line A, signs 10 and 12 of line B and the faint four-sign group - blocker: illegible; a full-resolution scan; 10 and 12 are probably the writer's slip.
- Lbs 1304 44r, the final s of Tómas and the abbreviation sign - blocker: no-key-material; the table gives r (a slip or a variant table), and the flourish has no value in any table.

## Escalation
- [x] siblings: the leaves next to each note were opened, and 65r and 115v were read together.
- [x] clear-pages: names in clear in the same manuscript were used as cribs (Lbs 2121 28r, 63v, 94r, 108r per the record). No clear copy of any note exists.
- [x] known-keys: every Icelandic table we could reach was tried: Lbs 4858 8vo 15v (Yraletr), JS 149 fol. 221r (Ramvillingar), Lbs 908 8vo 26v-27r, Lbs 2306 8vo 1v, the standard runes and Greek values.
- [x] print: Hash 2017 (*Dark Letters, Illuminated*, University of Iceland MA thesis) lists the tables but not these notes. No printed reading was found.
- [ ] key-rebuild: the one-word values of the rune row need another text in the same row (the 110r initials and the 115r alphabet).
- [ ] retry: after that.

## Open avenues
- Read Lbs 2121 4to 110r (verse initials) and 115r (an alphabet for verse initials) for a second use of the diamond-foot s, the footed L and Λ. That would move up to 5 signs and 2 words (Steingrímsson on 115v, sjálfur) from hole to read: 14 of 21 (66.7%); nóvember keeps its illegible last sign.
- A full-resolution scan of Lbs 2121 65r and 115v, for the faint group, the last sign of line A and the torn edge.

## Prior work
Checked on 27-28 Dec 2026:
- This repository: `gh search code` for villuletur, handrit, Lbs 2121, Lbs 1304 and Steingrímsson finds nothing on these notes before #4594. handrit.is appears only in sweep notes as refusing scripts.
- The handrit.is records name both scribes (Jón Steingrímsson in clear in Lbs 2121; Tómas Jónsson for Lbs 1304) and say "villuletur" without a reading. Credited as identification; the names were cribs.
- Hash 2017 catalogues the key tables, including Yraletr, not these texts.

## Limits
- All images are handrit.is display images (1271-2032 px wide) seen in a browser; no full-resolution scan was seen.
- No person has checked the transcriptions or the readings. The blind copies, the checking agent's copy and the recount are by AI agents (`verification/README.md`).

## Files and tools
- `transcription.tsv`: the frozen copy. Its data rows are byte for byte the Lbs 2121 and Lbs 1304 rows of the joint transcription frozen before decoding for #4594 (SHA-256 a407f44f…); only the comment lines at the top were written when the folders were split.
- `doubts.tsv`, `words.tsv`, `scripts/decode.py`, `scripts/recount.py`, `replay.py` (the adapter for `docs/_replay.py`), `verification/` (the blind copies, the sign inventory and the checks).
- Python 3, no other software. The work was done by Andrew Beling with AI agents.
