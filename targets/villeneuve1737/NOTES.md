# Louis-Sauveur, marquis de Villeneuve → Jean Otter, 29 June and 19 August 1737, BnF Français 22225

Status: no write-up of our own (result by George Lasry, presented on docs/villeneuve1737.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 22225): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 6/6 pages transcribed; 5/5 cipher pages deciphered
- Ciphertext-only: Yes
- Sender: Louis-Sauveur, marquis de Villeneuve
- Recipient: Jean Otter
- Date: 29 June and 19 August 1737
- Key: 323 codes: 46 letter signs, 273 in nomenclature, 4 unidentified; 27 structurally inferred
- Ciphertext: 815 elements, 811 identified (99.5%)
- Contents: French commercial and diplomatic plans in Persia, including an approach to Chah Nadir and a consul at Ispahan; reports of Ottoman, Russian and Imperial military affairs. The June letter repeats the commercial instructions and discusses Otter’s journey, oriental languages and political work.
- Method category (our classification): key recovered from ciphertext-only; extent: complete

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 22225
Contents: French commercial and diplomatic plans in Persia, including an approach to Chah Nadir and a
consul at Ispahan; reports of Ottoman, Russian and Imperial military affairs. The June letter repeats the
commercial instructions and discusses Otter’s journey, oriental languages and political work.
6/6 pages transcribed; 5/5 cipher pages deciphered
Ciphertext-only: Yes
Sender: Louis-Sauveur, marquis de Villeneuve
Recipient: Jean Otter
Year: 29 June and 19 August 1737
Key: 323 codes: 46 letter signs, 273 in nomenclature, 4 unidentified; 27 structurally inferred
Ciphertext: 815 elements, 811 identified (99.5%)
Gallica f143r

Excerpt and Translation
Excerpt
f145v — beginning of the excerpt
f146r — cipher continuation and cleartext
J’ay fait icy le plu[s] de caresses que j’ay pu à Kerim Bey ; & quoique je n’aye pu avoir avec luy
aucune conférence, j’ay lieu d’estre content des disposition favorables qu’il a fait paroître pour
notre nation au personnes qui ont été luy parler de ma part. Il faut continuer de cultiver son amitié et
luy témoigner la satisfaction que j’ay des marques qu’il m’a donné de la sienne.
Translation
I have shown Kerim Bey as much favour as I could. Although I have been unable to confer with him, I
have reason to be pleased with the favourable disposition toward our nation that he showed to the
people who spoke to him on my behalf. You must continue to cultivate his friendship and tell him how
pleased I am with the signs he has given me of his own.

Excerpt
f145v
l’avenir un consul à Ispahan. Le raport que vous nous faires de ce que vous aures pu decourvrir
des disposition de ce prince à ce sujet doit estre accompagné d’un[e] relation exacte &
circonstanciee de la situation des affaires de Perse & de quelques refflection mesme sur le tour
que vous pouves prévoir qu’elle prendront, pour eviter que les demarches que [le] Roy pourroit
faire en cette occasion ne nous missent en conpromis
Translation
[…] in future? a consul at Isfahan. Your report on what you have been able to discover about this prince’s
intentions on that subject must be accompanied by an accurate? and detailed? account of the state of affairs
in Persia, and some? reflections? on the course you can? foresee they will take, so that any steps the King
might take on this occasion do not compromise us.

Excerpt
f143v — five completecipherlines
Je vous fis conn[oistre] avant votre depart d’icy qu’il conviendroit au intérêt de la France de
retablir le commerce que nous avions autrefois en Perse. Cette idée, qui ne venoit allors que de
moy, me paroît avoir esté goutée.
Translation
Before you left here I made [known] to you that it would be in France’s interest to re-establish the
trade we formerly had in Persia. This idea, which then came only from me, seems to have been
welcomed.
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b525150814/f310.item>

## Images

