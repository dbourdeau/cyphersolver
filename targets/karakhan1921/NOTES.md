# Karakhan to Kopp, Nr 1979/S, 29 April 1921

Status: attempted, open (relabelled 7 Dec 2026 from "in progress": not being worked)

A different table from `kopp1921`. First pair nearly always a digit 4-7 and an odd digit; second pair two adjacent digits; phrases repeat. No group value recovered: two-table anneals scored like shuffled controls (`kopp1921/cv_solve2.py`, `tworun.py`); `mi.py` argues against chained consonant + vowel signs.

## Source

NARA RG 59, Central Decimal File 861.00, microfilm M316 roll 42 (file unit naId 604703234, 861.00/8623-8773), frame
M316-042-0255, typed copy of a radio intercept sent from Constantinople by Admiral Bristol (see `kopp1921/NOTES.md`).
Heading "APRIL 29th 1921 FROM MOSCOW TO BERLIN". The frame holds two messages: first a five-figure message to
"AUSWAERTIG BERLIN" signed Staehler, Nr 5262/1969/C, for Hilger (not this target, not tested); then this one,
addressed "KOPP BERLIN LUETZOWUFER I", where the typist notes "NR ...Few groups missing owing to interference", and
signed "--29/4-21 NR 1979/S-- KARACHAN.". Typist's initials "P.S." at the foot.

## Measured (179 groups without an unread digit; `karakhan_ct.txt`)

- 181 groups in all (`_check_profile.py --measure`), 2 with one unread digit.
- First pair: 175 of 179 are a digit 4-7 followed by an odd digit; first digits 6 (73), 5 (60), 7 (33), 4 (10).
- Second pair: 153 of 179 are two adjacent digits (65, 43, 89, 54, 87 most common).
- 38 groups occur more than once; 7543 eight times, 6543 seven, 5765 and 6154 five each. Two two-group sequences
  recur twice (6543 6154; 6543 7789); no longer repeat.
- `kopp1921/family.py` on the OCR of rolls 40-48: no other message has this shape.

## Transcription doubts
- 7548 (line 1, group 7) - read: 7548; checked: image; the second digit is overstruck by a darker character, 5 likely but not certain
- 58?9 (line 4, group 12) - read: 58?9; checked: image; the third digit is typed as a dot, left unread
- 6?75 (line 9, group 11) - read: 6?75; checked: image; the second digit is struck over (2 and another digit), left unread
- B between 7965 and 5965 (line 4) and between 6765 and 6154 (line 11) - read: not a group, dropped; checked: image; a lighter-struck capital B with no space, perhaps a typist's mark

## Remaining gaps
- All 181 groups: no group value known - blocker: no-key-material; no code book, crib, decipherment or second message in the same table found
- HW 12 (GC&CS decrypts, 1921) and RG 457 6707N - blocker: needs-physical-access; not online, whether this message was read in 1921 is unchecked

## Escalation
- [x] siblings: rolls 40-48 searched by OCR for the same table (`family.py`): none; the Staehler message on the same frame is a five-figure system
- [x] clear-pages: covering despatch 041-0871/0872 read (see `kopp1921`), no decipherment
- [x] known-keys: none known for this table; the small Kopp/Lutovinov table is a different system
- [ ] print: Dokumenty vneshnei politiki SSSR IV not fully checked (istmat.org refuses this machine, see `kopp1921`); no published text of Karakhan to Kopp, 29 April 1921, found
- [x] key-rebuild: two-table letter anneals against Russian (`cv_solve.py`, `cv_solve2.py`, `tworun.py`): -4.93 against -5.08 for shuffled controls, no Russian
- [n/a] retry: nothing has been read, so there is nothing to retry
