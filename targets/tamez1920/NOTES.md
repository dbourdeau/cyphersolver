# tamez1920: E. Tamez, Nogales, to General Calles, April [1920]

Status: read in part. 18 of 22 cipher words are sure (81.8%); four are probable and count as holes.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Colegio de México, Archivo Plutarco Elías Calles, MX CM_CFCE_0020_2821, PDF pp. 2-6 (catalogue 11472). Cipher on pp. 5-6 ([scan](https://repositorio.colmex.mx/downloads/44558h98g?locale=es#page=5)), in faint pencil. Linked, not copied (CC BY-NC-ND 4.0). [Spanish](reading.md) · [English](translation.md)

## What it says
Only the source is in cipher: the head of a department in Nogales, probably Intelligence, gave Tamez the news and asked not to be named. The clear text on pp. 2-4 warns Calles that federal troops are being sent against General Ángel Flores and are to land at Guaymas and Topolobampo.

## Key
One letter for one letter, from a typed sheet in the same archive headed "CLAVE", with the note "Sr. E. Tamez con el Sr. Gral Calles. Exclusiva" (MX CM_CFCE_0020_1065, [PDF p. 36](https://repositorio.colmex.mx/downloads/ng451n37g?locale=es#page=36), leaf 105). It is applied unchanged ([key.tsv](key.tsv)). `python docs/_replay.py tamez1920` repeats the decryption.

## Corrections to the catalogue entry
- The sender is E. **Tamez**, not Gámez. The signature reads Tamez, and a key book in the same archive ([MX CM_CFCE_0020_1064](https://repositorio.colmex.mx/concern/archival_documents/tb09j971b?locale=es), PDF p. 9; dated 1922-1923 in the archive record) lists "C. Emiliano Tamez, Insp. del Serv. de Migración, NOGALES, SON."
- The year is not on the form. The troops sent against Flores fit April 1920, as the entry says. The archive dates the file holding the key to 1923-1924.

## Transcription doubts
J and Y have the same shape inside a word in this hand, and the key gives them different values (N and C). Where a word needs one of them, the sense chose it.

- `Q` (QJTPUK, 1st) - read: Q; checked: image, decode, blind shape check; Q gives J, so the word comes out as *jnteligencia*
- `J` and `Y` (QJTPUK ZPJYKE) - read: J, J, Y; checked: image, decode; same shape
- `W` and `V` (WPJVF, 1st and 4th) - read: W, V; checked: image, decode, blind shape check
- `J` (WPJVF, 3rd) - read: J; checked: image, decode; same shape as Y
- `S` (SP, 1st) - read: S; checked: image, decode, blind shape check; D would give *be*
- `Q` (CKQPFE, 3rd) - read: Q; checked: image, decode; called illegible in the blind shape check; G is possible
- `S` (KJMVFSEYKVJ, 6th) - read: S; checked: image, decode; called illegible in the blind shape check; O is possible
- `J` (KJMVFSEYKVJ, last) - read: J; checked: image, decode; the blind shape check says G

## Blind shape check (23 Dec 2026)
Andrew Aymeloglu matched eleven boxed letters to shapes cut from the same telegram. The [rule](verification/sign-check-RULE.md), written the same day before any answer, took every sign where two AI transcriptions disagreed, plus one odd final letter, and three controls. Its [hashes](verification/sign-check-commitment.txt) were recorded locally before the answers and were not published. He had already seen the proposed Spanish, but the sheet did not say which sign each question showed.

- All three controls passed. Of the eight targets, four came back as transcribed, two were illegible, one was a different shape and one is not counted.
- The one not counted offered J and Y as separate options. He pointed out that they are the same letter shape, which led to the note above.
- That leaves seven targets, under the minimum of eight, so there is no `sign_check` record.
- Sure words before the check: 17 of 22. After: 18, because *me* is now sure. *Señor* stays probable because of its J.

Files: `verification/sign-check-*`. The sheet and the page renders the build script needs are not included, as they are copies of the archive's scan.

## Statistical test
`docs/_validate.py`: **pass** on 89 letters. The reading scores -2.214, random keys average -7.317, and the best key fitted to shuffled text reaches -3.306 ([validation.tsv](validation.tsv)).

## Limits
- A GPT model given only the enhanced lines, with no key, read none of the cipher words exactly as here ([its reading](verification/blind-reader.txt)). It mixes up u and n, c and e, and p and r. The transcription was therefore settled with the key at hand, and is not independently confirmed.
- Gemini, asked to read the enhanced lines before it opened the transcription, had CPH, CP and GOP as here, and *gijtpuk* and *zpjyjke* among its choices for QJTPUK and ZPJYKE. It could not read most of p. 6.
- The catalogue's own first reading, made without this key, has *qjytpuk, zpjykes, puutp uozef* for QJTPUK, ZPJYKE, PWTP, UOZEF.
- The faint clear text on pp. 2-4 is summarised, not transcribed.

## Remaining gaps
- *inteligencia* - blocker: illegible; J and Y cannot be told apart, and the first letter is Q (J) where I is K
- *señor* - blocker: illegible; J and Y cannot be told apart
- *dijera* - blocker: illegible; the third letter is Q or G
- *información* - blocker: illegible; the sixth and last letters

## Escalation
- [x] siblings - no other telegram in this key is known
- [x] clear-pages - pp. 2-4 are in clear, and no clear copy of the ciphered passages is in the file
- [x] known-keys - the filed key for these two correspondents
- [x] print - no edition or decipherment found on 23 Dec 2026
- [x] key-rebuild - not needed; the key sheet is complete
- [x] retry - pp. 5-6 read again at 720 dpi, then the blind shape check
