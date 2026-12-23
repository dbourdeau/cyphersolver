# Giovanni, cardinal Salviati → Not established, 16 October 1525, BnF Français 2933

Status: read in part, open avenues (22 Dec 2026: 874 of 956 cipher words sure, 91.4%, ff. 54r-57v, with George Lasry's key, extended by Brice Dudout; the added values await George Lasry's yes or no). Key and first reading by George Lasry, presented on docs/salviati1525.html.

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 2933): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): the repository holds only
his three-line excerpt of f54r, which reads with three `[?]` and has his translation (reviewed B in `profile.json`).
His 704/838 elements identified is key coverage, not a reading figure; his report says 3/8 pages deciphered in part.
`fraction_read` 0.84 -> about 0.1 (held text that reads, estimated). Nothing relabelled decoded, not read: the rest of
his decryption is not here to grade.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/8 pages transcribed; 1 more in part; 3/8 pages deciphered in part
- Ciphertext-only: Yes
- Sender: Giovanni, cardinal Salviati
- Recipient: Not established
- Date: 16 October 1525
- Key: 78 symbols: 18 letters, 54 syllables, 3 doubled letters, 3 words
- Ciphertext: 838 elements, 704 identified; 2 further groups with unresolved boundaries; transcription
- Contents: Salviati discusses restoration of possession and imperial territory, defence and government of the state, nobles and people, captains and guards, the archbishop of Toledo, Modena, and correspondence sent by land and sea.
- Method category (our classification): key recovered from ciphertext-only; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 2933
Contents: Salviati discusses restoration of possession and imperial territory, defence and government of the
state, nobles and people, captains and guards, the archbishop of Toledo, Modena, and correspondence sent
by land and sea.
2/8 pages transcribed; 1 more in part; 3/8 pages deciphered in part
Ciphertext-only: Yes
Sender: Giovanni, cardinal Salviati
Recipient: Not established
Year: 16 October 1525
Key: 78 symbols: 18 letters, 54 syllables, 3 doubled letters, 3 words
Ciphertext: 838 elements, 704 identified; 2 further groups with unresolved boundaries; transcription
incomplete
Gallica f54r

Excerpt and Translation
Excerpt
f54r — complete lines 13–15
e bisogniera trovare qualche modo [?] Pure a me pare che l’essere restituita la possessione basti
[?] maxime. Stando ancora le cose [?] di Modena [?] come stanno hora, V.S.…
Translation
and it will be necessary to find some way [?] Yet it seems to me that having possession restored
should suffice [?] especially with matters [?] of Modena [?] still as they now stand, Your Lordship…
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b90600674/f55.item>

## Images

