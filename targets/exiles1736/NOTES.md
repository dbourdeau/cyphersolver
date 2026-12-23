# exiles1736: a letter of the Polish exiles on King Stanisław's abdication, 4 February 1736 (AGAD 1/338/0/1/1401)

Status: read (7 Nov 2026). Contributed by Prabal Gupta (issue #320; repository `prabal-rje/branicki-1757`, folder `agad-1401`, CC BY 4.0, commit f465095): a letter in Polish with long Latin stretches, in a cipher of one number per letter, with a dash between words and a few code groups for names, read from the ciphertext alone. Checked here against its own files only (`VERIFICATION.md`); the AGAD scans are not reachable from the project, so no transcription was compared with a scan here. The contributor settled the 23 differences of his two transcription passes on the scan.

## The document

AGAD Warsaw, Zbiór Anny z Potockich Ksawerowej Branickiej (zesp. 338), 1/338/0/1/1401, 7 scans (https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/28225114). Catalogue 1579 listed it with letters 1398 to 1400 ("List cyfrowany, częściowo po polsku, może do Branickiej"); those three use the reciprocal alphabet of `branicki1757`, this one a different cipher. An unsigned letter beginning "Monseigneur", the date line "D. 4. Feb:" with the year inferred as 1736 from the contents; the signature is a flourish. The card's guess that it is to Branicka looks wrong: the text addresses a man and asks what the Turkish power and the Khan plan.

`reading.md` (Polish and Latin, cipher in bold) and `translation.md` are the contributor's, `transcription.txt` the numbers and the clear parts line by line, `decryption.txt` the line-by-line decryption, `key.tsv` the letter key (30 signs), `contributor_notes.md` his own notes (how it was read, the limits of his checks, the code groups, the date and addressee, what was searched).

## What it says

France has agreed preliminary articles with Vienna and an armistice and says it cannot keep Stanisław Leszczyński on the Polish throne; the courier Orlik brings this as happy news and the exiles receive it in despair; they answer with two conditions: Europe must first recognise Stanisław as lawful king for life, and he must call a Diet, use the royal rights there and only then abdicate; a second courier left Versailles on 11 January and the reply says that Du Theil has gone to Vienna with the articles and Stanisław must abdicate at once; the confederated estates refuse and ask for some weeks; two lords leave for Warsaw with passports from Keyserling, the Russian envoy; the writer asks what the Turkish power and the Khan plan.

## The cipher

One number stands for one letter (30 signs: 0 ł, 1 e, 2 u, 3 a, 4 h, 5 m, 6 l, 7 c, 8 i, 9 b, 10 w, 11 ą, 12 x, 16 d, 18 g, 19 q, 20 k, 21 s, 22 ę, 33 æ, 37 f, 44 œ, 45 n, 53 j, 67 o, 79 y, 85 p, 100 r, 101 t, 120 z), with a dash between words; code groups written without dots stand for names (125 Stanisław, 455 Augustus III, 136 and 142 Warsaw, 675 [?Monti], 435 and 4345 the Khan, spelled in letters). It is not the key of letters 446 and 1398 to 1400.

## Read share over cipher words only (16 Nov 2026)

README Conventions, 16 Nov 2026: the read share counts the words written in cipher. The recorded figure already did:
it was counted on the **bold** passages of `reading.md`. Recounted on the 52 bold passages with the `v2_score` hole rules:
517 of 529 words read, 12 holes (the nine code groups, [?Monti] twice, cza[s]), 0.977, the same as the recorded 518 of
530. The clear Polish and Latin are left out. No change; the letter stays read.

## Decrypt audit, 16 Nov 2026

The audit (`research/decrypt_audit/`) re-applied `key.tsv` to `transcription.txt` and compared the letters with `reading.md`: 99 of 552 words depart (18%), one text compared. A word-by-word comparison of the decrypt with the bold (cipher) passages of the reading, made by hand with a snippet, gives the causes:

- Clear text and an audit artefact: the script drops the `<< >>` clear passages from the decrypt (their words are not in the key), so every short clear passage between two cipher passages counts as "only in the reading", e.g. "expedyuię go, krociusienko donosząc". Most of the 99 words are of this kind. Nothing is wrong in the files.
- Key file incomplete: `key.tsv` holds the 30 letter signs only. The reading prints 16 uses of four code groups as names without brackets (125 Stanisław 12 times, 455 August twice, 136 and 142 Warszawa once each) and three undotted letter groups as words (435 "Ham" twice, 4345 "Han" once). The values were in this file, `contributor_notes.md` and `../branicki1757/numbers.md`, not in a key file. The names are inflected in the reading (Stanisława 5 times, Stanisławem, Augusta, Warszawy, Warszawie): the case endings are supplied and not marked.
- Normalised spelling, not stated in the header of `reading.md` (it states word division and punctuation only): Latin u or v where the key gives w in 9 words (qwidem, qwa, usqwe, qwam, witae, conserwabit, promowebat, ewentu, awec); "aż" for "asz" 3 times; Polish diacritics added on 57 letters (26 of them z to ż, e.g. "iuz" to "iuż"); i for j or y 12 times; "ae", "oe" for the signs 33 æ and 44 œ.
- Three letter changes with no mark that are not a spelling convention: "repplika" (p3.21) printed "replika", "wo Xa Litt" (p5.01) printed "W. Xa Litt.", and "z [125]" (p4.01) printed "ze Stanisławem". The one marked change is "cza[s]" for "czax".

Apart from these, every letter the key gives is the letter the reading prints. Changed: `codes.tsv` added, with the values of 125, 455, 136, 142, 675 (guess) and the letter groups 435 and 4345, each row copied from the files named in its source column; `profile.json` `outcome.key_file` now lists `key.tsv` and `codes.tsv`. No wording of `reading.md`, `decryption.txt` or `translation.md` was changed. The script's figure after the change is the same, 99 of 552, because it does not merge two key files and still drops the clear passages. Not checked: the transcription against the scans, and the clear passages of the reading against the clear passages of the transcription.

Marked on 16 Nov 2026: 11 places in `reading.md`, with no letter of the text changed. The case endings supplied on names written as code groups are in brackets in 9 places (Stanisław[a] 5 times, Stanisław[em], August[a], Warszaw[y], Warszaw[ie]); the supplied letter of "z[e]" before Stanisław[em] is in brackets; two whole words where the key gives other letters are in brackets ([repliką], key "reppliką"; [W.], key "wo"). A removed letter cannot be shown by bracketing letters, so those two words are bracketed whole and the header says what that means. Left unmarked: the spelling conventions (w to u or v, asz to aż, added diacritics, i for j or y, ae and oe), which are now stated in the header instead, and the names of the code groups themselves, as before. Header lines changed: the first paragraph now states the spelling convention and names `decryption.txt` as the text with the letters the key gives; the third paragraph explains the new marks. The hole rate of `research/reading_audit/v2_score.py` (language pl) goes from 0.018 to 0.026; `read_share`, `state` and `class` in the profile were not changed. The page `docs/exiles1736.html` was not changed: no statement on it was found false, but its count of holes ("12 are holes ... one supplied letter") and its embedded copy of the reading predate these marks.

## Remaining gaps

- Nine code groups unread (145, 156, 175, 195, 289, 505, 613, 715, 5455), "[?Monti]" for 675 a guess, and "cza[s]" written with 12 for 21 - blocker: open-codes; each occurs once or twice and no text fixes it (the contributor's table of what he tried is in `../branicki1757/numbers.md`)
- The signature (a flourish) and so the writer and the addressee - blocker: illegible; the scan shows no readable name, and the year digit "2" of 1736 looks like a 2 but is inferred from the contents
- A human check of the transcription against the AGAD scans - blocker: needs-physical-access; szukajwarchiwach.gov.pl is not reachable from the project and the images may not be redistributed

## Escalation

- [x] siblings: letters 446, 1398, 1399 and 1400 of the same fonds compared by the contributor (they share only stray phrases and use another cipher); the cards of 1397, 1402 and 1403 viewed
- [x] clear-pages: the clear Polish and Latin parts of the letter read and compared with the cipher around them; none is a decipherment
- [x] known-keys: no earlier key for this fonds or this correspondence is known to the contributor or the project
- [x] print: the contributor scanned Konopczyński (1909) for keywords and ran one web search on the names; no printed copy found; Polish editions of the 1733-36 correspondence not searched
- [x] key-rebuild: the key was found by the contributor's count-matching solver on Polish next-letter counts on this letter alone (98.2% of letter tokens), and settled by reading the numbers against the Polish; a solver on a Polish model agrees on 93.1% of tokens
- [x] retry: the doubtful groups were retried by the contributor against the scan; the project did not retry them

## Independent check of the transcription on the scans, 23 Dec 2026

Done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). AI-assisted; no human palaeographer took part. Files are in `verification_kubafracek/`. The seven AGAD scans were read from local copies; no image is in the repository. Both transcriptions were made by AI models from the same scans, so errors common to such readers would not show here.

**Blind step.** All 139 cipher rows of pages 1 to 8 (p1.05 to p8.11, the whole cipher text) were transcribed from the scans before any transcription, key, reading or note in this folder was opened. The column heading of `key.tsv` and one comment line of `codes.tsv` (no values) had been seen. The file is `blind_transcription.txt`, SHA-256 `ab1b52aeb591d189fe762d0eaf07a5bbd7c0c52b9a83dce64a1b61bfcc733aa4`; that it came first rests on our own record.

**Result** (`compare.py`): 2,844 signs on each side, 2,843 equal, 1 different. Of 2,673 word divisions 2,661 are equal and 12 differ. Every difference was looked at again at two to three times size:

- **p5.22: the code group is 156, not 136.** The middle digit has the raised flag of the 5 in "53" of the same row and not the round top of the 3s beside it. It is the same group as in p7.24. So the letter has no group 136, and 156 occurs twice.
- Divisions: in 11 of the 12 places the scan shows what the blind pass has (`corrections.tsv`). In p3.12, between 8.45 and 3.45, no mark can be seen, so that place is open and was not changed. No division changes a letter; "między" (p1.23), "ieżeliby" (p6.01) and "defensionis" (p7.14) are now one word in the numbers too.
- p4.13 does have 12, not 21, in "cza[s]": the slip is the writer's.

`transcription_v2.txt` is the transcription with these 12 changes. `transcription.txt`, `decryption.txt`, `codes.tsv` and `reading.md` were left as they are. With `key.tsv` the blind transcription gives the letters of `decryption.txt` in 138 of 139 rows; the one different row is p5.22 (`check_changes.py`).

**What 156 means for the open groups.** The value Warszawa was given to "136" for "iechać do [136] dla porozumienia się tamże cum ministris extraneis"; the clear text then says that the two lords left for Warsaw. That evidence belongs to 156. The other place, until now open, is "że [156] absolute non praetendit abdykacyi Stanisław[a]" and does not wish a general treaty (p7.24 to p8.02). "Warsaw" for the court of Augustus there fits, and the Saxon court was already one of the guesses for this group. One meaning therefore suits both places: **156 = Warsaw, or the court there (proposed, from context)**. Two uses are not a proof and no control is possible on them; "the court" as such would also suit both. If it is accepted, eight code groups stay unread instead of nine. 142 (p6.01, "w [142]") is read correctly on the scan, but its value Warszawa rests on that one place, and it is a second number for a name that already has one, so it is less sure than before.

The other eight groups (145, 175, 195, 289, 505, 613, 715, 5455) and 675 were read alike by both sides and stay open. Read as undotted letters, as 435 and 4345 are, none gives a word. No value is proposed.

**Clear text seen on the way** (not a full check; the clear parts were not transcribed blind):

- p1.07 "Krociusinko donosząc" (file: Krociusienko donoszę); p1.09 "certum" (file: centum; the reading has certum); p1.16 "upacyfikowania prędszego, ginącey" (file: przedsięgo, gingcey; reading: [?uspokoienia]); p4.16 "nieszczęśliwych" (file: niecierpliwych; reading: [?nieszczęśliwych]). p1.24 "à Christianissimo Rege" is plain on the scan, so its [?] can go.
- p2.16 has "cale", "wholly", where the file and the reading have "całe"; p5.13 "Odpowiedziały"; p7.16 "z Zaczesski" as far as the letters go (reading: [?zaczepki]), still doubtful.
- P.S., p8.21: the name printed [?Pekrzyńska] ends clearly in "-hrynska", with h and no "krz". "Czehryńska", the wife of the starosta of Czehryń (Chyhyryn), is proposed; the first two letters are not clear.

**Signature.** It is a monogram with an M and a closing loop like an O or b, after a large initial stroke. No name can be read; the gap stays. The third digit of the year has a round top and a base loop and can be read as 2 or 3; 1736 still rests on the contents.

`fraction_read` was not changed. The third remaining gap asked for a check against the scans by a human; the check against the scans is now done, by an AI model, and the human one is still missing.
