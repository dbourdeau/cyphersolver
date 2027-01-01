# rota1624: "Francesco Rota" to "Monsieur Vatron" in London, The Hague, 8 April 1624 (BSB Clm 10398 n. 106)

Status, 9 Nov 2026: **read in part**. Letter key recovered from this leaf alone (key recovered from ciphertext-only);
the code numbers and five single signs are not read. Catalogue item 2176.

## Document

- Munich, Bayerische Staatsbibliothek, Clm 10398 (Collectio Camerariana vol. 48), n. 106, fol. 233r. MDZ bsb00116447
  scan 469 (from microfilm, 1216 x 1849 px, the largest size the IIIF server gives). The verso (scan 470) is blank.
- One page, 20 lines of letter with cipher on lines 4-20, then the close, date, signature and address in clear.
- Italian. Dated "Haia. 8. Aprile. 1624", signed "Franc.o Rota", addressed "A Monsieur Monsieur Vatron. Londre."
- Halm's catalogue (1874, p. 95) says the leaf was written by Ludwig Camerarius, which would make it a copy. The hand
  was not compared here. It is not the hand of n. 107 (scans 471 and 473), which is signed "Francesco Rota".
- The catalogue entry (vetting of 4 Nov 2026) identifies "Francesco Rota" from Goetz and Gardiner as the cover name of
  the Capuchin P. Alexander of Hales, and suggests Rusdorf for "Vatron" (not verified). Neither was checked again here.

## The system (measured on this leaf)

Clear Italian with three kinds of cipher written into it (counts from `decode.py` on `transcription.txt`):

1. **Two-digit groups for single letters**, written together without separators, and mixed with clear letters inside
   one word: "discorre 32 do" = discorrendo, "peti 92 30 40 n" = petition(e), "91 30 gli 40 22 90" = migliore.
   79 groups. One number per letter as far as seen; 20 and 70 may be second values for n and o.
2. **Numbers with a tick above standing alone** (49', 81', 28', 93', 68', 80', 64', 85', 51', 94'; 64 also once without a tick) and **numbers after a
   prefix letter g, c or m** (g 34, g 37, g 24, g 27, g 57', c 94, c 85', c 34, c 84', m 34'), some with a bar above.
   25 in all (20 counted as code numbers and 5 with a bar). They stand where a name or a noun is needed, so they are
   code words. What the tick means is not established: a ticked 81 stands where "la" fits ("et 81' moglie") and 81 is
   the letter l, so a tick may mark a word cut to its first letter; that is a hypothesis, not a reading.
3. **Single signs standing alone**: q, t, p, p', z, x, r, n, pt, &, and a sign like a reversed 2 (written {~}), plus the
   prefix letters of (2). 40 tokens.

## How the key was recovered

No key and no decipherment exist for this leaf (see Prior art). The earlier attack on issue #254 treated the numbers
as a code and did not beat its shuffled control. The break here came from the clear text:

- "discorre 32 do" has clear letters on both sides of one group: 32 = n.
- "peti 92 30 40 n." before "Del resto": petitione, so 92 30 40 = t i o.
- "91 30 gli 40 22 90" after "cosa": migliore, giving 91 = m, 22 = r, 90 = e; "81' 91 40 gli 90" = moglie.
- "può 21 10 22 90" = fare; "ma a 10 81 92 22 40" = altro (twice); "ne è molto 51 90 81 40 94 70" = geloso;
  "che 30 40 71 10 31 30 10 essortato" = io habia; "non venni 41 40 94 92 30" = costì.

Sixteen letter values follow (`key.tsv`), each used in at least one word that the clear text fixes; 70 of the 79
letter groups decode with them (72 with 20 = n and 70 = o, one use each, plausible only) and every run that is complete
forms an Italian word. The signs q = che (4 uses),
t = non (2), p = per (2), p' = però (1), & = et (6) come from their sentences; z = se (3) is plausible only.

