# Dionisio de Antequera Arteaga (Madrid) to Francisco Traña, 22 September 1654: a number and letter syllable code on the recusal of the Duke of Montalto (AHNOB OSUNA CT.18 D.45(2), lead 2707)

Archivo Histórico de la Nobleza (Toledo), OSUNA, CT.18, D.45(2), PARES 3935263, images 7-8 (not reachable from the review
environment, so the images were not opened). Letter of Dionisio de Antequera Arteaga to Francisco Traña, secretary to the
Duke of the Infantado, Madrid, 22 September 1654: eleven cipher passages (92 groups, 40 words) inside a clear letter. This is one of
the three records of lead 2707 (research/leads.json: letters to the Infantado embassy, "cifrado" / "no descifrada": CT.15 D.5
Galarreta, CT.18 D.45 Antequera, CT.18 D.56 Gradiñán). The lead stays a lead; nothing in catalogue.json or leads.json was changed.
Of the other two records the contributor says each has a decipherment of the time in the margin, which would make them existing
readings; that was not checked here.

**Contributed by NikhilAPatel (GitHub), issue #1392, 7 Dec 2026**, with an AI model, in the issue body: key table (47 signs), the
passages sign by sign with the decode as units, the Spanish reading and an English translation. The issue body is filed as
`contributor_nikhilapatel/issue_1392_body.md`; the table is written out as `key_table.tsv` and the passages as
`1654-09-22_cipher_decode.txt` (one row per passage line: line, groups, units; nothing changed); the reading and translation as
`reading_1654-09-22_es.md` and `_en.md`. No files were attached (the images are linked, not attached). This target was set up the
same way as grana1650 (issue #1387, the same contributor).

## What the contributor reports

Reading: the Duke of Montalto's recusal ("recusación del Duque de Montalto", both men "por recusados"), advice that Infantado's side
should not let on ("no se dé por entendido") that it knew of the petition ("fue sabidor de que hubo memorial"), should write to the
King ([141]) and Don Luis, and say that no cause or reason for the slightest suspicion was given to Montalto ("no se ha dado causa ni
motivo para la menor sospecha al de Montalto"); and that [146] "corta el hilo al empeño". 92 groups, 40 cipher words, 35 read; the 5
others are name codes: 141 (once, probably the King) and 146 (four times, probably the Duke of the Infantado). "Don Luis" is read
as Luis de Haro; Montalto as Luis Guillermo de Moncada, Duke of Montalto, viceroy of Valencia (not checked here).

Key: vowels and some consonants as single signs (0 e, 5 a, 14 and 15 s, 20 y, 21 m, 24 n, 25 u, g r, t l); numbered series of five
signs in vowel order (40-44 c, 45-49 d, 60-64 m, 65-69 p, 70-74 s) and letter signs that keep the vowel and disguise the consonant
(d for r, r for n, s for t, t for l, x for v, n for f); 80 cha, 102 Duque, f3 que. "All 29 signs of those two kinds obey the rule and
none breaks it." How: "from the letter itself, with no key and no deciphered sibling"; the clear Spanish around the passages
requires *por entendido* for `68 g et se 24 47 48`, which fixes *por ?-?-?-do-?* in `68 g de 44 70 48 15` as *por recusados*, and
the rest followed. Limits, in his words: 26 of the 47 signs occur once (14, 15, 20, 21, 80, `f3`, 102 rest on context alone); `nu` = fu and
`f3` = que are the weakest values; not a blind test; the signs were read by the AI model and not checked against the images by a person;
no published reading found, and no source yet for a dispute between Montalto and Infantado in 1654.

## Checked here (own code, `replay/replay_key.py`, output `replay/replay_key.out`)

- The key table written out from the issue gives the contributor's unit for all 92 groups; no group lacks a value; all 47 signs of
  the table are used; 26 occur once. So table, decode and reading agree with one another.
- The 40 cipher words were counted from the reading: recusación del Duque de Montalto (5), por recusados (2), [146] (1), por entendido
  (2), fue sabidor de que hubo memorial (6), a [141] y al señor don Luis (7), [146] (1), se ha dado causa ni motivo para la menor
  sospecha al de Montalto (13), [146], empeño, [146] (3): 40, of which five are the name codes. So 35 of 40 read (0.875).
- Counting: `nu` = fu and `f3` = que have one occurrence each and are the contributor's weakest values; taken as probable, the
  sure share is 33 of 40 (0.825). Both numbers are under the 0.95 bar, and the five name codes are unread, so "read in part".
- Not checked: the transcription against the images (PARES not reachable), the identification of 141, 146, Don Luis and Montalto, the
  historical context (a dispute between Montalto and Infantado in 1654), the claim of no earlier reading (not searched beyond the
  existing records of lead 2707), and the translation of *empeño* as "quarrel", which is loose (closer to pledge, commitment or
  obstinacy; the sentence is read as sense either way).
- No statistical validation was run: 92 groups with 26 single-occurrence signs is too short for the project's control to mean
  anything.

## What stays open

See Remaining gaps. A person's comparison with PARES images 7-8 is the first need. The name codes need a second letter in the same
cipher, or a decipherment of one of the two sibling records (if the contributor is right that they have one) to be tested against this key.

## Remaining gaps

- Name codes 141 (once) and 146 (four times), five of the 40 cipher words, proposed as the King and the Duke of the Infantado - blocker: no-key-material (one letter; the identification is an inference from the sentences)
- The 26 signs seen once, among them 14, 15, 20, 21, 80, f3 and 102, and the weak values nu = fu and f3 = que - blocker: too-short (92 groups; no second occurrence to test them)
- The transcription of images 7-8 was not compared with the images - blocker: needs-physical-access (PARES images not reachable from the review environment; the transcription is an AI model's)
- The other two records of lead 2707 (CT.15 D.5, CT.18 D.56), by other writers, said to carry a decipherment of the time - blocker: needs-physical-access (not opened here)

## Transcription doubts

- nu (8b) - read: fu in *fue* (n stands for f); checked: image not reachable (PARES blocked here), decode (the letters build *fue sabidor* only with this value); one occurrence, from context only; probable
- f3 (8b, an f with a small 3 above it) - read: que; checked: image not reachable (PARES blocked here), decode (the sentence needs *que* after *de*); one occurrence, from context only; probable
- 14 (8e) - read: s in *sospecha*; checked: image not reachable (PARES blocked here), decode (series 70-74 s gives *so-s-pe-cha*); one occurrence; probable
- 15 (7b) - read: s in *recusados*; checked: image not reachable (PARES blocked here), decode; one occurrence; probable
- 20 (8c) - read: y in *y al señor*; checked: image not reachable (PARES blocked here), decode; one occurrence; probable
- 21 (8g) - read: m in *empeño*; checked: image not reachable (PARES blocked here), decode; one occurrence; probable
- 80 (8e) - read: cha in *sospecha*; checked: image not reachable (PARES blocked here), decode; one occurrence; probable
- 102 (7a) - read: Duque in "del Duque de Montalto"; checked: image not reachable (PARES blocked here), decode; one occurrence; probable
- 141, 146 (8c; 7c, 8d, 8f, 8h) - read: name codes, no value; checked: image not reachable (PARES blocked here), decode (the sentences construe without a value); the contributor's guesses are the King and the Duke of the Infantado

## Escalation

- [x] siblings: the other two records of lead 2707 are by other writers (three possible keys, as the lead says) and are not opened here; the sibling keys of albornoz1648 (same archive, same Osuna fonds, 1644-49) were compared with this key sign by sign on 7 Dec 2026: of the signs they have in common K1 (10 shared) agrees on 0 and K2 (21 shared) on 0, so neither is this cipher; grana1650 (Madrid, 1650) uses digits only in a different order
- [x] clear-pages: the letter is clear around the passages (that is where the cribs came from); no deciphered copy is filed with it (the catalogue says not deciphered)
- [x] known-keys: albornoz1648 K1, K2 and K2b compared as above (0 agreeing signs); the Luque table was not available to test
- [x] print: no search beyond the contributor's finding that no reading is published and the records of lead 2707; no Cryptiana or DECODE search was made here for this unit
- [x] key-rebuild: the key was built by the contributor from the letter; here the table was re-applied to the filed decode (92 of 92 groups agree); with 92 groups it cannot be rebuilt independently or tested held out
- [x] retry: not retried; the letter is too short to test the single-occurrence values, and the images cannot be reached

## Credits

NikhilAPatel, with an AI model: transcription, key table, reading and English translation (issue #1392).
