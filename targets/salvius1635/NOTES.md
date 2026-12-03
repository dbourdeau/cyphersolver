# salvius1635: Johan Adler Salvius to Axel Oxenstierna, Stockholm, 1/11 February 1635 (Riksarkivet, Oxenstiernska samlingen E 708 B, DECODE R4341)

Status: in progress - split on 3 Dec 2026 from `targets/oxenstierna1633/` (one key per target): its 1635 nomenclator is not
the 1633 code of R4338-R4340. 31 code values known from contemporary interlinear glosses (Prabal Gupta, 25 Nov 2026,
`glosses_r4341.tsv`); no full transcription, no decode; not read.

## What it is

One letter, DECODE R4341 ("Oxenstiernska_samlingen_E_708-4", 2 PDF images, public record; images not committed). Clear
Swedish with code numbers (3- and 4-digit nomenclator codes, letter-number codes such as `p. 39`, `L. 11.`, and a superscript
ending on `5178^t`), several of them glossed between the lines at the time. Signed with the `JAS` monogram (Johan Adler
Salvius); dated "4327 [gloss: Stockholm] den 1/11 febr. A.o 1635". Riksarkivet files it in E 708 B, "Salvius, Johan Adler",
1635-1646 (Brice Dudout's catalogue check, 14 Nov 2026, recorded in `targets/oxenstierna1633/NOTES.md`). DECODE dates the
whole E 708 group 1646 and records no sender, receiver or language.

## History in this repository

- 21 Sept 2026: fetched with the catalogue-207 group; filed in `riksarkivet1628`, then from 14 Oct 2026 in
  `oxenstierna1633` with R4338-R4340 (see that target's NOTES and profile for the earlier steps).
- 25 Nov 2026: Prabal Gupta (issue #922, merged in PR #1141) confirmed the JAS monogram and the dateline, transcribed the
  glossed passage into `glosses_r4341.tsv` (33 occurrences, 31 distinct codes) and showed in `targets/oxenstierna1633/check.md`
  section 4 that the code is not the 1633 one: 0 code numbers shared with R4338-R4340, 6 words with different codes in the
  two years (inthet 264 / ee., Men 538 / 119 1/2, han 233 / c., Drottning 2904 / 2103, restituere 3955 / 2983, hoppning
  2653 / 1905), and alphabetical bands that do not match (1635 codes reach 5178; the 1633 code stops near 3841).
- 3 Dec 2026: split into this folder (decision recorded in `targets/oxenstierna1633/NOTES.md`, 3 Dec 2026). The file
  `glosses_r4341.tsv` was moved here unchanged (`git mv`); `check.md` stays in `oxenstierna1633` and names it by its old place.

## 3 Dec 2026: the two images looked at (one AI reader, Claude)

- **Page order.** DECODE's image 2 (I26015) is the letter's first page: salutation "Hoghwalborne Herre, machtige patron",
  the body with all the glossed codes, ending "staller iagh till E. E."; image 1 (I26014) is its second page, continuing
  "nadiga behagh, om E. E. ...", with the closing, the dateline and the subscription ("underwilligste tienare och trogne
  tienare i dodhen", JAS monogram). So the "P2" of `glosses_r4341.tsv` is page 1 of the letter, and the "page 1, not
  inspected" of that file is page 2.
- **Page 2** has one code group: **4327**, glossed "Stockholm" in the dateline. Not in `glosses_r4341.tsv`.
- **Page 1, groups not in `glosses_r4341.tsv`** (seen at 250 dpi; readings of the glosses doubtful): on the line before
  "medh 633. p. 39. 3342." stand **Z. 48.** with a gloss read "krig" and **4025.** with a gloss read "Reo" (?); and over
  "633. p. 39. 3342." there is a gloss (read "allerwart grannar", doubtful), where the table marks the three groups
  unglossed. Not entered in the table (it is the contributor's file); to be settled in a full transcription.
- Not attempted: a full transcription of page 1 and page 2, a decode with the 31 glossed values, any attack.

## Credits

Prabal Gupta (transcription of the glossed passage and the proof that the code differs, issue #922); Brice Dudout
(Riksarkivet catalogue records, PR #569); the contemporary glosses.

## Remaining gaps

- R4341 pages 1 and 2, full transcription (clear text and every code group) - blocker: not-attempted; the two DECODE images are good enough to transcribe
- the 1635 nomenclator beyond the 31 glossed codes - blocker: no-key-material; no 1635 Salvius key found yet among the Riksarkivet Chifferklaver records fetched (R4259-R4329); AOSB II:14 (2012) not consulted (needs-physical-access)
- catalogue: entry 1614 of `catalogue.json` still names R4338-R4341; R4341 as an entry of its own would go through `research/leads.json` and the vetting gate, not by hand - blocker: not-attempted

## Escalation

- [x] siblings: R4338-R4340 (1633) compared code by code (Prabal Gupta, `targets/oxenstierna1633/check.md` section 4): a different code
- [x] clear-pages: the contemporary interlinear glosses on page 1 transcribed (`glosses_r4341.tsv`), with 4327 = Stockholm on page 2 (3 Dec 2026)
- [ ] known-keys: a Salvius key of 1635 in the Riksarkivet Chifferklaver records beyond R4259-R4329
- [ ] print: AOSB II:14, *Brev fran Johan Adler Salvius* (Ottosson and Backhaus, 2012), may print or summarise this letter
- [ ] key-rebuild: tabulate the glossed values as a key file and use the German alphabetical order of the nomenclator to bound open codes
- [ ] retry: not yet attempted (no attack made)
