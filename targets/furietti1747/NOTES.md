# Giuseppe Alessandro Furietti to Luigi Gualterio, Archbishop of Myra, Rome 1746-1747: three cipher letters read with the key sheet of BL Add MS 20681 (DECODE R8371)

Status: in progress. Read in part: 201 of 218 cipher words by the strict count (92.2%; per letter 96.7%, 87.9%,
92.0%). Three of the nine cipher letters that DECODE photographed in the volume are read here; six are not
transcribed yet (open avenues below).
Key state: key sheet of the time (DECODE R8371), transcribed twice and applied unchanged; nothing added or corrected.
Status stays "in progress": six of the nine cipher letters photographed in the volume are not transcribed yet.
DECODE permission: Beáta Megyesi (DECODE, Stockholm University) wrote to Andrew Beling by email on 10 Dec 2026, in
answer to his question whether he might put his transcription of a DECODE key (R5075) in this repository: "You can
upload your transcription of the key. Actually all transcriptions are open access in the database." The key
transcription here (R8371) is ours, made from the DECODE photograph; the photographs themselves are not included.

## What did not go to plan (read first)
- **The frozen decoder had a bug.** `verification/test/freeze/decode.py` treated every transcription line that begins
  with the cipher sign `#` as a page heading and skipped it: 11 of the 72 transcription lines (5 in R8374, 6 in
  R8380) were left out of the registered measurement. The test passed without them (below). The decoder that wrote
  the decryptions and readings in this folder fixes only that line (`verification/test/v2/decode.py`, a one-line
  diff); its run is reported as an after-test figure, not as the registered result.
- **The frozen script and the frozen protocol disagree on one setting.** `PROTOCOL.md` fixes a minimum word length of
  4 for the coverage score (the pass mark 0.45 was calibrated for it); `measure.py` calls the coverage function with
  its default of 3. Both were run: the protocol's setting through `verification/test/result/measure_minlen4.py`, which
  calls the frozen functions unchanged with 4; the script's own setting as written. Both pass.
- **One transcription sign was settled after the run.** R8380 f. 2 line 3: the figure written above a struck sign
  after "99908" is the clerk's footed 1 ("uno"); the measured file lacked it (`verification/settled/`).
