# costabili1491: the cipher of Beltrame Costabili, Esztergom to Ferrara, 1491

Status: decoded, not read here; known in clear (deciphered at Ferrara in 1491). New here: the key, which was not in the repository ("No key recovered during the
source/duplication survey", `costabili1491survey`), rebuilt from one letter and its period clear copy and tested on another.
Nothing unread is opened by it. The 1488 cipher of the same writer is not read.

Archivio di Stato di Modena, Ambasciatori Ungheria b. 2; photographs in the Vestigia database (free for non-commercial use; none
is reproduced here). Record numbers V... are Vestigia's.

## Prior work

- The Este chancery deciphered these letters: V4065 is the clear copy of V3005 (DF 295963, DECODE R1167), and a clear slip
  lies on V2998 (DF 295956, 1491 no. 37).
- `research/audit_2026-11-16_cat348/` listed the decipherments of the six letters R1162-R1168 and closed the entry.
- V2998 is not among the DECODE records found under "Costabili" (R1095-R1097, R1162-R1168; public list, 23 Dec 2026), not in lead 1900's
  list, and Vestigia does not tag it as cipher.
- HCPortal AI register: no record for Costabili (checked in the review of #3352).
- Berzeviczy 1914 (table of contents and OCR) prints no Costabili letter of 1491.

## Key

`key.tsv`. Simple substitution with homophones for a, b, e, m, n and o, single signs for ss, ll and qu, u = v, and code signs for persons:
S the queen's Majesty, X the king, -c the queen, 13 the barons. Word gaps are kept, and clear words stand among the cipher.
34 signs come from V3005 recto, 191 cipher words and 809 signs, aligned with V4065 (`test/train_v3005_r.txt`); every sign keeps one value there.
Eight more lines were added from V2998 after the test and are marked so.

The cipher spells its own way: *episcopo* where the copy has *vescovo*, *Zanadino* where it has *Zarnadino* or *Gianardino*. These words are
marked `*` in the alignment; their letters agree with the other words.

## Test (protocol hashed first, `test/`)

V2998, held out. Its signs were copied by a second agent who saw neither the slip nor any key: 385 tokens. Agreement with the slip 0.863,
best of 200 shuffled keys 0.235 (criterion 0.85, and 0.30 above the best control). **Passed, narrowly.** Line beginnings under the
folded slip count against it. Limits, declared:

- the writer of the key had seen the slip, not the blind copy, before building the key;
- the clear words and royal titles were taken out of the reference by hand before decoding (`test/ref_v2998.txt`);
- "fare intendere" in the reference should be "faci intendere": left as hashed (corrected, for information only: 0.867);
- the sign copied `S?` at the ends of lines 02 and 05 is an "et" abbreviation on the image, not the code sign S.

## Second copy of the two clears

Made after the test by another agent, without the first copy; compared word by word and settled on the photographs by a third reader (AI agents,
no palaeographer). Files in `second_copy/`; table `arbitration.tsv`, figures from `recheck.py`.

- Slip of V2998: no disagreement of substance (5 spellings, u/v and an accent; 3 abbreviations).
- V4065 p. 1: the first copy exists only as the 191 aligned words. 8 disagreements of substance: the second copy is right in 6, the first
  probably in 1, and 1 is lost in a tear. Apart from these, 13 spellings of the clear that the alignment had not marked `*`, and 2 abbreviations.
- Key: no value changes when the words in dispute are left out, nor when all the words spelled otherwise in the clear are left out.
  In that last case G (z) and H (s) are no longer attested: they rest only on *Zanadino* and *aspectava*, where the clear has *Zarnadino* and *expectava*.
- V2998: 0.863 stays the declared result. With the reference corrected ("faci") it would be 0.867, controls unchanged (0.235).

## Transcription doubts

- -e (V2998, lines 03-11) - read: n or t; checked: image, decode; two close forms, n in *non*, *habiano*, t in *presto*, *votum*, *ritrovano*
- H (V3005 line 3; V2998 lines 08 and 09) - read: unsettled; checked: image, decode; s, null and i each fit one place
- D (V2998 line 05) - read: unknown code or null; checked: image; nothing answers it in the slip
- first signs of line 06 (V2998) - read: struck out; checked: image; *termini* follows

## The four "unglossed" lines of V2977 (DF 295935, R1166)

The audit of 16 Nov counted about four lines without decipherment. On the photographs of pp. 1 and 4 the glosses run one line out of
step with the cipher and cover these lines too: on p. 4, *5 W v -o y a T + y b 9 L -o c + d W -o* is glossed "et ge ne dano che parte"
and the next line "epsi non presume de dirli". No unread cipher was found there.

## V2745, 13 May 1488: another cipher, not read

ASMo Ambasciatori Ungheria b. 2, 1488 no. 10 (DF 295721), p. 2: three cipher words, 23 signs, and a star used as a code sign
(`v2745_signs.txt`), in *"sapendo che io tengo ... cum ... ... del [star] se ha servito de me confidentemente"*. No gloss or slip in the
eight photographs. The 1491 key gives nothing, and several signs (3, l:) are not in it. The text is too short to settle alone: on a word list from
printed letters of the period, 291 word pairs fit the last two words and no triple fits all three. No reading is proposed. The letter was not
found in Berzeviczy 1914 or in the OCR of MDE III and IV. It needs another Costabili letter of about 1488 with a decipherment.

## Remaining gaps

- V3005 pp. 2-3 not transcribed (the clear copy covers them) - blocker: workable
- V4065 line 14: one word lost in a tear, between "sua maesta" and "mostra" - blocker: illegible
- The signs H, D and the two forms of -e - blocker: workable; other letters of 1491-92 with glosses exist
- V2745: 23 signs - blocker: too-short
