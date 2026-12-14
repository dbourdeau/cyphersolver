# argumedo1921: Argumedo's letters to Félix Díaz, 5 and 20 October 1921 (catalogue 1445)

Status: read (decision by Daniel Bourdeau, 1 Dec 2026, issue #1035: with the period decipherment slips of CEHM-Carso DCXXI.3.306.1 found by Andrew Beling, Narváez's table counts as the period key for the README one-digit rule, and A10's "H." is an initial; both letters 50 of 50 cipher words, 1.000: 42 as the key gives them and 8 one-digit slips counted read; no person has checked the reading yet). Before 1 Dec 2026: read in part (Brice Dudout, with AI agents, 25 Nov 2026; 41 of 50, 0.82). Written up 25 Nov 2026: docs/argumedo1921.html; updated 1 Dec 2026.

This target **completes Narváez's reading**; it is not a new break. Roberto Narváez broke the system and printed the
table (Documenta & Instrumenta 13, 2015, p. 122), and printed the clear of 10 runs. He wrote that the table reads the
rest but did not print it: he cut DCXXI.3.244.1 with "[...]" and gave the four f. 2 runs of DCXXI.3.250.2 in cipher
only. This target reads those 25 runs with his key, unchanged, in the way PR #941 (wellington1922, Andrew Beling)
completes his reading of the Wellington letter.

## Documents

- CEHM-Carso (Centro de Estudios de Historia de México, Fundación Carlos Slim), Fondo DCXXI Archivo de Félix Díaz:
  - **DCXXI.3.244.1**: Cristóbal Mateo Argumedo ("Don Mateo", signature in cipher), Mexico City, "Octubre 5 de 1921",
    to "Señor Gral. Díaz" (in cipher). Typed, 2 ff.; received stamp "DEC 31 ANS'D".
  - **DCXXI.3.250.2**: the same, "Oct 20/21", signed "Argumedo" in cipher. **Handwritten** in ink, 2 ff.; Narváez
    describes it as typed, but the images show a pen hand. Pencil letters above some groups of f. 1 and a pencil
    "C. M. Argumedo" under the signature are in a later hand of unknown date; they are not used.
- Plain Spanish with names and key words in two-digit pairs (25 cipher runs not printed by Narváez, 10 printed).
- Images: the CEHM-Carso public viewer, same path pattern as #941:
  `http://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/244/1/DCXXI.3.244.1.000{1,2}.jpg` and
  `http://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/250/2/DCXXI.3.250.2.000{1,2}.jpg`
  (fetched with curl on 25 Nov 2026, no sign-in; .0003 does not exist for either). The CEHM site says "Todos los
  Derechos Reservados" and publishes no terms of use, so **no image is committed here**: the images are linked only.
- AI analysis was not raised with the archive; the project's method was not presented to it at the time.

## System and key

A table of two-digit numbers for the 27-letter Spanish alphabet (A=34, B=35, C=36, D=37, E=01, F=02 ... N=10, Ñ=11,
O=12 ... Z=23), used only for names and key words inside a letter in clear. Codes 24-33 do not occur in these two
letters. `key.tsv` is Narváez's table copied as printed and frozen by SHA-256 before the transcription (the working
file and the hash are kept by the contributor; the SHA is quoted in the header of `key.tsv`). No key was searched for:
the key is Narváez's, and only the reading of the runs he did not print is new.

## Control

The ten runs whose clear Narváez prints (pp. 120-122) are the control (`control_narvaez2015.tsv`, written before the
decoding): the frozen key gives **88 of 89 letters (0.989)**. The one miss is the writer's: PELIGRO is enciphered
13-01-08-05-03-15-10, ending in N; Narváez corrects it silently. No test against null keys was run: the key is a
printed one, applied unchanged, not built from these letters.

## Reading

`scripts/decrypt.py` writes `decryption_DCXXI.3.244.1.txt` and `decryption_DCXXI.3.250.2.txt` (the unedited output of
the key) and prints the control. `reading_<doc>.md` gives the marked runs and each run in its clear Spanish sentence;
`translation_<doc>.md` the English. `scripts/check_marks.py` checks that every departure from the decryption is marked
and counts the words: passes.

