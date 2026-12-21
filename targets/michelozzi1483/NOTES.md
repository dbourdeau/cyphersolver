# michelozzi1483: Niccolò Michelozzi to Lorenzo de' Medici, Ferrara, 2 November 1483 (ASF MAP LI no. 269), catalogue 2562

Status: in progress

## Document

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza LI, no. 269 (old cc. 349r-350v). IIIF images in
`00100051`: A0000710 (c. 349r, clear letter with about nine lines of sign cipher at the foot), A0000711 (close "In Ferrara
a dì 2 di novembre 1483" and signature), A0000713 (address "Mag.co Laurentio de Medicis", docket 1483, stamp "F LI n° 269").
Identified by review round 29 (9 Dec 2026, `research/catalogue_2026-12-06_florence_gaddi_michelozzi/`): the catalogue
entry's first form (unknown writer, 2 Dec 1482, "doc. 349", viewer id 64016) was wrong; 64016 is Rucellai's Vigevano
letter of 17 Sept 1485, modern no. 349.

Morandini, *Archivio mediceo avanti il Principato. Inventario* III (1957), p. 4 (archive.org OCR, `src/morandini3.txt`)
lists Michelozzi's other letters in filza LI: Milan 9 Sept 1482 (no. 187); Ferrara 2 Nov 1483 (no. 269); "A Hostia"
4 Nov 1483 (no. 270); Milan 12, 14, 16 Nov 1483 (nos. 275, 277, 279); from the camp of the League 10 Jul 1484 (no. 341).
Nos. 270-279 belong to the same journey and are the first places to look for the same cipher with a gloss.

Images are not committed (`img/` is git-ignored).

## The cipher

c. 349r only (A0711, A0713 have none): six runs inside clear text at the foot of the page, 196 signs of 44 kinds
(`transcription.txt`), digits, Latin letters and signs (÷, ‡, +, #, π, ħ, ⊥, barred a/o, a barred "tt" sign).
Clear context: "Per saldare questo conto questo S. ha fatte grandi ... e vede quello che noi & [cipher] 00 . questo presto
[cipher] inanzi: Credo che 500 a 1000 [cipher]. Ad che noi possiamo bene avere ogni cosa ...". "00" is the code for
the Pope in the War of Ferrara key sheet MAP LXXII 185 ("Papa — 00", "Conte Hieronymo — 100").

## Key material checked

- **MAP LXXII 185** (key sheet "con Andrea Cambini", War of Ferrara names: Duca/Duchessa di Ferrara, Veneziani,
  Sanseverino, Trotti, Conte Hieronymo 100, Papa 00; images 00100072/A0000431-432, viewer ids 79540-79541): same code
  list, **different alphabet**. Its alphabet (a = 2/11/9, b = 5/=, c = £/4, d = σ/6, e = m/barred o, f = 1/n, g = 8,
  h = 0, i = 3/x, l = ꝛ/φ, n = 9/ʒ, o = ʃ/∂, p = c/ε, q = +/6, r = a/f, s = δ̄/H, t = λ/N, u = p/b; nulls 9 ÷ ⅄ 7 e
  barred o, barred a, ơ, ∝, ≈, #) gives no Italian on any run of no. 269, and ħ, L, π, ⊥, ç, τ, ρ, ‡ and the barred
  tt sign are not on the sheet. The nulls ÷, 7, #, barred a/o and ≈ do recur here in null-like positions.
- LXXII 183 (Milan embassy, 1494) and the other sheets of LXXII 176-189 bis and CXIX 115-127 (summary in
  `targets/mazzinghi1478/keysheets.md`): not this alphabet.

## Related family: the da Colle letters (targets/dacolle1491, 20 Dec 2026)

Ser Antonio da Colle's cipher letters to Niccolò Michelozzi of 1491-92 (Ginori Conti 29.91.d cc. 40r, 41r, 44r; catalogue 11298, 11348, 11349) and the Baglioni letter Ginori Conti 29.137 c. 16r (catalogue 11294) use Latin letters with ÷, π and ħ, like this letter. Brice Dudout's 14 table tests on them (issue #2801), including the castellani crib table of this folder, all failed; his transcriptions are in `targets/dacolle1491`. Whether the two families share a key is untested.

## Sibling with a contemporary decipherment: MAP LI no. 275

Michelozzi, Milan, 12 Nov 1483 (A0726-A0727, outer leaf A0729 stamped 275), same hand and the same signs, with
**interlinear glosses** over several runs, written small and faint: "castellani" (A0727, line 6), "i modi del S.or
di Calavria dove dice cose che non dirsi" (A0726), "el Co. Hier. el D. di Calabr." over "100 50 ...", "l'acquisto
di [..]mano" (A0726, foot), "como", "Mon. Ascanio", "e li Orsini e Co[..]" (A0727, line 2). "100" glossed as the
Count (Girolamo Riario) confirms the LXXII 185 code list. No. 279 (Milan, 16 Nov 1483, A0736) has no cipher.

## Log

- 9 Dec 2026: the ASF image server (all of cultura.gov.it) did not answer from curl, the built-in browser or Chrome
  (TCP connect timeout); no Wayback copy of the IIIF images. A background poll fetches filza LI images 700-745 when the
  server returns. Morandini vol. III OCR downloaded from archive.org and the Michelozzi letters listed (above).
- 9 Dec 2026 (after the outage): images 708-760 fetched; cipher runs of no. 269 transcribed (`transcription.txt`,
  `runs269.txt`); LXXII 185 fetched and compared (above); glossed runs of no. 275 located and partly transcribed
  (`runs275.txt`, best effort). Pandolfini's Rome key of 1483 (`targets/pandolfini1482`) compared: shares c = a, m = e
  and the nulls ÷ and barred h, no Italian.
- Crib from the clearest gloss, "castellani" over `÷ g c L v m d 11 tta ÷ 6 ‡` (A0727 l. 6): g=c c=a L=s v=t m=e
  d=l 11=l tt=a 6=n ‡=i, if ÷ is a null and "tta" one sign. "e li Orsini e Co[..]" (A0727 l. 2), "l'acquisto di
  [..]mano" (A0726 foot) and "i modi del S.or di Calavria ..." (A0726) contradict it as read: the runs hold codes
  (H with superscripts, 2 with a superscript) and some signs are not separable at 1272 px (g / 9, o / 0, ‡ / +).
- `solve_sa.py` (homophonic annealing with nulls, it-cinquecento 4-grams + unigram term): on no. 269 alone, on 269 +
  275, with the LXXII 185 nulls fixed, and with the castellani crib. Restarts never agreed on a key, no output read as
  Italian (`sa_all.log`, `sa_c2.log`). 196 signs of 43 kinds is below what a blind homophonic solve needs.
- DECODE: no record for this letter or for no. 275, so no queue edit; nothing to correct there.

## Remaining gaps

- The whole cipher of no. 269 (196 signs): unread. Blocker: illegible at the only resolution available (the ASF
  server's maximum, 1272 px; letters about 8-10 px tall, heavy JPEG blocking). The glossed siblings nos. 270 and 275
  hold key material, but the system is mixed (alphabet plus codes marked by small superscripts, as on LXXII 185), and
  the superscripts and several sign pairs (g / 9, o / 0, + / ‡) cannot be separated on these scans.

## Escalation

1. Siblings: no. 275 (glossed, same cipher) found and partly used; no. 279 has no cipher; nos. 270, 277 and 341 not yet
   checked for cipher (images 714-723 hold 270-274; 277 not located).
2. Clear pages: the clear text around the runs of no. 269 gives context only (the Pope, "500 a 1000").
3. Known keys: LXXII 185 (same nomenclator, other alphabet), LXXII 183, Siena no. 11 family, Pandolfini 1483: none fits.
4. Print: Lorenzo's *Lettere* VIII (1483-84, ed. Mallett) may summarise Michelozzi's Ferrara and Milan reports in its
   notes; not seen.
5. Key rebuild: next step is a full sign-by-sign transcription of every glossed run of no. 275 (A0726 ll. ~25-35,
   A0727 ll. 1-8), aligning each gloss with nulls and codes allowed, to rebuild the alphabet; then apply to no. 269
   and check against its clear context.
6. Retry: ciphertext-only annealing done and failed; retry only with the no. 275 alphabet as constraints.

## Log, continued (9 Dec 2026, evening)

- Two independent agent transcriptions of the glossed runs of no. 275 (`transcription_275_A0726.md`,
  `transcription_275_A0727.md`, with x positions): nine runs, glosses "castellani", "l'acquisto di [?]o[?]ano",
  "i modi del S.or di Calavria dub[b]i[o] ... che non s[tr]ingh[i]", "a[l] S.or ... el D.ca di Calavr[ia]" (over
  "100 50 ..."), "Mon. Ascanio" (over 2 with n above, a code), "como", "e li Orsini e Co[..]", "& lo ui[s] el co
  hieronymo" (run ending "50"), "co. hyeronimo" (over H with an f-like superscript, a code), "de' [..]glio di terzo".
- The glosses are written compactly over whole runs (e.g. "Orsini" spans four signs), so they align by run, not by
  sign. Whole-run alignment with nulls gives "castellani" = g c L v m đ 11 6 tt (ħ and a null) and "acquisto" = c a l
  0 v σ 5 9; they agree on c = a but clash on v (t against i).
- Annealing with these values fixed (`runs_all2.txt`, `crib_k2.txt`, `sa_k2.log`): restarts now agree on most of
  the key, but the text does not read ("igeretoalsignuoled", "acfutstodoeua", "castelacni"), so at least one crib or
  several sign readings are wrong. Not read.

- No. 270 (A0714-A0715) transcribed by a third agent (`transcription_270_A0714-15.md`): five runs; glosses "del s.
  Re" over the pair "9 9", "mille [ducati]" over about nine signs ending before "980", "in[n]yate"(?) near a short run.
  With "Orsini" over four signs, "co. hieronymo" over one H with a superscript and "castellani" over about six signs,
  this shows the glosses render codes and words, not letter-for-sign text: the system mixes an alphabet with many
  code signs. `gloss_csp.py` (exhaustive whole-run alignment with nulls): "acquisto" is incompatible with
  "castellani" and "como" under every alignment; annealing with the three compatible glosses as constraints
  (`sa_g3.log`) gives no Italian. Stopped here, 9 Dec 2026: not read.
