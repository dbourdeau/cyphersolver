# Villeroy; Henri IV → Pierre Jeannin and fellow envoys, 1607, BnF Français 3516 — Villeroy / royal cipher

Status: read (escalation pass of 28 Dec 2026 by this project: both whole letters recounted by the README word rule in `recount/`, Villeroy 745 of 780 cipher words, Henri IV 1,509 of 1,566, together 2,254 of 2,346 = 0.961; the holes left are the clerk's slips, signs in doubt, two codes with no value and a second value of one sign; key partial). Earlier status: all pages transcribed 22 Dec 2026 in `rest/` (one reader) and a second AI reading of all 15 pages with English translations in `attempt_fauxnatty/`; four selected signs compared by the contributor.

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3516 — Villeroy / royal cipher): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/15 pages transcribed; 2 more in part; 2/15 pages deciphered; 2 more in part
- Ciphertext-only: No
- Sender: Villeroy; Henri IV
- Recipient: Pierre Jeannin and fellow envoys
- Date: 1607
- Key: 110 symbols: 35 letter signs, 74 in nomenclature, 1 repetition sign.
- Ciphertext: Transcribed passages: 1,145 elements, 1,099 identified
- Contents: Instructions on negotiations with England and the United Provinces, support for Prince Maurice, and the choice between peace and a truce with Spain.
- Method category (our classification): key recovered based on adjacent plaintext; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3516 — Villeroy / royal cipher
Contents: Instructions on negotiations with England and the United Provinces, support for Prince Maurice,
and the choice between peace and a truce with Spain.
2/15 pages transcribed; 2 more in part; 2/15 pages deciphered; 2 more in part
Ciphertext-only: No
Sender: Villeroy; Henri IV
Recipient: Pierre Jeannin and fellow envoys
Year: 1607
Key: 110 symbols: 35 letter signs, 74 in nomenclature, 1 repetition sign.
Ciphertext: Transcribed passages: 1,145 elements, 1,099 identified
Interlinear plaintext: Interlinear plaintext at ff86r–86v and112r.
Gallica ff86r–88r
Gallica ff112r–116v

Excerpt and Translation
Excerpt
f86r, cipher lines8–11
comme à tous ceux qui affectionnent ceste union, sans toutefois par trop vous fonder ou confier
aux belles parrolles de son agent, ny des autres qui penchent de son coste, car ilz sont tous
trompeurs. Mais si nous
Translation
as to all those who favour this union, without however relying too much on or trusting the fine words of his
agent or of the others who lean to his side, for they are all deceitful. But if we
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b9059630p/f148.item>
- <https://gallica.bnf.fr/ark:/12148/btv1b9059630p/f192.item>
- <https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9059630p/f148/full/1600,/0/default.jpg> — image checked in the spot-check

## Images

