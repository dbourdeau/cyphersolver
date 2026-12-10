# Numbers in Aphra Behn’s Antwerp letters of 31 August and 17 September 1666

Status: read from existing decipherment, complete (maintainers' review, round 33, 10 Dec 2026). 9 read of 9 total cipher words (7 standing and 2 cancelled name numbers). Contributed by @minimumnz with OpenAI Codex (PR #1674, claim #1672).

**Catalogue 471. All seven uncancelled numeric groups in the two specified letters have published readings.** Two further groups are legible beneath cancellation strokes. Taylor Editions (Oxford, 2025) presents the manuscripts and transcriptions of both letters. Brice Dudout identified the edition for the catalogue on 27 October 2026. The scope here is the two passages identified by EMLO, including their continuations. The other seven letters in the catalogue description form the comparison series. [Catalogue brief](https://cyphersolver.com/solve/471.html) · [Oxford document 5](https://editions.mml.ox.ac.uk/editions/behn-d5/) · [Oxford document 10](https://editions.mml.ox.ac.uk/editions/behn-d10/)

| Number | Person | Manuscript evidence |
| --- | --- | --- |
| 159 | William Scot, also called Celladon | On 155r Behn assigns the number to Mr Sᵗ. In a cancelled postscript on 156r she repeats it beside his abbreviated alias. [155r](https://editions.mml.ox.ac.uk/images/editions/behn-d5/SP-29.169-f.155r_D5.jpg) · [156r](https://editions.mml.ox.ac.uk/images/editions/behn-d5/SP-29.169-f.156r_D5.jpg) |
| 160 | Aphra Behn | Behn assigns this to herself immediately after 159 on 155r. The cancelled lines repeat the pairing. Albert Helman explicitly gives both numbers in print. [Manuscript](https://editions.mml.ox.ac.uk/images/editions/behn-d5/SP-29.169-f.155r_D5.jpg) · [Helman, 1982, p. 5](https://www.dbnl.org/tekst/_maa003198201_01/_maa003198201_01_0094.php) |
| 38 | Bampfield | Behn uses 38 on 155v. The name is supplied in the digital edition. On 16r of the September enclosure a decoder wrote the surname above 38, as on 209r of the earlier letter. Bampfield follows Oxford’s spelling. [Target, 155v](https://editions.mml.ox.ac.uk/images/editions/behn-d5/SP-29.169-f.155v_D5.jpg) · [Sibling, 16r](https://editions.mml.ox.ac.uk/images/editions/behn-d11/SP-29.172-f.16r_D11.jpg) · [Sibling, 209r](https://editions.mml.ox.ac.uk/images/editions/behn-d2/SP-29.167-f.209r_D2.jpg) |

## Evidence for the count

The [August alignment](d5.tsv) and [September alignment](d10.tsv) give each code as photographed, its status, its referent and a short description of the surrounding passage. Line numbers count Oxford’s XML line breaks from one on each folio. The August letter has three standing occurrences and two cancelled repetitions. The September letter has four standing occurrences of 159. Cipher coverage is 7/7 standing or 9/9 including the cancellations. The denominators exclude dates, foliation and numbers written on other sheets visible at the edge of the photographs.

- On 156r the last two numbers are plain text inside the XML deletion element. Counting only the numeric cipher tags misses the cancelled assignments. [Postscript image](https://editions.mml.ox.ac.uk/images/editions/behn-d5/SP-29.169-f.156r_D5.jpg) · [August XML](https://editions.mml.ox.ac.uk/staging/behn-d5.xml)
- On 15Ar the fourth instance of 159 introduces the person who cannot visit Behn at her lodging. The XML contains the reading *Scot*, assigned to the undeclared witness `#decode`. The other three use the declared `#decoded`. The viewer selects the witness by exact identifier, which hides this last name in its Decoded view. [15Ar image](https://editions.mml.ox.ac.uk/images/editions/behn-d10/SP-29.172-f.15Ar_D10.jpg) · [September XML](https://editions.mml.ox.ac.uk/staging/behn-d10.xml) · [Viewer implementation](https://editions.mml.ox.ac.uk/js/ecep.functions.js)

## Reproduction and credit

Download the August and September XML files linked above. Run `python check.py path/to/behn-d5.xml path/to/behn-d10.xml` from this folder to compare the two alignments against the base witness, including the two cancelled occurrences. Open the linked manuscript images to check the assignments and cancellation strokes. Oxford describes W. J. Cameron’s 1961 edition as the base for its transcription. This contribution verifies existing readings. A second model first counted seven tagged groups, then checked the postscript against its image and confirmed the nine physical occurrences. Credit for the edition belongs to Taylor Editions. Its XML is available under CC BY-SA 4.0, and the manuscript photographs are hosted by Oxford under licence from The National Archives.

## Remaining gaps

All occurrences of the three numbers in the two named letters are accounted for. The digital display omission on 15Ar affects how a reader retrieves the published name.

## Transcription doubts

- 159, 160 (156r, cancelled postscript) - read: 159, 160 under the strokes; checked: image (contributor and a second model), transcription (Oxford TEI, plain digits inside the deletion); legible under the cancellation.
- 159 (15Ar, fourth occurrence) - read: 159 = Scot; checked: image (contributor), transcription (Oxford TEI, reading under the undeclared witness `#decode`); the name is in the XML, hidden only in the viewer's Decoded view.
- none other: the numbers are written in clear arabic figures in otherwise plain letters.

## Maintainers' review (round 33, 10 Dec 2026)

Checked by Claude (Opus 5.5) for the maintainers.

- The two alignments, the key and `check.py` were read against the claims: 5 occurrences in the August letter (3
  standing, 2 cancelled), 4 in the September letter (all standing), three numbers (38, 159, 160). 159 and 160 are set
  by Behn herself on 155r, so they are not cipher readings of anyone's: the letter gives them. 38 = Bampfield rests on
  the decoder's interlinear glosses in two sibling letters (SP 29/172 f. 16r, SP 29/167 f. 209r).
- The Oxford XML, the photographs and Helman (dbnl.org) could not be opened from this session (proxy), so `check.py`
  was not re-run here and the counts rest on the contributor's replay and his second-model image check. This is a
  limit of this session, not of the sources: anyone can re-run `check.py` on the two linked XML files.
- Outcome: read from existing decipherment (Taylor Editions 2025; Helman 1982 for 159 and 160), complete, nothing
  open. What the work adds: the scope and count of the occurrences, the two cancelled repetitions, and the `#decode`
  witness slip that hides one *Scot* in Oxford's viewer. Catalogue 471 comes out of the catalogue. The other seven
  letters in its description are already decoded interlinear or carry the symbol key (EMLO), as the entry said.
- Not a DECODE record; no queue entry.
