# acciaiuoli1513sep: Roberto Acciaiuoli to Niccolò Capponi, Amiens, 10 September 1513 (lead 11296)

Status: **key identified, decoded, not read.** The letter is in Acciaiuoli's own cipher, the one read in `targets/acciaiuoli1513` (Gabbrielli's key no. 120, table by Andrew Aymeloglu, PR #841). Applied to 12 of the letter's roughly 70 cipher lines, that key gives Italian phrases but not yet sentences: of about 212 words in those lines, about 70 are the key's output with nothing supplied, about 21 more are one sign or one superscript off, and the rest are unread. The 825 px public images do not separate the superscript vowels reliably, and that is where it stopped.

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.79, cc. 1r-2v (Manus record 612681; BNCF inv. 3421656). Images: the library's public viewer, [BNCF0003831109](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003831109) (825 px wide; no image is included here). Signed *Robertus Acciaiolus*, dated in clear *Ex Amiens die x Septemb. M.D.XIII*. c. 1r is clear (Pandolfini's despatch from Rome, Acciaiuoli's wish to be recalled); c. 1v has four clear lines (he has read the relevant chapter to Robertet), then about 22 cipher lines in three blocks with clear sentences between them; c. 2r is cipher throughout (about 31 lines); c. 2v has about 17 cipher lines, a clear paragraph and two more cipher lines before the close. No interlinear decipherment.

## System and key

The Florentine syllabary of `targets/acciaiuoli1513` and `targets/pandolfini1514`: a consonant sign with the vowel as a superscript figure (1-5 = u, o, i, e, a), bare letter signs, doubled consonants, word signs. `decode.py` uses `../acciaiuoli1513/key.tsv` unchanged and adds `key-hand.tsv`, the shapes of this hand that the letter of 23 October does not name (sigma, reversed c, the looped delta, the R-like e, phi, the gallows h and a few barred signs), each with its source: all but one come from Gabbrielli's alphabet as transcribed in `../acciaiuoli1513/gabbrielli-120.md`; the gallows = h rests on this letter (*et ha ragione*, *così havendo*).

`literal.txt` is the unedited output on `transcription.txt`.

## What the decode gives

Phrases the key gives with nothing supplied (holes and doubtful words in brackets):

- 1v L01: [?Sua Maestà] desidera [?spedire] questo concilio et ha ragione et Sua Maestà lo desidera [... 3] et non [...] et non ne tien conto
- 1v L02: et [?voglia] che fussi a casa el diavolo et quando se li ricorda [... 10]
- 1v L06: [... 12] volendosi convenire [... 3]
- 2v L01: [?voluto dare] el castello di [?Milano] [... 3] saremo con loro [... 5]
- 2v L02: [... 1] domandando loro che [... 5] non [?risponda] [... 4]
- 2v L03: [... 4] che darra loro et così havendo [... 4] mi [?prego]
- 2v L05: [... 5] non tenga [... 6] che

The council (*concilio*) fits the end of the Pisa-Lyon schism in autumn 1513, and *el castello di Milano* the French garrison still holding the castle; neither is used as evidence for the key.

## How it was checked

- Protocol written and hashed (SHA-256 036d6eb0...) before the images were fetched; three amendments, each hashed before the measurement (scope cut to 10 lines because of the 825 px images; lexicon enlarged; the score counts only words of four letters or more, since short words cover any syllable string). The criterion was changed before the measurement and the change is stated.
- Held-out portion: c. 2v cipher lines 1-5, transcribed shape by shape and frozen (SHA-256 9bf42c01...) before any decoding. One measurement on 19 Dec 2026: share of decoded letters covered by Italian words of four letters or more, S = 0.413; 200 keys with the values shuffled within each sign class (seed 20261219): best 0.357, median 0.200. S is above every control but under the bar set beforehand (S at least 0.55 and 0.20 above the best control), so the key is **not validated** on this letter by the measure. The same measure gives 0.638 against 0.354 on the transcription of `acciaiuoli1513` (positive control). Those lines are spent and will not be measured again.
- Review plate AC1 (19 Dec 2026): 30 signs of 1v lines 1-4 and 2v lines 6-10 shown as crops with shape classes, answered by Brice Dudout; the three control signs were named right. It confirmed 13 readings, corrected 5 (a single double-barred z where two signs had been read in *voglia*; the round d = r in *ricorda*; the superscript over the first T is 5, not the m of Sua Maestà; a 5 over a z; the looped sign after *desidera* is a struck 0, not *per*) and gave superscripts for two more.

