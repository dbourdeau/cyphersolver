# acciaiuoli1513sep: Roberto Acciaiuoli to Niccolò Capponi, Amiens, 10 September 1513 (lead 11296)

Status: in progress. **Key identified, decoded, not read.** The letter is in Acciaiuoli's own cipher, the one read in `targets/acciaiuoli1513` (Gabbrielli's key no. 120, table by Andrew Aymeloglu, PR #841). All 71 cipher lines are now transcribed and decoded with that key: 12 by Claude Opus 5.5 and 59 by Claude Fable 5.2 through the API. By a hand count on the raw decode, about 495 of about 1,024 words are the key's output with nothing supplied, and about 171 more are one sign or one superscript off: about 65% of words read as sense (about 48%, 495 of 1,024, on the clean key output alone), under the 95% bar. No reading file has been built yet. The 825 px public images do not separate the superscript vowels reliably.

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.79, cc. 1r-2v (Manus record 612681; BNCF inv. 3421656). Images: the library's public viewer, [BNCF0003831109](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003831109) (825 px wide; no image is included here). Signed *Robertus Acciaiolus*, dated in clear *Ex Amiens die x Septemb. M.D.XIII*. c. 1r is clear (Pandolfini's despatch from Rome, Acciaiuoli's wish to be recalled); c. 1v has four clear lines (he has read the relevant chapter to Robertet), then about 22 cipher lines in three blocks with clear sentences between them; c. 2r is cipher throughout (about 31 lines); c. 2v has about 17 cipher lines, a clear paragraph and two more cipher lines before the close. No interlinear decipherment.

## System and key

The Florentine syllabary of `targets/acciaiuoli1513` and `targets/pandolfini1514`: a consonant sign with the vowel as a superscript figure (1-5 = u, o, i, e, a), bare letter signs, doubled consonants, word signs. `decode.py` uses `../acciaiuoli1513/key.tsv` unchanged and adds `key-hand.tsv`, the shapes of this hand that the letter of 23 October does not name (sigma, reversed c, the looped delta, the R-like e, phi, the gallows h and a few barred signs), each with its source: all but one come from Gabbrielli's alphabet as transcribed in `../acciaiuoli1513/gabbrielli-120.md`; the gallows = h rests on this letter (*et ha ragione*, *così havendo*).

`literal.txt` is the unedited output on `transcription.txt`.

## What the decode gives

Phrases the key gives (holes and doubtful words in brackets; `literal.txt` has every line):

- 1v L01: [?Sua Maestà] desidera [?spedire] questo concilio et ha ragione et Sua Maestà lo desidera [... 3] et non [...] et non ne tien conto
- 1v L02: et [?voglia] che fussi a casa el diavolo et quando se li ricorda [... 10]
- 2r L05: pensi di preservare el re [...] nel [?grado] che merita
- 2r L07: vuole el concilio [...] vi si mandi prelati e se ne manderà
- 2r L08: se vuol procedere contro e cardinali
- 2r L21: dicendo che noi siamo rebelli et inimici [della chiesa]
- 2v L01: [?voluto dare] el castello di [?Milano] [... 3] saremo con loro [... 5]
- 2v L03: [... 4] che darra loro et così havendo [... 4] mi [?prego]

The council (*concilio*, the cardinals, "rebels and enemies of the Church") fits the end of the Pisa-Lyon schism in autumn 1513, and *el castello di Milano* the French garrison still holding the castle; neither is used as evidence for the key.

## How it was checked

