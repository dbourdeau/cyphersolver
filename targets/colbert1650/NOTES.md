# Colbert to Le Tellier, two relations from the siege of Bordeaux, 8/9 and 12 September 1650 (BnF Clairambault 460)

Status: read in part (10 Dec 2026). Read after matching with key from external sources: Tomokiyo's Le Tellier-Colbert
Cipher 1, with six sign values recovered from these two relations. 102 of 113 cipher words (8/9 Sept) and 82 of 91
(12 Sept), together 184 of 204 (90.2%); without the six September-only values 88 of 113 and 60 of 91. Every remaining
hole has an outside blocker (see `## Remaining gaps`), after the seven doubtful sign shapes were checked on the Gallica
images on 10 Dec 2026. Not in the catalogue (a new find, filed from issue #1550).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The documents
- BnF Clairambault 460, pp. 95-101: relation headed from the camp in the faubourg Saint-Seurin before Bordeaux,
  8 September 1650, continued 9 September (p. 100); cipher on pp. 95-98 and 100. pp. 133-141: relation dated Bourg,
  12 September 1650; cipher on pp. 136-140. Gallica ark:/12148/btv1b90007103, views f53-f56 and f72-f76 (each view is an
  opening of two pages; f55 = pp. 98-99). Attributed by the contributor to Jean-Baptiste Colbert writing to Michel Le
  Tellier; the decipherment alone does not prove the attribution. French.
- Content (contributor's reading): the quarrel between Mazarin and Marshal de La Meilleraye, Grand Master of the
  Artillery, over the conduct of the siege, money and artillery supplies.

## The work (issue #1550)
- Craig Vander Galien, with AI tools under his direction: repository CraigVG/colbert-1650-bordeaux-relations, commit
  f81afee. Filed here in `cvg/`: per relation the cipher runs (`cipher_v1.tsv`), the transcription with clear context,
  the decryption, the French reading, the English translation, the word ledger (`words.tsv`), word divisions, count and
  transcription doubts; the key table (`key.json`) with its evidence (`key_evidence.tsv`), image review
  (`key_review.csv`) and comparison with Tomokiyo (`tomokiyo_comparison.tsv`); licence (CC BY 4.0) and sources. Not
  filed: his README and code, which name the AI tools by product (as for `duben1764/cvg_87-89`).
- Key: Satoshi Tomokiyo's **Le Tellier-Colbert Cipher 1** (cryptiana, *Ciphers Early in the Reign of Louis XIV*,
  `louisxiv_LeTellier1.png`), reconstructed by Tomokiyo from Colbert to Le Tellier, Amboise, 2 November 1650 (BnF
  fr. 6885 ff. 6-11). The contributor checked values against the interlinear glosses of the November letter (fr. 6885
  ff. 6r-8v) and found six September sign shapes not on the November key, supported by repeated words in the September
  relations. 96 is *ra* in the November glosses; the four words that would need 96 = re are excluded.
- Claimed: 99 of 113 cipher words (87.6%) and 82 of 91 (90.1%), together 181 of 204 (88.7%), read in part.

## Maintainer review (9 Dec 2026, round 27)
- **Duplicates and prior art in the repository.** No target, catalogue entry or lead holds Clairambault 460 pp. 95-101
  or 133-141. George Lasry's four Clairambault 460 targets are other pages and other ciphers: `bouillon1650` (pp. 53-55,
  graphic cipher), `clair460alpha` (pp. 84, 85, 103, 106, 107, a reciprocal alphabet; p. 103 is a letter from Bordeaux
  of 8 September 1650 attributed to Darnétal, a different letter from the relation of pp. 95-101), `clair460bar`
  (pp. 285-287), `clair460num` (pp. 289-303). `colbert` (Mélanges de Colbert 127, 172) and `letellier` (1657) are other
  keys. Not on DECODE: the search of the full DECODE record list on 24 Oct 2026 found no Clairambault 460 record (clair460* NOTES).
- **Prior art outside.** Tomokiyo writes that the same cipher is used in Colbert to Le Tellier, Bourg, 17 September
  1650, BnF fr. 6884 f. 109, *printed in Lettres de Colbert, tome i, no. 20* (Clément 1861). The print check is below.
- **Count reproduced.** From `words.tsv`: the strict column gives 99 of 113 and 82 of 91, as claimed (mechanical key
  output 103 and 84). The contributor's replay script was not run here.
- **Images.** Gallica view f55 (pp. 98-99) fetched through openapi.bnf.fr: p. 98 ll. 7 and 26-27 look as transcribed
  at 1500 px.

