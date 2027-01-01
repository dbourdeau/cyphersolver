# camargo1908: Capt. Miguel Camargo Ibáñez, Ocampo, to the commander at Chihuahua, 17 June 1908: cipher telegram on the rising planned for the 25th (catalogue 11491)

Status: read in part (33 of 39 cipher words; write-up docs/camargo1908.html, 31 December 2026)

Class since 1 Jan 2027: still **read in part**. 85% is over the 75% bar of README Conventions, but the held-out test of the key missed its criterion, and a target whose own key test failed is not raised.

**State until 31 December 2026: decoded, not read (no reading_review).** The count in use is 33 of 39: every word that the regular table gives as the form spells it, *guerero* and *atisando* included; *que*, *han* and *veinticinco* use numbers that do not fit the table and are left out, though the key file gives them. The older count: 34 of 39 cipher words come from the key without a slip (87.2%); the five others have one wrong number each and are read from the sense (the table below counts them as sure). The held-out test **did not meet** its criterion (0.825; best of 200 shuffled keys 0.550). No person has checked the images or the reading.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, on Memórica México.

| id | PDF pages | date | route | numbers | sure | probable | open | words |
|---|---|---|---|---|---|---|---|---|
| 14710-5 | [exp. 14710, p. 5-7](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=5) | 17 Jun 1908 | Miguel Camargo Ibáñez (Ocampo) -> Gen. José María de la Vega (Chihuahua) | 195 | 39 | 0 | 0 | 39 |

PDF of exp. XI/481.4/14710: SHA-256 `4641a49a4f3b69031eca78687cac22ed84ced402c53601fec0f92510483eedae`, downloaded 22 Dec 2026.
Memórica serves the PDF without an account. Memórica gives the licence as non-commercial educational use, so no image or crop is here, only links.

## The system and the key

Homophonic substitution, two-digit numbers 10-96; a table of three rows by ten columns: tens 4, 7, 8 = a b c ch d e f g h r, tens 1, 3, 6 = i l m n o q s, tens 2, 5, 9 = t u v y, the units digit giving the letter (1 = a / t, 2 = b / i / v, 5 = c / u, 6 = e / n ...). Four numbers fall outside it, once or twice each (35 u, 80 a, 94 n, 96 e).

Values and their source are in `key.tsv`; `?` marks a number without a value.

## How it was solved

1. The other keys of the file score at the level of shuffled keys (0.10-0.22).
2. Homophonic annealing on pages 1 and 2 with the clear words as context (`verification/scripts/solve2.c`), then correction by hand.
3. The key was frozen, then page 3 was decoded and measured once. The absolute bar is met; the margin over the best shuffled key is
   +0.275, short of the +0.30 we had set. **We count it as not met.**
4. The three-row table shows in the key found; it was not imposed.
5. After the measurement: 33 = l (*general*), 30 = q (*que*), 24 = y (*y en caso dado*).

## Held-out test (`verification/`)

Trained on pages 1 and 2 (PDF p. 5-6); held out: page 3 (PDF p. 7) (40 numbers). Protocol `11491/PREREG.md` and transcriptions hashed in
`GEL-1.sha256`; key hashed in `GEL-2.sha256` before the held-out part was decoded. The key list `GEL-2.sha256` has an RFC 3161 timestamp by DigiCert (17:29:01 GMT, 22 Dec 2026).

Result, measured once: lexical coverage 0.825; 200 keys with shuffled values: best 0.550, mean 0.292, none at or above. Criterion (at least 0.80 and at least the best shuffled key + 0.30): NOT MET.

The held-out page is short (40 numbers), which makes the best shuffled key score high.

## Other keys of the same archive

