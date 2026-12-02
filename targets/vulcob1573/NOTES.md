# Charles IX → Jean de Vulcob, 7 March 1573, BnF Français 3318

Status: no write-up of our own (result by George Lasry, presented on docs/vulcob1573.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3318): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: Transcribed; Deciphered
- Ciphertext-only: No
- Sender: Charles IX
- Recipient: Jean de Vulcob
- Date: 7 March 1573
- Key: 43 identified symbols, 39 letter signs, 4 in nomenclature
- Ciphertext: 754 elements, 746 identified; 4 groups with unresolved boundaries and 19 null-marked groups
- Contents: Instructions about the Polish royal election discuss Anjou, Archduke Ernest, rival candidates and reports from the Duke of Lorraine’s court.
- Method category (our classification): key recovered based on adjacent plaintext; extent: complete

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3318
Contents: Instructions about the Polish royal election discuss Anjou, Archduke Ernest, rival candidates and
reports from the Duke of Lorraine’s court.
Transcribed; Deciphered
Ciphertext-only: No
Sender: Charles IX
Recipient: Jean de Vulcob
Year: 7 March 1573
Key: 43 identified symbols, 39 letter signs, 4 in nomenclature
Ciphertext: 754 elements, 746 identified; 4 groups with unresolved boundaries and 19 null-marked groups
not included in these counts
Interlinear plaintext: Interlinear plaintext on the same page, f32r. ·
Key elsewhere: Comparison key in a different volume: Colbert 398; 14 shared letter forms.
Gallica Gallica source

Excerpt and Translation
Excerpt
f32r, complete cipher lines 13–15
…election l'archiduc Erneste, sont semblables a ceu? que le sieur de Tanneberg a tenuz a la
court de mon frere le duc de Lorraine sur ce fait et pourroit bien estre ?
Translation
…election, Archduke Ernest, resemble what the sieur de Tanneberg has said on this matter at the court of my
brother, the Duke of Lorraine, and it could well be ?.
```

## Links

- Related cipher: Ancel's letters of Oct-Dec 1577 in Colbert 398, in Tomokiyo's Vulcob-Ancel cipher (1575-1584), contributed by Harumi-Matsuba (issue #53), have their own folder and page: [`targets/ancel1577/`](../ancel1577/NOTES.md), `ancel1577.html`. Whether the 1573 cipher is the same was not established.

- <https://gallica.bnf.fr/ark:/12148/btv1b9060207j/f33.item>

## Images

- `lasry_p065_2.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p065_1.png, p066_3.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b9060207j/f33.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f32r "Monsr de Vulcob", cipher block with contemporary interlinear; the interlinear over the excerpt lines reads "election larchiduc ernestes ont semblables a ceux que ...", matching his "election l archiduc Erneste, sont semblables a ceu? que"; symbols not re-decoded independently
- Verdict: **confirmed** (method key recovered based on adjacent plaintext, extent complete). The check is a sample, not a re-solution.
- Notes: Interlinear decipherment on the same page covers the cipher, so this largely restates an existing decipherment. Dorsal on facing page "du Roy ... May" docket.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/23_francais-3318.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the
full Readable text by folio). The page now shows it at the top. Measured: whole text 0.957 (v10_relabel.measure),
deciphered passages 0.974. His status: Transcribed; Deciphered. Outcome: read. He translates the excerpt only
(`lasry/report/translation_excerpt.md`).

## Read share over cipher words only (16 Nov 2026)

README Conventions now count the read share over the words written in cipher. Lasry's Readable text (`lasry/report/readable.md`) marks the deciphered passages in bold and leaves the letter's clear text in plain type, so the bold words are the cipher words and the entry declares `cipher_markup: **`. Counted by hand over the bold text, with `v10_relabel.py` (dry run) as a cross-check of the holes: **181 cipher words (177 bold words plus the 4 bare `[?]` marks), 13 holes** (the four bare `[?]` marks after "longueur", "qui", "ont" and "estre", pro[?]z, and the words with bracketed or doubtful letters parei[l], l[e?], uou[d?], q[u]alite, Emp[ereur], ceu[x], escriue[z], sui[s]); each hole is one word, the bare marks being of unknown extent. Share 168/181 = **0.928**, under 0.95. (The tool's 189 is a count of letter-run tokens, which splits the nine bracketed words into pieces and each elision such as d'auoir in two, and gives 1 - 13/(189 + 13) = 0.936; the word count by the README rules is the one kept.): **read -> read in part**. Before: 0.957 over the whole text (clear included, not the measure) and 0.974 over the deciphered passages with only the 5 unread groups counted (the bracketed letters were not counted). Emp[ereur] is counted as a hole because the files do not show whether it expands a written abbreviation. The result is George Lasry's; nothing was re-deciphered here, and the class change rests on his own marks.

