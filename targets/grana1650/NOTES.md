# Marqués de Grana (Madrid) to the Duque del Infantado, 9 April 1650: an alphabetical number code with its key in the letter of 28 April (AHNOB OSUNA CT.13 D.6, catalogue 4018)

Status: in progress

Archivo Histórico de la Nobleza (Toledo), OSUNA, CT.13, D.6, PARES 3939362 (not reachable from the review environment, so the
images were not opened). Letter of the imperial ambassador at Madrid, the Marqués de Grana, to the Duque del Infantado, Spanish
ambassador at Rome, 9 April 1650: about 30 lines of number cipher (images 2-3) ending in clear. The same unit holds Grana's letter
of 28 April 1650 with cipher on images 5-8 and a contemporary decipherment on images 9-11, from which the key was taken. Catalogue
entry 4018 ("a cipher letter of about 30 lines with no decipherment in the file") was reported by Brice Dudout (issue #1215, note 4);
the lead, the observation that the key should be recoverable from the 28 April pair and several sure anchors are his, as the
contributor says.

**Contributed by NikhilAPatel (GitHub), issue #1387, 6 Dec 2026**, with an AI model, in the issue body: key table, the cipher
groups of both letters with the decode as units, the Spanish reading with the corrections, an English translation. The issue body is
filed as `contributor_nikhilapatel/issue_1387_body.md`; the two tables are written out as `1650-04-09_cipher_decode.txt` and
`1650-04-28_cipher_decode.txt` (one row per line: line number, groups, units; nothing changed) and the key as `key_table.tsv`.
No files were attached (the images are linked, not attached).

## What the contributor reports

Key (99 values): letters in alphabetical order of number (a 2-4, b 5, c 6, d 7, e 9-10, f 11, g 12, h 13, l 17 ... j 32; i/y 30),
syllable families of five numbers (b/v 40-44, c 45-49, d 50-54, f 55-59, g 60-64, l 65-69, m 70-74, n 75-79, r 80-84, p 85-89,
s 90-94, t 95-99, h 110-114), ten words (125 Don Bernardino Barberio, 126 Cardenal, 127 Panzirolo, 139 Don Luis de Haro, 157
Nuncio, 163 quando, 165 Su Magestad, 167 Su Santidad, 171 Su Eminencia, 177 V.E.); a bar over a number voids it. 18 (m) and 44
(bu) are not attested in the 28 April letter and are supplied from the order; 11 (f) once stands for a slip for 12. All 163 words
of the cipher passage are read; 15 contain a corrected sign (eleven signs one digit from what the sense needs, listed in the issue,
and two supplied letters: *sa* in *casa*, *u* in *quiças*). Control: Spanish 4-gram score -4.12 per character against -5.64 for the
best of 1,000 keys shuffled within letters and syllables. Limits, in his words: not a held-out test (the letter was read by eye while
the key was still being worked out), the signs were transcribed by the AI and not checked against the images by a person. The
reading: another change is expected in the Italian viceroyalties after the interim government of Sicily; Grana offers to act for
Infantado at court. That agrees, he says, with the docket on the cover and the PARES summary; reading the two letters as an exchange
of favours is his stated inference.

## Checked here (own code, `replay/replay_key.py`, output `replay/replay_key.out`)

- The key table written out from the issue gives the contributor's unit for 542 of 576 counted groups of the 9 April letter and 1,142
  of 1,184 of the 28 April letter; every other group differs only in spelling of the unit (32 times `i/y` against `i`; hyphens in
  the titles). Two groups of the 9 April letter have no value (a cross `X`, and 36), one of the 28 April letter (155, marked
  "Nuncio?"). 13 and 26 overbarred groups are void. So the table, the decode and the reading are consistent with one another.
- 59 of the 63 distinct groups of the 9 April letter occur in the 28 April letter; the other four are 18 and 44 (supplied from the
  alphabetical order, as he says), 36 (no value) and 62 (a miscopy: he corrects every 62 to 42, *vi*).
- The Spanish reading is sense from the first line ("Aunque se ha proveído el interin del govierno de Sicilia, dicen que habrá
  otra mudança ...") and ends in clear with the date; Infantado was viceroy of Sicily from 1651, as the contributor notes.
- Not checked: the transcription of either letter against the images (PARES not reachable), the Spanish 4-gram control, the
  contemporary decipherment of the 28 April letter itself (it is not in the issue and not filed here; the key rests on it), the
  claim of no earlier reading (Piquer's thesis not seen by either side), and the 15 corrected words by eye on the page.
- Counting: the 15 words with a corrected sign are taken here as probable, not sure (the sign was changed to fit the sense), which
  puts the sure share at about 148 of 163 words (0.91), under the 0.95 bar. That is an estimate from the issue text, not a count
  from a reading file; hence "read in part", not "read".

## What stays open

See Remaining gaps. A person's comparison with the images could turn most corrected words into sure ones (the corrections are
single digits and mostly look like transcription slips), which would bring the passage over the bar; held-out evidence needs another
Grana cipher in the unit.

## Remaining gaps

- 15 words containing a corrected sign, the two supplied letters and the doubtful 10 / 20 signs in *esta*, *merece* and *eficacia* - blocker: needs-physical-access (a person's look at PARES images 2-3; the AI transcription is unchecked)
- No held-out test: the 9 April letter was read while the key was being worked out; 18 (m) and 44 (bu) rest on the alphabetical order alone - blocker: no-key-material (needs another Grana cipher letter in the unit or elsewhere)
- The 28 April cipher itself is not filed with a reading here (only the decode as units) - blocker: not-attempted
- Other cipher letters of Grana in the collection - blocker: not-attempted

## Escalation

- [x] siblings: the 28 April letter of the same unit is the key source; no other Grana cipher in the repository.
- [x] clear pages: the period decipherment of the 28 April letter (images 9-11) is the plaintext used for the key; the 9 April letter ends in clear.
- [x] known keys: the key is the one rebuilt; the catalogue entry names it "neither K2 nor the Luque table (PARES 3993075)".
- [ ] print: Piquer's thesis (Paris X, 1998) not seen; no print search made here.
- [ ] retry: a held-out reading of another Grana cipher, once found.

## Credits

NikhilAPatel, with an AI model: transcription, key table, reading and English translation. Brice Dudout: the lead, the pointer
to the 28 April letter as key source and several anchors (issue #1215).