- `lasry_p084_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p085_2.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9059630p/f148/full/1600,/0/default.jpg
- Folio matches the report: yes; cipher present: yes
- What we checked: f86r cipher lines 8-11: contemporary interlinear reads "comme a tous ceux qui affectionnent ceste union sans toutesfois par trop vous fonder ou confier aux belles parolles de son agent ny des autres qui penchent de son coste car ilz sont tous trompeurs Mais si nous" = his excerpt; no own sign-by-sign decode (key table not checked)
- Verdict: **confirmed** (method key recovered based on adjacent plaintext, extent partial). The check is a sample, not a re-solution.
- Notes: Only 2/15 pages deciphered (+2 in part). Interlinear on ff86 and 112. Jeannin negotiations 1607 printed (Negociations du president Jeannin, 1656) - likely in print.

## Notes and corrections

Probably printed in Jeannin's Négociations (1656; 1875 edition); the two siblings in Fr. 3516 (berny1607, laboderie1608) are.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/33_francais-3516-villeroy-royal-cipher.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the
full Readable text by folio). The page now shows it at the top. Measured: whole text 0.986 (v10_relabel.measure),
deciphered passages 0.968. His status: 2/15 pages transcribed; 2 more in part; 2/15 pages deciphered; 2 more in part. Outcome: read in part. He translates the excerpt only
(`lasry/report/translation_excerpt.md`).

## Second look at f. 86r rows 3 and 7 (issue 2387, 15 Dec 2026)

Craig Vander Galien (issue #2387, 14 Dec 2026; Gemini and OpenAI Codex as tools under his direction, all model work internal; he reports reviewing the check) compared the first six cipher rows and the beginning of row 7 through *au* with George Lasry's System A chart and `lasry/report/readable.md` (the mixed line after *faire scauoir* counted as row 1; row 7 added after consulting the report). The light interlinear reading was visible throughout. He proposes no key value:

- **Row 3** (955-1180, 490): above the dark signs after *en nostre endroit* the light hand reads *du Roy dangleterre* (850-1150, 450). The first dark sign, a long stroke and a comma, fits the chart's *de/du*, so he would fill the first question mark from the gloss; the remaining shapes cannot be assigned one by one. The dotted 15 for the King of England on ff. 112v and 113v is a different form.
- **Row 7** (1030-1350, 775): the gloss above the gap after *et parler* supports *ouuertement*. The dark signs are barred 95, a u-shaped sign, a crossed loop, the r form, the double stem, three points and barred 70. If the crossed loop repeats the preceding sign the chart gives `ou + u + u + r + t + e + ment`, *ouuurtement*; reading *ouuertement* puts e for the third consecutive u. He would print *ouu[e]rtement* with the repair marked. The next dotted 75 gives *au*.

Our look (15 Dec 2026, an AI agent for the maintainers, one reader, crops of rows 3 and 7 on the Gallica IIIF image (view 148)) : the light-hand glosses are there, *du Roy dangleterre* above row 3 and *ouuertement* above row 7 (the end of the word is cut by the crop). The sign-by-sign decomposition of row 7 was not checked against the chart here. The rows are outside the lines of f. 86r that `TRANSCRIPTION.txt` covers (it starts at 86r.11), so no file here changes. Not applied: key, counts and `key_additions.md` unchanged; the proposed *ouu[e]rtement* is held for a second reader.

## Remaining gaps

Counted on the recount of 28 Dec 2026 (`recount/holes.tsv`, 92 words: 35 Villeroy, 57 Henri IV). The earlier lists (Lasry's 10 unread groups; the counts of `rest/` and of `attempt_fauxnatty/`) are kept in their own files.

- Clerk's slips, 70 words (27 Villeroy, 43 Henri IV) - blocker: no-key-material; the signs are as written and give another word or form (*reuolution*, *agent* for *argent*, `rComma` *de* where the gloss has *et* five times, *au* for *aux*, dots for the bar of 68 *ma* at 196.03.12). The period gloss and the print give the word. Checked on the image where in question (148.05.23 *uoit*: the gloss writer first wrote *voiant*, then *soit*); `rest/reading.txt` marks the same slips on the pages it covers. No key settles a slip of the time.
- Signs in doubt, 9 words (149.02.21, 149.17.8, 151.21.13; 193.05.23, 193.18.22, 195.21.21, 196.22.13, 197.14.22, 199.22.14) - blocker: illegible; gutter, paper patch, blot, cramped line ends. Looked at again on 28 Dec 2026 on the Gallica IIIF image: 151.21.14 is a plain c or a short gamma, 193.05 is cut at the gutter; not settled. A blind copy is asked for below; beyond that only the leaf would settle them.
- Signs with no value, 8 words: barred 5 and plain c (148.04.12 *fruict*, 150.14.13-14 *cognoistre*), plain 84 and 54 written without their bar (151.20.17 *nous*, 195.26.17 *les*), gutter fragments (193.07.20, 193.11.24, 193.13.24) - blocker: open-codes; each code is seen at one or two places and the order of the code does not place it (barred 5 sits among 3 *quilz*, 4 *fin*, 6 *faut*, 8 *princ*, which follow no initial). Another letter in System A would be needed.
- `gComma` for *comm-* in *commun(e)*, 4 words (192.14.10, 198.14.2, 199.09.11, 199.20.21) - blocker: no-key-material; the sign is *comme* elsewhere, and taking *comm* here is a second value, a hole by the README rule. Another letter in the same key would show whether the table had *com*/*comm*.
- One word left out by the clerk (152.04.6, *a*) - blocker: no-key-material; nothing in the cipher.

## Escalation

- [x] siblings: the volume belongs to Lasry's BnF survey; no sibling key on DECODE known (24 Oct 2026). 28 Dec 2026: Lasry's chart for La Boderie to Jeannin, 1608 (`../laboderie1608/lasry/report/images/key_1.png`), the other letter to Jeannin in Fr. 3516 written up here, is another system (74 *nous*, 56 *la*, 84 *pro*, against 84 *nous* and 53 *la* in System A), so it gives no values here; its code is laid out the same way, by initial letter (49-52 j/i, 56-59 l, 62-66 m, 72-75 n, 80-84 p, 87-88 q), which supports the order used in key-rebuild below. Berny's key (81 symbols) was not compared sign by sign. No other letter in System A is in the repository
- [x] clear-pages: the period's interlinear decipherment stands on every cipher page (ff. 86r-88r, 112r-116v); it is the plaintext the key was built from
- [x] known-keys: Lasry's reconstructed key is the only key; shown on the page
- [x] print: the passages are in the 1656, 1819 and 1875 editions of Jeannin's Négociations (see Passage verification and key additions; `attempt_fauxnatty/print_differences.md`)
- [x] key-rebuild: 28 Dec 2026, this project: the order of the code (`recount/structure.py`): 16 of 20 values seen once fall in the initial-letter block of their series, set from corroborated values only, no gloss; dotted 68 placed as *amis* by the same order (`recount/key_project.tsv`). Barred 5 and plain c are not placed by it
- [x] retry: 28 Dec 2026: every hole of `attempt_fauxnatty/holes.tsv` recounted by the README word rule (`recount/recount.py`); the doubtful signs retried on the Gallica IIIF image (148.10.4 settled as p, *trop*); the slips confirmed against the gloss and `rest/`

## Escalation pass, 28 Dec 2026 (this project)

An AI agent for the maintainers. Credits above are unchanged; nothing in `attempt_fauxnatty/` or `rest/` was edited.

1. **Recount by the README word rule.** The contributor's count makes a word a hole when one of its signs has a value seen at one place only. The README read bar has no such rule: a word is read when the key gives it, or the plain text beside it does, with nothing supplied. `recount/recount.py` reruns `attempt_fauxnatty/tools/count.py` and `build_reading.py`, unchanged, on a copy in which the values marked `single` count; everything else stays a hole. Villeroy 737 &rarr; 744 of 780, Henri IV 1,483 &rarr; 1,508 of 1,566. Outputs in `recount/`: `holes.tsv`, `decryption.txt` (the key applied unedited, with this project's additions), `reading_villeroy.md`, `reading_henri.md` (the English stays `attempt_fauxnatty/translation_*.md`, which keeps the contributor's brackets: the words the recount moved are translated there, still in brackets), `counts.txt`.
2. **The order of the code** (`recount/structure.py`). Built from corroborated values only: barred numbers 21-27 are g-words, 38-52 i/j, 53-58 l, 68-77 m, 84-90 n, 94-98 o (3, 4, 6 are *quilz*, *fin*, *faut*); dotted numbers 59-83 are a-words and 84-89 b-words, below them titles and names (5 *Sa Majesté*, 11, 15, 20, 21, 22, 38); dotted letters are e-words (x.. *faict* the exception); letters with a comma are c/d words. Each value seen once was placed between its corroborated neighbours without the gloss: 16 of 20 fit their block (barred 21, 26, 27, 38, 46, 75, 86, 87, 90; dotted 69, 84; dotted iii, k, o, r; q-comma *conseil*). Barred 8 *princ* does not (between 6 *faut* and 23 *guerre*); dotted 5, 56 and 83 are a title and two names, among the names. The singles are thus not only the gloss restated: their numbers agree with the layout of the table.
3. **Dotted 68.** No value in `attempt_fauxnatty/` (glossed *ma* once, *amis* once). It lies between 65 *armes* and 69 *aduis* in the a-block, so *amis* (as `rest/key.tsv` has it, provisional); at 196.03.12 the gloss *ma* is barred 68, which has ten places: the clerk put dots for the bar, a slip. Henri IV 1,509.
4. **Image checks** (Gallica IIIF, `openapi.bnf.fr`, views 148, 151, 193; script-friendly, no browser needed). 148.10.4 matches the p of Lasry's chart, and Lasry's reading has *trop*: settled (Villeroy 745). 148.05.23 is the two-minim u: *uoit*, and the gloss writer first wrote *voiant* before *soit*, so the slip is the clerk's. 151.20.10 `fh` is an h with a crossed ascender, glossed *d* in *entendent* (two rows above the same word has the plain h). 151.21.14 and 193.05.23: not settled.
5. **Statistical validation** (`docs/_validate.py`, pairs `validation.tsv` from `recount/mk_validation.py`): 6,335 read signs (repeat signs left out), 165 types; reading -2.181 per letter, random keys -4.295 (z 8.9), a key annealed onto shuffled ciphertext at best -2.855: pass. A first run that counted the repeat signs (6,514 signs) also passed; it was redone because a repeat sign takes the value of the sign before it, which the pairs file cannot show. Model fr-1750-nospace, because the corpus of fr-1600-letters is fetched from archive.org download servers, which this session's network refuses (`dn760006.eu.archive.org`, `ia600801.us.archive.org`); rerun with fr-1600-letters where that host is open.
6. **Not done.** No new held-out test: `tools/holdout/` needs the freeze to reach GitHub before the measure, and this session does not push. The values added after the f. 115r measure of `rest/`, the singles included, are therefore not covered by a held-out test; the evidence for them is the gloss, the print and the order of the code.

Result: Villeroy 745 of 780 (95.5%), Henri IV 1,509 of 1,566 (96.4%), together 2,254 of 2,346 (96.1%); repository measure on `recount/reading_*.md` 785 of 821 (0.956) and 1,616 of 1,679 (0.962). Class read in part &rarr; read; key partial.

## Blind copy wanted

For the nine signs in doubt (Remaining gaps), a copy by a reader who has not seen the key or the decode, with the gloss masked where possible. Pages and images (Gallica IIIF, full page): view 149 `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9059630p/f149/full/2000,/0/default.jpg`, and likewise f151, f193, f195, f196, f197, f199. Places (view.row.sign, rows counted over all dark rows from the top, signs over all row tokens as in `attempt_fauxnatty/signs.txt`): 149.02.27, 149.17.8, 151.21.14, 193.05.25, 193.18.26, 195.22.1, 196.22.15, 197.14.22, 199.22.18. Format: one line per place, `place | label` with the labels of `attempt_fauxnatty/SIGN_GUIDE.md`, `?` for doubt, `[?]` for unreadable. A result moves the count only where it removes a `?` and the key then gives the word.

## Passage verification and key additions

A sign-by-sign collation of selected passages adds six corroborated values to Lasry’s chart. On f. 87r the cipher and contemporary gloss preserve a negative omitted by the 1656, 1819 and 1875 editions. On f. 116v the cipher gives *leurs navires* where the checked editions print *les navires*. The proposed value of barred 90 remains provisional. The sampled wording on f. 113r matches the 1875 text. Contemporary glosses are also visible beyond the leaves identified in the original report.

See the [contribution note](CONTRIBUTION_NOTE.md), [cipher transcription](TRANSCRIPTION.txt), [French readings, alignments and English translations](PLAINTEXT.md), [key additions](key_additions.md), [source locations](SOURCES.md) and [Python verifier](verify.py). This evidence covers the listed passages and comparisons. The original report’s document-level coverage figures still refer to Lasry’s work.

## Ff. 87v-88r and 112v-116v (22 Dec 2026)

Brice Dudout, with a Claude agent (Claude Opus 5.6). The eleven pages left open are transcribed (5,184 signs) and read in [`rest/`](rest/REST.md). **The text was already known**: the period decipherment stands between the lines, and both letters are in print. New here: the signs, a longer key and the variants of this witness.

- Test on f. 115r, kept out until the key was frozen: 0.928 agreement with the period gloss, best of 200 shuffled keys 0.290.
- 1,855 cipher words, 1,793 given whole by the key (96.7 %). One reader, so not claimed as read.
- 60 key entries beyond Lasry's chart and `key_additions.md`, 24 of them seen once. They include a cancel sign, a pair of signs around a cancelled passage, a second repeat sign and nulls.
- Main variant: on f. 114r the cipher has *cinq cens mil livres* where the print has *quinze cent mille écus*; a darker hand made that correction on the gloss.

## Whole-letter translation and second sign transcription (22 Dec 2026)

[The complete French texts, English translations, key, signs and replay](attempt_fauxnatty/NOTES.md) cover Villeroy (15 June, ff. 86r–88r) and Henri IV (8 July, ff. 112r–116v). This adds to [#3255](https://github.com/dbourdeau/cyphersolver/pull/3255), which first provided sign transcriptions of ff. 87v–88r and 112v–116v. It adds the four earlier pages, an English translation of each letter, and the comparison with the 1656 edition and the page images of 1875. The second full sign transcription permits replay of both letters. The contemporary gloss was visible to both AI transcribers; shared mistakes are possible. The contributor has checked four selected glyphs against clear manuscript examples; the rest of the transcription remains AI-checked.

| Letter | Repository read share | Strict reading |
|---|---:|---:|
| Villeroy | 0.949 (779/821) | 737/780 (94.5%) |
| Henri IV | 0.951 (1,596/1,679) | 1,483/1,566 (94.7%) |

Both readings are partial. A separate count implementation reproduces the original count (737/780 and 1,489/1,566) under its original alternate-value rule. The AI review marked four newly doubtful words and four *commun(e)* words requiring the secondary reading of `gComma` (primary mechanical decode *comme*). The contributor’s four-glyph comparison restored two of the doubtful words and corrected one sign, leaving the affected word a hole. The fourth mark remains uncertain. The 95% threshold is measured on each complete letter. Brice's earlier counts and test remain in `rest/REST.md` unchanged.

The 20 randomly chosen cipher rows comprise 419 reference signs. On a further AI image pass, there were no confirmed errors in the existing transcription that changed a word. The later targeted human comparison resolved three glyphs, correcting U2 to nSingle at 197.22.4. Unresolved shapes and outcomes of the earlier doubts are listed below. [Print differences](attempt_fauxnatty/print_differences.md) notes the manuscript variants, including those also identified by Brice. For source and reuse conditions see the attempt notes.

**23 Dec 2026, two files asked for in the thread of #3255.** [The English of ff. 87v-88r and 112v-116v in one file](attempt_fauxnatty/translation_ff87v-88r_112v-116v.md) is cut from the two whole-letter translations, which now carry page marks; it covers the pages of `rest/` and lists the five places where the two French readings differ in sense. Ff. 86r-87r and 112r are in the whole-letter files. [The sign differences from `rest/signs.txt`](attempt_fauxnatty/differences_from_rest.md) number 22 in about 5,190 signs. Looked at again on the image with an AI assistant: six support a change in `rest/signs.txt` (87v.06.14, 87v.17.12, 87v.20.17, 113v.26.17, 114r.03.12, 114r.10.23), six show `rest/signs.txt` right or safer, three are in doubt both ways, and seven signs that only the second list has change no word. `rest/` itself is left as it was.

## Transcription doubts

References include clear-text groups when numbering signs. Each entry gives the current reading and its evidence. The gloss was visible in the AI image checks.

- `yFour?` (148.10.4) - read: p (yFour); checked: image, decode, transcription; 28 Dec 2026, Gallica IIIF crop: the 4-shaped head and long descender of the p on Lasry's chart, and Lasry's reading has *trop*; settled, *trop* read (`recount/recount.py`, SETTLED).
- `rFoot?` (149.02.27) - read: uncertain r; checked: image, decode; clipped at leaf edge, word remains a hole.
- `fComma?` (149.17.8) - read: uncertain *ce*; checked: image, decode; patch obscures the sign and possible comma.
- `cFlag` (151.19.21) - read: l; checked: image, decode; contributor selected B (cFlag) against the gamma example on 22 Dec 2026. *l'avoir* restored.
- plain c / gamma (151.21.14) - read: doubtful f; checked: image, decode; arc is similar to both exemplars, *offencive* remains a hole. Looked at again 28 Dec 2026 (IIIF crop): a short c with a slight hook at the top, not settled.
- gutter signs (193.05.25, 193.07.24, 193.11.26, 193.13.27) - read: unresolved; checked: image, decode, transcription; cut off or obscured, words remain holes.
- `eq?` (193.18.26) - read: probable s; checked: image, decode, transcription; left strokes at the gutter only. Contributor could not tell in the four-glyph comparison; *desdites* remains a hole.
- `[?]` (193.19.25) - read: stray mark or clipped sign; checked: image, decode, transcription; isolated edge speck with no securely assignable word.
- `ro` (194.10.24) - read: r; checked: image, decode; contributor selected B (ro) against the nn example on 22 Dec 2026. *restablir* restored.
- `fStraight?` (195.22.1) - read: se/n doubtful; checked: image, decode, transcription; faint curved head and crossbar; *representees* was already a hole.
- `de?` (196.22.15) - read: doubtful et; checked: image, decode, transcription; thick overlaid blot, word remains a hole.
- `89^?` (197.08.14) - read: probable barred 89; checked: image, decode, transcription; bold overmark, cancelled, no word impact.
- `77^?` (197.14.22) - read: mon/me doubtful; checked: image, decode, transcription; second digit looks like 7 but short head, word already a hole.
- `nSingle` (197.22.4) - read: z; checked: image, decode; contributor selected B (nSingle), the two bare minims, against the U2 example on 22 Dec 2026. The literal replay is *iazrai*, so *j'auray* stays a hole. The existing two supporting z attestations are retained.
- `dagger?` (199.22.18) - read: probable n; checked: image, decode, transcription; near-straight crossed stem, word already a hole.
- dotted 11 (eight occurrences) - read: separated strokes for king, joined for Spaniards; checked: image, decode, transcription; the morphology is distinct but the gloss disagrees with the 199.16.2 value and a human reading is pending.
