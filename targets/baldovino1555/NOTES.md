# Baldovino del Monte to Cosimo I, Rome, 14 March 1555 (catalogue 2345): figure cipher with a two-layer nomenclator, deciphered with the key of his earlier deciphered letters

Status: read (133 of 138 cipher words read, 96.3%; the five signs the contributor relabelled after decoding were confirmed on 25 Dec 2026 by a second human reader who had not seen the reading; holes: two codes with no witness, one word at the gutter, two writer's slips, each blocked from outside. Round 33, 10 Dec 2026: 128 of 138, read in part)

Archivio di Stato di Firenze (ASF), *Mediceo del Principato* 443, cc. 678r-679v (ASF PAD images 602630-602633, 2000 x
2829 px, `mdp_carteggio_universale/443/1362_C_678_R.ptif` to `1365_C_679_V.ptif`). Baldovino Ciocchi del Monte, brother of
Pope Julius III, to Duke Cosimo I de' Medici, Rome, 14 March 1555, nine days before the Pope's death (23 March 1555). c. 678r-v
clear; c. 678v last line and c. 679r lines 1-6 cipher (block 1), the clear close and date, then a postscript of 10 cipher lines
(block 2), signed "S.re Bal. de monte"; c. 679v address. No decipherment is written on or with the letter (catalogue vetting
of 6 Nov 2026). Catalogue 2345, class A.

**Contributed by Viktor Kvant (ORCID 0009-0005-3886-6007, Tydverk; GitHub: Precatio), PR #1690 and issue #1691, 10 Dec 2026**,
with AI agents. Files as sent: `README.md`, `key.tsv`, `words_c678v_c679r.tsv` (one row per cipher word: groups, key output,
reading, source, status), `decryption.txt` (key output, marked reading, his diplomatic transcription of the whole letter and an
English translation), `blind_pass1_reader_a.txt` and `_b.txt`, `relabel_checks.md`, `verify_replay.py`, `verification/`
(two `tools/holdout` runs with RFC 3161 tokens). Made here (round 33): `transcription.txt` (the groups of his word table, one
manuscript line per row), `decryption_key_output.txt` (key applied group by group, unedited), `reading.txt` (the letter with
the clear text in ⟨⟩ and the holes marked by our rule), `translation.txt` (his translation adjusted to the reading), `replay.py`.

## The key and where it comes from

A run-on figure cipher: two-digit letters (01 c, 02/04 a, 03 d, 08 b, 25 l, 27 z, 29 p, 33 f, 35 m, 39 r, 43 g, 45 n, 49 s,
59 t; vowels 13/3 e, 15/5 i, 17/7 u, 19/9 o, the one-digit forms used from January 1555), a few syllables and words (4 qua,
37 et, 47 con, 98 per), a tall 6/b sign as null between groups, and a nomenclator in two layers: undotted codes for names and
titles (14 papa, 24 imperatore, 34 re ...) and codes with a dot over the first digit for common words and cities (12. quello,
22. che, 24. non, 32. siena, 42. sanesi ...). `key.tsv` has 49 entries, each with its witness in two earlier letters of
Baldovino to Cosimo that carry a decipherment of the time: Mediceo 436 cc. 849r-850r (21 Dec 1554) with its decipherment at
c. 851r, and Mediceo 443 c. 78r-v (6 Jan 1555) with c. 79r. No value is taken from catalogue 2345; the two undotted codes 42
and 72 that occur in it and in neither sibling are left without a value.

Outcome method: **key recovered from external plaintext** (the key was rebuilt by the contributor from the decipherments of
the time of two other letters, then applied to this one, which has none).

## Checked here (round 33, 10 Dec 2026)

- **Replay.** `verify_replay.py`: 138 words, 759 tokens, 0 mismatches against `key.tsv`. `docs/_replay.py` (our adapter
  `replay.py` over `transcription.txt` and `reading.txt`): reproduces, every difference marked (word codes in another
  inflection, questo/queste, tanto/tanta, quello/quelli, declared as polyphony).
- **Held-out tests** (`python tools/holdout/check.py baldovino1555`: 2 results, valid; order shown by RFC 3161 tokens,
  manifests stamped 10 Dec 2026 07:52 UTC, results committed after; TSA chain not verified here):
  H1, key from 436 and 443 c. 78r, scored on c. 78v against its decipherment c. 79r: char 0.7538, best of 200 controls 0.1971
  (bar 0.70), validated. H2, key from 436 and 443 c. 78r-v (`key_v2.tsv`), scored on the bare blind transcription of 2345:
  lexicon share 0.6317, best control 0.2563 (bar 0.5063), validated. The final `key.tsv` equals `key_v2.tsv` except that it
  splits dotted 42. (sanesi) from undotted 42 and drops four undotted forms (12, 22, 32, 54) that the dotted layer replaces: it
  only removes values after the test, it adds none.
- **Image.** cc. 678v and 679r fetched from ASF PAD (DeepZoom tiles, 2000 px, the largest the viewer serves). Line 1 of
  block 1 (`03 5 b 01 b 04 7 b 02 39 45 3 12. 29 9 01 9 22. 49 5 29 7 b 9 ...`, *di cauarne quello poco che si puo*) and line
  P01 of the postscript (`5 45 b 59 3 45 b 03 9 b 03 9 b 08 9 45 5 ...`, *intendo do bonisimo loco*) agree with the
  transcription, including the writer's *do* for *da*. The clear text of c. 678v was read against his transcription for
  its first lines and agrees. Each of the eight digit or dot relabels of `relabel_checks.md` was then looked at, enlarged,
  with no overlay: two are confirmed (the 2 of 29 in *poco*, which blind reader B also has; 04 39 in *star*, where a small
  0 stands between 9 and 4); one is the gutter (*cercato*, counted as a hole by him too); five are not settled by the
  scan and are counted as holes: 37 for 57 (*et*, c. 678v l. 20, the image reads 57 as well as 37), 13 for 03 at the end
  of *solamente* (c. 679r l. 1), 59 for 19 (*ostination*, l. 3, the sign is a narrow stroke with a hook), and 22. for 12.
  twice (*che*, l. 3 and P01: both blind readers read 12, and the image shows a first digit like 1). In each the sense
  needs the relabelled value; the sign may be the writer's slip or a 2/5 form of this hand, which a sharper photograph
  of the original could settle. The 16 regroupings change no digit and need no image check.
- **Two blind readers.** 99.55% agreement on 1,116 glyphs by his record (5 single-character differences); not re-measured.
- **Recount by the read bar** (supplied or corrected letters and unsettled signs are holes): 138 cipher words; holes the
  codes 42 and 72 (no witness), *cerca[to]* (the last groups run into the gutter; he counts it as a hole too), *d[a]*
  (written 03 9, *do*), *d[e]l* (written 03 25, *dl*; he counts it as read) and the five words on unsettled relabels (*et*,
  *solamente*, *ostination*, *che* twice). **128 of 138 read, 92.8%** (block 1: 53 of 60; block 2: 75 of 78), under the 95%
  bar: read in part. His own figure, 134 of 138, counts *dl* and the relabelled words as read. Every open piece is blocked
  from outside (codes with no key material; signs the only scan does not settle), so the target is finished as read in part.
  *(Count and class of 10 Dec; since 25 Dec 133 of 138, see Second look.)*
- **Prior art.** Catalogue vetting of 6 Nov 2026 (known.py and DECODE, Cryptiana, Lasry's GL.htm, Desjardins III, the ASF
  inventory, web searches): no key or decipherment of this letter; the ASF key attributed to Baldovino (Cifrari II serie)
  is not online and, per the inventory, does not fit 443 c. 78. No reading existed before this one (first break).

## Reading

Block 1: Ascanio della Corgna, who has spoken with the French ambassadors, thinks that their show of preparations only
aims to make the Sienese hold out to the last hour, so that the [42] stays tied down in Tuscany and does not go to help
Piedmont. Block 2 (postscript): letters from Montalcino say that the [72] distrusts *mastro Ambrosio*, to whom he had told the
preparations for the defence of Siena and a plot (*un tratato*) he had in Piombino; since Ambrosio came back from Florence the
garrison of Piombino has been increased. The contributor suggests the Marquis of Marignano or the army for [42], Piero Strozzi
for [72]; the text does not give them.

## Remaining gaps

- code 42 undotted (block 1, l. 4, *l' [42]*) - blocker: no-key-material; occurs once, in neither deciphered sibling; the ASF key (Cifrari II serie) is not online
- code 72 undotted (postscript, l. 2, *l' [72]*) - blocker: no-key-material; occurs once, in neither sibling
- *cerca[to]* (c. 678v l. 20): the last groups run into the binding - blocker: illegible; the gutter on the PAD scan; the original could settle it
- *d[a]* written *do* and *d[e]l* written *dl* - blocker: illegible; the writer's own slip and abbreviation, read as written

## Escalation

- [x] siblings: Mediceo 436 cc. 849-851 and 443 cc. 78-79, both deciphered at the time, are the key source; c. 677 and c. 680 are unrelated (vetting)
- [x] clear-pages: no decipherment on or beside cc. 678-679 (vetting, neighbouring carte checked)
- [x] known-keys: the key of the two deciphered siblings applied; the ASF Cifrari key is not online
- [x] print: Desjardins III, the ASF inventory, Cryptiana, GL.htm (vetting): nothing for this letter
- [n/a] key-rebuild: 42 and 72 occur once each and in no sibling; context alone would fill them, which our rule does not count
- [x] retry: every word replayed with the key and every relabel looked at on the image (round 33): two confirmed, five left as holes, these five confirmed on 25 Dec by a second human reader

## Transcription doubts

- 29 (c. 679r l. 1, *poco*) - read: 29; checked: image, decode, transcription; blind reader A missed the 2, reader B and the image have it
- 03 9 (c. 679r P01, *da*) - read: 03 9 = do; checked: image, decode, transcription; the writer wrote do; counted as a hole
- 04 39 (c. 679r l. 5, *star*) - read: 04 39; checked: image, decode, transcription; a small 0 between 9 and 4 (reader A had b 4 39)
- 37 (c. 678v l. 20, *et*) - read: 37; checked: image, decode, transcription; both readers 57; one person and two blind AI passes (same model) read 37 on 22 Dec, and a second human reader on 25 Dec; settled
- 13 (c. 679r l. 1, end of *solamente*) - read: 13; checked: image, decode, transcription; both readers 03; one person and two blind AI passes (same model) read 13 on 22 Dec, and a second human reader on 25 Dec; settled
- 59 (c. 679r l. 3, *ostination*) - read: 59; checked: image, decode, transcription; both readers 19; weakest of the five, see the sheet fault in Second look; one person and two blind AI passes (same model) read 59 on 22 Dec, and a second human reader on 25 Dec; settled
- 22. (c. 679r l. 3, *che*) - read: 22.; checked: image, decode, transcription; both readers 12.; one person and two blind AI passes (same model) read 22. on 22 Dec, and a second human reader on 25 Dec; settled
- 22. (c. 679r P01, *che*) - read: 22.; checked: image, decode, transcription; both readers 12.; one person and two blind AI passes (same model) read 22. on 22 Dec, and a second human reader on 25 Dec; settled
- 59 9 (c. 678v l. 20, *cercato*) - read: unsettled at the gutter; checked: image, decode; hole

## Second look at the five signs (22 and 25 Dec 2026)

The five values are Viktor Kvant's own (their relabels of PR #1690); round 33 counted the words as holes. They were put
again to readers on forced-choice sheets whose rules were hashed before any answer. A second human reader answered on 25 Dec.

| sign | place | value needed (Kvant) | the two transcription readers had | person, 22 Dec | AI pass 1 | AI pass 2 | second human reader, 25 Dec |
|---|---|---|---|---|---|---|---|
| ET | c. 678v l. 20, word 7 `b 37`, first digit | 3 | 5 | 3 | 3 | 3 | 3 |
| SOLA | c. 679r l. 1, word 19 `b 59 13`, first digit of the last code | 1 | 0 | 1 (answered "1 then 3") | 1 | 1 | 1 |
| OSTI | c. 679r l. 3, word 30, first digit of the first `59` | 5 | 1 | 5 | 5 | 5 | 5 |
| CHE1 | c. 679r l. 3, word 35 `b 22.`, first digit | 2 | 1 | 2 | 2 | 2 | 2 |
| CHE2 | c. 679r, postscript P01, word 67 `b 22.`, first digit | 2 | 1 | 2 | 2 | 2 | 2 |

- **The person of 22 Dec:** B. Dudout (GitHub bdudout), one reading; 4 of 4 controls right; remarked a dot above on CHE1 and CHE2.
  The hashed rule of that sheet classes this reader as not independent and asks for a second human reader before the
  95% bar is claimed; the question "had you seen the expected reading?" was left blank.
- **The AI passes:** two Claude Opus 5.6 agents, each new to the sheets and to the expected values, one pass each;
  7 of 7 controls right for both. They are the same model, so not independent of each other, and they are not the second
  human reader. They chose among shapes offered; the two transcription readers of 10 December had no list of shapes and
  read the other value on all five. The cause of that difference is not established.
- **A fault in the person's sheet:** the frame for OSTI covered the small hook and the edge of the 9, not the thin stroke
  (x 657-668). The person saw the whole crop, but the question pointed at the frame, so their 5 there is weaker. The
  frame for the AI passes covered stroke and hook (x 657-679, y 961-997 on the 2000 x 2829 scan of c. 679r).
- **The second human reader (25 Dec):** a different person from Brice, who had not seen the reading (initials kept on file).
  The question "have you seen the expected reading?" was answered no. One sheet, one pass: the
  five signs and 7 controls of known value (0, 1, 2, 3, 5, a dotted 1, a dotted 2), mixed and not marked as such, each with the
  same six shapes to choose from (0, 1, 2, 3, 5, 7), "none of these" and "cannot tell". **7 of 7 controls right, 5 of 5 signs
  with Kvant's values.** The frame for OSTI was the corrected one. The rule (sha256 `dc71b974...`) was hashed before any answer:
  a sign is confirmed only if every valid reader chooses its value. One sheet has been returned so far; a later valid sheet
  with another value would take that word back to a hole.
- **Count:** 128 + 5 = **133 of 138 (96.3%)**, block 1: 57 of 60, block 2: 76 of 78; the holes are the codes 42 and 72,
  *cerca[to]*, *d[a]* and *d[e]l*. This is the condition set in the maintainer review of PR #3624. The answer of 22 Dec and
  the AI passes are not part of the count.
- **What still speaks against:** the two transcription readers of 10 December, with no list of shapes, had the other value on
  all five; the cause is not established. A sharper photograph of the original would be a further check.
- Fewer than 8 target signs, so no `sign_check` record. No image is filed here.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two blind readers), the key from the two deciphered siblings, the
held-out tests, the word table, the reading and translation. The decipherments of the time in Mediceo 436 c. 851 and 443
c. 79 are the plaintext the key rests on.
