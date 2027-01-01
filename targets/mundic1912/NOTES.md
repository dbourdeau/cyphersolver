# mundic1912: "Mundic", Mexico, to Luis León de la Barra, Paris, February and March 1912 (catalogue 1463)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

WAINUT, 12 Nov 2026. Work done with AI language-model agents viewing the CEHM images; no human palaeographer has
checked the text. An independent AI language-model agent reviewed the reading blind from the scans (below).

Read in part, 12 Nov 2026: both telegrams (X-1.3.207.1, X-1.3.239.1) are read in part. Recounted 1 Dec 2026 (decision by Daniel Bourdeau, issue #1061: "embajador" verbatim): 207 8 of 10, together 19 of 22 (0.864); still read in part. Written up on the site
(mundic1912.html) at the integration of PR #466, 12 Nov 2026.

## Documents

| doc | shelfmark | date | form | cipher |
|---|---|---|---|---|
| 207 | CEHM-Carso, Fondo X-1, X-1.3.207.1 (2 images) | 13 Feb 1912 (Paris Bourse stamp) | French received form, Mexico no. 139, 23 words, VIA ANGLO; address "Barradella 42 / M. Luis L. de la Barra / 9 Alfred de Vigny / Paris" | 10 groups, 75 letters, word division kept; signed "mundic" in clear |
| 239 | CEHM-Carso, Fondo X-1, X-1.3.239.1 (2 images) | 15 Mar 1912 (Paris Bourse stamp) | French received form, Mexico no. 103, 18 words, VIA ANGLO | 15 groups of five, 75 letters; "= Mundic" in clear |

Images (direct JPG, no login): http://visor.cehm.org.mx/assets/docx/fondos/jzd/X-1/3/207/1/X-1.3.207.1.0001.jpg
(and .0002), .../X-1/3/239/1/X-1.3.239.1.0001.jpg (and .0002). Catalogue records reached from
https://www.cehm.org.mx/Buscador/FichaBasica/58286?Tipo=A. Scans are not in this folder.

## System

Lower-case monoalphabetic letter substitution of Spanish, the same key in both telegrams. 21 cipher letters seen
(key.tsv). Two cipher letters each stand for two plain letters: n = t and u (situación has both: m-o-n-n-x-z-o-b-w),
u = n (necesario) and w (Wilson). Two single slips, marked in the readings: e = l once (vuelvas; d elsewhere), one l missing (resuelvas). Until
1 Dec 2026 a third was counted, o = o once (embajador; i in eight other places); that sign is now transcribed b (see the
blind shape check below).

The key sheet in the same fondo, X-1.5.466.1 ("Abecedario y su clave", typed on Secretaría Particular del Presidente
paper, addressed to Lic. Francisco L. de la Barra), is a different key: applied either way it gives no Spanish
(scripts/keysheet_test.py, output in work/keysheet_test.txt).

## Key source

Ciphertext only. No decipherment is on either form and none was found in the fondo or in print. Since 1 Dec 2026 the key
is confirmed by an archival key sheet found after the solve: the period key sheet CEHM X-1.24.2918.1, sheet 3 (headed for
Ing. Ignacio L. de la Barra), applied mechanically, gives the same 150 letters within the published alternatives; at one
letter (necesario) the sheet gives w where the telegram has u, an encipherer's slip (Brice Dudout, PR #1139, `dudout/`;
see the dated section below). Simulated annealing
over the 150 letters with Spanish 4-gram statistics (two Project Gutenberg texts) gave fragments (considera necesario,
situación incierta tendencia); the word division of 207 finished it by hand (regresar, Wilson, pronto), and each value
was checked on the 2x crops.

## Held-out test

key_frozen.tsv holds only the values needed by telegram 207's reading (19 letters, majority value where there were two).
Applied mechanically to telegram 239 (scripts/heldout.py; line 1 counted by hand because its first letter is marked not
read): **72 of 75 letters right (96.0%), 0 wrong, 3 not in the frozen key** (l twice, t once). The frozen key alone
turns 239 into "?aclaraciones buena impresion situacion incierta tendencia general vivo an?elo de pa?".
Weakness: both telegrams were run together in the first machine solve, so 239 was not unseen in the strict sense.