## Letter-by-letter reading of the interlinear by a person (29 Nov 2026)

Mention: « lecture lettre par lettre de l'interligne d'époque, Brice Dudout, planche 140 vulcob1573-lettres-2911 ; résultat de George Lasry ».

The reading, the key and the transcription stay George Lasry's. What was added: six of his thirteen holes filled from the
contemporary interlinear decipherment written letter by letter above the cipher of f. 32r (Gallica btv1b9060207j view 33,
"Source gallica.bnf.fr / BnF"; no image committed).

- **Method.** A blind shape plate (plate 140, vulcob1573-lettres-2911), one question per screen: one letter of the
  interlinear framed in red, its neighbours blurred; the options are forms of letters taken elsewhere in the same hand
  (2 or 3 examples each, look-alikes included), with no letter or value written, plus "another shape", "cannot tell",
  "illegible", "not a sign" and a free remark. Lower case and capitals offered apart. The rule (targets, options,
  controls, integration criteria) was written and hashed before the vignettes and before any answer
  (REGLE-SELECTION.md sha256 090193036b79cf3806c2dedc20b1b33bab543c645946820e7718ccebf7d74493). The plate was built by
  Claude Opus 5.5 agents; the answers are Brice Dudout's own.
- **Controls.** Three hidden control letters (n of "election", y of "pays", t of "ceste"): 3/3. Below 3/3 nothing would
  have been taken.
- **Criteria.** A letter counts only if, with Lasry's other letters, it gives one coherent sixteenth-century French
  word; a hole counts only if every letter put to the plate is validated; a remark may withdraw a letter, never add one.
- **Taken (6 holes).** "qui [?] ordinairement" -> **est** (e, long-s-final, t); "l[e?] noblesse" -> **le**;
  "pro[?]z" -> **propoz** (p, o); "Emp[ereur]" -> **Emp^r**, the interlinear's own abbreviation with r superscript, so a
  written abbreviation and no longer a hole; "escriue[z]" -> **escriuez**; "sui[s]" -> **suis**.
- **Not taken (4 holes on the plate).** "quil" (third letter answered as another shape), "pareilz" (long s answered
  after i), "uou[d]a" (another shape), "q[u]alite" (the a form). Three holes were not put to the plate (above).
- **Count.** 168/181 = 0.928 -> **174/181 = 0.961**, over the README read bar (0.95): read in part -> **read**.
- **Files.** `reading.md` is Lasry's Readable text with the six words filled and a header listing them (no mark in the text, which docs/_check_reading.py would count as holes);
  `lasry/report/readable.md` is unchanged. profile.json: `outcome.texts[0]` points at `reading.md`, `reading_review`
  grade B by Brice Dudout (replacing the model's review of 24 Oct 2026), `human_check`, a verification credit.

## Remaining gaps

Seven holes left after the plate of 29 Nov 2026 (174 of 181 cipher words read, 0.961):

- the bare `[?]` after "la longueur" (interlinear "quil"?) - blocker: illegible; on plate 140, q, u and l confirmed, the third letter answered as another shape (remark: u), so the word is not validated
- parei[l] (interlinear "pareilz"?) - blocker: illegible; on plate 140 the final z (s in ʒ form) is confirmed, the letter after i answered as a long s with a bar, which gives no word
- uou[d?]a (uoudra) - blocker: illegible; on plate 140 the letter after "uou" was answered "another shape" (a dark ascender: the d or a stroke of the cipher below)
- q[u]alite - blocker: illegible; on plate 140 the letter after q was answered as the a form, which gives no word
- the bare `[?]` after "qui uous ont" (interlinear "esté t" + "enuz"?) - blocker: too-short; left out of plate 140, a looped sign lying on its side with no reference form in the interlinear hand
- ceu[x] - blocker: too-short; left out of plate 140, no other x in the interlinear hand to offer as an option
- the bare `[?]` after "pourroit bien estre" - blocker: illegible; at the fold, pale interlinear (e and a superscript letter?), no hypothesis, left out of plate 140

## Escalation

- [n/a] siblings: not worked here; the result is Lasry's and the project did not re-decipher it
- [n/a] clear-pages: the letter's own clear text is the plain type of the readable text; no separate clear copy is recorded
- [n/a] known-keys: Lasry notes a comparison key in Colbert 398 sharing 14 letter forms; not tried here
- [n/a] print: not searched in this recount
- [n/a] key-rebuild: the key is Lasry's (43 identified symbols); not rebuilt here
- [done] retry: ten of the thirteen holes put to a blind letter-by-letter plate on the interlinear (29 Nov 2026), six filled; the three others have no reference form or no hypothesis