Control: none run with a shuffled key. The check is internal: the same sixteen values make far, fare, altro (twice),
geloso, migliore, moglie, petitione, discorrendo, io habia, costì, bene, ho, mi, un, vi è. Not checked by a second
reader or against an independent copy.

## Reading

`reading.txt` (Italian) and `translation.txt` (English); `decode_raw.txt` is the decoder's line-by-line output.
The clear text and the spelled words give the frame: the writer could not leave before today because the Nuncio gave
him business in Amsterdam; he has pressed g34 hard to do something (x 49'), and g34 admitted that for the greatness
of his house there is nothing better, while the wife laughs at it; someone (g37) might say in London that he exhorted
g34, and g24 can say whether that is true, "Non erubesco Evangelium"; g27 writes that once the writer is in Brussels
he will say whether x can do it, and g27 is very jealous of something (51'); the recipient is to maintain that the
writer did not come to London for g57 c34 (in code, not read) but for something else. Greetings to Father Anderson, the Count and "that
gentleman with the Capuchin beard who eats with you".

Who g34 and the others are is **not read**. The frame fits the Capuchin's mission to Frederick V at The Hague as the
catalogue entry describes it (g34 the Palatine, his wife laughing at the proposal), but no code number is confirmed.

Measured (decode.py): 144 cipher tokens = 79 letter groups + 25 code numbers + 40 single signs. Read: 72 letter groups
and 18 signs = 90 of 144 = 62.5%.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py rota1624` apply `decode.py`'s own tables (letter groups `L`, including the
plausible 20 = n and 70 = o; word signs `S`) to `transcription.txt` and compare the result with `reading.txt`. The
letter is one run (the reading's paragraphs do not follow the leaf's lines) and the clear text is kept only to anchor
the alignment. Ticked and barred numbers, code 64, numbers after a prefix g/c/m, letter groups `L` does not list and the
signs with no value ({x} {n} {r} {pt} {~}, the prefixes) are open codes; in the reading `g[34]`, `[49']` and `{x}` are
holes. Words are counted over the reading.

All 90 valued units (72 letter groups and 18 signs) are the key's output, and 39 of the 41 reading words they fall in
are exact; 54 open-code units are not counted. The two differences had no mark: *etc.* twice where the sign & gives
*et*. Brackets added in `reading.txt`, no letter changed: *et[c].* twice, with a line on the new [x] marks under its
Conventions. The replay now finds every difference marked. The check is weak: the key was recovered from this same leaf
through its clear text, and only 41 words carry a valued cipher token.

## Transcription doubts (issue 2222, 14 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) compared lines L4-L20 of the leaf (the letter's own lines, Ricevo = L1) with `transcription.txt`: 143 cipher positions (104 two-digit groups and 39 signs, recounted here, the same count) agree, with three shapes he reads as possible alternatives on scan 469. A second look here could not settle them at the 1216 px size of the scan; they are doubts, not changes, and `transcription.txt`, `key.tsv`, `reading.txt` and the counts stay as they are.

- L16, the mark on 51 near the line end (`51'` in the transcription): a bar above (51^) rather than a tick. The count of 25 code numbers and 144 tokens does not change. A third AI reader (31 Dec 2026) and a look in the review of 1 Jan 2027 also see a bar, like the one on 34^ of L19; `51^` is the likelier copy.
- L19, the sign before 34^ (`{c}`): perhaps e? rather than c, and the second `{c}` of the line (before 84') perhaps e too. A third AI reader and the look of 1 Jan 2027 also see e in both places.
- L9, the three strokes before 34' (`{m}`): m or "in".
- 70 = o stays tentative, as in the key.

Effect on the prefix point: the example of 34 after c on L19 and after m on L9 is weaker, since both prefix letters are in doubt. The prefix c still stands before 94, 85' and 84'. The values of the sixteen letters are unaffected.

## Remaining gaps

- 25 code numbers (ticked numbers standing alone 49', 81', 28', 93', 68', 80', 64', 85', 51', 94', the bare 64, and the numbers after g, c, m: g 34, g 37, g 24, g 27, g 57, c 94, c 85, c 34, c 84, m 34) - blocker: no-key-material; no key or decipherment for this code is known, the neighbouring leaves are in clear, and each code occurs once or twice on a single page (the number 34 four times, after g, c and m)
- 7 unticked numbers inside letter runs (72, 86, 87, 16, 24, 25, 11) - blocker: too-short; each occurs once and no word is fixed around it ("[86][72]ifo", "[16]al[24]", "[25]ara l")
- single signs x (5 uses), r (2), n, m, pt and the reversed-2 sign - blocker: too-short; x is either a person or "si", the page does not decide
- values 20 (n?) and 70 (o?) - blocker: too-short; one use each ("so[20]", "gelos[70]")
- Goetz's "Chiffr. Or./Abschr." reports of Hyacinth and Alexander, Munich St.A. K. schw. 442/19, may be in the same code - blocker: needs-physical-access; not online

## Escalation

- [x] siblings: scans 465-490 opened (n. 105, 107-112), 10 Nov 2026: all in clear, no cipher and no key. n. 107 is Rota to Camerarius, Brussels 29 April (scans 471, 473); n. 108 is Giacinto's letter of 22/23 April (475-479); n. 110 (483) is an extract of a letter of Rota's, written on Hyacinth's order, on German affairs and the Saxon declaration, so later than n. 106 and not a parallel of it; n. 111 (485) is Fra Jacinto's letter in Spanish, Brussels 2 July. Halm's catalogue was searched as text (MDZ search service, bsb11184610): 'Chiffern' marks 13 pages and 'chiffrirt' one, and n. 106 is the only piece of the Rota correspondence marked as cipher; the others are other systems (Anhalt, the Solms letters, Sultan Osman, Ragoczi, Pawel, Fegraeus); 'cifra', 'cifris', 'Zahlen', 'Ziffer' and other spellings gave nothing. So no second leaf in this code is known in the Camerarius volumes, going by Halm's wording only
- [x] clear-pages: the verso (scan 470) is blank; no decipherment on or beside the leaf
- [x] known-keys: camerarius1621 key.tsv does not fit (issue #254: German one-part code with groups to 3200; 3 of 104 groups have a value there)
- [x] print: vetting of 4 Nov 2026 searched Rusdorf's Mémoires (1789), Goetz, Briefe und Akten N.F. II/1, Khevenhüller, Söltl, Gardiner, Krüner: the mission is described, this letter and Vatron are not; Schubert (1955) not online, not seen
- [x] key-rebuild: letter key rebuilt here from the clear context, 16 values; the code numbers have no alphabetical order to bracket (too few, 1-3 uses)
- [x] retry: every group decoded again with the 16 values (decode.py); 7 letter-run numbers and all code numbers stay open

## Context from the clear siblings (10 Nov 2026): proposals, not readings

The clear letters give the persons and the business, but no parallel text for n. 106. These are proposals for the code numbers, each from the context only and not counted in the 62.5%:

- g 27 and g 27' = Father Hyacinth (grade M). The sentence before names him by his motto 'Non erubesco Evangelium', which Halm says Camerarius added to the signature of n. 108, and he is the one who writes from Brussels (n. 108 is dated Brussels).
- g 34 = the Elector Palatine or his house (grade M). n. 107 and n. 108 are about the Palatine, 'la sua Ser.ma moglie' and 'la casa Palatina'; the sentence 'per grandezza della sua casa non vi è cosa migliore ... et la moglie ne ride' fits them. The number 34 also stands after m and c (m 34', c 34), so the prefix letter is not a class mark that fixes the meaning (weaker since 14 Dec 2026: the sign before 34^ on L19 and the m before 34' on L9 are both in doubt, see Transcription doubts; c 94, c 85' and c 84' remain).
- The Nuncio (Monsignor Nuncio, Bagni) and 'Mons. di Tillier' are written in clear in n. 106; n. 107 names a 'sig. Plessen' in clear. None of them is among the code numbers.
- g 24, g 37, g 57, the ticked numbers and all the signs: no proposal; n. 107 and n. 108 name no one who fits.

Nothing here was tested against a second passage, so none of it moves a token to 'read'.

## Prior art (contamination)

No reading existed when the work was done (9 Nov 2026). Catalogue 2176 vetting, 4 Nov 2026: no DECODE record, nothing
in Tomokiyo or Lasry, not printed in Rusdorf, Goetz or the other editions searched. Issue #254 (Brice Dudout): not the
camerarius1621 system; a fresh attack did not beat its shuffled-key control. Lead found by WAINUT (PR #242).

## Files

- `transcription.txt`: line-by-line, one AI transcription from the scan and 4x crops; digits 4 and 7 told apart by
  form (the 4 is crossed, the 7 is an open angle). No second pass by another reader.
- `key.tsv`, `decode.py`, `decode_raw.txt`, `reading.txt`, `translation.txt`.
- `img/`: scans and crops (git-ignored).

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review scan 469 was looked at, not blind: the remarks on L16 and L19 look right, see the doubts above; the scripts gave the figures below.)

Performed a true-blind independent verification (kubafracek, with Google Gemini in Antigravity) against BSB MDZ IIIF scan 469 of Clm 10398 n. 106, fol. 233r (`bsb00116447_00469.jpg`, `1216 x 1849` px, `287,368` bytes, SHA-256 `e11e38922a46438aa653e841b4f196ff2be7b2605b08d0a4bf044c3b4741a283`), using 3x full-line strips and 5x zoomed crops of disputed shapes.

- **Blind transcription freeze & collation:** Transcribed all 17 cipher lines (letter lines L4–L20) before opening `transcription.txt`, `key.tsv`, `decode.py`, or `reading.txt` (`blind_transcription.txt` SHA-256 `7f8564a11c193255f0209326224b516092fb3735befb734e7145e11a331e9bc6`). Comparison confirmed **103/104 exact two-digit groups (99.0%)**, with the single discrepancy at L9 (`ch 87`, flagged blindly as `84?` before inspection showed an open top hook leaning `7` over crossed `4`, though slightly ambiguous at `1216` px). No change to transcription, key, reading, or counts.
- **Independent adjudication of disputed shapes (5x zooms):**
  - **L16 `51^` (written `51'` in `transcription.txt`):** **Confirmed as a wide horizontal overbar (`51^`), not a slanted tick**, matching `34^` (L5, L13, L19) and independently corroborating issue #2222.
  - **L17 `70` (in *geloso*):** The first digit has a clean, sharp, uncrossed hook matching `7` (e.g. `71`), **not** a badly formed crossed `4` (cf. `key.tsv`). Whether `70` is a distinct homophone for `o` or a writer's slip for `40`, the ink itself reads `70`.
  - **L19 `{c} 34^` and `{c} 84'`:** Both prefix letters show a small closed upper eye/loop resembling `e` (unlike the open `c` in `poco` beside `84'`), corroborating issue #2222's `e?` doubt.
  - **L9 `{m} 34'`:** Three compact minims without a visible dot (`m` or `in`); `34'` has a clear slanted tick.
  - **L11 `{pt}`:** Clearly two separate glyphs `p` and crossed `t`.
- **Script & statistical replay (`python -B`):**
  - `decode.py`: `{'letters': 79, 'letters_read': 72, 'ticked': 20, 'bar': 5, 'signs': 40, 'signs_read': 18}` (90/144 = 62.5%).
  - `docs/_replay.py rota1624 --check`: `39/41` words (`95.1%`, `2` marked `et[c]`), `90/90` valued units (`100.0%`), `54` open-code units (`reproduces (every difference marked)`).
  - `docs/_validate.py rota1624` reproduced **`verdict: too short`** verbatim: `72` read tokens (`7` unread), `18` types (`4.0` tokens/type, `55` letters, model `it-cinquecento`), reading `-2.450` (polyphony `0.0`).
