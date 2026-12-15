# Averardo Serristori to Cosimo I, Rome, 9 April 1554 (catalogue 2341)

Status: read in part, open avenues.

**The 80.44% word count applies only to the edited c. 193v.** It contains 1,927 of the dispatch’s 4,446 figures (43%). The larger c. 193r (2,218 figures) and the three shorter passages have literal decodes only. A separate transcription of four lines and contemporary correspondence support the provisional reading of c. 193v.

Archivio di Stato di Firenze (ASF), Mediceo del Principato 425, cc. 192v–195r. The figures on cc. 193r–v make up one insert. There are three other figure passages amid clear text. The entire cipher body, 54 lines on five folios, is transcribed. [Catalogue 2341](https://cyphersolver.com/solve/2341.html) · [C. 192v](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=576373&ua=425) · [C. 193r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=576374&ua=425) · [C. 193v](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=576375&ua=425) · [C. 194r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=576376&ua=425) · [C. 195r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=576378&ua=425)

## Method and evidence

Key recovered based on adjacent plaintext. The adjacent plaintext is the interlinear decipherment **on the separate 1552 insert**, ASF MdP 410 c. 1006r. The inventory attributes the insert to Serristori provisionally. The catalogue pointed to it. Aligning its figures with the gloss gave starting values. Recurring stretches of cipher on c. 193r extended the table. The working table B was refined using both sides of c. 193, and a four-gram Italian letter model selects unit boundaries and polyphonic values. The system combines single letters, syllables, word signs and nulls in one-, two- and three-figure units. The replay keeps the last of the two assignments for 56. There are 86 distinct entries in table A and 100 in table B. [Inventory V, printed p. 224](https://archiviodistatofirenze.cultura.gov.it/asfi/fileadmin/risorse/allegati_inventari_on_line/s27-5_carteggio_universale_v_inv.pdf)

On c. 193v, A assigned 1,819 of 1,927 figures. 468 of 1,421 eligible output letters fell in matched vocabulary substrings, versus maxima of 48 and 41 in 200 key shuffles and 200 figure shuffles respectively. The stricter shuffle fixing the gloss assignments reached at most 141. These are language scores. The available Git record contains A and its verso output in the same snapshot, so the claimed pre-decode freeze cannot be verified. The independent model transcription of four consecutive lines included 371 figures. A assigned 350 of those figures and matched 80 of 273 eligible letters.

B assigns 1,872 of 1,927 figures on the verso. The 971 selected units include 35 unvalued units. The revised reading follows a separate collation of the verso, with 1,874 figures assigned and 31 open units among 970. It reads **292 of at least 363 cipher words (80.44%)**, one word above the 80% threshold of 291. The 71 holes include the seven doubtful word tokens in the capitalized brackets, including [?Marta]. Ink obscures the 4 in its 42. The counter splits each V.E. into two words and counts each bare gap as one. Some gaps span more than one word, so the share of the leaf actually read is lower. The Italian and English versions preserve the gaps. The literal decode records all five folios. In the separate qualified view, brackets also enclose every model-selected dot-dependent value, the disputed 03 and 81, and all unvalued units. The count covers c. 193v only. Doubtful capitalized words carry an explicit question mark so the counter treats them as holes.

## Decoder and training texts

The decoder keeps `italian_model.npz` to reproduce the published cuts. With the same key, beam and penalties, [a comparison](compare_model.py) using the shared `it-cinquecento` model at orders 1–4 without spaces changes 23 of 54 literal lines. On c. 193v L13 it groups the figures as `88 13 68 58` in place of `8 81 36 85 8`. That removes the boundary after the marked 8 at figure 80 needed for *comparso*. Run `python targets/serristori1554/compare_model.py` from the repository root. The separate whole-cipher statistical tests use `it-cinquecento`.

The bundled model uses Witten–Bell interpolation on letters without spaces. The following files supplied the training text.

- [Canestrini, *Legazioni di Averardo Serristori* (1853)](https://archive.org/download/bub_gb_eAY_I94htiwC/bub_gb_eAY_I94htiwC_djvu.txt), `bub_gb_eAY_I94htiwC_djvu.txt` (local copy `serristori_legazioni.txt`), lines 1,766–16,317 inclusive, counted three times. The later letters from May 1554 onward were excluded.
- Each Project Gutenberg file was counted once. The texts were Manzoni, *I promessi sposi* ([pg45334.txt](https://www.gutenberg.org/ebooks/45334)), Machiavelli, *La mandragola, La Clizia, Belfagor* ([pg56498.txt](https://www.gutenberg.org/ebooks/56498)) and Villari, *Niccolò Machiavelli e i suoi tempi*, volumes I–III ([pg61704.txt](https://www.gutenberg.org/ebooks/61704), [pg61705.txt](https://www.gutenberg.org/ebooks/61705), [pg61706.txt](https://www.gutenberg.org/ebooks/61706)).

## Reading the marks

The superscript mark is transcribed as ^ after the group. Figure positions count from one in each written row. The full five-folio replay remains available alongside the revised verso. Every change of cut in the latter preserves the figure string.

- The interlinear *suo* on MdP 410 c. 1006r, line 3, has 9^ 41. With 41 already *o*, 9^ gives *su*. On the 1554 recto L11, 9^ 12 gives *sul* in *in sul confino*. On the verso L11 and L20, 9^ 41 gives *suo*, the latter in *questo suo mandato*. The surrounding passage on the recto L5 does not establish another reading.
- The recto L4 has 4^ 30 89 after the figures ending in *-iaciuto*. The reconstructed value 4^ = *pu* gives *punto*. The context also admits *ponto* under *po*, the same word with a different spelling, so that alternative leaves the word count unchanged. This cut on the verso L13, figure 42, gives *in questo punto che è* with 205 and 90. The next two groups give *cu-n*. The *c* is unexplained. The proposed *publicamente* on L1 would require changing the literal *pubilicamente* and stays marked.
- The dotted 8 in *persone* on the recto gives *so*. It completes *aviso* on L11 and L18, *comparso* on L13 and *soi* on L21. The marked 10 of *tutto* in the gloss gives *tu* in *efetuassi* on the recto and *efetuarsi*, *effetuare* on the verso. The single consonants reflect the figures. The dot on recto L17 before 27 does not give a secure word.
- The gloss has *gle lo* at 51 49 96. Taking 96 as *lo* in all 14 places on the verso gives *loghi* on L1, *haverlo* on L5 and *l'ordine* twice, identical 96 42 72 56 on L15 and L19. Compare *logo*, *farlo* and the recto's distinct 80 50 72 56 and 41 42 72 56 for *ordine*. The readings around 96 remain broken on L3, L7 and L9. If both *l'ordine* readings are bracketed, the count falls to 288 of 363.
- The complete string 23 30 17 89 occurs on L14, L16 and L20 for *mandato*. L7 *potrebono* and L12 *potrebe* share 99 45 59. The second form repeats at recto L21. The letters of *ogn'altra* on L9 and *mover le poste* on L18 are in the base output.

The comparisons are retrospective. Each of the four marked values was checked outside its proposed fitting site. In the Italian lexicon 10 of 13 selected forms matched. Swapping *pu* and *su* tied that score, even after collapsing repetitions. Excluding the recto L24 check with only one exact transcription leaves 9 of 12 and the same tie. Longer phrases in Canestrini distinguish them. No other two-letter value among 56 substitutions gives `in questo __nto che` in the book. No alternative matches both `in __l confin-` and `__o mandato`. The parallel has *confine*, while the figures give *confino*. *Mio mandato* also occurs. The *suo mandato* example is in an earlier document printed in the appendix. These are comparisons of usage. Parts of this volume trained the decoder and the volume includes appendices by others.

Fixing 96 to *lo* gives seven of seven selected comparison forms, against five at best for the other 73 one- or two-letter choices. The existing 63 = *ve* gives four of four outside *mover*, against two at best for the alternatives. The checks fix word boundaries and do not prove a general rule about dots.

The revised unit stream is in [marked_193v.txt](marked_193v.txt). [The supplemental key and tests](dot_pass.py) give the positions and the word frames. The optional corpus input is the [Internet Archive OCR of Canestrini](https://archive.org/download/bub_gb_eAY_I94htiwC/bub_gb_eAY_I94htiwC_djvu.txt). [The edition check](edition_audit.py) reports differences against B before comparing with the supplement. The whole-cipher validation with the revised verso also passes, with 2,154 valued and 70 unvalued units. It scores −2.020 per letter against −2.569 for the best refit on shuffled text. Both validations treat selected variants as separate types.

## The insert

On c. 193v Serristori relays a report about ladders and bridges in Castro and a design against an unnamed fort. A messenger from Franciosino of Perugia brings news of a possible change in the posts. Cosimo's reply of 12 April 1554 acknowledges the dispatch and names Franciosino at Montefiascone, Cardinal Santa Fiore and Paolo. The continuation identifies **Alberto da Sipicciano**, supporting the alternate 17 83 in c. 193r L18, where the majority has 17 03. Paolo Simoncelli already described the interception of French money in 2018, using Cosimo's instructions and reply. [MdP 31 c. 100r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=234135&ua=464) · [C. 102r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=234139&ua=464) · [C. 102v](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=234140&ua=464) · [C. 103r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=234141&ua=464) · [Simoncelli, La Repubblica fiorentina in esilio, vol. I, near nn. 124–125](https://iris.uniroma1.it/handle/11573/1671200)

Outside the verso, selected anchors remain provisional. The recto mentions Porcena, Baccano and Signor Alberto [da Si]piciano. Paolo's name on L8 requires an alternative division of the figures. On c. 192v, the cipher follows “al quale non farò intendere cosa alcuna senza nuovo avviso dell'E. V.” Cardinal Parigi, Carpi and Ferrara are legible, with the negative and travel clauses unresolved. On c. 194r, the preceding clear text reads “La lettera se ben mostra esser data in Siena, però è scritta in Roma.” The cipher contains “[…] de Serragli”. On c. 195r, the cipher sits between “Quanto a i danari” and “mi ha mandato a dire havere nelle lettere sue particulari di suo fratello un capitolo che dice”. It decodes “l'Orso di Venetia”, with the title or name open.

## Remaining gaps

- Unsettled digits and dots on cc. 193r–v, including the blotted digit in the proposed Marta - blocker: illegible. The available images and transcriptions leave the disputed strokes unresolved.
- The remaining unresolved words and group boundaries on cc. 192v–194r, including the openings of cc. 193r–v - blocker: no-key-material. The 1552 gloss and checked parallels leave these cuts or values unconfirmed.
- C. 193v, the official near the fort and the two headcounts - blocker: no-key-material. The replies do not identify the official or give the headcounts. The repeated 302 is not the proposed 502.
- The name before de Serragli at c. 193v L10 and c. 194r L2 - blocker: no-key-material. The 511 and dotted 501 may be whole signs, and neither is explained by the reply.
- Title or name at c. 195r - blocker: too-short. This isolated cipher phrase is insufficient to establish the Venetian referent.
- Chancery decipherment of the original, MdP 3273 - blocker: needs-physical-access. The legation volumes are outside the digitized series.

## Escalation

- [x] siblings. Inspected nearby material, the 1552 gloss and the same-day Franciosino degli Oddi dispatch in 425 cc. 188r–v. Compared Cosimo's instructions and reply.
- [x] clear-pages. Checked surrounding clear leaves and the clear Cortona memorial. It is a separate report.
- [x] known-keys. Recovered starting values from the suggested gloss. The 1538 Barcelona key is a different system, and the surviving Florence chancery key holdings are outside the digitized series.
- [x] print. Searched the 1853 Legazioni and the reachable summaries and editions in PRIOR_ART.md. Cantagalli's full book was unavailable.
- [x] key-rebuild. Refined the interlinear alignment and tested context extensions and alternative segmentations.
- [ ] retry. Some dot and figure disagreements remain unresolved.

## Transcription doubts

- 17 03 / 17 83 (193r L18) - read: 17 83 remains a candidate; checked: image, decode, transcription; the three copies disagree on the rounded digit. Cosimo’s reply supports the proposed name.
- 96 (193v) - read: *lo* in the supplement; checked: image, decode, transcription; the 1552 gloss supports *lo*. The contexts on L3, L7 and L9 remain broken. Other polyphonic choices remain provisional.
- 4, 8, 9 and 10 (193v) - read: marked 4 = *pu* (provisional), 8 = *so*, 9 = *su*, 10 = *tu*; checked: image, decode, transcription; see the enlarged-image comparisons and parallel readings above. The unmarked 10 on L14 does not establish *fatto*. The pairing of 408 on L1 casts doubt on the title. Two marks suggest 409 72 708 on L11. Neither triple has a known value. The group 03 in the same row may conceal 83 in *[familiarissimo]*.
- 81 (193r and 193v) - read: unresolved; checked: image, decode, transcription; the seven contexts disagree. *Qui* fits after *fino a* and *comparso*, but fails before *importanza*.
- 4? (193v L14 start), 4? (L20 end) and ?9 (L22) - read: unresolved; checked: image, decode, transcription; the copies and image do not settle the figures. “Homo”, “sospetto” and “tre” remain bracketed.
- 501 (194r L2) - read: dotted 501, value open; checked: image, decode, transcription; the grouped reading cannot safely be equated with 511 at c. 193v L10.
- Remaining uncertain figures (all five folios) - read: ? where unresolved; checked: image, decode, transcription; uncertain digits stay marked in the transcription and unknown units remain in brackets in the literal decode.

## Open avenues

Compare the uncertain units with the unscanned original in MdP 3273 or a corresponding register copy in MdP 3470. Check individual unsettled signs against the best available witness before revising the word count.

## Credit

Craig Vander Galien (CraigVG), with AI assistance. Anthropic Claude Fable recovered and applied the extended table. OpenAI Codex and Google Gemini assisted in transcribing the images. OpenAI GPT-6.3 Astra transcribed the first four lines of the verso separately, reran controls and checked the manuscript parallels. Codex assembled the edition, collated the marked figures and checked both replays. Anthropic Claude Opus checked the added words and the strict count against the manuscript images. The chancery’s anonymous interlinear decipherment supplied the seed values. The Cyphersolver Florence sweep identified the duplicate and pointed to the gloss. No human reading review is recorded. Scans are linked to the archive's public viewer.
