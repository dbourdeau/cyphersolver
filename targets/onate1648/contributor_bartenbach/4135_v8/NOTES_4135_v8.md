# Catalogue 4135, fuller reading (key v8): notes

Follow-up to #1506 (read in part, 545 of 595 words by the count used there) and PR #1535. This corrects the filed
reading and extends it. **Read in part: 537 of 573 cipher words, 93.7%** (36 holes; every `[?word]`, supplied
letter and word resting on a doubtful sign counted as a hole). The filed reading, recounted by the same strict rule,
is about 90%. `docs/_check_reading.py`: clean share 0.584 with the file header (filed reading: 0.491 the same way).

## What changed from #1506

**Corrections** (values the margins of this unit contradict; found by an independent review):

| sign | filed | now | evidence |
|---|---|---|---|
| lun | plaza | junta | f044 "una junta del Reg.te Casanate", f045 "esta Junta tratando", f057 "junta-remos" |
| 162 | digo | pues | nine glossed places in five letters; 4137 folio "pues yo no dudo" |
| 166 | pues | quando | f058 "y quando yo llegue"; f041 "aunq.do" |
| mal | cuidado | España | seven places in four letters; *mal / le s* = "Españoles", same sequence glossed at f070 l19 |
| F/f | ministro | S. A. | 4137 folio, four places; p3 l1, l6, l10 confirmed on the image |

Also p1 l3: the decode is *en no m no ra r*, read as *en nom[x]rar*, not "en no nombrar". The crossed f carries both S. A.
and *ministro* (p3 l22 reads *siendo yo [?ministro]* once 38 = yo was settled on the image), so p3 l12 and l22 are marked.

**New values** (each glossed in another letter of the unit; both blind readers agree): 154 para que, 198 también,
165 quanto, 150 oficio, 199 tenga, 201 tanto, 163 particular, 2= dos, T después, et^4 dede, la^4 rara (f033
"considerara"), 193 secretario (f011 "con el S.rio Leguia"), vi fi (f010 "desconfianza"), fol dicho, 79 algun,
dul mucho, 110 + CR ella, lu ru, Z i, CR (writes -a after a word sign), the flat-footed caret *aunque* and the
underlined crossed f *S. A.* (4137 folio), / o (*mal / le s* = Españoles; 199 / = tengo). Sources for every entry
are in `key_v8.json`.

**Regent identified.** "el regente [?Caca]cho" (three times) is Giovan Camillo Cacace (Lat. *Cacacius*), president of
the Sommaria, who was provided to the Neapolitan regent's seat in the Council of Italy in Madrid and would not make the
journey to Spain: Magnati's letter of 26 Feb 1648 in Capecelatro, *Diario* II p. 364; DBI (Mazzacane 1972), which dates
the appointment and refusal to 1647; Giannone XXXVIII.4; Toppi 1666. The letter's "porque se dispensase la jornada a
España", "no se le dé posesión" and "esta plaça para otro sugeto" fit. 25^4 = *caca* is by the doubling rule only and no
source spells *Cacacho*, so the name stays marked (`REGENT_ID.md`).

## What it says

Summer 1648, after Naples was retaken. Through Secretary Leguía, Don Juan José of Austria's side tells Oñate that
Don Juan has agreed to put Regent Casanate on a junta he wants to form to examine the privileges to be granted to the
towns and communities; to keep Onofrio de Palma off it in favour of Don Gaspar de Soto, so that there would be two
Spaniards on it; to give the Golden Fleece to the Prince of la Roca with some income; to reward others; and to settle
with Regent Cacace so that his journey to Spain might be dispensed with. Oñate replies that since Don Juan wants the
junta he should issue the decrees; he agrees to the Fleece but only by the King's order; he would give no favours now,
when the kingdom's endowment needs the money, and would content the lesser people with money rather than offices.
Cacace's dispensation can be negotiated but not concluded: the King orders that unless he agrees to the journey he is
not to take possession of his seat. Leguía warns that Don Juan is being told Oñate wants to curb his plenipotentiary
authority; Oñate answers that Don Juan should do as he sees fit, that if consulted he will give his opinion, and that
Don Juan's ministers must use their powers with great moderation or the King will shorten their hand. He expects to be
slandered for it and so reports it to the King himself.

## Tests

