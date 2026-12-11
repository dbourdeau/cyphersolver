# Colbert to Le Tellier, two relations from the siege of Bordeaux, 8/9 and 12 September 1650 (BnF Clairambault 460)

Status: in progress (filed 9 Dec 2026 from issue #1550 by CraigVG, Craig Vander Galien; not written up: the print check
of Clément's *Lettres de Colbert* t. I and of BnF fr. 6884 is owed, see Escalation, and the values fitted on these two
relations are not yet separated from the glossed ones in the count).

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
- **Prior art outside: one lead to follow.** Tomokiyo writes that the same cipher is used in Colbert to Le Tellier,
  Bourg, 17 September 1650, BnF fr. 6884 f. 109, *printed in Lettres de Colbert, tome i, no. 20* (Clément 1861). So
  Colbert's September 1650 letters to Le Tellier are in fr. 6884, and Clément printed at least one of them deciphered.
  Whether the relations of 8/9 and 12 September are also in fr. 6884 (as originals or copies) and printed in Clément t. I
  near no. 20 has to be checked before any claim of a first reading; the contributor says Clément was searched and
  that fr. 6884 is unexamined. archive.org downloads, Gallica and HathiTrust were not reachable from this session.
- **Count reproduced.** From `words.tsv`: the strict column gives 99 of 113 and 82 of 91, as claimed (mechanical key
  output 103 and 84). The contributor's replay script was not run here.
- **Fitted values.** 15 counted words of 8/9 September and 23 of 12 September use one of the six September-only sign
  shapes, whose values come from repeated words in these two relations, not from a gloss or Tomokiyo's table. Without
  them the counts would be 86 of 113 (0.761) and 60 of 91 (0.659). Whether they count as read (several contexts each)
  or as holes (values fitted on the text they read) is open; neither figure reaches the read bar, so the class is read
  in part either way.
- **Images.** Gallica view f55 (pp. 98-99) fetched through openapi.bnf.fr: p. 98 ll. 7 and 26-27 look as transcribed
  at 1500 px; no sign-level check was made.

## Remaining gaps
- the 14 + 9 holes of the contributor's strict count (96 = re words, the predicted 53 = fi, the ce/se repair, hidden or
  doubtful signs) - blocker: not-attempted; not yet reviewed sign by sign against the images here.
- prior reading in print or in fr. 6884 - blocker: not-attempted; Clément t. I and fr. 6884 not checked in this session.

## Escalation
- [ ] siblings: BnF fr. 6884 (Colbert to Le Tellier, September 1650; f. 109 is the Bourg letter of 17 September in
  this cipher) and fr. 6885 (the November key letter) - fr. 6884 not yet looked at.
- [ ] clear-pages: whether fr. 6884 holds a deciphered copy of either relation.
- [x] known-keys: Tomokiyo's Le Tellier-Colbert Cipher 1 applied by the contributor; Cipher 1A (June 1650) and 2
  (December 1650) are other tables.
- [ ] print: Clément, *Lettres, instructions et mémoires de Colbert* t. I (1861), letters around no. 20 (17 Sept 1650);
  the contributor reports Clément, Chéruel, Cosnac and Boscheron des Portes searched; to be confirmed here.
- [ ] key-rebuild: the six September-only shapes and 96.
- [ ] retry: after the above.

## Transcription doubts
- The contributor's `cvg/0809sept/TRANSCRIPTION_DOUBTS.md` and `cvg/12sept/TRANSCRIPTION_DOUBTS.md` list the doubtful
  signs; not yet checked here against the images.
