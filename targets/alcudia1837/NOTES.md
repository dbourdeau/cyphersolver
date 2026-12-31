# alcudia1837: the conde de la Alcudia's cipher dispatches from Vienna, May-September 1837 (catalogue 2425)

Status: **read in part, open avenues** (1,702 of 1,924 cipher words, 88.5%, strict count over six letters; 30 Dec 2026)
Key state: recovered (both keywords)

Filed 10 Dec 2026 by the maintainer review (round 33) from PR #1713 / issue #1714 by Viktor Kvant (@Precatio). All cipher leaves copied and read
since 30 Dec 2026 (issue #5213, Carlos Ortega): see "The whole cipher" below. The sections of rounds 33 and 34 give the earlier state.

## Document

Madrid, Archivo Histórico Nacional, DIVERSOS-COLECCIONES,161,N.1 (PARES 3735700, 61 images): letters nos. 726-747
and later of the conde de la Alcudia, Carlist envoy at Vienna, to the encargados of the Primera Secretaría de Estado
of the pretender Carlos V (Wenceslao María de Sierra, May 1837; José Arias Teijeiro, September 1837). Several letters
are wholly in letter cipher (runs of single letters, no word division). Catalogue entry 2425 has the description.
Images on PARES without login; none are copied here.

Related, same fonds: villafranca1837 (N.5, Villafranca from St Petersburg) uses the same family (Vigenère table over a
Spanish alphabet with a keyword) but another key and another alphabet (27 units with ll and ñ, keyword VILLAVICENCIO):
a different key, with its own folder. azuares1837 (N.2) is a different system.

## History of the work

- 9 Nov 2026, Brice Dudout (issue #367 item 5, with Claude; notes in his carlistas-1837/ folder, not in this
  repository): key of no. 728 recovered; its decoded end announces the key of the next letters, which reads no. 746;
  one pre-registered held-out measurement on no. 746 (image 22) gave 0.787 against 0.419 (margin 0.368, under his
  0.85 threshold): partial, not validated. No key or reading posted.
- 10 Dec 2026, Viktor Kvant (PR #1713, issue #1714): keys BABILONICO (no. 728) and AMABILISIMO (from September),
  three pre-registered held-out runs (H1 and H2 not validated, H3 validated), four passages transcribed, decoded,
  word-divided and translated. Summary and review below.

## System and keys (`key_babilonico.tsv`, `key_amabilisimo.tsv`)

- Additive Vigenère over a 25-letter alphabet `a b c d e f g h i j k l m n o p q r s t u v x y z` (no w, no ñ; ll and
  ch as two letters): plaintext = (cipher - key) mod 25. The key runs on across lines (each line of
  `transcription.txt` carries its starting phase).
- **BABILONICO** (period 10) for no. 728 of 29 May 1837 (images 12-13) and, per the contributor, its triplicate
  (images 42-43, not transcribed). How the contributor obtained BABILONICO is not stated in the PR (no riddle or clear
  statement is cited); Brice Dudout recovered the key of no. 728 on 9 Nov 2026. Recorded here as recovered from the
  ciphertext pending the contributor's answer.
- **AMABILISIMO** (period 11) for the September dispatches: announced in clear words inside no. 728's decryption ("La
  palabra que me propongo en lo sucesivo usar para clave de la cifra es AMABILISIMO"). This is evidence for both keys
  from outside the text each reads: the BABILONICO decryption names the second key, and that key, never fitted to the
  September letters, reads them.

## Review (maintainer round 33, 10 Dec 2026)

- `verify_replay.py`: MISMATCHES 0 (the key files applied to `transcription.txt` give the `raw_decode` column of
  `reading_words.tsv`). `tools/holdout/check.py alcudia1837`: result valid (3 results; order shown by the RFC 3161 tokens,
  certificate chain not verified; the commits were cherry-picked with `-x`, so git ancestry is not a second proof).
- **Held-out runs.** H1 (image 60, 0.2240 vs best control 0.1366) and H2 (image 22, 0.1034 vs 0.1149) failed their bars;
  H3 (image 47 lines 1-7, 125 letters) scored 0.6400 vs 0.2880, margin 0.352, 0/200 controls: validated. H3's
  threshold (0.40) and margin (0.20) were lowered from H1/H2's 0.45/0.25 after the two failures, calibrated on a slice
  of image 21; H3 would also have passed under H1/H2's settings (0.64 is above both 0.45 and best control + 0.25 = 0.538). Image 22 had been used by
  Brice Dudout's held-out test of 9 Nov. Since the keyword AMABILISIMO comes from no. 728's plaintext, not from fitting,
  the held-out runs test the transcriptions more than the key.
- **Recount.** `reading_words.tsv` has 232 words: 169 decode as written (W), 62 are read only after emending one or
  more letters of the decode (W_typo: "p/f visual", "a/h", "dropped n"), 1 is unread. An emended word is a hole under
  the read bar until the letter is checked at the image, so the strict count is **169 of 232 cipher words (72.8%)**, not
  the 231/232 (99.57%) of the PR: no. 728 67/77 (87.0%), no. 746 page 1 40/62 (64.5%), 14 Sept lines 1-7 20/28
  (71.4%), 15 Sept 42/65 (64.6%). Most W_typo notes are reading slips between similar cursive letters, which a second
  look at the image may settle; the reading itself is coherent Spanish and the emendations are mostly obvious.
- Reading files generated in review: `decryption_<doc>.txt` (the key's output, word-divided), `reading_<doc>.txt`
  (W as decoded, W_typo in [ ], HOLE as [...]); `translation_<doc>_en.txt` are the contributor's translations from README.md.
- Extent: the passages are no. 728 (complete, 362 letters), no. 746 page 1 (image 21 only, of images 21-32), the
  14 Sept dispatch lines 1-7 (image 47) and the 15 Sept dispatch (image 60). Images 22-32, 34-36, 47 lines 8 onward,
  48 and 49-58 are not transcribed (the contributor's count of the untranscribed pages).
- Contamination: Brice Dudout's key and partial reading (9 Nov, unpublished); no edition of these dispatches is known
  (catalogue vetting). The contributor names no AI model.

## Round 34 (10 Dec 2026): BABILONICO's source and a second pass at the images (PR #1733)

- **How BABILONICO was found** (contributor's answer to round 33): by ciphertext-only cryptanalysis of no. 728, period
  10 by Kasiski and index of coincidence over the 25-letter alphabet without w and ñ; no clear statement or riddle in
  the dossier names it. Corroborated by the decoded close of no. 728, which announces AMABILISIMO, and by the
  triplicate of no. 728 (images 42-43, enclosed in no. 748), whose second half is enciphered again under BABILONICO at
  a shifted phase ending with AMABILISIMO (contributor's report; the triplicate is not transcribed in this folder).
  Brice Dudout had recovered no. 728's key earlier (issue #367, unpublished), so this is an independent recovery.
- **Second pass at the images.** The contributor re-read the 62 emended words and the unread one at the PARES images
  (2.5x) and changed 64 letters in `transcription.txt` (`relabel_checks.md` section 3), so 49 more words now decode as
  written: their count is 218 of 232 (94.0%; no. 728 75/77, no. 746 page 1 61/62, 14 Sept 27/28, 15 Sept 55/65), with
  13 words kept as the writer's slips and 1 unread. `verify_replay.py`: 0 mismatches; holdout check valid (files
  unchanged).
- **Count kept at 169 of 232 (72.8%) until a second reader.** The re-read was made by the first transcriber with the
  decode in view, and every one of the 64 changes goes toward the expected word. Under the standard of this folder and
  of villafranca1837 (jeanfrrr's 24 re-read signs), a sign changed after decryption is settled by a second reader at
  the image; until then the 49 words stay holes. The changes are recorded, and the contributor's 218 of 232 is given
  beside the strict count.

## The whole cipher (30 December 2026, issue #5213)

Carlos Ortega (coforfe), with Claude, copied the leaves that were missing (images 22-32, 34-36, 47 from line 8, 48, 49-58) and the triplicate of
no. 728 (images 42-43) from the PARES viewer, with both keywords unchanged. A second AI reader, who saw neither the key nor a reading, copied
images 12, 13, 21, 47 (lines 1-7) and 60 and three control leaves.

| No. | Words given whole by the key | With words that rest on a changed letter |
|---|---|---|
| 728 | 75 of 78 (96.2%) | the same |
| 746 | 657 of 750 (87.6%) | 708 (94.4%) |
| 747 | 149 of 171 (87.1%) | 157 (91.8%) |
| 750 | 99 of 110 (90.0%) | 105 (95.5%) |
| 751 | 659 of 747 (88.2%) | 695 (93.0%) |
| 752 | 63 of 68 (92.6%) | the same |
| all | **1,702 of 1,924 (88.5%)** | 1,803 (93.7%) |

- The count is ours (`letters_count.py`): each word of the reading is set against the key's output, letter by letter; u/v and i/y count as one.
  A wrong, missing or hidden letter makes a hole. So does a letter that was changed at the photograph with the expected letter known (134 letters,
  marked in `letters_transcription.tsv`), and a word that the writer left out (two in no. 752). The contributor's own count is 1,709 of 1,922
  and 1,813 of 1,922 (30 Dec 2026, after a note by Brice Dudout).
- **The 49 words of round 34.** The blind second copy agrees with `transcription.txt` in 1,070 of 1,091 letters (our count). By the contributor's
  table it has the new letter in 56 of the 64 places that Viktor Kvant changed, so 41 of the 49 words are confirmed. The counted copy of those leaves is now
  the second reader's, with nothing corrected.
- **A fixed error of the writer.** With key letter m the plain letter u is never written with its right sign: the sign for v stands there each time (73 times in
  the September letters, by our count, v itself included). It explains *svponiendo* and *sv* in no. 752. The two letters count as one here.
- **The gap of no. 752** (image 60, lines 8-9) is *en propias [manos] del Emperador*; the writer left out *manos*.
- The triplicate of no. 728 has the same text with small differences: it leaves out *lo cual, estoy seguro*, has *extro* for *extremo* and ends *sera la
  de amabilisimo*. It is not counted.
- `docs/_replay.py`: reproduces (1,701 exact, 220 marked, 1 more by i/y).
- **Not checked in the review:** the scans; the contributor's trigram test (AMABILISIMO -2.79, best of 200 shuffled keys -3.74); the comparison with Thomas J.
  Sablyar's copy (86.6% of the letters the same). No person has checked the readings.

## Outcome

Method: key recovered from ciphertext-only for BABILONICO (period-10 analysis of no. 728, contributor's answer of round 34), AMABILISIMO
from the plaintext of no. 728. Class: read in part, open avenues. No. 728 is read (96.2%); the other five are read in part, none under 87%.

## Remaining gaps

- 101 words that rest on a letter changed at the photograph with the expected letter known - blocker: workable; a blind second copy of images 22-36 and 47-58
- 119 words with a wrong, missing or hidden letter, and 2 words that the writer left out - blocker: illegible; the contributor went back to the photographs; most are slips of the writer or letters under the margin

## Escalation

- [x] siblings: villafranca1837 (N.5) same family, other key; azuares1837 (N.2) other system; the triplicate of no. 728 is copied and gives the same text.
- [x] clear-pages: the clear parts of the six letters are read; the clear letters nos. 726, 727, 744, 745 (images 3-8, 14-18) are not, and no key is missing.
- [x] known-keys: the keyword of no. 728 names the next key (AMABILISIMO), which reads the September letters.
- [x] print: no edition found (catalogue vetting, 9 Nov 2026). A. Bullón de Mendoza, "Don Carlos y Maroto", Aportes 29 (1995), cited by Brice Dudout for a Carlist key of 1838-40, was not seen.
- [n/a] key-rebuild: both keywords are complete.
- [ ] retry: a blind second copy of the leaves that have one copy.

## Open avenues

1. A blind second copy of images 22-32, 34-36, 47 (lines 8 on), 48 and 49-58. It could bring the count from 88.5% to at most about 94%.
2. Thomas J. Sablyar's own copy (issues #2051 and #2249, closed; still owed as files under a licence) as a third witness.

## Transcription doubts

- the 134 letters changed in `letters_transcription.tsv` (column corrected) - read: the new letter; checked: image (contributor, expected letter known), decode; not by a second reader
- images 12, 13, 21, 60 and 47 lines 1-5 - read: as the blind second copy; checked: image (two readers, one of them blind), independent transcription, decode; pairs q/g, c/e, n/u, r/v, o/v are hard to tell apart in this hand
- the 64 letters changed in round 34 (`relabel_checks.md` section 3) - read: the letter that gives the word; checked: image, decode, independent transcription; 56 of 64 confirmed by the contributor's second reader

## Credits

Carlos Ortega (coforfe), with Claude: copy, reading and translation of the leaves that were missing, the triplicate, and the blind second copy
(issue #5213, https://github.com/coforfe/cartas-alcudia-1837, CC BY 4.0). Viktor Kvant (keys as filed, held-out runs, transcription, word division and translation, PR #1713); Brice Dudout
(first key recovery of no. 728 and the announced second key, issue #367, unpublished).

## Files

`transcription.txt`, `key_babilonico.tsv`, `key_amabilisimo.tsv`, `reading_words.tsv`, `relabel_checks.md`,
`verify_replay.py`, `README.md` (contributor's), `verification/` (H1-H3 frozen manifests, RFC 3161 tokens, results);
`decryption_*`, `reading_*`, `translation_*_en.txt` (per passage, review).
`letters_transcription.tsv`, `letters_decode.py`, `letters_decryption.txt`, `letters_reading.md`, `letters_words.tsv`, `letters_count.py`,
`letters_translation.md`, `replay.py`: the six letters, 30 Dec 2026. They take the place of the per-passage files.