Ballesteros (Precatio, PR #3084; our PR #3083), Sapién (PR #3112) and the Ministry's telegrams (catalogue 11488, read by
willwilliams111 in PR #3158) are in the same file and use **other keys**: 1 equal value in 31, 1 in 14 and none in 26. Rivera's (catalogue 11490, #3159) also: 1 in 22.
`verification/key_comparison.txt` has the counts.

## Prior art

- Repository, 22 Dec 2026 (main c2583d09dda, open pull requests with their files, issues, contributor branches): nothing on this telegram.
- Catalogue vetting of 21 Dec 2026 (entry 11491): no decipherment filed, no record in the DECODE dump, nothing in local copies of
  Cryptiana's unsolved.htm and GL.htm; Narváez 2015 reads other telegrams.
- DECODE's public list, searched on 23 Dec 2026 for "Camargo" and "14710": no record.
- **Not searched:** HCPortal, Cryptiana's thematic pages, the UNAM edition of the Archivo del General Porfirio Díaz.
  We therefore make no claim of priority.

## Deviations

- The freeze was not posted on #1023 before the measurement; the order of the steps rests on the RFC 3161 token only.
- The word list used by `measure.py` (29,691 Spanish words, SHA-256 a404de88...) is local and not committed; the freeze lists name it as `lex/`.
- The second transcription and the second reading are by Claude agents, blind to the first ones but of the same model family.
- The protocols are in French.

## Transcription doubts

- "revolucionario", third number of its second line - read: `12` (i); checked: image, decode, transcription; our first transcription, used for the measurement, had 19 (s). The blind second transcription read 12, and the image confirms it. The training text in `verification/` keeps the old reading; page 3 is not touched
- 66 in *telegra[m]a* (p. 5) - read: 66 (n), where m is 14 or 64; checked: image, decode, transcription; the number is clear on the form
- 89 once in *Guerero* (p. 6) - read: one 89, so *guerero*, kept as spelled and counted; checked: image, decode, transcription; nothing is missing on the line
- 60 in *c[o]ntacto* (p. 6) - read: 60 (q), where o is 17, 37 or 67; checked: image, decode, transcription; the number is clear on the form
- 91 in *atisando* (p. 6) - read: 91 (t), where v is 52 or 92; checked: image, decode, transcription; the number is clear. *Atisando* (watching) is also a Spanish word
- 44 for the last letter of *tod[a]* (p. 7) - read: 44 44 (dd); checked: image, decode, transcription; both numbers are clear
- 96 in *v[e]inticinco* (p. 5) - read: 96 (e), outside the table; checked: image, decode, transcription; the number is clear, and the pencil mark below it is a cross where the other numbers have a tick
- the day of the date (p. 5) - read: 17; checked: image, decode; hard to read on the form, and the telegram does not repeat the date

## Remaining gaps

- six words of 39 (*telegrama, que, han, veinticinco, contacto, toda*) - blocker: needs-physical-access; *telegrama*, *contacto* and *toda* have a wrong number that is clear on the received form, so only the sender's own copy could explain it. *Que han* and *veinticinco* use 35, 80, 94 and 96, which do not fit the table (35 and 96 fall on empty cells, 80 and 94 would be h and y); our key gives *que han*, George Lasry reads *que hay*, and they are kept out of the count
- 24, 30, 33 (once each) - blocker: too-short; values from one word each, given after the measurement

## Escalation

- [x] siblings: the other cipher telegrams of exp. 14710 (Ballesteros, Sapién, Rivera, the Ministry of War) use other keys, `verification/key_comparison.txt`
- [x] clear-pages: no decipherment of this telegram in the pages opened; most numbers on the forms have a pencil tick and no letter; one mark under a 44 on p. 6 could be a *d* (31 December 2026)
- [x] known-keys: the other keys of the file score at the level of shuffled keys (0.10-0.22)
- [x] print: Narváez 2015 reads other telegrams; nothing in the local copies of Cryptiana or in DECODE's public list. The UNAM edition of the Díaz archive was not searched
- [x] key-rebuild: every number of the telegram has a value
- [x] retry: the slips were looked at again on the scan on 31 December 2026 and are as transcribed

## Credit

Catalogue entry by Daniel Bourdeau's vetting pass. Transcription, with a key and a reading that are confirmed by George Lasry on ww1ciphers.com; the held-out test missed its mark: dudout (Brice Dudout, with Claude agents).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Miguel Camargo Ibáñez to Gen. José María de la Vega, 17 June 1908](https://www.ww1ciphers.com/m/3941) (his count: 193 of 195 (deciphered)). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
