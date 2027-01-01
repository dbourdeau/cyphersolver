# lombard1944 — Radio message of "Lombard" (Vercors maquis) to the FF Section, 23 June 1944

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Written up on the site (docs/lombard1944.html, 30 Nov 2026). Images are under rights: no snip, portrait or reveal was
made. The plaintext was known from the decipherment of the time; what is new here is the key, both passes of it.

Source: Service historique de la Défense (SHD), BCRA radio traffic (exact shelfmark not found). Two sheets: the
ciphertext as received in London (header SRL. A 1147/26, PREFIX FGX ENCODED GR 68, TOO 0925 GMT) and the decipherment
typed in London (FROM LOMBARD, PLEASE PASS TO FF SECTION VIA RENAISSANCE VIOLET, 23 JUNE 44). Shown by the Musée de
la résistance en ligne (https://museedelaresistanceenligne.org/musee/doc/album_photo/4081.jpg and `4082.jpg`) and by
Klaus Schmeh, Cipherbrain, 14 Jan 2022
(https://scienceblogs.de/klausis-krypto-kolumne/an-encrypted-message-from-the-resistance-during-the-second-world-war/;
comments on the German version,
https://scienceblogs.de/klausis-krypto-kolumne/2022/01/14/eine-verschluesselte-nachricht-der-resistance-aus-dem-zweiten-weltkrieg/).
**No image, crop or derivative is included here** (SHD, rights reserved): the images were consulted for study only.

## Context
"Lombard" is, by the two sources below, the radio operator Jean Cendral, trained in England, parachuted on 1-2 April 1944, in the Vercors until
14 July 1944, one of the operators of the Britière radio post at Saint-Agnan (Bulletin no. 94 of the Vercors veterans'
association, Nov. 1996, "Les radios du Vercors",
https://www.vercors-resistance.fr/wp-content/uploads/2019/05/Bulletin_n°94_novembre_1996.pdf; Albertelli, as cited by
Thomas, also names Cendral). His London correspondent was Colonel Lejeune, "Delphin".
The identification is theirs and is not certain: Brice Dudout reports that p. 11 of the same bulletin has a note by
A. Darier, "Lombard : celui-ci est inconnu" (section "Corrections reported on PR #1118" below).
"Bob" is Captain Robert Bennes, air-operations officer of the Vercors (same bulletin). The message reports a landing
ground at Vassieux, 1,000 by 400 m, flat, fit for a Lysander and perhaps a Hudson.

## Prior art
- Schmeh (14 Jan 2022) published both sheets: plaintext known, method unknown ("not what was encrypted, but how").
- The 10 comments on the German post (read in full, 25 and 29 Nov 2026): Dooley (1) and ShadowWolf (3) see a
  transposition; TWo (2) identifies FF and the aircraft; Thomas (4, 5) describes the Resistance double transposition;
  Max Baertl (6, 8) reads WMDAQ as indicator and SGBEZ as identification group; Thomas (7, 9) gives Albertelli's key,
  "nature, couleurs, le, le, coucher, tout", 29 letters, from a poem; Baertl (8) reports that it fails as a single key
  and split in two; Paolo Bonavoglia via Schmeh (10): a transposition, perhaps double. No solution.
- S. Albertelli, *Les services secrets de la France libre*, p. 177 (cited by Thomas; not seen here; Google Books gives
  a snippet only): double transposition, 29-letter key, operator Jean Cendral. As cited, it names one key and gives no
  decryption.
- Web searches (29 Nov 2026) on the key words, WMDAQ/SGBEZ, Cendral, Albertelli; the museum's teaching sheet on
  Resistance radio (texte/5874.pdf: how the double transposition works, no key for this message); the 1996 bulletin;
  Cipherbrain's other Resistance posts: no second key and no keyed decryption found. Not in `catalogue.json`,
  `research/leads.json` or `targets/` (fetch of 29 Nov 2026).

## Transcription
Ciphertext transcribed from the image by an AI agent without looking at the plaintext (25 Nov 2026,
`prereg/transcription/chiffre-passe1.txt`), plaintext sheet in a separate pass (`clair-passe2.txt`), both checked
again on the image on 29 Nov 2026 (`VERIFICATION-2911.md`, in French). Canonical body in `transcription.txt`: 64 groups,
320 letters, without WMDAQ (first and last group) and SGBEZ.

## Transcription doubts
- P(F) four times (OXAP(F)I, EP(F)SVE, XERP(F)S, ROP(F)TO), U(A) (OLSEU(A)), L(Z) (XSVOL(Z)) - read: the letter outside the brackets; checked: image, decode, transcription; the brackets hold a Morse variant (P ·−−· / F ··−·, U ··− / A ·−, L ·−·· / Z −−··), and the main reading is the one the key needs at all six places.
- PTTSX pos. 4 (S or E, under a stroke) - read: S; checked: image, decode; it decodes to S where BOB is meant (BO[B]), so it stays a restored letter either way.
- PSRTE, CTORG, ORTTB, ULNTT (letters under a stroke) - read: as transcribed; checked: image, decode; PSRTE and CTORG decode into sure words; ORTTB pos. 5 (B for P) and ULNTT pos. 2-3 (L for C, N for E) are received errors restored from the sense.
- Struck-out group after XDNBT ("MA?", 3 signs) - read: left out; checked: image, decode; the 320-letter body decrypts in full, so no group was lost (the "lost group" variant of the pre-registration is refuted).
- RUORH pos. 3 (O as transcribed, in two passes; D in two blind AI readings of issue #1906) - read: O; checked: image (500 x 655 px reproduction, a letter about 6 px high), decode; not decided on the reproduction. With D the key gives DU directly and the count would be 53 sure of 63 (0.841), still read in part. The other restored letters (ORTTB 5 P/B, TIUNP 4 M/N, ULNTT 3 E/Y/N) were read differently by the two AI readers as well (split readings, #1906); no change.
- WMDAQ (ShadowWolf: WNDAQ), UOAVQ (ROAVQ), MNPVB (KNPVS), MNEAR (MNEAS), TOTLR (TOTLE) - read: ours, not ShadowWolf's; checked: image (29 Nov 2026), decode, transcription; ours decodes into the plaintext, ShadowWolf's (Cipherbrain comment 3) is the independent copy it was compared with.

## Method (pre-registered)
`prereg/PREREG.md` (in French) was written before any computation on the real ciphertext in this round, frozen with the
scripts and transcriptions in `prereg/MANIFEST.sha256` and timestamped by FreeTSA (RFC 3161): `openssl ts -verify -in
MANIFEST.sha256.tsr -data MANIFEST.sha256 -CAfile cacert.pem -untrusted tsa.crt` gives "Verification: OK",
29 Nov 2026 10:58:05 GMT. `shasum -a 256 -c --ignore-missing MANIFEST.sha256` checks 19 of the 20 frozen files; the
20th, `scripts/dev/trace_rang_vrai.py` (a development script run on synthetic ciphertexts only), is left out because
it holds a local path.
- 32 of the 319 plaintext letters were held out (`random.Random(19440623).sample(range(319), 32)`) and replaced by
  "." in everything the search read.
- The search (`prereg/scripts/beam.c`, `run_grid.py`) is a beam search over the K2 permutation, with K1 completed by
  annealing against the aligned plaintext; score = longest common subsequence with the training plaintext. Every
  pair (k1, k2) from 5 to 50, on the 320-letter body and on a variant with a lost group (2 x 2,116 pairs).
- Calibration on 90 synthetic ciphertexts made from the real plaintext with random keys and 10 garbled letters:
  recovered (LCS >= 0.85) in 13 of 16 cases for the band 21-35; some other bands are blind and declared so.
- Albertelli's key was tested first as K1 = K2 and split in two (approach A): best 0.321, fail, as expected.
- Result (`measure/`): one pair above the noise, (29, 31), training LCS 0.962; the next 0.599; 20 shuffled
  ciphertexts at most 0.578. The single measure on the held-out letters gave **0.938**; 200 random keys of 29 and 31
  columns at most 0.469 (mean 0.277). Criterion (>= 0.85 and >= 0.469 + 0.30): **pass**.
- The recovered K1 is exactly the column order of NATURE COULEURS LE LE COUCHER TOUT: the printed key was right, and the
  earlier tests failed because they used it for both passes. K2 is another key of 31 columns (`key.md`).
- Departures, declared: about 3 h 30 of computing instead of the 2 h budgeted (a loaded machine; parameters
  unchanged); the search for K2's keyword (a bonus in the pre-registration) found nothing.

## Letter count
Decryption against the 1944 decipherment (`measure/ecarts.txt`, recounted with `decrypt.py`): of 320 letters, 306
agree; 1 is an S the 1944 typist dropped (VOISINE[S], agreeing with *hauteurs*; the key gives it, so it is sure); 13
are received errors that the 1944 decipherer corrected from the sense, each a confusion of one or two Morse signals:

| Word | received → restored | group, letter |
|---|---|---|
| VOTRE | U → V; N → E | CPNUI 4; ULNTT 3 |
| CINQ | V → C | EPSVE 4 |
| DU | O → D | RUORH 3 |
| TERRAIN | S → R | ERSTO 3 |
| ATTERRISSAGE | Q → G | DEQPE 3 |
| CENT | L → C | ULNTT 2 |
| METRES | N → M | TIUNP 4 |
| PLAT | R → L | XERPS 3 |
| TERRAIN (2nd) | Y → T; H → N | NTYRT 3; ASDSH 5 |
| STOP | B → P | ORTTB 5 |
| BOB (2nd) | S → B | PTTSX 4 |

Words: 63 (nulls CLSTO and ONHRAITO not counted), 52 sure, 11 with a restored letter (holes), 0 unread: 0.825, read in
part under the 95% bar. (An earlier count in our working notes said 307 sure and 12 restored letters; the recount from
the files gives 306 and 13.)

## Remaining gaps
- Keyword of K2 (31 columns) - blocker: needs-physical-access; probably more words of the same poem; Albertelli
  p. 177 and the poem not seen.
  Candidate wording offered by Mark Vladimir Prizmic (issue #1999, 12 Dec 2026): EST CHATOYANTES MOMENT DU SOLEIL EST.
  It reproduces the K2 order exactly (rechecked 13 Dec 2026: 31 letters numbered alphabetically, ties left to right,
  give the reading order in `decrypt.py`), but it was derived from the order pattern alone, any 31-letter string with
  the same order pattern gives the same K2, and no source for it was found. It is a fit, not an identification, and is
  not adopted as the key. A sighting in Albertelli p. 177 or a BCRA poem list, or a second message of the same net whose
  K2 fits the same words, would settle it. The reading does not depend on it.
  Tarruck Wheeler (issue #3585, 24 Dec 2026) noted that with this wording the two keys pair up in five runs, one for each
  letter of the indicator WMDAQ: nature / est, couleurs / chatoyantes, le / moment, le coucher / du soleil, tout / est.
  Of the 25 ways to cut both keys into five runs it is the one that reads as French throughout. It would explain the
  indicator. It rests on one message, and the wording of K2 was itself chosen to fit K1's phrase or the order pattern, so
  it is a hypothesis and not a second proof of that wording. A second message with its keys would test it.
- The 11 words with a received Morse error - blocker: no-key-material; reception errors of 1944, not key errors;
  restored from the sense, as the 1944 decipherer did.
- Exact SHD shelfmark, and a human check of the letters on the image - blocker: needs-physical-access; only the
  museum's 500 x 655 px reproduction was used.

## Escalation
- [n/a] siblings: no other Lombard message seen.
- [x] clear-pages: the decipherment of the time (second sheet) is the known plaintext; the decryption agrees with it
  except for the 13 received errors and the dropped S.
- [x] known-keys: Albertelli's poem key tested as one key and split (fails), then found as K1 by the search.
- [x] print: Schmeh 2022 and its comments, Albertelli (as cited), web searches and museum sheets (29 Nov 2026).
- [x] key-rebuild: both keys rebuilt; K2's keyword open.
- [x] retry: the variants with a lost group and with SGBEZ inside the transposition were run and refuted.

## Credits
Brice Dudout set the protocol; Claude Opus agents (Anthropic) transcribed, pre-registered, calibrated, searched and
measured. AI work; no person has checked the letters on the image. The plaintext is the 1944 decipherment (SHD),
published by Klaus Schmeh; the first key is Albertelli's, found in his book by Thomas; the observations of Dooley,
ShadowWolf, TWo, Max Baertl and Paolo Bonavoglia are in the Cipherbrain comments.

## Files
`transcription.txt`, `key.md`, `decrypt.py` (`python decrypt.py` prints `decryption.txt`), `decryption.txt`,
`decipherment-1944.txt` (the decipherment of the time, not ours), `reading.md`, `translation.md`; `prereg/`
(pre-registration, scripts, frozen transcriptions in French, manifest and timestamp); `measure/` (grids, controls,
the single measure, the letter differences).

## Corrections reported on PR #1118 (Brice Dudout, 2 Dec 2026) [contributor's report, not checked here]

Brice Dudout, https://github.com/dbourdeau/cyphersolver/pull/1118#issuecomment-7361643908 (2 Dec 2026, 23:09 UTC):

1. **FF.** TWo's comment 2 on Schmeh's German post reads "Free French section of SOE", that is the RF Section, not
   Buckmaster's F Section. `profile.json` had "FF = SOE French Section" in TWo's credit, and the docstring of `decrypt.py`
   had "SOE F Section"; the typed decipherment itself says only "FF SECTION". Changed: the credit note now gives TWo's words
   as Brice quotes them, and the docstring says "FF Section" as the sheet does. `prereg/PREREG.md` ("section F") is frozen
   in `prereg/MANIFEST.sha256` with a timestamp and is not edited; this note corrects it.
2. **Lombard.** p. 11 of bulletin no. 94 has a note by A. Darier, "Lombard : celui-ci est inconnu"; Brice suggests
   "perhaps Jean Cendral". Changed: the Context section and `route` now give Cendral as the identification of the bulletin's
   list and of Albertelli as cited by Thomas, with Darier's note beside it.

Both sources were to be read before the change. On 3 Dec 2026 neither could be reached from the session (scienceblogs.de
and www.vercors-resistance.fr refused by the session's network; web.archive.org refused too, though the Wayback index lists
captures of both), so TWo's wording and p. 11 rest on Brice's quotation. Recorded with credit to Brice Dudout (decision by
Daniel Bourdeau, 3 Dec 2026). The keys, the reading and the counts do not change.
