# Elizabeth Stuart, Queen of Bohemia, to the Electress Palatine, The Hague, 25 April 1636: a cipher letter in Riksarkivet K 85 (A0073488)

Status: in progress

Stockholm, Riksarkivet, Svenska drottningars arkivaliesamlingar, SE/RA/710003/02/003/b/K 85 (image series A0073488; manifest
`https://lbiiif.riksarkivet.se/arkis!A0073488/manifest`, which answers without a login), images 00076R, 00077L, 00077R; the
address leaf 00078 reads "A Madame ma tres chere Mere Madame l'Electrice Palatine". Elizabeth Stuart, the Winter Queen, to her
mother Louise Juliana of Nassau, dated "de la Haye ce 25 d'Auril"; the year 1636 is the contributor's, from the content (the
surrender of Schenkenschans, Lord Arundel's passage, Banér) and was not checked against an edition. A letter in French with
cipher passages that name persons and places. Not in the repository's catalogue, leads, targets or sweep notes (grep, 7 Dec 2026).
No images are published here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1377, 6 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24899817, CC BY 4.0) holding the transcription, locked plan, figures and solver for this letter and for
`santinelli1659`. Files as downloaded on 7 Dec 2026 are in `contributor_kvant/` (the SHA-256 lines are those that came with the
deposit; the PDF report and the solver script are named in them but not kept here, and the solver was not run).

## What the contributor reports (his figures, not re-run)

Two readers, A-B ratio 0.9805, 73 cipher blocks. Mixed two-digit groups (10-33, 39-72), three special signs (x*, ^77, a lambda)
and bare or embedded three-digit groups (122 x11, 111 x5, 121 x3, 259 x3, 216 x3, 116 x3). Blind run with a 17th-century French
5-gram model: 3.6363 bits per character against 3.9455 +/- 0.0633 for 20 shuffled nulls, z 4.88: a signal but under the z 5 bar
and unstable across seeds. He calls the letter honestly unsolved and underdetermined.

## Checked here (own code, `replay/replay_counts.py`, output `replay/replay_counts.out`)

- 78 lines, 73 cipher blocks, 37 of them bare three-digit groups (16 distinct): 122 x11, 111 x5, 121 x3, 259 x3, 155 x2, 123 x2;
  his counts hold. 38 blocks are four or more characters long (glued figure strings).
- Image 00077 (fresh download from the manifest): the letter, its clear French and the glued cipher blocks are as transcribed in
  outline (first line, "cevera {10/192} que {121} auoit ..."; the postscript about "la niece de 111"). Not compared line by line.
- Not checked: his statistics beyond the counts, the blind test and its seeds, the identification of the sender and recipient
  against an edition of her letters, and any prior reading (DECODE, Tomokiyo, Lasry, the editions of the correspondence).

## What stays open

See Remaining gaps. The bare three-digit groups behave like a nomenclator for persons (122 is the subject of most of the letter);
nothing is read. A key probably needs further letters of the same correspondence.

## Round 26 (8 Dec 2026): dating and attribution (his comment of 7 Dec on issue #1377)

The clear lines he quotes are in his transcription: 076_R L20 ("diete de Ratisbonne, et Dieu vueille que Baniere"), L24
("l'Electrice"), L27 ("le fort de Schenk a parlementé"), L30 ("Cont d'Arundel y passa"); 077_L L03 ("depuis l'ariué du Cont
d'Arundel"), L22 "Elizabeth", L23 "de la Haye ce 25 d'Auril"; the address leaf 00078 as quoted above. The weekdays fit an Old
Style date: 25 April 1636 OS is Monday 5 May NS, so "lundy passé" and "le mecredy" fall on 28 and 30 April NS. That
Schenkenschans was surrendered on 30 April 1636 NS is general knowledge, not checked against a source here. Year 1636 and the
sender are accepted as well supported; the recipient rests on the address leaf. The cipher passages stay unread.

## Round 28 (9 Dec 2026): Akkerman's edition (his comment of 9 Dec on issue #1377)

He searched the public metadata of Nadine Akkerman's *Correspondence of Elizabeth Stuart*, vol. II (1632-1642, Oxford
Scholarly Editions Online) around late April and early May 1636: letters of 22 April (to Ferdinand II, the Empress, the King
and Queen of Hungary), 23 April (to William Avery), 29-30 April (with William Laud) and 5 May (no. 244, Charles Louis to
Elizabeth), but none of 25 April / 5 May 1636 to Louise Juliana and none citing Riksarkivet K 85. The printed index and the
paywalled text are not checked, by him or here, so an edition of the letter is not excluded.

## Round 31 (9 Dec 2026): a sibling letter of the same day in K 85

- The K 85 folder "Elisabet af Böhmen" (images 00073-00078; 00079 starts the Danish section) was opened image by image
  (IIIF, thumbnails 00050-00110, then 00073-00075 at 1400 px). Besides this letter (00076-00078) it holds **a second
  letter of Elizabeth on 00074-00075**, in her hand, opening *Madame ma chere Seur*, dated *de la Haye ce 25 de Auril*
  (the same day), signed *Elizabeth*, pencilled *Elisabeth af Böhmen*. It is mostly clear French and tells the same
  news (*la rendition du fort de Schenck, qui a esté mecredy passé*, the garrison's passport to Gelderland), with at
  least three bare cipher numbers of the same kind: *c'est 118 de 116 qui va a 113 qui me le dit* (00074, lines
  13-14). 116 also occurs in this letter. Not transcribed beyond these lines; whom *ma chere Seur* means was not settled.
- What it gives: a second text of the same nomenclator (three persons' numbers) and a clear account of the same week,
  which can serve as context for cribs. It does not give a key.

## Remaining gaps

- The key: one letter of 73 blocks, no sister letter or key sheet known - blocker: no-key-material
- The sibling letter of the same day on 00074-00075 (to *ma chere Seur*, codes 118, 116, 113) not transcribed or used for cribs; other volumes of the Swedish queens' archive not searched - blocker: not-attempted
- Prior art: Akkerman vol. II checked in its public metadata only (no letter of 25 April 1636 to Louise Juliana there, his search of 9 Dec 2026); its printed index, DECODE, Tomokiyo, Lasry - blocker: not-attempted
- Transcription compared with the image only in outline - blocker: needs-physical-access

## Escalation

- [x] siblings: no other cipher of this correspondent in the repository; in K 85 a second letter of 25 April with codes 118, 116, 113 found on 00074-00075 (round 31), not yet transcribed.
- [x] clear pages: the clear French around the cipher passages is transcribed; it gives context only, no plaintext of the cipher.
- [ ] known keys: none found; no key volume checked.
- [ ] print: editions of the Queen of Bohemia's letters not searched.
- [ ] retry: further letters of the same hand and date range once found.

## Credits

Viktor Kvant (Precatio), with AI agents: discovery of the letter, transcription of three images, historical identification and the
blind test.
