# Villeroy; Henri IV → Pierre Jeannin and fellow envoys, 1607, BnF Français 3516 — Villeroy / royal cipher

Status: in progress (all pages now transcribed; ff. 87v-88r and 112v-116v added 22 Dec 2026 in `rest/`, one reader; a second blind reading is open; a second AI reading of all 15 pages with English translations is in `attempt_fauxnatty/`, with the translation of the eleven pages of `rest/` as one file and the list of sign differences from `rest/signs.txt`; four selected signs compared by the contributor)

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

- ff86r-87r, f112r: 10 unread groups, 3 doubtful words (1,099 of 1,145 elements identified) - blocker: no-key-material; interlinear plaintext only at ff86r-86v and 112r.
- ff87v-88r, ff112v-116v: transcribed and read on 22 Dec 2026 (see below); 11 words with letters supplied, 25 slips of the cipher clerk, 5 signs not read, 24 key values seen once - blocker: workable; a second blind reader is needed, and ff86r-87r, f112r have not been re-read with the longer key.
- Second reading of all 15 pages (`attempt_fauxnatty/`, 22 Dec 2026; ff. 86r-87r and 112r re-read there with a longer key), values seen once and signs with no value - blocker: open-codes. Another letter in System A could settle them (`attempt_fauxnatty/attestations.tsv`, `holes.tsv`).
- Second reading, signs in doubt (gutter, paper patch, blot, cramped line ends) - blocker: illegible. See Transcription doubts below. Clerk's slips stay holes.

## Escalation

- [x] siblings: the volume belongs to Lasry's BnF survey; no sibling key on DECODE known (24 Oct 2026)
- [x] clear-pages: the plaintext beside the cipher is the one he used (see his summary); no further decipherment known
- [x] known-keys: Lasry's reconstructed key is the only key; shown on the page
- [x] print: the sampled passages are in the 1656, 1819 and 1875 editions of Jeannin's Négociations (see Passage verification and key additions; the 24 Oct 2026 entry here said no edition was known)
- [n/a] key-rebuild: the key reconstruction is George Lasry's, not this project's work
- [x] retry: his full Readable text (24 Oct 2026) read and measured; holes left as he marks them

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

- `yFour?` (148.10.4) - read: p/de doubtful; checked: image, decode; the tail is joined but the value is a single occurrence of the chart shape, so *trop* remains a hole.
- `rFoot?` (149.02.27) - read: uncertain r; checked: image, decode; clipped at leaf edge, word remains a hole.
- `fComma?` (149.17.8) - read: uncertain *ce*; checked: image, decode; patch obscures the sign and possible comma.
- `cFlag` (151.19.21) - read: l; checked: image, decode; contributor selected B (cFlag) against the gamma example on 22 Dec 2026. *l'avoir* restored.
- plain c / gamma (151.21.14) - read: doubtful f; checked: image, decode; arc is similar to both exemplars, *offencive* remains a hole.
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
