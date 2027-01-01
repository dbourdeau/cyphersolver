# Mary Queen of Scots to Ligons, Sheffield, 3 August 1577: the cipher passage missing from the period decipherment

Status: read in part; every gap is blocked from outside. Filed 24 Dec 2026 (Zenodo, then this pull request) on Malcolm McBratney's standing filing say-so: Prof. Megyesi's reply of 23 Dec 2026 allows text results citing DECODE and the archive (no images); TNA's terms allow publishing transcriptions of Crown copyright public records under the Open Government Licence (checked 24 Dec 2026). Page: docs/maryligons1577.html. Reading state: the 129-sign passage is read in part (coherent English, modern English rendering in reading.md, 26/31 words); the rest of the letter is not re-deciphered here and is not claimed.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Zenodo deposit: https://doi.org/10.5281/zenodo.25586182 (CC BY-NC 4.0, 24 Dec 2026).

Licence of the files in this repository: CC BY 4.0 for text and MIT for code (Malcolm McBratney, PR #3484, 24 Dec 2026).

Citation: DECODE record 3826; TNA SP 53/10 (nos. 85-86).

AI-checked; no person has checked this by hand. The checks were done with AI tools.

TNA, SP 53/10 no. 85 (cipher leaf) and no. 86 (period decipherment) · DECODE R3826 · held key leaf R4008 (SP 53/23, Somer no. 41) · Cyphersolver lead 11340 and SOLVED_CATALOGUE line 402 list this letter as read at the time.

## What is new here (a lead, not a find)

Prior art (PRIOR_ART.md, 24 Dec 2026, including the non-Anthropic ChatGPT check): RISK on the rest of the letter, which Boyd V no. 260 prints from the period decipherment and Tomokiyo lists with its decipherment (no. 86) and key (SP 53/23 no. 41); NOT FOUND for the Buxton passage, which Boyd prints without and Tomokiyo does not mention.

Only one thing. The cipher leaf has 129 signs, at cipher lines 24-25, that have no counterpart on the period decipherment leaf. The printed calendars follow the decipherment, so they lack the passage too. Everything else in the letter was deciphered at the time and is printed nearly in full in Boyd V no. 260; nothing else is claimed.

The passage sits after "And farther can tell you nothing" and before "to conclude". With the frozen key, corrected by the held key leaf, it reads:

> but that since his parting from Bukstoun r[?] ⟦name sign⟧ is cum thither, who kepeth himself as quyet in al sortis as the other did mak demo[n]stration every way of his magnificence

Plain English: since his (P's) departure from Buxton, [someone] has come there, who keeps himself as quiet in every way as the other made a show of his magnificence in every way.

- "his" refers back to P, who is named only as "P" on the decipherment. P = Leicester is inference (Labanoff IV pp. 369-370: Leicester's journey to the Buxton baths, July 1577, and his marriage plans).
- The name sign is on neither key. It is probably the Lord Treasurer, Burghley: inference (Boyd no. 262, the same day, Mary to Morgan: "The Lord Great Treasurer is now at Buxton in quiet manner"; Labanoff IV p. 370: Burghley, jealous of Leicester's journey, meant to go on to the baths).
- Why the decipherer left it out is not known. A skip from one "but" to the next is a guess. No crossing-out is visible on the cipher leaf (BLIND-6).

## Figures of record

- Single frozen decode, 129 signs: S 123, E 4, N 2 = 95.3% S (decode_stretch.tsv). S = the right letter, or the start of the right word for a word sign. Graded by the same agent that froze the key, after the key leaf was seen.
  - E: line 24 sign 43 x = r (unexplained, directly before the name sign); line 24 sign 73 "7" = o (leaf: q); line 24 sign 74 "lam" = w (leaf: u); line 25 sign 27 "4" = r where n is wanted in "demo[n]stration" (r is right for the sign: an encipherer's slip or our misreading).
  - N: line 24 sign 44 (name sign, on no key); line 24 sign 57 "XO" (leaf: who).
  - An earlier stamped note (KEY_LEAF_COMPARISON) says 124/3/2: it counted the "demo[r]stration" letter as right. 123 is the figure of record. Which letter that note counted is my reconstruction from the arithmetic and the emendations; the note does not name it.
- Words, strict count: 31 words, 5 holes or emendations (r[?], name sign, who, quyet, demonstration): 26/31 = 83.9%. So "read in part". "That" and "of" are among the 26: the frozen key gives their first letter only, the key leaf R4008 the word; without the leaf 24/31 = 77.4%.
- docs/_check_reading.py (24 Dec 2026), last line: `target: clean share 0.567, worst sp531085 0.567, shapes {'reading': 1}, translated 1/1`. It scores the whole of reading.md, notes and marks included; the passage itself is one sentence with two holes and three emendations.
- Key replay (docs/_replay.py, 24 Dec 2026): units 127 with a value, 124 exact, 3 marked, 0 unmarked; words 30, 24 exact, 5 marked, 1 reported unmarked ("but"): a tie in the edit-distance aligner, explained in replay.py. `_check_writeup.py` lists this as a MISS; it is not an unmarked emendation, and fixing it needs a tie-break change in docs/_replay.py, not in this folder.
- Controls: 5,000 key shuffles at seeds 20261112 and 7, none at or above the real score; held-out half beats all 10,000 shuffles; same aligner on reversed plaintext 34.1% and shuffled ciphertext 32.1% against 91.3% (controls/README.md).
- Blind second reading (BLIND-6, images only, no key): lines 24-25, 155 of 161 signs agree (96.3%) with the label map learnt on other lines; one true difference, line 24 sign 33, inside the stretch ("from": oo = o). blind/COMPARISON_v1.0.md.

## Files

- cipher.txt: lines 22-28 verbatim from the frozen MQS-04 transcription; cipher_signs.txt: the same signs for counting (499, measured).
- key.tsv: every sign value from the alignment with the decipherment leaf (period plaintext), its support, other alignments, values resting on one occurrence (YES), and the leaf R4008 reading where the leaf comparison recorded one.
- decode.py, decode_stretch.txt: the decoder and its output (identical to the stamped frozen decode). decode_stretch.tsv: per-sign S/E/N.
- reading.md: the reading with holes, emendations and inferences marked, and a modern English rendering.
- decipherment_leaf.txt: our transcription of the period decipherment (nos. 86) and neighbour leaves.
- controls/: frozen control script and output, a re-run (identical), alignment log.
- blind/: BLIND-6 sheet (text only) and comparison.
- replay.py, replay.tsv, replay.json: key replay (docs/_replay.py): 127 units with a key value, 124 exact, 3 marked, 0 unmarked; one word row ("but") reports silent, a tie in the aligner explained in replay.py, not an unmarked emendation.
- validation.tsv: docs/_validate.py output.
- PRIOR_ART.md, STAMPS.md.

## Tools used

1. Claude (Anthropic): transcription from the DECODE images (MQS-04; exact model not recorded), the BLIND-6 blind reading (claude-opus-5-6, images only, no key), and this package (claude-opus-5-5).
2. EM alignment of cipher signs to the period decipherment (align2.py) and a quenched simulated annealer (sa.c, runsa.py); two earlier builds failed (align.py, sa_v1_failed.c).
3. Trigram language model on Thorpe 1858 OCR text, for the control scores (decode_once.py, controls/controls_frozen_script.py).
4. decode.py: the single frozen decode of the 129 signs.
5. Cyphersolver checkers: docs/_check_profile.py, docs/_check_terms.py, docs/_check_reading.py, docs/_check_writeup.py, docs/_validate.py (model en-1640s), docs/_replay.py.
6. ChatGPT (OpenAI): the non-Anthropic prior-art search (PRIOR_ART.md). No decipherment by it.
7. stamps/stamp.sh: RFC 3161 time stamps and OpenTimestamps (STAMPS.md).

## Transcription doubts

Who checked: one AI transcriber (MQS-04) and one AI blind reader (BLIND-6, claude-opus-5-6, images only, lines 22-28). No person has checked the images, the signs or the doubts below. Each doubt was checked by AI against the image, the decode and the blind transcription only.

- gp (line 24 sign 44) - read: tall ringed eight with a cross, a sign of its own, no value; checked: image, decode, blind transcription; not on the key leaf. The blind reader gave it, with a doubt mark, the label it uses for the "key shape" sign that we read as g8 (= b). If it were g8 the text would read "Bukstoun r b is cum", which makes no sense, but the blind reading does not confirm that it is a separate sign. Unresolved: a person should look at it enlarged.
- oo (line 24 sign 33) - read: barred oval = o, giving "from"; checked: image, decode, blind transcription; the blind reader marked it doubtful and offered three labels (a malformed r or th, r, or another sign). The one true difference between the two readings.
- x (line 24 sign 43) - read: r; checked: image, decode, blind transcription (agree); value fits nothing here.
- 7 (line 24 sign 73) - read: plain 7; checked: image, decode, blind (G16, 3 uses); leaf value q gives "quyet".
- XO (line 24 sign 57) - read: large curled X with circle; checked: image, decode, blind (G45, matched by label only within lines 24-25); leaf value who.
- "#" closed-box and open forms - read: one sign, n, in the stretch; checked: image, decode, blind transcription; key leaf R4008 gives two signs (closed-box = a, open = n). Merged in the frozen file; in the stretch the merged sign is used 5 times, all as n; the decode reads sense at each, so no letter in the stretch hangs on the merge.

## Remaining gaps

- name sign, line 24 sign 44 - blocker: no-key-material; on neither key; occurs once; identity by inference only; the blind reader's label for it is doubtful (Transcription doubts)
- letter r, line 24 sign 43 - blocker: too-short; well-attested value, makes no word, one occurrence in this place; flagged for a person's look at the image enlarged
- doubtful sign, line 24 sign 33 (read o, giving "from") - blocker: needs-physical-access; the blind reader marked it doubtful and offered three labels; only a person's look at the original or a better image than the DECODE scan can settle it

Limits of the checks (not unread pieces):

1. One transcriber (MQS-04) and one blind reader (BLIND-6), and the blind reading covers cipher lines 22-28 only; lines 1-21 have a single transcription.
2. Signs 33, 43 and 44 of line 24 are flagged for a person's look; `outcome.human_check` stays empty until that is done without AI help.
3. The grading (S/E/N) was done by the same agent that froze the key, after the key leaf was seen.

## Escalation

- [x] siblings: SP 53/10 nos. 91-92 (R3827/R3828), 98-101 (R3830-R3832), R3824, R3829 checked in MQS-05 and MQS-06; R3827 has 15 signs missing from its decipherment (separate lead, weak)
- [x] clear-pages: the decipherment leaf no. 86 is the source of the key
- [x] known-keys: held key leaf R4008 (Ligons, Aug 1577) compared after the decode; the name sign is not on it. R4005 (Mary and Glasgow) names Leicester's sign in another cipher: context only, not tested on this letter
- [x] print: Thorpe 1858 p. 924, Boyd V nos. 260, 262, 275, Labanoff IV-VII; British History Online paywalled, NOT CHECKED there (Boyd V read from archive.org calendarstatepa01boydgoog); re-check 24 Dec 2026 (PRIOR_ART.md): Cyphersolver fresh clone, Zenodo API, DECODE R3826 page, none mention the passage; Tomokiyo cryptiana entry checked by ChatGPT 24 Dec 2026 (letter, decipherment no. 86, key SP 53/23 no. 41; nothing on Buxton); BHO, Lodge, Leader 1880, Richards 1974 NOT CHECKED (FILING_CHECKLIST)
- [n/a] key-rebuild: the only unkeyed sign (line 24 sign 44, the name sign) occurs once, in this letter and on neither key, so no value can be rebuilt from the text; every other sign in the stretch already has a value
- [x] retry: every E and N sign of the stretch was checked against the held key leaf R4008 after the decode and regraded in reading.md (decode_stretch.tsv, key.tsv column leaf_R4008); the frozen first pass stays the figure of record (123/4/2); statistical validation 24 Dec 2026 (docs/_validate.py, en-1640s): pass, z 9.1 against random keys, z 3.6 against keys fitted to shuffled text

AI-checked; no person has checked this by hand.
