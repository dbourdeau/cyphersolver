# gaddi1482: Francesco Gaddi, copy of a letter to Lorenzo de' Medici, 13 Nov 1482 (MAP XLIX 8), catalogue 2561

Status: read in part (9 Dec 2026). Key recovered from the contemporary interlinear decipherment of another Gaddi
letter (MAP XLVIII 5, 22 Apr 1483) and extended on this text; 36 of 47 words of the cipher stretches read (0.77).

## Source

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza XLIX, doc. 8, image positions 17 (recto) and 18
(verso, filing number 8); IIIF maximum 1272 px, no higher resolution online
(`.../00100049/A0000017.ptif/full/max/0/default.jpg`). Page images in `img/` are not committed.

Catalogue 2561 had "Florentine orator ... November 1485". The identification in
`research/catalogue_2026-12-06_florence_gaddi_michelozzi/README.md` (Morandini, *Archivio Mediceo avanti il
Principato. Inventario* II, PDF p. 484) corrects it to Francesco Gaddi, *ex castris prope Sanctum Laurentium in
Campania*, 13 November 1482 (day probable: a stain runs through the Roman day), copied signature *Franciscus Gaddius*.
The leaf is a copy headed "Copia": clear text with two cipher blocks of three lines each (218 sign tokens,
`transcription/xlix8.txt`).

## Key source: MAP XLVIII 5

Gaddi's letter from Rome of 22 April 1483 (Morandini II, PDF p. 479, n. 5; image 00100048/A0000009, 1360 px) has a
contemporary interlinear decipherment over its cipher passages, legible only in parts at this resolution: *se la
electione de buoni per ... tornera al*, *al R.mo ... di milano*, *Io sono stato advertito ... come costoro
attendono a S...*, *habbiate*, *loro li ...*. Its cipher uses the same sign set as XLIX 8 (ıı, ɔ, ø, θ, π, ʒ, the '>'
hook, ł, crossed q). The glossed words were aligned sign by sign with the cipher (key.tsv, source "gloss"):
G/7/y = a, n = d, 4/p = e, U = n, Th/B/e = t, v = r, m/3 = o, 5 = l, = = m, t/O = c, c = h, Lb = b, Ps/Al = s,
Pi = u, 6 = i (and n), o/b = i, 2 = a/o, q = o/s/a. The 157 sign tokens of XLVIII 5 are in `transcription/xlviii5.txt`.

The gloss could not be read in full (A2a, parts of A1 and A3), so the key was not complete from it. It was extended
on November with the Italian n-gram model (`lang` model `it-cinquecento`, order 5), annealing with the gloss values
fixed (`solve.py`, `fixed.tsv`); every proposed value was then kept only if it built words in context (key.tsv,
source "nov"): H = m (Roma, mandare, Marino), 8 = g (tengono, inteligentia), E2 = f (fanti), X/T = p, LS/r6/h = r,
Om = t, Ox = l, 6a/R = i, Qx = u, 9 = u/o/s, Pq = a.

