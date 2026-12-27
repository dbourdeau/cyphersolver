# Giovanni, cardinal Salviati → Not established, 16 October 1525, BnF Français 2933

Status: read in part, open avenues (26 Dec 2026: 875 of 956 cipher words sure, 91.5%, ff. 54r-57v; 874 on 22 Dec 2026; with George Lasry's key, extended by Brice Dudout; the added values await George Lasry's yes or no). Key and first reading by George Lasry, presented on docs/salviati1525.html.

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
- Signs without a value or unclear, and the {probable} words - blocker: workable; second transcriptions are done for all eight pages (f. 56r 0.971; the other seven 0.987, 23 Dec 2026, KubaFracek, `verification_kubafracek/`). The 14 corrections are in the main files since 25 Dec 2026. `mx` (value bb by context) should be checked: reader B saw a distinct sign.
- Paper lost or stained (among others f. 56r l. 10-12) - blocker: illegible.
- Values by grid or by context, and the three sign corrections above - blocker: workable; await George Lasry's yes or no.

## Escalation

- [x] siblings: Français 2933 neighbours belong to Lasry's BnF survey; no sibling key on DECODE (record search 24 Oct 2026)
- [x] clear-pages: f54r-f57v opened on Gallica 13 Oct 2026; no decipherment or gloss
- [x] known-keys: Lasry's reconstructed key is the only key; shown on the page
- [x] print: no edition of this letter found; DECODE has no record (24 Oct 2026)
- [x] key-rebuild: the key is George Lasry's; extended by grid and context on 22 Dec 2026 (`key.tsv`)
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them

## Second reading of the shapes of the other seven pages (2026-12-23)

By Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). Files in `verification_kubafracek/`. The key
and first reading are George Lasry's, the transcription and extended values Brice Dudout's. `transcription/`, `key.tsv`,
`reading_it.md` and `fraction_read` are not changed. No human palaeographer has checked this.

**Order of work.** Only f. 56r had a second reading (seen from the file list), so ff. 54r-55v, 56v, 57r and 57v (Gallica canvases
55-59, BnF image API) were transcribed from the images with the labels of `LEGEND.md`. `blind_transcription.txt`, SHA-256
`60ad57902dc440917a52bd50cf04b5cb76937eaf0fb23b4aba5b7059931dd8d5`, was hashed at 22:50 UTC, before the first transcription,
the reading and these notes were opened. Seen before that: `LEGEND.md`, the sign column of `key.tsv`, `FREEZE.txt`, and the picture of George Lasry's key, which
shows his values beside the signs. So this was not a reading without values; the clear Italian between the cipher runs was in view too.
The order rests on our own log. No print was searched.

**Result.** 2,470 of 2,503 signs agree (98.7 %; `compare.py`, `comparison.txt`). The 31 places that differ were looked at again
at higher zoom (`corrections.tsv`): the first transcription is right in 11, the second in 14, 2 are the same unknown sign under
two names, 4 stay open. That second look was not blind to the reading. `transcription_v2.txt` carries the 14 corrections.

**What changes in the reading**
- f. 55r l. 19 {Desidera} and f. 57r l. 17 {sospetti}: a missed dot over the 3 gives de-si-de-ra and so-s-pe-tt-i. Both now sure.
- {d'epso} (f. 54v l. 4) and {n'è} (f. 55v l. 15) are written letter for letter and can count as sure.
- f. 56v l. 5: *discorso*, not *discorse* (dot over the 3). f. 57r l. 10: *da* Reggio, not *di* (no dot).
- f. 57v l. 11: {sagillata} is si-g-i-ll-a, *sigillata*, with the end lost.
- f. 57r l. 9 *possessione*: the page has possess-i-ne. The `hj` (o) of the first transcription is not there.
- f. 57r l. 12 *diudicata*: the mark over the last sign is lost.
- f. 55r l. 11 {disporre}: the mark over the m looks like a 2 (pe), not the 5 (po) the word needs. Weaker than before.
- f. 55v l. 11 {in} {quella}: the signs are ci-n-que-ll and then the hole. *Cinque* needs no slip; open.

All 54 probable words are listed with what the image shows in `probable_words.tsv` (`count_words.py`, `word_count.txt`): 4 become
sure, 49 stay, 1 is weaker. In 15 the signs are clear and both readers agree, so the slip is the writer's (for example mark
7 for 5 in {concludino} and {computando}). Taken over, with the two sure words above that lose a sign, the strict count would be 876 of 956
(91.6 %) in place of 874. It is not taken over here.

**Values set by grid or context** (`test_values.py`, `value_test.tsv`). Each value was put against every other value of the same length
in all its places, with an Italian letter model (`it-cinquecento`, order 4). Rank 1 means that the key's value scores best:

| grade | signs | rank 1 | rank 1-3 | rank 1 by chance |
|---|---|---|---|---|
| L (Lasry) | 46 | 40 | 46 | 1.1 |
| L? (Lasry, with ?) | 30 | 23 | 27 | 0.8 |
| G (grid) | 13 | 5 | 8 | 0.3 |
| C (context) | 19 | 10 | 13 | 0.8 |