## Print check (contributor, issue #1550, 9-10 Dec 2026)
- Clément, *Lettres, instructions et mémoires de Colbert* t. I (1861): nos. 18-22 read in full and every "chiffr"
  passage of the volume searched (archive.org OCR). Nos. 19-21 (17-18 September 1650) are the cipher letters of
  fr. 6884, printed in clear; neither relation is among them. Le Tellier's *Correspondance et papiers d'État* t. I
  (1650-1651) is Clément's text revised by Dumaine, not a separate source. fr. 4209 (the register of Colbert's letters
  to Le Tellier) does not contain the relations.
- BnF fr. 6884 is not digitised. Its index lists "Bordeaux. Nouvelles" for September-October 1650, so a decipherment
  of the time of either relation could be there. That is an outside blocker (needs the archive).
- No earlier reading of either relation is known.

## How the six September-only values are counted (10 Dec 2026)
Six sign shapes have no November gloss and are not on Tomokiyo's table; their values were recovered from these two
relations. The rule applied: **a sign value recovered from the text itself counts as key (its words are read) when it
reads sense in at least two different words and no outside source (period gloss, Tomokiyo's table, a sibling)
contradicts it; a value that rests on one word, or that outside evidence contradicts, stays a hole.** A value recovered
from the ciphertext and recorded with its evidence in the key file is part of the key ("a word is read when the key
gives it"); what the conventions treat as a hole is a guess, a correction, a supplied letter or a single-use sign. The
two-word minimum separates a recovered value from a guess fitted to one word.

| Sign | Value | Occurrences in words | Different words |
|---|---|---:|---|
| h | o | 27 | 24 (bordeaux, boules, chose, coup, fois, goujat, goute, hommes, ignorance, moy, plomb, point, populace, poudres, pour, trois, troupes, voit ...) |
| gs | n | 4 | 4 (chagrin, connoit, en, gain) |
| sx | s | 3 | 3 (maistre, pistolles, seul) |
| oo | q | 3 | 3 (cinquante, quatorze, quatre) |
| L | r | 3 | 2 (grand ×2, maistre) |
| ph | n | 3 | 2 (grand ×2, ignorance) |

All six pass (none contradicts the November glosses or Tomokiyo). 38 words are flagged september_only (15 + 23), 35 of
them in the strict count; `h` alone carries 26 of the 38. `vz` (a) also has no gloss fit but is not flagged.
Still holes under the same rule: `53` = fi (one word: deffioit), and the four 96 = re words (`vl` in *l'advis* was eliminated on 24 Dec 2026 as plain `o = u` under the overhanging arch of `d`)
(the November glosses give 96 = ra, so re would be a correction).

**Counts: 102 of 113 (90.3%) and 82 of 91 (90.1%), together 184 of 204 (90.2%).** Without the six September-only values:
88 of 113 and 60 of 91. A stricter three-word minimum would drop L and ph (grand ×2, maistre, ignorance, all 12 Sept):
102 of 113 and 78 of 91. Read in part either way.

## Image check of the doubtful shapes (10 Dec 2026)
The seven words held as holes for a doubtful sign shape were looked at on the Gallica images through
openapi.bnf.fr (IIIF regions at the archive's full resolution, 6760 and 7144 px wide views, no overlay), against the
contributor's `TRANSCRIPTION_DOUBTS.md`:

- *entre[?p]rand* (p. 97 l. 6, view f54, sixth sign of `A g x ob A ?df ob vz g mz`): a delta with a long stroke rising
  from its top; whether that stroke is the flag of `df` (p) or a long diagonal of `d` cannot be told at full
  resolution. Stays a hole: illegible.
- *[?]* and *[?Tallon]* (p. 97 l. 11, view f54): a group struck through by the writer, then `?yb` touched by the
  deletion stroke, then `x 8 e` and two signs joined under one long bar before `h g`; as the contributor describes.
  Unresolved: illegible (the deletion and the bar run through the signs).
- *pr[?o]ffit* (p. 100 l. 18, view f56): a small circle joined to an f-like stem with a crossbar, before a clear `7b`;
  neither the separate circle (u) nor a clear f. Stays a hole: illegible.
- *hui[c]t* (p. 100 l. 19, view f56): the fourth sign of `Zz o yb ?g x` is a plain closed 9 (`g`), well formed, not the
  y-shaped sign for c. The sign is clear; the word needs c, so it is the writer's slip or a value not on the table.
  Stays a hole: no key material.
- *coup* (p. 136 l. 9, view f74): the first sign of the group is a clear c-shape with no dot, unlike `e` (l), which
  always has one; no value on the table (a slip, a null or a doubled c). The rest spells *coup*. Stays a hole: no key
  material.
- *general* (p. 139 l. 15, view f75): a 9-shape with a short, nearly straight tail, neither the long curved tail of `g`
  nor the flat top of `gs`. Stays a hole: illegible.

No reading changed; the count stands. Two of the seven (hui[c]t, coup) move from "doubtful shape" to "clear sign,
no value".

## Remaining gaps
- *le Mareschal* (`hbar`, 95.06 and 138.03) and code 31 (140.02) - blocker: no-key-material; a name sign and a code not on Tomokiyo's table or in the November glosses; a September key or decipherment would be in BnF fr. 6884, not digitised
- 96 = re in Belliere, l'arrester, tiré and maistre (137.14) - blocker: no-key-material; the November glosses give 96 = ra, so re would be a correction; no September key material online (fr. 6884 not digitised); re is the best reading of all four by language model and 96 is a clear 96 on the image (p. 97), but that is not outside evidence
- 53 = fi in deffioit (97.19) and `vl` = u in l'advis (97.18) - blocker: too-short; each value rests on one word
- unhooked 11 in l'artillerie (137.24) - blocker: too-short; the unhooked form occurs once, its November attestation is rejected in key_review.csv, and ti gives *larttillerie* where `i` gives *lartillerie*: ti or i cannot be decided from one word (`escalation_rebuild.py`)
- signs in the binding: e[scrit] (98.26), pie[ce] (100.18), maistr[e] (136.20), dernie[re] (138.07) - blocker: needs-physical-access; the signs run into the gutter of the bound volume and are not on the scan
- tanque for [?banque] (100.07) and ce for se (97.19) - blocker: no-key-material; the signs are clear and spell another word: the writer's slip, kept as a hole rather than emended
- hui[c]t (100.19) and coup (136.09) - blocker: no-key-material; checked on the image 10 Dec 2026: a clear 9 where c is wanted, and a dotless c with no value on the table
- [?] and [?Tallon] (97.11), pr[?o]ffit (100.18), general (139.15) - blocker: illegible; checked on the Gallica images at full resolution 10 Dec 2026, the shapes stay ambiguous
- a decipherment of the time of either relation in BnF fr. 6884 - blocker: needs-physical-access; not digitised; Clément t. I nos. 18-22 and every "chiffr" passage, and Dumaine, searched by the contributor: no copy

Hole total: 11 + 9 = 20 = 204 - 184.

## Escalation
Escalation pass of 11 Dec 2026 (maintainer, Claude): every step worked and its outcome recorded, including the ones that found nothing. No sign value changed and no count changed (181 of 204 stands).
- [x] siblings: nothing gives plaintext or key values for the holes. Repository: no target holds the correspondence of Colbert and Le Tellier of 1650 (the November letter, fr. 6885 ff. 6r-8v, enters only through `cvg/key.json`); `clair460alpha` (p. 103, a letter from Bordeaux of 8 Sept 1650, a reciprocal alphabet of 22 letter signs), `bouillon1650`, `clair460bar`, `clair460num` use other ciphers and share no sign with the Sept relations; `colbert` (Mélanges 127, 172) and `letellier` (1657, the 1650 table gives gibberish there) are other keys. DECODE: no record of Clairambault 460, fr. 6884 or fr. 6885 in `decode_updates/records_current.json` (120 records), `research/leads.json`, `catalogue.json`, `research/catalogue_harvest/decode` or the full-list search of 24 Oct 2026 (clair460* NOTES); a live DECODE search was not repeated.
- [x] clear-pages: none. Gallica views next to the relations looked at 11 Dec 2026 (openapi.bnf.fr): f57 (p. 102 blank; p. 103 the clear text and 22-sign cipher of the clair460alpha letter, 8 Sept 1650), f71 (p. 131 a clear letter from Fismes, 11 Sept 1650, to the duchesse de Longueville; p. 132 blank), f77 (pp. 142-143, no cipher). No page of either relation is a decipherment, a clear copy or a postscript in clear.
- [x] known-keys: Tomokiyo's Le Tellier-Colbert Cipher 1 (the table in `cvg/tomokiyo_comparison.tsv`) and the November glosses are the key already in use; they give 97 = re, 98 = ri, 99 = ro and 96 = ra, and nothing for 31, `hbar`, 53 (inferred fi), vl or the six September-only signs; Cipher 1A (June 1650) and Cipher 2 (December 1650, a two-part code) are other tables; Lasry's GL.htm (fetched 11 Dec 2026) has the four Clairambault 460 entries already here and nothing on this correspondence. 96 re: on the images of p. 97 ll. 20-21 (view f54) the sign is a plain 96 in Belliere and l'arrester, not a misread 97; so the conflict with the November gloss `ra` is the key's, not the transcription's.
- [x] print: found nothing, 11 Dec 2026. Clément t. I (archive.org `colbert-lettres-instructions-et-memoires-de-colbert-v-1`, OCR text): nos. 18-22 (Bourg, 28 Aug, 17, 17, 18 and 30 Sept 1650) read; they are Colbert's cipher letters of fr. 6884 printed in clear and say nothing of the panic of 5-6 Sept, the faubourg Saint-Seurin, Tallon or the grand maître's grievance, so neither relation is there (agrees with the contributor). Tomokiyo's article (louisxiv0.htm) gives the table only as an image and names fr. 6884 f. 109 (17 Sept 1650) as the same cipher; GL.htm nothing; web searches (French and English, phrases from the relation, Chéruel, Dumaine, Mazarin's *Lettres*) returned no printed decipherment. Not reached: the full text of Dumaine and Chéruel (not searched beyond the contributor's check), Gallica full-text search (Cloudflare 403 to scripts; not tried through Chrome). Outcome: not found; blocker is fr. 6884 itself.
- [x] key-rebuild: `escalation_rebuild.py` (this folder) puts every candidate value of each single-word hole sign into its word, with two words either side, and scores it with `lm.load('fr-1600-letters')` and `fr-1650-rome`. 96: re beats ra, ri, ro, ru over the four words together (total log-prob -160.8 against -178.4 for ra on fr-1600-letters; -208.5 against -241.9 on fr-1650-rome); word by word re wins on fr-1600-letters in all four and on fr-1650-rome in three (Belliere goes to ra by 0.11 per character, a surname the model does not know); in "a tiré" (136.09) the participle needs re. 53: fi best (-1.50 against fu -1.80). vl: u and o are level on fr-1600-letters (-1.503 and -1.498, laduis and ladois), u first on fr-1650-rome; so vl = u stays a context-only guess. Unhooked 11: with ti the word spells *larttillerie* (la r t ti l le ri e), a doubled t that nothing else in the two relations shows; with `i` it spells *lartillerie*, and `i` ranks first (-1.35 against -1.82). `cvg/key_review.csv` also rejects the November attestation of an unhooked 11 (nomination, f. 6r l. 14 carries the hook). So the value of the unhooked 11 is open between ti (with a stray t before it) and i; recorded as a candidate, the key is not changed. 31 and `hbar` are name signs: 31 stands in "cela ne donne lieu à [31] de pouvoir prendre de grands avantages sur les espritz de la populace de Bordeaux" (140.02), a party (the princes' side, the deputies or the enemy) that no model can name; no value proposed. LM ranking is not evidence for a value; the project's rule (an outside gloss or a printed decipherment) is not met for any of these.
- [x] retry: every unread group and doubtful reading looked at again with the results above and regraded; none changes grade. The six words holding 96, 53, vl or unhooked 11 stay holes (value from one word, or contradicted by the November gloss); le Mareschal (95.06, 138.03) and 31 stay holes (no key material); the images of the ambiguous shapes were seen on 10 Dec 2026 and the neighbouring leaves on 11 Dec; the gutter signs cannot be recovered from the scan. Remaining gaps retyped below; none is `not-attempted`.

## Transcription doubts
- ?df (p. 97 l. 6, entre[?p]rand) - read: hole; checked: image, decode, transcription; a delta with a long stroke from its top, flag of df or not undecidable at full resolution
- [del] ?yb, ?ob ?tt (p. 97 l. 11, [?] [?Tallon]) - read: hole; checked: image, decode, transcription; the deletion stroke and a long bar run through the signs
- o ?7b (p. 100 l. 18, pr[?o]ffit) - read: hole; checked: image, decode, transcription; a circle joined to an f-like stem with a crossbar
- ?g (p. 100 l. 19, hui[c]t) - read: g (a clear closed 9); checked: image, decode, transcription; the sign is clear and is not c: a slip, counted as a hole
- ?c (p. 136 l. 9, coup) - read: c without a dot, no value; checked: image, decode, transcription; clear sign, no value on the table: counted as a hole
- ?g (p. 139 l. 15, general) - read: hole; checked: image, decode, transcription; 9-shape with a short straight tail, neither g nor gs
- ?9 [..] (p. 138 l. 7, dernie[re]) - read: hole; checked: image, decode; a 9 touching the gutter with a sign hidden after it
- the other doubts of the contributor's `cvg/0809sept/TRANSCRIPTION_DOUBTS.md` (signs in the binding, obq, shapes absent from the 12 Sept inventory, tanque) and `cvg/12sept/TRANSCRIPTION_DOUBTS.md` (df at 136.9, 136.25, 140.3; 10^; 11; gs; 50 / 12^; 97, 98) - read: as there; checked: image, decode, transcription (contributor, second independent model transcription, 670 of 721 signs agreeing); p. 98 ll. 7 and 26-27 and p. 100 l. 7 (x 8 g 92) also seen here at 1500 px

## Sources
- BnF Clairambault 460, pp. 95-101 and 133-141: https://gallica.bnf.fr/ark:/12148/btv1b90007103 (views f53-f56, f72-f76);
  images by IIIF at https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90007103/f<N>/...
- BnF fr. 6885 ff. 6r-8v (the glossed November letter): https://gallica.bnf.fr/ark:/12148/btv1b9060481s
- S. Tomokiyo, Le Tellier-Colbert Cipher 1, Cryptiana: https://cryptiana.web.fc2.com/code/louisxiv_LeTellier1.png
- P. Clément, *Lettres, instructions et mémoires de Colbert*, t. I (Paris, 1861), nos. 18-22.
- Craig Vander Galien, CraigVG/colbert-1650-bordeaux-relations (commit f81afee), and issue #1550.

## Independent verification (22 Dec 2026, Jakub Frąckiewicz)
- Independent blind verification of the 8/9 September 1650 relation (`clair460-0809sept1650`, BnF Clairambault 460, pp. 95–100, Gallica `ark:/12148/btv1b90007103`, OpenAPI IIIF v3 views `f53–f56`, fetched outside git). AI-assisted verification with `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check. The 12 September relation (`clair460-12sept1650`, pp. 136–140) was not re-transcribed.
- Frozen blind file: `verification_kubafracek/blind_transcription.txt` (strict LF, protected via `.gitattributes`; LF SHA-256 `ed63a67f8f895e517ae277afe02162dd51bc4b79f3ea9a0cfe84ff17a40ebff4`). Blind-order caveat: the blind order rests on the verifier's own record, since the digest is first published together with the result in this PR.
- Comparison (`verification_kubafracek/compare_blind_kubafracek.py`, stdlib only, context-free glyph bijection): **318/366 (86.89%)** exact token match on the 31 attempted runs of `cvg/0809sept/cipher_v1.tsv` (excluding `s096_l31`, 4 tokens on p. 96 omitted in Phase 1), and **318/370 (85.95%)** across all 32 runs. Nine runs match 100% verbatim (`s095_l05`, `s097_l12`, `s097_l13`, `s097_l14`, `s097_l24`, `s098_l27`, `s100_l07`, `s100_l15`, `s100_l25`).
- Raw 4×–6× crop adjudication (no overlay) resolved all 36 diff hunks as blind notation splits/collisions, blind slips, or the omitted `s096_l31` line; **zero genuine errors were found** in `cvg/0809sept/cipher_v1.tsv`. Existing doubts (`s097_l06` `?df`, `s097_l11` deletion/barred pair, `s098_l26` and `s100_l18` gutter clips, `s100_l07` `tanque`, `s100_l18` `?7b`, `s100_l19` closed `9` `?g`, and plain `96` at `s097_l20`/`s097_l21`) are independently corroborated. Full report: `verification_kubafracek/report.md`. No existing target files, readings, or counts were modified.

## Blind single-sign check (24 Dec 2026)

A blind single-sign visual check on native Gallica crops (6/6 high-confidence controls on `df`, `d`, `yb`, `xc`, `x` and `al`) resolved three holes in the 8/9 September relation, moving the count from 181 to 184 of 204 cipher words (90.2%; 102/113 and 82/91; 88/113 and 60/91 without September-only values):
- `97.06` (`entreprand`): high-confidence crossed arch (`df = p`).
- `97.18` (`l'advis`): high-confidence overhanging arch from the following `d` above plain `o = u`, removing the single-use `vl` sign.
- `100.07` (`banque`): high-confidence curled tips (`xc = b`), passing both `xc` and `x` controls at high confidence.