- Protocol written and hashed (SHA-256 036d6eb0...) before the images were fetched; three amendments, each hashed before the measurement (scope cut to 10 lines because of the 825 px images; lexicon enlarged; the score counts only words of four letters or more, since short words cover any syllable string). The criterion was changed before the measurement and the change is stated.
- Not reproducible from this folder (review of PR #2791, 20 Dec 2026): the protocol and its three amendments, the frozen held-out transcription of 2v L01-L05, the lexicon, the scoring script and the raw outputs of both measurements are not filed here, nor the per-line hand counts behind 495 / 171 / 65%. The two S values and the shares below are as reported; `decode.py` and `literal.txt` do reproduce.
- Held-out portion: c. 2v cipher lines 1-5, transcribed shape by shape and frozen (SHA-256 9bf42c01...) before any decoding. One measurement on 19 Dec 2026: share of decoded letters covered by Italian words of four letters or more, S = 0.413; 200 keys with the values shuffled within each sign class (seed 20261219): best 0.357, median 0.200. S is above every control but under the bar set beforehand (S at least 0.55 and 0.20 above the best control), so the key is **not validated** on this letter by the measure. The same measure gives 0.638 against 0.354 on the transcription of `acciaiuoli1513` (positive control). Those lines are spent and will not be measured again.
- Review plate AC1 (19 Dec 2026): 30 signs of 1v lines 1-4 and 2v lines 6-10 shown as crops with shape classes, answered by Brice Dudout; the three control signs were named right. It confirmed 13 readings, corrected 5 (a single double-barred z where two signs had been read in *voglia*; the round d = r in *ricorda*; the superscript over the first T is 5, not the m of Sua Maestà; a 5 over a z; the looped sign after *desidera* is a struck 0, not *per*) and gave superscripts for two more.
- The other 59 lines: transcribed by Claude Fable 5.2 (API, one request) from the page images and line strips, with five calibration lines and an inventory of shapes but no key values. Agreement with Opus on the seven lines both did: 0.84 on shapes, 0.71 on shapes with superscripts. Decoded with the key unchanged; a second measurement, planned and hashed before scoring, on those 59 lines (3,391 letters): S = 0.429 against 200 shuffled keys (best 0.390, median 0.243), again above every control and under the bar: not validated. The raw decode had been seen before the plan was written; neither key nor transcription was changed after.
- Review plate AC2 (19 Dec 2026): 37 signs (three controls) of Fable's lines, one crop per shape class, answered by Brice Dudout. Two controls right; the third (S against a flat 5, already named S on plate AC1) was missed, so the four S-or-5 questions are not counted. Two questions were badly framed and two unanswered. Confirmed: *cose*, *quello* (2r L8), *cardinali*, *conosciamo*, *della*, *preservare*, *procedere*, *manderà*, *facto*. Brice saw at four places a "barred 6 or barred b" that the plate never offered: it is the b-like sign with a flagged top that Gabbrielli lists under I and key.tsv names W (= i); Fable had written it 6. With it *l'intentione*, *in mano*, *noi* and *noi siamo* are the key's output. The sign before r in *nostro*, *nostra*, *nostri* was seen as a phi (four times), not the dash-and-loop t of the key, so those words stay probable. A D with a raised 3, in no key, stands where *del* fits (2r L7).

## Remaining gaps

- About 358 unread words (of about 1,024) - blocker: illegible (superscript 3, 4 and 5 and the tilde are not told apart at 825 px; sigma, small circle and reversed c; looped delta and round d; z with a hooked tail against 9)
- About 171 words one sign or superscript off (among them nostro, nostra, nostri, questo, questi) - blocker: illegible (phi against the circle with a stroke; S against a flat 5 not told apart even on a review plate)
- The word signs M with a raised 1, T with a raised 5 and D with a raised 3 (proposed *del*) - blocker: open-codes (not in Gabbrielli's key no. 120 or in key.tsv)
- Shapes Fable could not name ([~°], [Cu], [&], barred p) - blocker: illegible
- No reading file yet (sentences with holes marked, translation) - blocker: workable

## Escalation

- [x] siblings: `acciaiuoli1513` (23 Oct 1513, same writer and place) and `pandolfini1514` share the system; key.tsv of acciaiuoli1513 applied unchanged
- [x] clear-pages: cc. 1r, 1v and 2v clear passages read for context; c. 3r of the folder fetched, it is another letter
- [x] known-keys: Gabbrielli no. 120 (through key.tsv and gabbrielli-120.md); Dudout's machiavelli-1510 key (Dieci, VI/82) is a letter cipher without superscripts and does not apply
- [x] print: Desjardins-Canestrini vol. II prints Acciaiuoli's letters of 26 Sept and 20 Nov 1513 only (vetting of lead 11296); this letter is to a private correspondent
- [ ] key-rebuild: n/a, the key is known; what is missing is a legible transcription
- [x] retry: doubtful signs put to a second reader on two plates (AC1, AC2), corrections applied; the missing barred-b sign identified as key.tsv W
- [ ] better images: a request to the BNCF for reproductions of cc. 1v-2v is the next step (not sent)

## Transcription doubts

- superscript figures 3 / 4 / 5 / tilde throughout (e.g. 1v L01 t in *spedire*, 2v L01 the vowels of *Milano*) - read: as transcribed; checked: image, decode; plate AC1 settled eight of them; the others stay holes
- sigma / six / small circle (1v L01, L03, L04; 2v L04) - read: sigma = s, six = p with a vowel; checked: image, decode, plate AC1 (S1-S3: six)
- bare б, the b-like sign with a barred top (89 places; 2r L01, L10, L13, L21 on plate AC2) - read: W = i (key.tsv, Gabbrielli's I); checked: image, decode, plate AC2 (remarks "barred 6 or barred b" at all four)
- circle with a stroke before r (2r L10, L11, L15, L16) - read: phi as transcribed (e), t wanted by the sense (nostro); checked: image, decode, plate AC2 (phi four times); words left probable
- D with a raised 3 (2r L7, L9; 2v L7) - read: D^3, no value; checked: image, plate AC2; *del* proposed at 2r L7
- looped delta (d) / round d (r) (1v L01 *spedire*, L02 *ricorda*, L04 *trovar*) - read: delta at L01, round d at L02 and L04; checked: image, decode, plate AC1
- z with two bars (1v L02 *voglia*) - read: gg (key.tsv g#); checked: image, decode, plate AC1-11; *voggia* for *voglia*, left as a proposal
- gallows sign (1v L01, 2v L03) - read: h; checked: image, decode, plate AC1-08 (not an F)
- 5 against S (2v L05 *[?questa] cosa*) - read: 5; checked: image, decode; the sense wants S with 4
- phi and barred phi (2v L04-05) - read: e and x; checked: image, decode; no word results at the end of 2v L04

## Prior art

Lead 11296 (Dan Bourdeau, vetting of 18 Dec 2026): Desjardins-Canestrini vol. II has Acciaiuoli's letters of 26 Sept and 20 Nov 1513, not this one; known.py on the shelfmark no hit. Searches of the repository's issues and pull requests (19 Dec 2026) for 11296, Acciaiuoli and Ginori found only the vetting PR and the work on the letter of 23 October. DECODE not searched.

## Tools

Claude (Anthropic, Claude Opus 5.5) as an agent for Brice Dudout: download of the viewer images, transcription of 12 lines, decoding, measurements and this folder; Claude Fable 5.2 through the Anthropic API for the transcription of the other 59 lines (one request); further Claude agents built the two review plates. Brice Dudout answered the plates. Python 3 (`decode.py`), macOS sips for crops (not kept).