## Remaining gaps

- About 121 unread words in the 12 transcribed lines - blocker: illegible (superscript 3, 4 and 5 and the tilde are not told apart at 825 px; sigma, six and small circle; looped delta and round d)
- About 58 cipher lines not transcribed (1v lines 8-22, all of 2r, 2v lines 6 to the end) - blocker: workable (the same images; slow at this size)
- The word sign M with a raised 1 (1v L04) and T with a raised 5 (1v L01) - blocker: open-codes (not in Gabbrielli's key no. 120 or in key.tsv)
- The struck 0 after *desidera* (1v L01) - blocker: illegible (cc in Gabbrielli's doubles, or x; no word results)

## Escalation

- [x] siblings: `acciaiuoli1513` (23 Oct 1513, same writer and place) and `pandolfini1514` share the system; key.tsv of acciaiuoli1513 applied unchanged
- [x] clear-pages: cc. 1r, 1v and 2v clear passages read for context; c. 3r of the folder fetched, it is another letter
- [x] known-keys: Gabbrielli no. 120 (through key.tsv and gabbrielli-120.md); Dudout's machiavelli-1510 key (Dieci, VI/82) is a letter cipher without superscripts and does not apply
- [x] print: Desjardins-Canestrini vol. II prints Acciaiuoli's letters of 26 Sept and 20 Nov 1513 only (vetting of lead 11296); this letter is to a private correspondent
- [ ] key-rebuild: n/a, the key is known; what is missing is a legible transcription
- [x] retry: the doubtful signs of 1v lines 1-4 put to a second reader on a plate (AC1), corrections applied
- [ ] better images: a request to the BNCF for reproductions of cc. 1v-2v is the next step (not sent)

## Transcription doubts

- superscript figures 3 / 4 / 5 / tilde throughout (e.g. 1v L01 t in *spedire*, 2v L01 the vowels of *Milano*) - read: as transcribed; checked: image, decode; plate AC1 settled eight of them; the others stay holes
- sigma / six / small circle (1v L01, L03, L04; 2v L04) - read: sigma = s, six = p with a vowel; checked: image, decode, plate AC1 (S1-S3: six)
- looped delta (d) / round d (r) (1v L01 *spedire*, L02 *ricorda*, L04 *trovar*) - read: delta at L01, round d at L02 and L04; checked: image, decode, plate AC1
- z with two bars (1v L02 *voglia*) - read: gg (key.tsv g#); checked: image, decode, plate AC1-11; *voggia* for *voglia*, left as a proposal
- gallows sign (1v L01, 2v L03) - read: h; checked: image, decode, plate AC1-08 (not an F)
- 5 against S (2v L05 *[?questa] cosa*) - read: 5; checked: image, decode; the sense wants S with 4
- phi and barred phi (2v L04-05) - read: e and x; checked: image, decode; no word results at the end of 2v L04

## Prior art

Lead 11296 (Dan Bourdeau, vetting of 18 Dec 2026): Desjardins-Canestrini vol. II has Acciaiuoli's letters of 26 Sept and 20 Nov 1513, not this one; known.py on the shelfmark no hit. Searches of the repository's issues and pull requests (19 Dec 2026) for 11296, Acciaiuoli and Ginori found only the vetting PR and the work on the letter of 23 October. DECODE not searched.

## Tools

Claude (Anthropic, Claude Opus 5.5) as an agent for Brice Dudout: download of the viewer images, transcription, decoding, measurement and this folder; a second Claude agent built the review plate. Brice Dudout answered the plate. Python 3 (`decode.py`), macOS sips for crops (not kept).
