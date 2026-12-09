# Jan Jędrzej Józef Borch to his son Michał Jan Borch (Warsaw, 8 June 1777) - Catalogue #4567

Status: read in part (9 Dec 2026, filed from issue #1549 by CraigVG, Craig Vander Galien): 15 of 25 cipher words read (0.600), 10 holes, every gap without key material or illegible. Written up: docs/borch1777.html, linked with borch1778 and borch1778b (same family key).

## The document
- Lviv, Vasyl Stefanyk National Scientific Library of Ukraine, fond 13 (Archiwum Borchów z Warklan), rkps 96, fols. 93r-94v; Ossolineum facsimile `rl_f13_rkps_96.pdf` pp. 160-163 (PDF page = facsimile page). Dated Warsaw 8 June 1777 on p. 160, signed Jan Borch on p. 163. Letter of the father, Jan Jędrzej Józef Borch (addressed as Crown Chancellor on his son's letter of 1778), to his son Michał Jan Borch, then at Naples.
- The letter is in Polish. On p. 161, after *do Cyfry uciekam się. Król mi powiedział:* ("I have recourse to the cipher. The King told me:"), come five lines of comma-separated number groups (56 groups) with three clear French bridges (*nous ne vous*, *vous fera*, *ou on vous enverra au*); then the Polish resumes (*Ja od siebie przydaię zaklinanie...*).
- Prior art: Jarosław Kurkowski, *Grand Tour Michała Borcha - życiowe rozterki uczonego arystokraty*, Analecta XXX/2 (2021), p. 257 n. 155, prints the Polish introduction and says the cipher that follows is unread. The catalogue vetting (7 Dec 2026) found no reading in DECODE, Cryptiana or Lasry. Not on DECODE.

## The work (issue #1549)
- Craig Vander Galien (CraigVG), with OpenAI Codex (transcription, gloss alignment, reading, replay), Google Gemini (an independent blind transcription and an evidence review) and Anthropic Claude (coordination): repository CraigVG/borch-1777-4567-cipher, commit d4c1af8 (transcription, decryption, key.json with evidence, direct_gloss.tsv of the 1777 glosses, words.tsv, reading_fr.md, translation_en.md, code/replay.py). Claimed 15 of 24 cipher words sure (62.5%), read in part.
- The key is the family nomenclator rebuilt in `borch1778` (wrapper decipherment of the Naples letter of 17 Feb 1778 and the interlinear glosses of the son's letter of 22 July 1777, rkps 90 pp. 518-519) and extended on `borch1778b`, plus two values read off the 1777 glosses: 360 = Espagne (*du Roi d'Espagne* over 543.18.184.360) and 531 = ho (over 531 in *honorable*; 531 is glossed *mo* elsewhere and is *mo* in the son's letters).

## Maintainer review (9 Dec 2026, round 27)
- **One key or two.** Of the 56 groups, 50 have a value in the shared `key.tsv`; 40 of them, the null 7 included (a null as in borch1778b), give the reading unchanged (si, le, roi, d, ou, n, g, ri, e, in, t, gu, re, pl, us, on, en, co, f, r, da, s, un, se, c, te, de, me ...), 531 gives it with its glossed second value ho; the other nine are 688 twice, 8 once and the six groups of [?reverrons]: the same family key, node `k-borch1777` in `docs/keys.json`. It is filed as its own folder, linked to both 1778 folders, because it is the father's letter, in another volume (rkps 96, the letters from the parents), and three values suggest the father's copy of the table may have differed in a few cells: 688 stands twice where *la* fits (the son's letters give 688 = be three times: chambellan, beaucoup, besoin), the glosser of the 1777 letter wrote *ho* over 531 (the son's letters have 531 = mo), and the single group 8 stands where *Reine* fits (key *re*). `key.tsv` here is the shared key plus 360 = espagne; 531 = ho is declared as a second value in `replay.py`.
- **Facsimile.** `rl_f13_rkps_96.pdf` (312 pages, 153 MB) fetched from dbs.ossolineum.pl (the host approved for the Borch volumes); p. 161 extracted at 300 dpi (scratch, not committed). Every group of the five lines compared with the transcription: no digit differs. The blot on p161.01 no. 9 hides the first digits (a final 6 shows): 336 is the contributor's reading, 536 (de) is not excluded. On p161.05 no. 2 the 5 of 518 is under a blot, 18 clear. The two glosses (360, 531) checked on the earlier crop of rkps 90 p. 519.
- **Reading.** `reading.md` rewritten from `decode.txt` (the key output), every place where the groups do not give the word marked. Replay (`docs/_replay.py`): reproduces, every difference marked.
- **Count.** By words (`v10_relabel.measure_detail` on `reading.md`): 25 cipher words (the measure counts *d'Espagne* as two; the contributor as one), 15 read, 10 holes, 0.600. One hole more than the contributor's nine: the single group 8 is counted a hole for *Reine*, as the same group is kept marked in the Naples letter (borch1778), although the wrapper there has *Reine*. Under 40 words, the floor allows 2 holes: it does not hold. Read in part.
- **Not adopted.** 688 = la (two contexts, this letter only, against be three times in the son's letters); 946 = prison (fits *une [?946] secrète* here and *nous risquons la [?946]* in borch1778b; two contexts and no gloss, which borch1778b counts as holes); 8 = Reine as a code value (wrapper of borch1778 and here). Accepting all three would give 19 of 25 (0.760): still read in part.

## Remaining gaps
- 5 unvalued codes, one word each (563 in [?563]rend, 49, 118 in da[?118]s, 946, 669 in [?669]nd) - blocker: no-key-material; no key sheet survives, the 1777 glosses carry none of them, all lie outside the alphabetical run 680-910.
- the blotted group p161.01 no. 9 ([?336], *de* expected) - blocker: illegible; heavy ink blot over the first digits on the only image.
- 688 twice ([la]) and the single group 8 ([?Reine]) - blocker: no-key-material; the values that fit rest on this letter (and for 8 on one wrapper reading); a key sheet or a gloss would settle whether the father's table differed.
- [?reverrons]: the groups 828.890.8.838.242.83 give re ve re ro on s - blocker: no-key-material; written so on the facsimile, no clear copy known.

## Escalation
- [x] siblings: the son's letters with this key in rkps 90 (pp. 518-519, 585-590, 633-634) are worked in borch1778 and borch1778b; the father's letters of 1776-1780 in rkps 96 (pp. 149-232) looked over at thumbnail size, pp. 160-163 at reading size: no other cipher block evident at that size.
- [x] clear-pages: the letter is in clear Polish around the passage; it does not restate the cipher. Kurkowski prints the introduction only.
- [x] known-keys: the shared borch1778/borch1778b key.tsv and the 1777 glosses (direct_gloss.tsv of the contributor, checked on p. 519): applied.
- [x] print: Kurkowski 2021 (p. 257 n. 155: unread); the catalogue vetting's DECODE, Cryptiana and Lasry searches: nothing.
- [x] key-rebuild: 688, 946 and 8 tried from context (see Not adopted); the open codes lie outside the alphabetical run, so bracketing gives nothing.
- [n/a] retry: no new key material came from the steps above, so there is nothing to rerun the open groups against.

## Transcription doubts
- ?336 (p161.01 no. 9) - read: ?336, unvalued; checked: image, decode, transcription; a heavy blot over the first two digits, a final 6 visible on the 300-dpi facsimile; the contributor's two transcriptions read 336 and BLOT1; 536 (de) fits the sense and is not excluded. Kept as a hole.
- 518 (p161.05 no. 2) - read: 518 (n); checked: image, decode, transcription; a blot over the 5, 18 clear; inside the hole word [?669]nd either way.
- 536 (p161.05 no. 4) - read: 536 (de); checked: image, decode, transcription; a heavy stroke at the foot of the 5, the open bay and cap of the 5 legible.