- `lasry_p014_3.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p012_1.png, p013_2.png, p015_4.png, p015_5.png, p016_6.png, p017_7.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b525150814/f310.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f143r = "a Constantinople ce 29 juin 1737", to M. Otter, clear opening; cipher sample from his f145v crop "287.227.288.320.419.138" -> 287 jay, 227 fait, ..., 138 de per his key table, consistent with "J ay fait icy le plu[s] de"; middle groups (288,320,419) on key pages not checked
- Verdict: **confirmed** (method key recovered from ciphertext-only, extent complete). The check is a sample, not a re-solution.
- Notes: Large 2-part-ish nomenclator (323 codes); 27 codes structurally inferred. Otter = Jean Otter, orientalist sent to Persia.

**23 Oct 2026, verification 5 (plain bar; research/reading_audit/VERIFY5_BRIEF.md)**: Lasry's excerpts written out alone as lasry_excerpt_reading.md (the report page had been scored): plain 0.6, explicit 1.0; failures are 1737 spellings (raport, refflection, allors), Kerim Bey and 'pu'. Rescored with research/reading_audit/v2_score.py (plain word-list share and explicit-hole share); both figures are in each entry's reading_review note. Keeps read.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF, extracted with `research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the full Readable text by folio). The page shows it at the top. Measured: whole text 0.985 (v10_relabel.measure), deciphered passages 0.996 (bare ? counted as unread). His status: 6/6 pages transcribed; 5/5 cipher pages deciphered. Outcome: read.

## Independent verification (22 Dec 2026, Jakub Frąckiewicz)

- **Scope & method:** Independent blind transcription of all five cipher folios of BnF Français 22225 from the Gallica OpenAPI IIIF v3 scans (`ark:/12148/btv1b525150814`, views `f311`–`f312` = fols. 143v–144r [29 June 1737] and `f314`–`f316` = fols. 145r–146r [19 August 1737]), frozen before unblinding `targets/villeneuve1737/` (`verification_kubafracek/blind_transcription.txt`, 6,327 bytes Unix LF, LF SHA-256 `fd7aac888f154d22588c6b160d2a3220269f534357b86c683b283314b48563f7`). AI-assisted verification with `Gemini Neon High`; no human palaeographer check. Because the digest is first published alongside the comparison in this pull request, the blind order rests on our own record.
- **Replay & match (`verification_kubafracek/compare_blind_kubafracek.py`):** Replaying the frozen blind tokens through George Lasry's published key sheets (`lasry/report/images/key_1.png`–`key_3.png`) and aligning against all 16 bold cipher spans of `lasry/report/readable.md` confirms Lasry's 815-element count, key, and full reading:
  - Aligned numeral match: **812 / 815 = 99.63%** (`f311` 206/206, `f312` 154/155, `f314` 141/141, `f315` 135/135, `f316` 176/178).
  - Over all 816 raw blind tokens (including one sublinear diacritic beneath `388` on `f315 L09` blindly read as `11?`): **812 / 816 = 99.51%**.
  - Strict numeral + underline/diacritic match: **809 / 815 = 99.26%**.
  - Zero unaccounted character diffs across all 16 spans (2,227 normalised characters) after the 4 documented token divergences.
- **Visual adjudication (5×–6× raw scan crops; see `verification_kubafracek/report.md`):**
  - *Blind slips (3):* `f312 L05 tok2` (`192?` vs ink `112` = `com` in `compties`), `f315 L09 tok14` (`11?` vs sublinear double-caret on `388` = `occasion`), and `f315 L07 tok12` (missed truncation underline on `455_` = `pou`).
  - *Blind slip, called ambiguous in the report (1):* `f316 L11 tok11` (`397` vs `337` = `mi` in `Niemirova`). The scan has `337` (maintainers' AI review, 22 December 2026).
  - *Mark missed by the check (1):* `f316 L03` has the same underline under `228` as under `133`. Neither the blind file nor the strict count (809/815) records it; *favorables* does not change (maintainers' AI review, 22 December 2026).
  - *Genuine discrepancies flagged for maintainers (2):*
    1. `f316` (fol. 146r) `L10 tok4`: ink clearly shows **`36`** (matching the scribe's open-curved `3` in `325` and `394`), probably `367` (`ni`) with the last digit left out, in `plé[ni]potenciaires`, rather than `96 ?` in `lasry/report/images/key_3.png`.
    2. `f315` (fol. 145v) `L02 tok13`: ink clearly shows a diagonal truncation underline **`133_`** (`cou`, dropping final `r` from `133` = `cour`, parallel to `46_` = `ave` and `48_` = `avoi`), yielding `decouvrir` rather than Lasry's `decourvrir`.
- Existing Lasry readings, key images, scores, and `reading_review` were left unchanged.
