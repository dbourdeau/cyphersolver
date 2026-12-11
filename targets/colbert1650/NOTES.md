# Colbert to Le Tellier, two relations from the siege of Bordeaux, 8/9 and 12 September 1650 (BnF Clairambault 460)

Status: read in part (10 Dec 2026). Read after matching with key from external sources: Tomokiyo's Le Tellier-Colbert
Cipher 1, with six sign values recovered from these two relations. 99 of 113 cipher words (8/9 Sept) and 82 of 91
(12 Sept), together 181 of 204 (88.7%); without the six September-only values 86 of 113 and 60 of 91. Every remaining
hole has an outside blocker (see `## Remaining gaps`), after the seven doubtful sign shapes were checked on the Gallica
images on 10 Dec 2026. Not in the catalogue (a new find, filed from issue #1550).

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

All six pass (none contradicts the November glosses or Tomokiyo). 38 words are flagged september_only (15 + 23), 36 of
them in the strict count; `h` alone carries 26 of the 38. `vz` (a) also has no gloss fit but is not flagged.
Still holes under the same rule: `vl` (u, one word: l'advis), `53` = fi (one word: deffioit), and the four 96 = re words
(the November glosses give 96 = ra, so re would be a correction).

**Counts: 99 of 113 (87.6%) and 82 of 91 (90.1%), together 181 of 204 (88.7%).** Without the six September-only values:
86 of 113 and 60 of 91. A stricter three-word minimum would drop L and ph (grand ×2, maistre, ignorance, all 12 Sept):
99 of 113 and 78 of 91. Read in part either way.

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
- 96 = re in Belliere, l'arrester, tiré and maistre (137.14) - blocker: no-key-material; the November glosses give 96 = ra, so re would be a correction; no September key material online (fr. 6884 not digitised)
- 53 = fi in deffioit (97.19) and `vl` = u in l'advis (97.18) - blocker: too-short; each value rests on one word
- unhooked 11 in l'artillerie (137.24) - blocker: too-short; the value ti for the unhooked form rests on this one word (the hooked form gives ti in another word)
- signs in the binding: e[scrit] (98.26), pie[ce] (100.18), maistr[e] (136.20), dernie[re] (138.07) - blocker: needs-physical-access; the signs run into the gutter of the bound volume and are not on the scan
- tanque for [?banque] (100.07) and ce for se (97.19) - blocker: no-key-material; the signs are clear and spell another word: the writer's slip, kept as a hole rather than emended
- hui[c]t (100.19) and coup (136.09) - blocker: no-key-material; checked on the image 10 Dec 2026: a clear 9 where c is wanted, and a dotless c with no value on the table
- entre[?p]rand (97.06), [?] and [?Tallon] (97.11), pr[?o]ffit (100.18), general (139.15) - blocker: illegible; checked on the Gallica images at full resolution 10 Dec 2026, the shapes stay ambiguous
- a decipherment of the time of either relation in BnF fr. 6884 - blocker: needs-physical-access; not digitised; Clément t. I nos. 18-22 and every "chiffr" passage, and Dumaine, searched by the contributor: no copy

Hole total: 14 + 9 = 23 = 204 - 181.

## Escalation
- [x] siblings: fr. 6885 ff. 6r-8v (the glossed November letter) used for the key; fr. 6884 (Colbert to Le Tellier, September 1650) not digitised, outside; Lasry's four Clairambault 460 targets are other ciphers.
- [x] clear-pages: no clear copy of either relation in Clairambault 460, in Clément t. I or in fr. 4209 (contributor); fr. 6884 not digitised.
- [x] known-keys: Tomokiyo's Le Tellier-Colbert Cipher 1 applied by the contributor; Cipher 1A (June 1650) and 2 (December 1650) are other tables.
- [x] print: Clément, *Lettres de Colbert* t. I nos. 18-22 read in full and every "chiffr" passage searched, Le Tellier's *Correspondance et papiers d'État* t. I (Dumaine) checked: no copy of either relation (contributor, issue #1550, 9-10 Dec 2026); Chéruel, Cosnac and Boscheron des Portes searched by the contributor.
- [x] key-rebuild: the six September-only values recovered from repeated words and counted under the two-word rule (10 Dec 2026); what is left rests on one word each or is contradicted by the November glosses.
- [x] retry: the seven doubtful shapes looked at again on the Gallica images at full resolution (10 Dec 2026) and regraded; no reading changed.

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