New runs (not printed by Narváez), as first counted on 25 Nov 2026: **25 runs, 32 cipher words: 25 read as the key
gives them, 7 marked, 0 supplied, 0 unread.** The 7 marked words are one-code slips by the writer or an overstrike: BEN{E/I}TEZ twice and D{E/I}AZ
(01 for 05), {D/A}LFREDO (37 for 34, the same slip as Narváez's "Pdncho", written "Pancho" in clear in the 5 October
letter), FELI{Z/X} (23 for 21, or the writer's spelling), A{?/G}UA PRIETA (an overstrike of 06 and 03; 03 gives
Agua Prieta) and a stray "{H}" (04) before HEREDIA. The new cipher portion is short, about 205 letters.

Per letter, over all its cipher words (control runs included, README rule of 16 Nov 2026), until 1 Dec 2026:
- DCXXI.3.244.1: 38 cipher words, 31 read, 7 marked: read share 0.816, read in part.
- DCXXI.3.250.2: 12 cipher words, 10 read, 2 marked (both in Narváez's control runs: PELIGR{N/O}, P{D/A}NCHO):
  read share 0.833; read by the short-text floor (fewer than 40 cipher words, 2 holes).

Until 1 Dec 2026 the one-digit rule of 14 Nov 2026 was not applied: Narváez's table is a reconstruction, not a
surviving key of the period, so the slips were counted as holes. That changed with the period slips (next section).

## Period decipherment slips and the recount of 1 Dec 2026

**The witness.** CEHM-Carso DCXXI.3.306.1 (catalogue record 91087, "transcripción de notas en clave", 13 viewer images,
`http://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/3/306/1/DCXXI.3.306.1.00NN.jpg`) is a set of slips on which
Félix Díaz's office wrote the clear of Argumedo's runs, in order, with the received stamp "DEC 31 ANS'D" that is also
on DCXXI.3.244.1. Found by Andrew Beling (issue #1035, 28 Nov 2026; PR #1034, merged, files in `beling/`:
`period_slips_DCXXI.3.306.1.tsv` and `_blind.tsv`). Image 0004 glosses the 20 October letter ("peligro / de Dn. Pancho
y Socios / Panindícuaro / Grado de Coronel / Argumedo"); images 0006 then 0005 gloss the 5 October letter ("Lic.
Pimentel / Horda / Agua Prieta / Pueblo / Gral. Vicente Benítez / Cástulo / Gral. Benítez / Estado / H. Heredia /
Benítez / Michoacán / Heredia / Mata y Montaño / [a struck word] / Alfredo Gutiérrez / Sr. Gral. Díaz / Guerrilla /
armar / Nombramiento / Panindícuaro / Mena / Miguel / Félix / Juan T. de Arana / Argumedo"). The slips were read three
times by AI agents (once after decoding, twice blind from the images); no person has looked at them, and the images
are linked only. Brice Dudout (with Claude, 28 Nov 2026) compared them with this reading word by word: 32 of the 35
runs are glossed (A01 and B01, GRAL DIAZ, and B05, DON MIGUEL, are not), and the slips differ from this reading in
sense nowhere. Each of the nine marked words has the slip word we read by sense. A02 "Lic. Pimentel" (only LIC is in
cipher; the "P." is in clear) and A26 "Argumedo" (for DON MATEO) identify people: they are notes, not read words.

**Decision by Daniel Bourdeau, 1 Dec 2026 (issue #1035).**
1. A10 loses its `{H}` mark: the key gives H as typed, nothing is corrected, and the slip's "H. Heredia" (with
   Hermenegildo Heredia named in full in DCXXI.3.235.1) settles its sense as an initial. Counts 41/9 → 42/8.
2. The slips show Díaz's office reading every glossed run with the values of Narváez's table, so the table counts as
   the period key for the README one-digit rule (14 Nov 2026). The eight remaining marked words are each one digit off
   in one pair, seen on the image, inside words whose other pairs are read from the key: BEN{+E/I}TEZ (A08, A11) and
   D{+E/I}AZ (A17), 01 for 05; {+D/A}LFREDO (A16) and P{+D/A}NCHO (B03), 37 for 34; FELI{+Z/X} (A24), 23 for 21;
   PELIGR{+N/O} (B02), 10 for 12; A{+?/G}UA PRIETA (A04), an overstrike where 03 cannot be told from 06 on the image,
   which counts as read either way. They count as read, marked `{+x/y}` in the readings.

**Counts after the decision** (`scripts/check_marks.py`, 1 Dec 2026):
- DCXXI.3.244.1: 38 cipher words, **38 read** (32 as the key gives them, 6 one-digit slips), 0 marked: 1.000, **read**.
- DCXXI.3.250.2: 12 cipher words, **12 read** (10 as the key gives them, 2 one-digit slips), 0 marked: 1.000, **read**.
- Both letters: **50 of 50** (before: 41 of 50, 0.82). New runs: 32 of 32 (before: 25 of 32).
- The key replay (`docs/_replay.py argumedo1921`) is unchanged: every difference from the key output is marked.

**Method.** The class becomes read; the method stays *read with known key*. The README defines *read from existing
decipherment* as the case where a complete decipherment already existed and the work was transcribing and checking
it. The slips are a decipherment of the time, but (a) the reading here was made with Narváez's table on 25 Nov 2026,
before the slips were found (28 Nov 2026), and the README records an earlier solution found afterwards in
`prior_solution`, not in the method; (b) they are not complete: A01 and B05 (4 cipher words, both new runs) are
not glossed, and they gloss by sense, not letter for letter ("Alfredo" for DLFREDO, "Sr." copied from the clear).
Together with Narváez's print they cover 46 of the 50 cipher words. This is flagged to Daniel Bourdeau in the
report on #1035.

**Narváez 2019.** Andrew Beling looked at pp. 358-364 of *Criptografía diplomática, política y militar en México
(1813-1926)* from photographs of a library loan copy (pp. 359, 360, 361 and 364 checked by eye, the rest from OCR).
They print the clear of the same ten runs as the 2015 article; three more runs of 3.244.1 in cipher only (08-05-36.-P,
04-12-15-37-34 and 34-06-18-34-13-15-05-01-17-34) and the four f. 2 runs of 3.250.2 in cipher only; and name no other
Argumedo letter ("otras de ese autor", p. 364). As far as these pages go, none of the 25 runs read here is read in
print. Not checked here: the pages themselves.

What the cipher hides. A Michoacán landowner's son, Alfredo Gutiérrez, offers through Argumedo his father's whole
hacienda and a guerrilla of 80 to 100 men his father has armed, and asks for a *nombramiento* to win over the peons of
the district of Panindícuaro. Agents named: Gral. Benítez (probably the Gral. Vicente Benítez of Narváez's control runs),
Heredia, Mata, Montaño, Lic. Mena, Lic. P., "Don Miguel". The 20 October letter closes the loop: the document asked of
Don Miguel "for the person of Panindícuaro" was granted "with the rank of colonel". The 5 October letter also calls
Obregón's government the "reigning horde" and its men the "Agua Prieta mob".

## Prior art

- Narváez, R., "Sobre algunos criptosistemas mexicanos de principios del siglo XX", Documenta & Instrumenta 13 (2015),
  pp. 107-132 (https://revistas.ucm.es/index.php/DOCU/article/view/49742), pp. 117-122: the system, the table and the
  clear of the 10 control runs. The 25 runs read here are not printed there.
- Narváez's book *Criptografía diplomática, política y militar en México (1813-1926)* (Mexico, 2019), cited in #941
  for the Wellington letter, was not consulted for these two letters: it may print more of them.
- DECODE: no record for these letters (known.py on the project's DECODE harvest dumps, write-up of 25 Nov 2026: no
  hit for Argumedo or DCXXI).
- This repository (25 Nov 2026): no target, PR or issue on Argumedo; catalogue 1445 cites the two letters as broken by
  Narváez, without a target. Family: duhart1921 (#511) and sanchez1922 (#512), both WAINUT; wellington1922 (#941,
  Andrew Beling, open at the time of writing).

## Transcription doubts

- A04 pair 2 (3.244.1 f. 1, "turba de 34-0?-...") - read: 03, a 0 with 6 and 3 typed over each other; checked: image, decode; 03 gives AGUAPRIETA, 06 (Narváez's figure) gives AJUAPRIETA; kept as "0?" in the transcription, marked in the reading.
- A06 pairs 5 and 11-12 (3.244.1 f. 1) - read: 10, 17, 17 typed "L0", "L7"; checked: image, decode, transcription (Narváez prints "Benit-L7-ez").
- A10 (3.244.1 f. 1, "El Señor 04:04-01-...") - read: 04 then HEREDIA; checked: image, decode, transcription (period slip DCXXI.3.306.1 image 0006, "H. Heredia"); an initial (Hermenegildo Heredia); the {H} mark dropped 1 Dec 2026.
- A15 (3.244.1 f. 1) - read: 10-17 typed "1017"; checked: image, decode (MONTAÑO).
- A26 (3.244.1 f. 2) - read: 10 overstruck; checked: image, decode, transcription (Narváez: Don Mateo).
- B02 last pair (3.250.2 f. 1) - read: 10; checked: image, decode, transcription (Narváez prints the clear "peligro"); a writer's slip.
- B08 pair 1 (3.250.2 f. 2) - read: 36, rewritten over another figure; checked: image, decode (CORONEL).

## Remaining gaps

None in the reading since 1 Dec 2026: every cipher word of both letters reads (50 of 50). The eight one-digit slips
(A04, A08, A11, A16, A17, A24, B02, B03) count as read under the README rule, with the period slips of DCXXI.3.306.1
as a second witness to each word; until then they were listed here as holes (blocker: illegible). What stays unchecked
is under Limits.

## Limits of the check (not gaps in the reading)

- No person has checked the transcription or the reading against the images. The reading review in the profile is the
  integration review of PR #962 (an AI agent for the maintainers, grade B), which compared the runs with the images at
  A01-A26 and B05-B09; it replaced the solving model's own review.
- Narváez's 2019 book: closed on 1 Dec 2026 on Andrew Beling's check of pp. 358-364 (pp. 359, 360, 361 and 364 by eye,
  the rest from OCR; see the section on the period slips): none of the 25 runs read here is read in print. Our own
  search on 25 Nov 2026 could not open it (Google Books id 1CrBzgEACAAJ, no preview, no search inside; CAPTCHA and bot
  checks). The pages themselves were not seen here.
- No person has looked at the period slips (DCXXI.3.306.1, images 0004-0006); they were read by AI agents three times.

## Escalation

- [x] siblings: catalogue 1445 (duhart1921, sanchez1922, wellington1922). Amaya, Havana, DCXXI.3.242.1 (to Félix Díaz,
  27 Sep 1921) fetched from the CEHM-Carso viewer and looked at on 25 Nov 2026: its pairs run to 79, 86, 90, 96 and 97,
  outside the 01-37 of this table, so it is another table, not a sibling. Mina (3.263.1, 3.278.1) uses groups of
  numbers and letters. No second copy of either Argumedo letter found.
- [x] clear-pages: the clear text around every run agrees with the reading; the second letter answers the first.
- [x] known-keys: Narváez's table applied unchanged.
- [x] print: Narváez 2015 read for these letters (the clear of 10 runs, none of the 25 read here); his 2019 book
  not reachable here on 25 Nov 2026; pp. 358-364 checked by Andrew Beling from a loan copy (issue #1035): they print
  no clear of the 25 runs.
- [x] second witness: the period decipherment slips CEHM-Carso DCXXI.3.306.1, images 0004-0006 (Andrew Beling, issue
  #1035), gloss 32 of the 35 runs with the words read here.
- [x] retry: every marked word looked at again on the image and against the decode; the slips stand as listed, and
  since 1 Dec 2026 count as read under the one-digit rule (decision by Daniel Bourdeau).
- [n/a] key-rebuild: the table is complete for these letters.

## Credits

Brice Dudout, with AI agents (transcription, decoding and reading by Claude, claude-opus-5-5; no person has yet checked
the reading). Key, system and the earlier partial reading: Roberto Narváez (2015). Images: CEHM-Carso (Centro de
Estudios de Historia de México, Fundación Carlos Slim). Family and viewer path: #511 and #512 (WAINUT), #941 (Andrew
Beling). The period decipherment slips (CEHM-Carso DCXXI.3.306.1), their three transcriptions and the check of Narváez
2019 pp. 358-364: Andrew Beling (ajbeling), with AI agents (issue #1035, PR #1034). Comparison of the slips with this
reading: Brice Dudout, with Claude (28 Nov 2026). Recount of 1 Dec 2026 on Daniel Bourdeau's decision: Claude (AI
agent) for Daniel Bourdeau.
