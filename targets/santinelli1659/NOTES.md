# Francesco Maria Santinelli (Vienna) to Queen Christina, 19 May 1659: a cipher letter in Riksarkivet K 413 (R0003475)

Status: in progress

Stockholm, Riksarkivet, Azzolino collection, SE/RA/710003/04/~/K 413 (Nr 20; image series R0003475; manifest
`https://lbiiif.riksarkivet.se/arkis!R0003475/manifest`, which answers without a login), images 00194R, 00195L, 00195R; image
00196R is, by the contributor, a sworn Italian deposition on Santinelli and Queen Christina's signature on polize. Italian letter
signed "Fr.co Maria Santinelli", "Di Vienna li 19. Magg.o 1659" (checked on the image), to the Queen. Not in the repository's
catalogue, leads, targets or sweep notes (grep, 7 Dec 2026). The paging sweep of 11 Nov 2026 (`research/sweep_2026-11-11_riksarkivet_paging/`)
looked at K 413 only as 12-image sheets over images 2-142 and 154-294 and recorded "dense Italian drafts, clear": a short cipher
letter at 194-195 is consistent with that. No images are published here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1377, 6 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24899817, CC BY 4.0), shared with `elizabethstuart1636`. Files as downloaded on 7 Dec 2026 are in
`contributor_kvant/` (the SHA-256 lines are those that came with the deposit; the PDF report and solver script are not kept
here, and the solver was not run).

## What the contributor reports (his figures, not re-run)

Two readers, 219 tokens (A-B ratio 0.9817). Dot-separated groups up to 150 (155 tokens, 64 distinct) as a homophonic letter or
syllable band, 34 groups above 150 (64 tokens) as nomenclator; recurring phrase `471 388 469 413`. Blind run with a 17th-century
Italian 5-gram model: 2.8556 bits per character against 3.0288 +/- 0.1085 for 20 nulls, z 1.60, seed agreement 6 of 64 symbols:
underdetermined on one letter. He suggests that two or three further dispatches in the same 20-519 number range would make it
solvable.

## Checked here (own code, `replay/replay_counts.py`, output `replay/replay_counts.out`)

- 64 lines, 219 cipher tokens, 98 distinct; 155 tokens in 64 groups up to 150, 64 tokens in 34 groups above 150; most frequent
  above 150: 272 x6, 471 x5, 469 x4, 378 x4, 478 x4. All his counts hold.
- Image 00195 (fresh download from the manifest): the dateline and the right-page lines "dubito che sebene si stabilirà 471 388
  469 / 413 tanto 478 34 20 132 116 poi effetto e ..." agree with the transcription. Not compared elsewhere.
- Not checked: his statistics beyond the counts, the blind test, the identification of the surrounding events, and any prior
  reading (DECODE, Tomokiyo, Lasry, the Santinelli literature). The deposition at 00196R was not read.

## What stays open

See Remaining gaps. The clear Italian around the cipher gives strong context for cribs (the phrase 471 388 469 413 sits after
"si stabilirà"), but with 219 tokens nothing is read and no key is claimed.

## Round 26 (8 Dec 2026): dating and attribution (his comment of 7 Dec on issue #1377)

The clear closing he quotes is in his transcription: 195_R L15 "Di Vienna li 19. Magg.o 1659", L16 "Di V. S. Real M.ta", L17
"Humil.mo devot.mo obb.mo servo Fr.co Maria Santinelli". Date, place and sender are therefore written on the letter; the
addressee, Queen Christina, rests on the form of address and the collection (Azzolino, K 413 Nr 20). The cipher stays unread.

## Round 31 (9 Dec 2026): the Santinelli dossier of K 413 looked through

- K 413 (R0003475) images 00170-00215 opened (IIIF, 360 px, then 00183-00215 at 600 px). The letter sits in a dossier
  of its own: 00181 a wrapper *Santinelli F. M.*, 00182 *Papiers divers regardant le marquis F. M. Santinelli
  1657-1659*, then about thirty letters and papers in French and Italian to 00215 (00209 a copy noted *cavato
  dall'originale*, 00211 a letter naming the *Marchese Francesco Maria Santinelli*). At 600 px only 00194-00195 (this
  letter) show runs of cipher numbers; the other pages read as clear writing. Not checked at full resolution, so a
  short cipher passage could have been missed.
- So no sister dispatch in the same numbers was found in the dossier; the key stays without material.

## Remaining gaps

- The key: one short letter, no sister dispatches known here - blocker: no-key-material
- Other Santinelli letters in the Azzolino collection outside the K 413 dossier (00181-00215 looked through at 600 px in round 31: no other cipher seen) - blocker: not-attempted
- Prior art: DECODE, Tomokiyo, Lasry, literature on Santinelli and Monaldeschi - blocker: not-attempted
- Transcription compared with the image only on one page - blocker: needs-physical-access

## Escalation

- [x] siblings: no other Santinelli cipher in the repository; the K 413 Santinelli dossier (00181-00215) looked through in round 31: no other cipher seen at 600 px.
- [x] clear pages: the clear Italian around the cipher is transcribed; no plaintext of the cipher.
- [ ] known keys: none found; no key volume checked.
- [ ] print: not searched.
- [ ] retry: further Santinelli dispatches of the same hand, then a crib on 471 388 469 413.

## Credits

Viktor Kvant (Precatio), with AI agents: discovery of the letter, transcription of three images, historical identification and the
blind test.