- **Held-out (public freeze):** key v7 frozen on #1023 before frames 41-42 were decoded; pass, 0.666 and 0.667 against a
  bar of 0.634 and best controls of 0.300 and 0.292 (PR #1535). v8 adds values found after that test, so v8 itself has
  no held-out test; the frames that could serve were used by CraigVG's 4136 key or for v8's evidence.
- **In-sample check, v7 to v8** on the ten earlier readings of the glossed letters: nine improve, none worse.
- **4137 clear folio:** key v5 (built without it) 82.1%, best of 300 controls 22.3% (`4137_CHECK_CLEAR_FOLIO.md`).
- **Two independent reviews** (Claude Fable, not shown the authors' reasoning): `REVIEW.md` (on v7: not ready; its
  findings gave v8) and `REVIEW2.md` (on v8: ready with fixes; fixes applied).

## Transcription doubts

Checked by Charles Bartenbach V on zoomed crops and side-by-side sheets (`IMAGE_CHECKS.md`), against the decode and the
two blind readings.

- D (p1 l5, end) - read: d; checked: image, decode, transcription; small d with no tail: pueblos
- 3 (p1 l7, l23) - read: 3 (was Z); checked: image, transcription; the same full-height flat-topped 3 twice, not the p2 Z; [?f] by context
- 13 13 (p1 l10) - read: 13 13; checked: image, decode; not 17, so [?Díxome] stays marked
- deletion (p1 l19) - read: deletion (leaning); checked: image; se(r)uido stays marked
- E_ (p1 l22) - read: E_ (S. M.); checked: image, side-by-side with four S. M. signs; exact same
- 110 (p2 l10) - read: 110 (leaning); checked: image; [?ello] marked
- 25 2= (p2 l13) - read: 25 2= (was 28 7=); checked: image, decode; recados, dije
- it (p2 l14) - read: it (was ro?); checked: image, decode; dinero
- 65 (p2 l15) - read: 65 (was 68?); checked: image, decode; quedarían
- nil (p2 l18) - read: nil (was mil); checked: image, decode; regente
- n^- (p2 l20), n^' (p2 l24) - read: unresolved, leaning n with a mark; checked: image; holes
- 2d (p3 l5) - read: 2d; checked: image; the reviewer read id; [2d]tención stays a hole
- 65 (p3 l11) - read: 65 (was 63); checked: image, decode; lo que quisiese
- f (p3 l1, l6, l10, l12, l22) - read: the same crossed f (l12 smaller); checked: image, side-by-side with 4137; S. A. at l1, l6, l10; l12 and l22 marked
- 31 (p3 l25) - read: 31 (leaning); checked: image, decode (31 = he glossed six times); [?he] marked
- 27, CR 18 (p3 l27) - read: 27 (was a?), CR 18 (was 118?); checked: image, decode; noticia, muchas
- 38 (p3 l22) - read: 38 (was 88); checked: image, side-by-side with 3s and 8s; yo
- Z (p2 l17) - read: Z (the ruido sign); checked: image; y
- M (p2 l1, end) - read: M (was X?); checked: image; muy
- uc (p3 l2), ui (p1 l13) - read: unresolved, uu or uc at 50/50; checked: image; [?resistía] and [ui] stay holes
- Fil (p1 l13) - read: Fil, not "L il" (no stroke through the centre); checked: image; hole
- ab (p1 l11, end) - read: ab (was ato); checked: image, decode; renta
- el (p1 l9) - read: el (was D); checked: image, decode, margin f070 l19; Españoles

## Remaining gaps

- [87] (p2 l21, "posesión del [87]", context: the regent's seat) - blocker: no-key-material; in none of the 36 glossed frames transcribed in this unit
- [buc]es, [val], [ben]s, [len]nos, [Fil]ego, [197]n, Ob[xw]do, [Y], [4^T] - blocker: no-key-material; signs that occur only in 4135
- [?Caca]cho ×3 - blocker: no-key-material; doubling rule only; identification above
- [?tres] (3=) - blocker: no-key-material; numeral rule only, the one gloss is "tercio"
- [n^-]llane, Legui[n^'] - blocker: image; n with a mark, unresolved
- [?habría], [?embargo], [?esperando], [?razones], [?resistía], [?quisiese], [?calumniará], [?Díxome] - blocker: the decode is one letter or sign away (copyist's slip or a doubtful sign); not counted as read
- [?ello], [?he] - blocker: image (leaning answers)
- [?ministros], [?ministro] - blocker: one sign carries S. A. and ministro
- nom[x]rar, Ono[?f]rio, su[?f]ren, se(r)uido, [2d]tención, [?jus]tificada, [s], [ui] - blocker: image or a single sign

The original sent to Madrid may survive at Simancas (Secretarías Provinciales, Nápoles); it was not searched.

## Files

`reading_es.md`, `translation_en.md`, `decryption_lines_v8.txt` (unedited key output, line by line), `transcription/`
(the three pages as now read), `key_v8.json` (every value with its source; SHA-256 41fd5d62518799bd…), `IMAGE_CHECKS.md`,
`REGENT_ID.md`, `REVIEW.md`, `REVIEW2.md`. New glossed transcriptions used for evidence (frames 10-11, 33, 101, 102, 108,
112, 113, 137-139; two blind readers each) are in our working repository and can be added on request.

Credit: Charles Bartenbach V (GitHub: @cmerchant98), with Claude. Tools: Claude Opus 5.5 (key building, reading,
translation, tests); Claude Fable (blind transcriptions of frames 10-11, 33-139 and 41-42, both independent reviews,
the regent identification). Charles checked the doubtful signs on the images. No human specialist has checked the
reading word by word.
