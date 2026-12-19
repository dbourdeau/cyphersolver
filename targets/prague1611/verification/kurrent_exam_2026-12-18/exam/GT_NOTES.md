# Exam ground truth: how it was checked (18 Dec 2026, Claude Opus 5.5)

Source of the text: the 33 lines cut on 18 Dec by the finishing agent (`finish_prague1611_2026-12-18/blind/reference/
REFERENCE_TEXT.tsv`), each checked by me on the image (the same full-size archive images, img03 and img07) and against
Hurter, *Geschichte Kaiser Ferdinands II.*, vol. 6 (1853), nos. CCLII-CCLIII, pp. 694-695 (Internet Archive
`10009992bsb`, OCR text held at `sources/raw/rudolf1608_2026-11-28/print_hurter/hurter_vol6_10009992bsb_djvu.txt`;
no new request was needed) and against the cipher key's output for the same words (`target/prague1611/reading/
letter1_words.tsv`, `letter2_words.tsv`). Plus 8 margin lines of letter 2 added by me. The text was read by the
clerk (the decipherer of 1611), printed by Hurter, and transcribed by our agents on 28 Nov and 9 Dec 2026; I checked it
with the answer in view, which is checking, not blind reading.

## Lines whose reference text or cut I changed (5 of 33)
1. E05 (letter 1 line 5): the reference had "[Es seyn, heavily inked / struck] seyn". On the image one stroke runs
   through "Es" and the first "seyn"; Hurter and the key keep "Es". To avoid deciding, both are painted out and the
   ground truth starts "Catholische. seyn leüt gewesen".
2. E08 (letter 1 line 8): "zu" and "et" are struck on the page (the reference said so; letter 1's running
   transcription keeps them); painted out. "excludierē" and "ē" (est) carry abbreviation strokes: written
   `excludiere(n)`, `e(st)`.
3. E15 (letter 1 line 15): the reference had "general"; the ink reads **genelar** (so does Hurter, who printed
   "genelar"; the cipher has "general"). Ground truth "genelar". Abbreviated "turbulentꝰ quisq." written
   `turbulent(us) quisq(ue)`.
4. E21 (letter 2 line 5): the struck word before "Et domus" painted out (mask widened to cover its last stroke).
5. E14 and E32: struck "sed turbulentus q" (letter 1 line 14) and the struck sign at the end of letter 2 line 16
   painted out.
Other notation added, not text changes: `religione(m)` (E09), `aemuloru(m) instigatione(m)` (E22), `v(er)bleibe(n),
od(er)` (E26), where the page has suspension strokes. No line cut was misplaced; L2 line 3's faint "also" is inside
the crop.

## Margin lines E34-E41 (letter 2's continuation, new)
`lande(n) zu verbleibe(n)` / `durch de(n) ?Kayser` / `v. Vngarn od(er) gantze` / `hauss mit glimpf` /
`behandelt würdt` / `so ist diser gefar` / `vorkomen. E. F. D.` / `vndertenigister.` The third word of E35 (the
clerk's word for code 6) looks to me like "Kaiser" (one i-dot, no descender), while the earlier transcription and
Hurter give "König"; left unscored.

## Where Hurter's print departs from the ink (a reader is scored against the ink)
Hurter modernises capitals, punctuation and many spellings, and drops or changes words:
- letter 1: Dess→Das, hatt→hat, alss→Alß, denen Böhmen→den Böhmen, vndergang→Untergang, vnnd→vnd,
  aggrandierung→aggrandirung, Catholische→Catoliſche, solle→soll, schliessen→ſchluſſen, Erz. Leop.→Erzherzog Leopold,
  gantze→ganze, **ewig omitted**, excludieren→excludiren, mer davon→mehr dauon, zu sagen→zueſagen, jezt→Jeczt,
  alhie→allhie, darff→derf, **hierauff→darauff**; struck words left out.
- letter 2 (heavily normalised): stehet→ſteht, dz→daß, Kayser→Kaiſer, von hinn wegk→von hier weg, ein Reichstatt→eine
  ſtadt, auss denen österreichischen→aus den öſt[erreichischen], villeicht→vil[leicht], anraitzen→Anreizen,
  aemulorum→aemulatorum, Römisch→Römiſche, füren→füehren, oben im reich bey ein andern→aber im Reich, aber bey einem
  andern, h. öst.→das Haus Oesterreich, möcht→möchte, disen grossen→Dieſer große, weil dan→Weil daran,
  **möchte→müßte**, gehorsambist→gehorſamiſt, seinem→feinen [OCR], landen zu verbleiben→Land zu bleiben,
  würdt→wird, diser gefar vorkomen→dieſer Gefahr vorgekommen; the closing "E. F. D. vndertenigister" not printed.