Not the key of Bernardo Rucellai's letters from Milan of 1482 (`targets/rucellai1482`, family HP) or of his
1483-85 letters (family ##): different sign sets.

## Reading

`reading/xlix8_reading.md` (with the raw decode), translation in `translation.md`, decode by `decode.py` into
`decryption/xlix8.txt`; `replay.py` + `python docs/_replay.py gaddi1482`: reproduces, every difference marked.

Block 1, after the clear *et per questo ritengha*: *onor(?) li è piaciuta la [...] di [...] a Roma [... 3] perche
da Roma è suto avisato* «*ch[e] p[er] muover*» *[...] si doveria mandare* «*no dimeno no ha potuto obviare*».

Block 2, after *come per la lettera de Dieci vedrete*: *tengono [...] [29] d'alchune tere circustanti, tuta nocte vi
sono mandati ducento fanti per receperare Marino per certa inteligentia [... 3] colomnes[i]* «*et stimasi la cosa
debbi riuscire*».

Two hundred foot soldiers are sent overnight to recover Marino through a secret understanding, with the Colonnesi
named. The first block reports that someone's going to Rome pleased him and that word came from Rome that someone
should be sent; its subject is not read.

Count (by words, README Conventions): read 36, unread 11 (two [... 3] holes, four single holes, the code group
[29]); 36/47 = 0.77. Below the read bar: read in part.

The key letter XLVIII 5 decodes with the finished key (`reading/xlviii5_reading.md`) to *al cardinal di Milano*,
*io sono stato advertito [...] come costoro n'atendono a Siena habiate*, agreeing with the gloss where the gloss is
legible.

## Remaining gaps

- block 1, N2 "Ph U W Th R Pq Ph Y c G n Ph = U 2 Th G" (about 3 words before *perche*) - blocker: too-short; W and Y occur once each in XLIX 8, Ph has two values (v/a), no value tried builds Italian
- block 1, N1 "Ph H n G Th 2" after *la* and the H with a b above after *di* - blocker: too-short; a name or abbreviation in single-occurrence forms, no gloss to compare
- block 1, N3 "q 6a" before *si doveria* - blocker: too-short; q has three values, two signs give no unique word
- block 2, N4 "6 o 4 v Th p" (*-erte*) - blocker: illegible; the first sign may be 6 or a damaged c at 1272 px (*certe*?), no higher image online
- block 2, N4 the underlined pair 2 9 - blocker: open-codes; set off as a code group (person or place), occurs once, no code list
- block 2, N6 "Ph Pi R Th G Ch 9 4" before *colomnesi* (about 3 words) - blocker: too-short; Ch occurs once, Ph and 9 have several values

## Escalation

- [x] siblings: MAP XLVIII 5 (the glossed letter, key source); XLVIII 209 (Milan, 30 Jun 1483, pos 533-534) has only a 4-sign group "2 7 q̄ U", probably a name code; XLVIII 6 recto has no cipher; pos 524 is Rucellai's letter in his own key
- [x] clear-pages: XLIX 8 is itself a copy; no decipherment on the recto or the verso
- [x] known-keys: Rucellai 1482 (HP) and 1483-85 (##) keys do not share the sign set
- [x] print: catalogue 2561 vetting and the 6 Dec 2026 identification record no edition of XLIX 8; Morandini gives a summary only
- [x] key-rebuild: annealing with the gloss values fixed and the Italian 5-gram model, per-occurrence polyphony; 16 sign values added to the 27 from the gloss, each checked in context
- [x] retry: every unread stretch re-run with the extended key and all values of its polyphonic signs (Ph v/a, q o/s/a/u, 6 i/n, 2 a/o, 9 u/o/s); none builds a word with confidence

## Controls asked in review (17 Dec 2026, PR #1661)

B. Dudout's review (15 Dec) asked for a shuffled-refit control with at least 100 draws, a held-out passage, and a
look at the ASF images. `refit_control.py` (results with every draw in `refit_control.json`), 200 draws each; p is
(draws at or above the real score + 1) / 201, so 0.005 is the smallest it can give:

- A, `docs/_validate.py` null 2 with 200 shuffles instead of 6 (same annealer, same iterations, 2 restarts per
  shuffle): reading -2.071 per letter; keys refitted to shuffled XLIX 8 tokens mean -2.451, sd 0.050, best -2.325;
  0 of 200 reach the reading, z 7.6, p 0.005. The annealer run on the real text from 20 random starts reaches
  -2.370 on average, -2.250 at best, below the reading.
- B, the fit as it was made (`solve.py`: gloss values fixed, the other signs annealed over the letters with the
  5-gram model, polyphony per occurrence, 40,000 iterations, 4 restarts), on the real cipher of XLIX 8 and XLVIII 5
  and on 200 copies with the tokens shuffled across the segments: real -1.877 per token (the weakest of 8 runs;
  all 8 lie in -1.877 to -1.872), shuffled mean -2.593, sd 0.069, best -2.413; 0 of 200, z 10.4, p 0.005.
- C, as B but only the tokens of the 19 signs not fixed by the gloss shuffled among their own places (the gloss signs
  stay where they are), which tests the November extension of the key by itself: shuffled mean -1.984, sd 0.022,
  best -1.926, against -1.877; 0 of 200, z 4.9, p 0.005.

All three are on the training text (XLIX 8 and the gloss of XLVIII 5); none replaces a held-out test. B and C score
the annealer's best fit, not the hand-kept key. The model files used are the main checkout's `it-cinquecento`
(order 4 built from a 26.5 MB it-nunziature corpus): a fresh `lang` fetch on 17 Dec gave a 15.3 MB it-nunziature and
scores 0.09 lower (-2.157 for the reading), so scores are comparable only within one build.

**Held-out passage: not done, blocked.** XLVIII 209 has only the 4-sign group "2 7 q̄ U" (above): too short to test.
The archive.org OCR of Morandini's inventory (vols 1-3) lists other Gaddi letters of the same months, any of which
may carry the same signs: XLI 390 (*In Campania*, 22 Nov 1482, nine days after XLIX 8), XXXIX 15 (Rome, 19 Apr
1483), XCVI 134 (Rome, 26 Apr 1483), n. 227 (Rome, 24 Apr 1483; after the OCR heading "LXXXEX", so LXXXIX, but the
headings XC-XCIII are missing from the OCR, check the filza), LI 194 and XCVI 140 (Milan, 24 Jan 1483), XCVI 141
(7 Feb 1483), LXVII 170 (14 Feb 1483), n. 41 (Milan, 13 Dec 1483; heading "XCVIN", probably XCVII). Filze are taken
from the OCR's headings; the inventory does not say which letters are in cipher. On 17 Dec the whole cultura.gov.it domain timed out from curl and from Chrome (a background retry ran for
about an hour), so none could be opened. Next step: open XLI 390 first, then the three Roman letters of April 1483,
freeze key.tsv before reading any of them, and decode.

**Images, 17 Dec (a model's look, not a human reading).** The ASF images saved on 9 Dec (XLIX 8 pos 17, XLVIII 5
pos 9, 1272 and 1360 px) were re-cropped at 4-5x and compared with transcription.txt by Claude Opus 5.5. N1, N2, N3,
N4 (first half) and N6 agree sign for sign with the transcription as far as the model could separate the signs.
Points of doubt: in N2 the sign after W (transcribed Th) looks like a plain small circle (o) at this size; in N6
the sign after R (Th) has a curl more like ϑ; in N6 the signs transcribed 9 look the same as q to the model, so
9 (u/o/s) and q (o/s/a) may be one sign class, not two; the eighth sign of N3 (4) could be 4 or 6. On the gloss of
XLVIII 5, A3 *Io sono stato advertito* sits over "6 2 q m U q Al Th G e m q n Pi 4 v", where the three q's carry s,
o and a under the gloss itself, so q's polyphony comes from the gloss alignment and not only from the November fit.
No transcription was changed on this look.

## Transcription doubts

- rho (N1, 2nd sign) - read: ρ, no value; checked: image at 9x, decode; occurs once; *onor* is read from the other four signs
- W (N2) - read: ʋ; checked: image at 9x, decode; once in XLIX 8 (once in XLVIII 5, inside *advertito*), left without a value
- Y (N2) - read: heavy crossed q; checked: image at 9x, decode; occurs once, unread
- Ch (N6) - read: χ; checked: image at 9x, decode; occurs once, unread
- 6 o (N4, before *-erte*) - read: 6 o; checked: image at 9x, decode; 6 may be a damaged c (*certe*), left unread
- 3 (N6, last sign of *colomnesi*) - read: ʒ (= o); checked: image, decode; *i* read from sense and marked [i]
- H with b above (N1) - read: H (m) + superscript b; checked: image at 9x, decode (no word forms with m or b); left unread
- e (N4-N5, in *suto*, *nocte*, *ducento*) - read: e-like sign = t; checked: image at 9x, decode; constant in November, glossed t in XLVIII 5
- the day of the date (dateline) - read: xiij; checked: image at 6x, decode (not applicable, clear text; Morandini gives 13); stain over the minims, 13 as in Morandini is probable

## Work log

- 9 Dec 2026: ASF server unreachable for hours (all of cultura.gov.it timed out from curl, the browser pane and
  Chrome); waited with a background loop until it answered.
- Automatic line and glyph segmentation (`segment.py`) merged glyphs and was abandoned; the stretches were
  transcribed by hand from 5-9x enlargements (`crop.py`).
- First annealing runs collapsed to *i*-heavy decodes: glyph classes had been merged (б vs 6, accented 6, ɞ, 5ſ,
  ộ, ꝙ, ꝗ, ʋ, ρ; ɔ vs '>'; the ø in *cardinal* misread as θ). Splitting the classes on the image fixed it.