Statistical check (docs/_validate.py on validation.tsv, 149 read letters, es-modern 4-grams): the reading scores
-2.899 per letter, against -7.18 for random keys of the same structure (z 5.9) and -3.68 at best for a key annealed
onto the shuffled ciphertext (z 6.7). Verdict: pass.

## Reading

- 207 (reading_207.md): "Aplaudo resuelvas regresar. Embajador Wilson considera necesario vuelvas pronto ayudar.
  Mundic." 10 cipher words: 7 verbatim, 3 with a marked one-letter repair, 0 holes. State proposed: **read in part**
  (70% verbatim; every word read).
- 239 (reading_239.md): "[H...] aclaraciones, buena impresión. Situación incierta; tendencia general, vivo anhelo de
  paz. Mundic." 12 cipher words counting the opening h: 11 verbatim, 1 not read. State proposed: **read in part**
  (91.7%).
- Dan's reading checker (docs/_check_reading.py --file, origin/main 4a71baf89) on the normalised sentences:
  reading_207_sentences.txt clean share 0.5 (1 of 2 sentences; flagged words are Wilson, Mundic and modern words not
  in the period word list); reading_239_sentences.txt clean share 1.0 (2 of 2).
- Context: Francisco León de la Barra left the interim presidency in November 1911 and went to Europe; he returned
  in spring 1912. Henry Lane Wilson was US ambassador in Mexico. "Mundic" is not identified.

`python scripts/check_marks.py` rebuilds both decryptions from transcription + key.tsv and fails on any unmarked
departure; it passes.

## Integration check (12 Nov 2026)

Done by the integrating session, not by the contributor. Reproduced: check_marks.py passes; heldout.py gives 58 of 60 on
lines 2-4 (line 1 counted by hand, 72 of 75 in all), 0 wrong. An own decoder written from key_frozen.tsv gives the same
decryption of 239. Own control (lang es-modern, 4-grams, no spaces): the frozen-key decode of 239 scores -2.317 per
letter against -6.91 for 2000 keys with the same plain values shuffled over the cipher letters (best -3.99, z 5.1), so
the key is not an overfit of the short texts. Images X-1.3.207.1.0001 and X-1.3.239.1.0001 were fetched from the CEHM
viewer (no host refused) and compared with the transcriptions: all groups agree at that reading.
Order of events: the freezing of key_frozen.tsv before the 239 count rests on the contributor's record (one commit, no
external timestamp); both telegrams had been solved together first, as the held-out section says. Strict read share by
the README rule (a word with a marked repair or not read counts as not read): 207 7/10 = 70%, 239 11/12 = 91.7%,
together 18/22 = 81.8%. The profile's earlier fraction_read of 1.0 was key coverage and is replaced by 0.818.

## Added on 29 December 2026