- **The cold check changed the reading after the test.** A second AI agent that did not build this folder (Claude
  Opus 5.5, 11 Dec 2026) transcribed R8376 from the photograph before opening these files, had a blind helper
  transcribe R8380, and read the decryptions again. Changes: R8374 L05-L06 "capito la cond{+o}tta" (was "capitola con
  detta"); R8376 L09 the group read "02" (gli) is "01" (che), the same footed 1 as in "1078" on that line (doubt kept);
  R8376 L11-L14 "è esenziale", "ricordatevi", "avete" read with assumed slips of the clerk (holes); R8380 L27 "Napoli"
  rests on 5201, a fold-digit code, and is now a hole as the count rules require. Count before the cold check 200 of
  220 (90.9%); after, 201 of 218.
- The volume holds decipherings of the time (British Library catalogue: "In cipher, with decipherings, and a key
  prefixed"). DECODE's 34 photographs of the volume show none, and none was seen. The reading here was made from the
  key alone and has not been compared with them.

## Documents
British Library, Add MS 20681: "Letters of [Giuseppe Alessandro Furietti] to L. Gualterio, Archbishop of Myra,
relating to political affairs", 25 Jan 1746 - 1 Aug 1747, Italian, "in cipher, with decipherings, and a key
prefixed" (British Library catalogue, searcharchives.bl.uk). DECODE photographed the key and nine cipher letters or
parts (records 8371 and 8374-8382, entered 20 Sep 2024, status N/A, "Authentication required"; photographs of the
open volume taken in the reading room, about 3000 x 4000 px). Dates are those written on the pages seen; "undated"
means none was seen on the photographed pages.

| DECODE | photographs | date | read here |
|---|---|---|---|
| R8371 | 1 | [1746-1747] | key sheet: `key.tsv` |
| R8374 | 1 | undated; f. 3r only: the text runs on to f. 3v, which is probably the first photograph of R8375 (its first line shows through R8374's page) | yes |
| R8375 | 4 | undated | no |
| R8376 | 1 | undated, end of a letter (pencil folio 10) | yes |
| R8377 | 4 | undated | no |
| R8378 | 7 | "25 del 1746" (month not read) | no |
| R8379 | 9 | undated | no |
| R8380 | 2 | Roma, 1 Agosto 1747 (clear; pencil folio 38) | yes |
| R8381 | 2 | undated | no |
| R8382 | 3 | undated | no |

Writer and recipient are from the British Library catalogue: Giuseppe Alessandro Furietti (1684-1764, a prelate of the
Roman curia, cardinal 1759) and Luigi Gualterio (1706-1761), titular Archbishop of Myra and papal nuncio at Naples.
The letters fit: "cotesta Corte" and the King of Naples (R8380), the curia's concordats with Naples and Florence. That
these three letters are Furietti's is inferred from the volume and the shared key and hand; none is signed on the
photographs seen.

## Cipher and key
A two-part nomenclator in figures (`KEY.md`): letters with one or two two-digit homophones, 29 two-digit syllables and
short words, about 300 four-digit code words beginning with 5, and the figure 4 reserved for nulls (4, 44, 464, 474,
484) and signs (434 colon, 494 full stop, 404 new paragraph; the letters also use 424 where a comma or bracket would stand, probably the sheet's "Parentesi
4?4", whose middle sign is unclear on the photograph). The figures run on without spaces; words in clear are mixed in, especially in R8380. The clerk writes
the 4 as a cross- or H-shaped sign (the year is written "17#7" in R8380's clear date line) and gives code words new
endings with a letter group: QUESTO + a = questa, TANTO + i = tanti, VESCOVO + i = vescovi, VENEZIANI + o = Veneziano.
His 1 has a foot and is easily taken for 2; his 2 has a flat base.

## How it was read
1. **Pairing.** Found by indexing DECODE's 10,106 records (public list) and looking for holdings with both a key and
   cipher letters that no target, catalogue entry, pull request or issue of this repository cites (11 Dec 2026).
2. **Key.** Transcribed twice from the DECODE photograph, the second reader blind; settled on enlarged crops
   (`KEY.md`, `verification/keyA/`, `verification/blind_helper/key_B.tsv`).
3. **Letters.** Transcribed twice. The blind reader's transcription of all three letters was made from the photographs
   without the key. The builder's own transcription is independent only for R8380 (made before the blind one was
   opened); for R8374 and R8376 it is a check of the blind transcription line by line against the images, made after
   the builder had seen it. In R8380 the two transcriptions differed at 11 places, all settled on enlarged crops in
   favour of the blind reader except one doubt kept (f. 2 line 1, 11 or 12); the builder's error was reading the
   footed 1 as 2 (`verification/settled/SETTLEMENT.md`). After the test, the cold check (above) transcribed R8376
   independently from the photograph (8 differences in about 410 signs, settled on enlarged crops: 6 as the package
   had them, "02" changed to "01", and "62" twice kept as written), and its blind helper transcribed R8380 (7
   differences in about 710 signs, all at places already listed as doubts or settled in SETTLEMENT.md).
4. **Frozen test, before any letter was decoded** (`verification/test/freeze/PROTOCOL.md`; manifest of the settled
   key, the scripts, the calibration and the blind letter transcriptions stamped by DigiCert's RFC 3161 service,
   11 Dec 2026 19:16:00 GMT). Score: share of decoded letters covered by Italian words of at least 4 letters from a
   fixed list of 7,207 words; null: 1,000 keys with the values shuffled among the two-digit groups and among the code
   words. Pass mark written first: at least 0.45 and above all 1,000 shuffled keys (calibration: shuffled keys about
   0.19, at most 0.27; an Italian passage enciphered with this key 0.66-0.68). Exposure before the freeze: the builder
   had looked at previews of all letters and read one line of R8380 at reading size while checking the signs; no
   letter had been decoded.
5. **Result, 11 Dec 2026 19:20-19:21 UTC** (`verification/test/result/RESULT.txt`), three letters pooled:
   - registered setting (word length 4, PROTOCOL.md): **0.580 over 817 decoded letters; shuffled keys mean 0.189,
     maximum 0.294; none of 1,000 at or above; pass.** Per letter 0.575, 0.586, 0.579.
   - the frozen script as written (word length 3): 0.756 against a maximum of 0.626; also above all 1,000.
   - after the test, with the page-heading bug fixed (v2, all lines): 0.591 over 1,041 letters, shuffled maximum 0.321
     (on the files as measured); 0.585 over 1,051 letters, shuffled maximum 0.322, on the final transcriptions
     (rerun by the cold check).
6. **Reading.** The decryptions (`decryption_*.txt`, unedited output of `key.tsv` by `decrypt_lines.py`) were divided
   into words and read as Italian (`reading_*.md`), with English translations (`translation_*.md`). Nothing in the key
   was changed to make a word read.

## Counts
`count_words.py` (output `COUNTS.json`): cipher words only (clear words in { } are not counted); a word is read when it
carries no doubt mark, no supplied letter and no value graded probable.

| letter | cipher words | read | holes | share |
|---|---|---|---|---|
| R8374 | 60 | 58 | 2 | 0.967 |
| R8376 | 58 | 51 | 7 | 0.879 |
| R8380 | 100 | 92 | 8 | 0.920 |
| all | 218 | 201 | 17 | 0.922 |

Holes include the words that rest on a code whose last digit is in the key sheet's fold (Nunziatura, occasione,
Napoli) and the clerk's slips (pas{+s}ati with three s groups, Camer{+i}no, cond{+o}tta, mi{+o}, ritirar{+si};
esenziale with a lone 9 for 90; ricordatevi and avete with 62 for 61).

## What the letters say
- **R8374** (undated; first page only): the Prince of Wales (probably Charles Edward Stuart) is being helped in earnest by the Spaniards; whether
  the French will do as much the writer would not swear: who has ever understood the conduct of that nation? Keep
  the news secret. Paolucci and Stoppani (probably the nuncios Camillo
  Paolucci and Giovanni Francesco Stoppani; the Queen is probably Maria Theresa; not checked) are fuming at having to leave; the first says that after so many years of nunciature, leaving
  without seeing the Queen again and on the quiet seems very strange.
- **R8376** (undated, end of a letter): has the recipient learnt anything there about (Cardinal) Acquaviva? In Spain
  his endless lies have been exposed, and here too, over the governorship of Camerino and Spoleto in the past months;
  he is not as strong as he was; Salas is thinking about the change; this is essential for Austria (rests on two
  holes); the recipient is asked to send news and to remember the oppression he has seen.
- **R8380** (Rome, 1 August 1747): Carvajal is master of Spain, supported by the King's confessor, his creature; the
  King of Naples must use great prudence; of the Infante Don Philip's brother no notice is taken, as he passes for a
  boy. Piombino will go [...] or to Spain. That court cannot be for him, nor anyone with sense; the placards against
  Fogliani should persuade him to retire. In Rome they think only of new concordats, the final ruin of the Holy See:
  one is being negotiated with Florence and one will be made with Naples ("Napoli" rests on a fold-digit code); the one now proposed would reduce all
  bishops to their state in the Venetian Republic, and the plan from Naples is worse still.
People named are identified by inference from the time and place, not from the letters: Charles Edward Stuart (the
"Principe di Galles", the Jacobite title used in Rome); José de Carvajal y Lancaster
(Spanish first secretary of state from late 1746); the Infante Philip, brother of Ferdinand VI; Giovanni Fogliani, Neapolitan secretary
of state; Cardinal Troiano Acquaviva (d. March 1747), Spain's minister at Rome.

## Who read these letters before
Luigi Gualterio's office, which deciphered them at the time (the decipherings are in the volume; not seen). No modern
reading or edition was found: none in DECODE (status N/A, no transcription attached), none upstream, and a web search
for Furietti's letters to Gualterio found only the catalogue entries (11 Dec 2026). Satoshi Tomokiyo's page on
Cardinal F. A. Gualterio's ciphers (cryptiana.web.fc2.com/code/gualterio.htm) and his list of George Lasry's
solutions (GL.htm) do not mention this volume (checked 11 Dec 2026). In this repository the volume appears only as a
British Library catalogue hit in `research/venice_milan_print/bl_hits.jsonl` and `bl_clean.json`, not worked. The key transcription in DECODE
is not attached to R8371; the key here is our transcription of DECODE's photograph.

## Transcription doubts
- 11 or 12 (R8380 f. 2 line 1, "1209 11 27") - read: 11; checked: image, decode, transcription; the two transcriptions differ; on the enlarged crop both signs have the clerk's foot of a 1; the decode reads "concordati" with either.
- 1 written above a struck sign (R8380 f. 2 line 3, after "99908") - read: 1; checked: image, decode, transcription; settled after the test; it gives "uno con Firenze" (with 2 the decode would give "unt").
- 2 written over another figure (R8374 line 6, "12") - read: 12; checked: image, decode, transcription; both readers read 12; it gives "con".
- odd number of figures (R8376 line 11, "39102398628199739") - read: as written, a lone 9 taken for 90 (n); checked: image, decode, transcription (three readers); read in pairs from the line start the decode is out of step ("e se ma g o u x"); with the lone 9 it gives "esenziale", a hole.
- 01 or 02 (R8376 line 9, "1011 # 01 71 1078") - read: 01 (che); checked: image, decode, transcription; the blind reader wrote 02, the cold check's reader 02 72; on the enlarged crop the second signs of both groups have the shape of the 1 of "1078" on the same line; "So che non sta" reads, "So gli non sta" hardly.
- 62 where 61 is expected (R8376 lines 13 and 14, "963262" and "87672362") - read: 62 as written, words read as "ricordatevi" and "avete" with an assumed slip of the clerk (61 te is the next cell of the strip); checked: image, decode, transcription; the blind reader wrote 62, the cold check's reader 61 at first, 62 on the enlarged crop (curled 2); both words are holes..
- 6 then # at a line end (R8376 line 9, "0711276#") - read: 6 and a null; checked: image, decode, transcription; "forte" would need 61; the word is a hole.
- struck and blotted 4s (R8380 f. 1 lines 7, 16, 19; f. 2 lines 3, 6) - read: dropped or as nulls; checked: image, decode, transcription; no word depends on them.
- clear words "aveverlo", "mulissimo", "c'é né" (R8380) - read: as written; checked: image, decode, transcription; clear text, not counted.

## Remaining gaps
- Six letters of the volume photographed in DECODE are not transcribed (R8375, R8377, R8378, R8379, R8381, R8382; about 29 pages) - blocker: workable.
- The decipherings of the time in Add MS 20681 are not photographed in DECODE and were not compared - blocker: needs-physical-access.
- 25 code numbers of the key sheet have their last digit in the binding fold (15 graded probable, 10 unread; and the nine time words); "Nunziatura" and "occasione" rest on two of them - blocker: needs-physical-access.
- R8376 "esenziale" (lone 9), "ricordatevi" and "avete" (62 for 61) rest on assumed slips of the clerk; R8380 "s u c i o", "con g n ti", code 5193 (fold) - blocker: workable.

## Escalation
- [x] siblings: the key sheet R8371 and all nine letter records of the volume on DECODE (R8374-R8382) opened; three read here, six left for the next round (Remaining gaps).
- [x] clear-pages: the 34 photographs of the volume checked for decipherings or clear copies: none photographed (the catalogue says the volume has decipherings).
- [x] known-keys: the volume's own key sheet applied unchanged under a frozen, time-stamped test (pass).
- [ ] print: British Library catalogue read; a web search for an edition of Furietti's letters to Gualterio found none (11 Dec 2026); no printed calendar of the Naples nunciature for 1746-1747 was searched.
- [ ] key-rebuild: not needed for the groups that read; the fold digits need the volume itself.
- [ ] retry: the unread groups were not retried beyond the image checks listed above.

## Open avenues
Transcribe and read R8375-R8382 with the same key (twice, the second blind; the same frozen test can be reused on
them as held-out letters); obtain the decipherings and the key sheet's fold from the British Library.

## Sources and credits
- Key sheet and letters: British Library Add MS 20681, photographed in the DECODE database (de-crypt.org), records
  8371 and 8374-8382, entered 20 Sep 2024 (contributor not named on the records). Images are not included here.
- British Library catalogue entry for Add MS 20681 (searcharchives.bl.uk), for writer, recipient and dates.
- Work: Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5): pairing, two transcriptions of key and letters,
  frozen test, reading. Cold check by a second AI agent of ours (Claude Opus 5.5, 11 Dec 2026) that did not build the
  folder: reran the tests, transcribed R8376 and (through a blind helper) R8380 independently, and corrected the
  readings listed under "What did not go to plan". No person has checked the transcriptions, the key or the reading.
