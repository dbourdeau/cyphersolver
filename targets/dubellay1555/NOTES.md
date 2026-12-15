# Jean, cardinal Du Bellay → The Constable, 1555, BnF Français 3142 — Du Bellay, ff60–61

Status: no write-up of our own (result by George Lasry, presented on docs/dubellay1555.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3142 — Du Bellay, ff60–61): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 3/3 pages transcribed in part; 3/3 pages deciphered in part
- Ciphertext-only: No
- Sender: Jean, cardinal Du Bellay
- Recipient: The Constable
- Date: 1555
- Key: 17 letter signs
- Ciphertext: 193 elements transcribed, 109 identified; remaining ciphertext not fully transcribed
- Contents: Memorandum to the Constable, including discussion of a promotion; a historical decipherment survives at ff62r–v.
- Method category (our classification): read from existing decipherment; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3142 — Du Bellay, ff60–61
Contents: Memorandum to the Constable, including discussion of a promotion; a historical decipherment
survives at ff62r–v.
3/3 pages transcribed in part; 3/3 pages deciphered in part
Ciphertext-only: No
Sender: Jean, cardinal Du Bellay
Recipient: The Constable
Year: 1555
Key: 17 letter signs
Ciphertext: 193 elements transcribed, 109 identified; remaining ciphertext not fully transcribed
Plaintext in another folio of the same volume: Historical decipherment of the ff60–61 memorandum
at ff62r–v. ·
Excerpt and Translation
Excerpt
f60v, three consecutive cipher rows (legacy A2–A4)
toutes leurs espiez soubz couleur de [?] des Lutheriens et le
Translation
all their spies, under the guise of [?], of the Lutherans, and the
```

## Links

- No link in the report.

## Images

- `lasry_p105_2.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p105_1.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: none (no Gallica link; fr. 3142 ark not resolvable offline)
- Folio matches the report: unclear; cipher present: yes
- What we checked: his f60v crop, row 1: ψ π a ψ — + = t o u t e s ("toutes") with his table, then signs consistent with "leurs espiez"; only ~6-10 signs readable at crop resolution
- Verdict: **partly confirmed** (method read from existing decipherment, extent partial). The check is a sample, not a re-solution.
- Notes: Historical decipherment of the memorandum at ff62r-v (same volume), so reading rests on it; only 109/193 transcribed elements identified, ciphertext not fully transcribed. Date 1555 unverified.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/43_francais-3142-du-bellay-ff6061.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/`. The page shows it at the top.
Measured: whole text 0.869 (v10_relabel.measure); deciphered passages alone 0.784. His report: 3/3 pages transcribed in part, 3/3 deciphered in part. Outcome: read in part. He translates only the excerpt (`lasry/report/translation_excerpt.md`); no full translation.

## Contemporary decipherment and full reading (Brice Dudout, 29 Nov 2026)

Brice Dudout, with Claude Opus 5.5. The memorandum is mostly in clear, with nine short cipher passages. Folio 62r–v
(Gallica btv1b9060320r, views 65–66) is a 16th-century plain copy of the **whole** memorandum, clear and cipher parts
together, so every cipher passage has its plaintext. Files in `dudout/`:

- `decipherment-62rv.md`: transcription of ff. 62r–v.
- `reading.md`: full reading of ff. 60r–61r (clear parts read on the images, cipher parts from 62r–v), with a list of
  the probable and unresolved words and the clear-text corrections.
- `alignment.md`: the nine cipher passages aligned on 62r–v, word by word and letter by letter where the signs are legible.
  No conflict.
- `key.md`: key in two layers. Lasry's 17 letter signs are all confirmed; f, g, m, q, x added (inferred, one passage each).

Most of the `[?]` in the current reading are clear text left unread, not cipher. Two clear-text corrections:
« le **decanat** appartenoyt aux **presentz** » (not « le dernier … aux presbitres »), and « **Je croy que** le cardinal de
Carpy » (not « car le cardinal »). The gap blocker « no-key-material » did not hold: the key material is f. 62r–v.

Count (dudout/reading.md, 29 Nov 2026), after blind plate 142: 324 words, 310 sure, 7 probable, 7 unresolved: 0.957
sure, 0.978 sure + probable (before the plate: 309 sure, 7 probable, 8 unresolved, 0.954 / 0.975).
The content is a contemporary decipherment (existing), so it is credited to the period decipherer; our part is the
transcription, the alignment and the reading of the clear parts.

Lecture lettre par lettre, Brice Dudout, planche 142 (dubellay1555-lettres-2911): five letters of the clear hands,
one red-framed letter per question, options drawn from an alphabet of the same hand, neighbours blurred, no whole word
shown, selection rule hashed before the thumbnails and the answers; hidden controls 3/3 (an earlier plate, 127, had
1/3 and counted nothing). Results: the 60v initial of « Pirart » is a p, so the name is sure; the 62r letter after
« ad » is a j, so 62r reads « adjousté » (added) and the 60v word, another hand, goes from unresolved to probable;
62r « Tirad » begins with a t (the copyist's spelling); the word after « on se » begins with M only and stays
unresolved; the 62v initial of « peyne » is an I/J with a low loop, not a p, so « peyne » stays probable and the 62v
word is to be looked at again. The class stays read in part: a letter check does not change a
class.

## Remaining gaps

- ff60-61: 84 of 193 transcribed elements unidentified, the rest of the cipher not transcribed in his report - blocker: no-key-material; his key has 17 letter signs; the historical decipherment at ff62r-v is the plaintext he read it from.
- ff60-61r (our reading, 29 Nov 2026): 7 of 324 words unresolved in the clear hands (a null-like 'vingt', 'cinquante quatorze deux' at the end, a proper name, 'sta', 'mose') and 7 probable - blocker: illegible; all cipher passages have their plaintext in ff. 62r-v (dudout/reading.md).

## Escalation

- [x] siblings: neighbouring items of the volume belong to Lasry's BnF survey; his report uses what he found
- [x] clear-pages: the plaintext he names in his report (interlinear, margin or same-volume decipherment) is the material the key came from
- [x] known-keys: Lasry's reconstructed key is the key used; shown on the page
- [x] print: only the editions his report cites; none closes the unread groups (24 Oct 2026)
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them