- [beling_226/](beling_226/NOTES.md): X-1.3.226.1 (7 March 1912): 16 of 18 cipher words, read by the short-text floor with this key, not in the counts above. First noticed and drafted in research/hunt_2026-12-23/cehm4/held.json (Daniel Bourdeau). By Andrew Beling, with AI agents (PR #5138).

## Remaining gaps

- 239: the first letter (h) is not read; it may be the remnant of a word such as "Hechas". - blocker: too-short; one
  letter before "aclaraciones", and nothing on the form decides it.
- 239: "buena" rests on reading the first sign of group 4 as a variant f (pass 1 f, pass 2 t). - blocker: illegible;
  the shape is unusual for this hand; the independent blind review also reads f.
- The two slips in 207 are read from sense, not from a second witness. - blocker: too-short; ten cipher words give
  no second place for either (cipher e read as l, not d; one l missing).
- t (z) and l (h) rest on one and two occurrences. - blocker: too-short.

Not reading gaps: "Mundic" (the sender) is not identified, and the telegraphic address "Barradella" is read from the
address strip. Pass 2 of both telegrams was made after a first machine solve had been seen; the independent blind
review of 12 Nov 2026 re-read every sign from the scans and agreed in all but the one sign of 207 listed above.

## Prior art (checked 12 Nov 2026)

No decipherment on the forms; the CEHM catalogue records them "En clave" with no translation. Web search
'"Mundic" León de la Barra telegrama 1912 clave' found nothing on these telegrams. The vetting of 2 Nov 2026 (DECODE
harvest, Tomokiyo, Lasry, Narváez 2011/2015/2019/2025 titles) found no edition. Narváez 2019 (SRE book) was not read.
No collision in dbourdeau/cyphersolver (PRs, issues, targets/ and research/ on origin/main, 12 Nov 2026).

## Independent review (12 Nov 2026)

An AI language-model agent that did not take part in the solve read the scans before opening any transcription,
re-ran every script, and read both texts as sentences against the translations. It agreed with the reconciled
transcription in every sign but one (207 L2 g1, 8th letter: o or b, above), reproduced the held-out count (72/75,
0 wrong) and the mark check, and agreed with the states: 207 read in part (grade B: 7 of 10 words verbatim, 3 marked
one-letter repairs, no holes), 239 read in part (grade A: 11 of 12 words verbatim, only the opening h unread). It also
noted a second check on the key: in plain-to-cipher order it shows regular runs (abc -> xyz, de -> ef, gh -> kl,
ij -> op, mn -> vw, op -> bc, st -> mn, yz -> st), which points to a structured key alphabet, not an overfit one.
Its grades are recorded as `reading_review` in profile.json.

## Escalation

- [x] siblings: the other items of catalogue 1463 opened: X-1.4.310.1 (1913, a different key, target delabarra1913),
  X-1.4.380.1 (clear), X-1.1.94.1 (clear letter with person numbers, seen at the 2 Nov vetting; its key is not in the
  file), and the key sheet X-1.5.466.1.
- [x] clear-pages: both forms and their address strips checked; no decipherment is written on either.
- [x] known-keys: the fondo's key sheet X-1.5.466.1 tested in both directions (scripts/keysheet_test.py): not this key;
  the 1913 key of X-1.4.310.1 differs as well.
  Found after the solve (1 Dec 2026, PR #1139): the key sheet X-1.24.2918.1, sheet 3, is this key (dated section below).
- [x] print: two web searches (12 Nov 2026) and the vetting of 2 Nov 2026 (DECODE, Tomokiyo, Lasry, Narváez titles);
  no edition found. Narváez 2019 not read.
- [x] key-rebuild: every cipher letter of both telegrams has a value (key.tsv), from annealing and by hand.
- [x] retry: every doubtful sign re-checked on 2x-5x crops, by the solver and again blind by the reviewer; the gaps
  left have the blockers listed above. 207 L2 g1 settled as b by the blind human shape check (28 Nov 2026), applied 1 Dec 2026.

## Files

transcription_<doc>.txt (+ _pass1, _pass2), decryption_<doc>.txt, reading_<doc>.md, reading_<doc>_sentences.txt,
translation_<doc>.md, key.tsv, key_frozen.tsv, validation.tsv (cipher letter and reading pairs for docs/_validate.py),
scripts/ (decrypt.py, check_marks.py, heldout.py, keysheet_test.py), work/ (sa.py and saw.py, the annealing solvers,
which need two Project Gutenberg Spanish texts, pg2000 and pg15532, not included; keysheet_test.txt).

AI language-model agents (WAINUT) did the transcription, solve and reading; no human palaeographer checked it.

## Blind human shape check of 28 Nov 2026 (issue #1061, Brice Dudout with Claude)

Source: one of five plates, each showing only the framed sign and reference shapes with no reading or gloss and 3 hidden controls (all controls passed on all five plates). The selection rule and what each answer would change were hashed before the thumbnails were made; the answers are kept unedited with their SHA-256 (the hashes are with the contributor, not in the repo). The plates were made by Claude; the shape answers are by Brice Dudout. This only settles what the sign looks like. It is not a validation of a key, and whether to change a reading is the maintainers' decision, so the reading, key and counts below were NOT changed by this entry.

- Result: X-1.3.207.1, L2 g1, 8th letter, is the **b** shape, which is o in this hand. 'Embajador' therefore reads verbatim, without the marked repair Embajad{i/o}r (+1 word); this settles the open gap that the independent blind review of 12 Nov 2026 raised.
- CEHM image, not shared. Not applied: reading_207, counts.

**Decision by Daniel Bourdeau, 1 Dec 2026 (issue #1061): "embajador" is read verbatim.** Applied by Claude (AI agent)
for him:
- `transcription_207.txt`: L2 g1 fvyxpxeoh -> fvyxpxebh, with a dated header line; the raw passes `_pass1` and
  `_pass2` are kept as they were. `decryption_207.txt` rebuilt with `scripts/decrypt.py` (L2 now "embajador").
  `validation.tsv`: the pair at that sign is b/o (was o/o); `docs/_validate.py` was not re-run for one pair.
- `reading_207.md`: "Embajador" without its mark. `python scripts/check_marks.py`: both decryptions rebuilt identical,
  no unmarked departure; 207 now 9 verbatim and 2 repairs of 11 words with the clear signature, i.e. **8 of 10 cipher
  words verbatim (0.80)**, before 7 of 10 (0.70).
- Both telegrams: **19 of 22 cipher words (0.864)**, before 18 of 22 (0.818). Under the 95% bar: **read in part**, no
  class change. The Remaining-gaps item on this sign is closed; the slips line now names two slips.

## Period key sheet found, 1 Dec 2026 (PR #1139, Brice Dudout with Claude Opus 5.5 agents)

Brice Dudout found the key in the archive while working on catalogue 1463: CEHM-Carso, Fondo X-1, X-1.24.2918.1, "Claves
para comunicarse" (Archivo No. 122,957 in our own sweep hits, `research/latam_mexico/cehm_hits.json`), four typed
substitution alphabets headed for F. I. Madero, Lic. Manuel Calero, Ing. Ignacio L. de la Barra and Ernesto Madero.
Sheet 3 (Ignacio L. de la Barra) is transcribed in `dudout/key_sheet3.tsv`; `dudout/apply_sheet3.py` applies it. No image is
in the repository (CEHM material); the sheet image was not viewed by the integrating session.

- Checked here (2 Dec 2026, Claude (AI agent) for Daniel Bourdeau, with its own script, not the contributor's): sheet 3 has a
  value of `key.tsv` for each of the 21 cipher letters; **150 of 150 letters agree within the published alternatives**. At one letter, the
  "necesario" letter, the published decryption has (n|w) and the sheet gives w, so the telegram's u there is an
  encipherer's slip; `dudout/README.md` says "150 of 150 letters agree" in its headline and gives the slip in a bullet.
- The two-valued cipher n = t|u is explained: plain u is enciphered as ñ, which the telegraph sends as n.
- It does not change the reading: the marked repairs vue{d/l}vas and resue{+l}vas are in the telegrams. (The README
  still lists embajad{i/o}r as a repair; that one was removed on 1 Dec 2026, issue #1061, above.) Count 19 of 22 cipher
  words (0.864) and class **read in part** unchanged; method unchanged (key recovered from ciphertext-only by WAINUT,
  PR #466). The sheet is an archival confirmation found after the solve, not a held-out test.
- "Mundic = Ignacio León de la Barra" is a suggestion from the sheet's heading only; not verified.
- The contributor reports that none of the four alphabets, nor X-1.5.466.1, reads X-1.4.310.1 (delabarra1913); not
  re-tested here.

**Decision by Daniel Bourdeau, 2 Dec 2026 (PR #1139, issue #1137): integrate the PR with this record.**

A related find of the same contributor, to come as a new target by PR (issue #1137 addendum, decision by Daniel
Bourdeau, 2 Dec 2026): **CEHM X-1.2.100.1**, Francisco I. Madero to F. L. de la Barra, 13 Jul 1911, 21 coded words; image
0002 of the same item is the period decipherment, so it is not a catalogue item. The contributor reports a solve from the
ciphertext alone (simple substitution, annealing) made before opening image 0002, 21 of 21 words agreeing with the
period copy (score -4.19 against at most -6.44 for 200 shuffled keys) [contributor's report, not checked here; issue
#1137, 1 Dec 2026]. His sha256 freeze was not entered in the freeze registry (#1023), so it stands as his note on
blindness, not a registered held-out test. Not in `catalogue.json`, `research/leads.json` or the CEHM hits file (searched
2 Dec 2026). Expected as a target folder by PR (transcription, key, decryption, reading, profile with the period copy as
a prior decipherment found after the attempt, method key recovered from ciphertext-only).