- `lasry_p031_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p032_2.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b90600674/f55.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f54r: interleaved clear words "Pure a me pare ... maxime. Stando ancora le cose ... come stanno hora" match his L13-15 excerpt; cipher sign after "pare" = H-10 = "che" per his key, consistent with "che l essere"; longer cipher run not decoded
- Verdict: **partly confirmed** (method key recovered from ciphertext-only, extent partial). The check is a sample, not a re-solution.
- Notes: Opening reads "Rdo Dno Lang. Ptri" - recipient looks named (Langeac?/Langi?), though he says not established. 704/838 identified, 3/8 pages in part.

## Notes and corrections

The recipient is in the heading: the letter opens "Rdo Dno Lang. Ptri". The report says the recipient is not established.

Correction, 23 Dec 2026: Brice Dudout's transcription has "R.de Dne tanq. Pater etc.", a form of address, not a name. The recipient is not
established, as George Lasry's report says. The image was not opened again to compare the two readings.

## Verification v8, 23 Oct 2026

The excerpt of f54r held here (`lasry_entry.md`) does not read on its own: `v2_score.py` 0.0 on explicit holes and plain
(0/2 sentences, a `[?]` in each, hole rate 0.152). The reading is George Lasry's (3/8 pages deciphered in part, not in
the repository); the entry's state is left as his pointer, with a note saying so.


## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/09_francais-2933.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the
full Readable text by folio). The page now shows it at the top. Measured: whole text 0.809 (v10_relabel.measure),
deciphered passages 0.758 (bare ? counted as unread). f54r-f54v build sentences with holes between the deciphered runs;
ff55r-57r are mostly unread (his status: 2/8 pages transcribed, 1 in part; 3/8 deciphered in part). Outcome: read in part.

## Proposed sign corrections from blind shape checks (issue #1122): awaiting George Lasry

Brice Dudout (with Claude) checked doubtful signs of this reading on blind shape plates (29 and 30 Nov 2026, issue #1122):
one sign per question, thumbnail options taken elsewhere in the same hand with no value shown, rule and criteria hashed
before the thumbnails, three hidden controls per plate, all passed (the plates and hashes are with him, not in the
repository). **Decision by Daniel Bourdeau, 1 Dec 2026:** the proposals are recorded here as a re-reading log, **awaiting
George Lasry's yes or no**. George Lasry's own report (`lasry/report/readable.md`) is not edited, and no reading, key,
count or class here is changed until he answers. Recorded by Claude (AI agent) for Daniel Bourdeau; the shapes were not
looked at here. Credit, if used: "blind shape check, Brice Dudout, plate salviati1525-2911 (plate 131)".

| place | in readable.md | sign seen (blind) | proposed with Lasry's key |
|---|---|---|---|
| f. 54r l. 6-7 | fe[?]liuole | L with inner mark = L+7 ("fi", as in "confidente"); next sign ω ("g", as in "guardia") | *figliuole* |
| f. 54v l. 2 | il[?]cere | Z+n with dot ("vi", as in "vicere" f. 54r l. 8) | *il vicere* |
| f. 54r l. 9 | la[?]perio[?]rità | 9 + 3 + two dots, the shape of "suo" (f. 54v l. 1); the 7+4 after "perio" stays an extra sign | *la superiorità* |

Effect if accepted: three [?] become words; the class stays read in part (ff. 55r-57r are not transcribed).
Checked here against the repository: the three places are in `lasry/report/readable.md` as quoted.

## Pages 55r-57r read in part with George Lasry's key, extended (22 Dec 2026)

By Brice Dudout with Claude Opus 5.6. The key and the first pages are George Lasry's; ours are the transcription of all
eight pages as shape labels and the extension of his key. His report (`lasry/`) is not edited.

- **Key** (`key.tsv`). The cipher is a syllabary: the base sign gives the consonant, the mark above it the vowel. Each
  value has a grade: L = his (46), L? = his with a question mark (30), G = filled by the regularity of the grid (20),
  C = fixed by context (51, one of them, `mx` = bb, found after the measure). Null signs are listed with `-`. The
  extensions await his yes or no.
- **Held-out test.** f. 56r was set aside (`PREREG.md`), the key and scripts hashed (`FREEZE.txt`), and only then were the
  detail images of f. 56r opened. One low-size view of the whole page had been seen before; nothing was decoded there.
  One measure (`MEASURE.txt`), letter trigrams of 16th-century Italian: true key -2.0542, best of 2,000 keys with shuffled
  values -2.4945 (mean -3.0538, sd 0.2316). Pass criterion, set beforehand: above all 2,000. Passed. To run it again with
  the frozen key, drop the last line of `key.tsv`. The values are then those frozen; the SHA-256 differs from `FREEZE.txt`
  only because empty note columns were trimmed here (the hashed file is kept with Brice Dudout). `score.py` names the corpus:
  Gutenberg 56498, 61705 and 61706.
- **Reading** (`reading_it.md`, English in `translation_en.md`; raw output in `decryption.txt`). Cipher words only, counted
  by `count.py`; a probable word counts as a hole:

| page | cipher words | sure | {probable} | [restored] | [?] | strict |
|---|---|---|---|---|---|---|
| f54r | 112 | 103 | 6 | 0 | 3 | 92.0 % |
| f54v | 137 | 119 | 12 | 1 | 5 | 86.9 % |
| f55r | 138 | 128 | 8 | 0 | 2 | 92.8 % |
| f55v | 109 | 96 | 9 | 0 | 4 | 88.1 % |
| f56r | 120 | 115 | 4 | 0 | 1 | 95.8 % |
| f56v | 92 | 84 | 4 | 0 | 4 | 91.3 % |
| f57r | 150 | 141 | 5 | 0 | 4 | 94.0 % |
| f57v | 98 | 88 | 6 | 0 | 4 | 89.8 % |
| all | 956 | 874 | 54 | 1 | 27 | 91.4 % |

- **Second reading.** A blind second transcription of f. 56r (reader B, shape labels only, no key, no values; `transcription/f56r_B.txt`) agrees with the first on 338 of 348 signs: token agreement 0.971 (`compare_B.py`, `ACCORD-B-f56r.txt`). The ten differences are dots or crosses (ed.pd/ed.pdd, BL.ox/BL.oxd, en/en.d, gg.3dd/gg.3), two lost marks, one sign at a hole, and twice `mx`, which B saw as a sign not on the chart (m with a small cross). Other pages: one reader.
- **What this does not show.** Below 95 % sure words, so no page is called read, f. 56r included.
  The test covers the key as a whole, not each value; names given by code signs (Emperor, Pope, France, Naples, Milan)
  rest on context. The words of ff. 54r-54v and 57v are in part George Lasry's reading, not an independent one, and his three
  proposed corrections of 1 Dec 2026 were known when these pages were transcribed.
- **Print.** Two web searches found no edition. Molini, Serassi, Desjardins, Hook, Sanuto and the Calendar of State Papers,
  Spain, for October 1525 were not checked: inconclusive.
- **Images.** Source gallica.bnf.fr / Bibliothèque nationale de France, Français 2933, ark:/12148/btv1b90600674, through the
  BnF image API; none is copied here.

## Remaining gaps

- Code signs KK.1, KK.6, PP.10, SS.2, SS.3, GG.3, VV.13 - blocker: open-codes; the context does not fix the name.
- Signs without a value or unclear, and the {probable} words - blocker: workable; blind second transcription done for f. 56r only (0.971), the other pages next. `mx` (value bb by context) should be checked: reader B saw a distinct sign.
- Paper lost or stained (among others f. 56r l. 10-12) - blocker: illegible.
- Values by grid or by context, and the three sign corrections above - blocker: workable; await George Lasry's yes or no.

## Escalation

- [x] siblings: Français 2933 neighbours belong to Lasry's BnF survey; no sibling key on DECODE (record search 24 Oct 2026)
- [x] clear-pages: f54r-f57v opened on Gallica 13 Oct 2026; no decipherment or gloss
- [x] known-keys: Lasry's reconstructed key is the only key; shown on the page
- [x] print: no edition of this letter found; DECODE has no record (24 Oct 2026)
- [x] key-rebuild: the key is George Lasry's; extended by grid and context on 22 Dec 2026 (`key.tsv`)
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them