- *What was changed after a mismatch.* In the first run a value competed with values of any length (`value_test_run1.tsv`). Short
  strings win there by their length, and George Lasry's sure syllables lost to bare vowels. The rule was then changed to equal length, and the
  whole-word codes were left out, because this test cannot judge them. In `compare.py` the lines of f. 57v from 9 on are shifted by one, because
  the first transcription gives the signature its own line. In `count_words.py` the clause on rank 1 was added after the test; it took
  back Ippolito and Busbacca, which had been listed as sure.
- The values were chosen by context on these same pages (f. 56r excepted), so a good rank shows consistency, not independent proof.
- Not supported by the test: `lr` ba (37 of 81), `fxx` ff (20), `bo.n` za (17), `bo.nd` zi (12), `xg.cd` gi (10), `mx` bb (10), `bo.nx` ze (6),
  `s2` pp (5), all in one to four places. This does not refute them. No value of the key is changed.
- `mx`: the sign of f. 56r l. 2 and 4 is an m with the cross joined to its foot, a sign of its own. f. 57v l. 12, which looked like a
  third case, is an m and `ss` cut by the edge of the old repair.
- `gg.3xdd` (key: so, once): f. 55r l. 8 has it a second time, where the sense wants *suo*. The shape is su with a cross too many, or so
  with a dot too many. The model prefers so by 3.7 in log-probability over both places, which decides nothing.
- Seven values of the grid (al.3, r9.3, ZZ.ndd, bo.nxd, bo.ndd, xg.cdd, SQ.axd) stand nowhere in the letter, so nothing tests them.

**Still open.** The code signs KK.1, KK.6, PP.10, SS.2, SS.3, GG.3 and VV.13: both readings see the same shapes, except the blotted mark
on f. 54v l. 2, which may or may not be KK.6. No evidence outside the sense was found. Also `pq`, the 3-shape and the plain A of f. 54r l. 6. The gap
"blind second transcription of the other pages" is done; what is left behind the probable words is lost paper, codes and the writer's slips.

## The 14 corrections taken into the main files (2026-12-25)

By Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek), at the maintainers' request on PR #3512. The key
is George Lasry's, extended by Brice Dudout, and is not changed; no value that awaits George Lasry's answer is touched. No human
palaeographer has checked this.

- **Images.** All 14 places were looked at once more on the BnF images, with the reading known. None speaks against its correction. The
  least certain is f. 55r l. 11: only the start of a flat mark is seen over the m, then a flaw of the scan (`~em.2`).
- **Files.** `transcription/` now equals `verification_kubafracek/transcription_v2.txt` (14 corrections in 13 lines); `decryption.txt` is
  rebuilt with `decode.py`; the words are changed in `reading_it.md` and `translation_en.md`. The files as they were are in
  `verification_kubafracek/before_2026-12-25/`, and `compare.py`, `make_v2.py` and `count_words.py` now read that copy, so the figures of
  23 Dec 2026 still come out. The seven transcription files other than f. 56r had the hashes of `FREEZE.txt` until now; that copy still has them.
- **Words.** Now sure: *d'epso*, *Desidera*, *n'è*, *sospetti*. No longer sure: {possessione} (f. 57r l. 9) and {diudicata} (f. 57r l. 12).
  Changed: *discorso*, *da Reggio*, {sigillata}, which stays probable because its end is lost.
- **Count** (`count.py`; old and new side by side in `verification_kubafracek/check_main_update.txt`):

| page | cipher words | sure | {probable} | [restored] | [?] | strict |
|---|---|---|---|---|---|---|
| f54r | 112 | 103 | 6 | 0 | 3 | 92.0 % |
| f54v | 137 | 120 | 11 | 1 | 5 | 87.6 % |
| f55r | 138 | 128 | 8 | 0 | 2 | 92.8 % |
| f55v | 109 | 97 | 8 | 0 | 4 | 89.0 % |
| f56r | 120 | 115 | 4 | 0 | 1 | 95.8 % |
| f56v | 92 | 84 | 4 | 0 | 4 | 91.3 % |
| f57r | 150 | 140 | 6 | 0 | 4 | 93.3 % |
| f57v | 98 | 88 | 6 | 0 | 4 | 89.8 % |
| all | 956 | 875 | 53 | 1 | 27 | 91.5 % |

- **Two words to know about.** {suo} (f. 55r l. 8) is counted as probable (maintainers' review of PR #3976, 26 Dec 2026): its first sign is now
  `gg.3xdd`, which the key gives as so, so `decryption.txt` prints "so o". Counted as sure it would make 876. Before *Borbona* (f. 55v l. 10) the null `xg.4` is now `xg.4d`,
  which has no value in the key; the word itself is not affected.
- The signs, counted by script, are now 2,849 with 165 labels (before: 2,848 and 163).
