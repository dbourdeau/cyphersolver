# Lane bnf_whole, 23 Dec 2026

Result: 0 ready, 3 held (one of them pending), 0 attached. **Most of the assigned paging was not done**: the host answered 429 after 46 images.

## Block

openapi.bnf.fr returned HTTP 429 on fr. 20651 view 148, between 01:12 and 01:18 on 23 Dec, after one connection reset. The lane was fetching one image every
3 seconds or slower. All its requests stopped there and none was made later. Another process on the same machine (PID 9576, the script `fetch_pages.py` in
`C:/Users/dbour/cypher-bnfarabe/research/sweep_2026-12-23_bnf_arabe_deep`) was fetching from the same host at about four requests a second. That it caused the 429 is
an inference. It was not touched.

## Seen: BnF Français 20651 (btv1b9062224p)

- Views 102-147: every view, 480-640 px per opening. One cipher: f. 101v, Richelieu to du Tour, March 1617 (`messages.json`).
- Views 150-258: only every third view (37 images already on disk from `paging_bnf2`). One key sheet, view 186. No cipher letter.
- Nothing seen bears on the f. 57 reading in `paging_bnf2/readings`.
- Left: views 148-260 except the multiples of three.

## Seen: images already on disk from paging_bnf2, never looked at by eye

These are every-third-view samples, not whole volumes. They were viewed as contact sheets of 320-480 px per opening, at which a short or faint cipher passage can be missed.

| Volume | Views covered by the sheets opened | Result |
|---|---|---|
| Clairambault 324 (btv1b9000770c) | 6-321 | none |
| Clairambault 317 (btv1b90006968) | 6-372 | none |
| Clairambault 313 (btv1b9000775f) | 9-339 | views 319 and 322: du Bellay, June 1529, already in `targets/dubellay` |
| Dupuy 261 (btv1b10035459x) | 3-222 | view 71: believed to be the letter `paging_bnf2` already holds; not compared again |
| Français 20978 (btv1b105006740) | one sheet | none; 78 near-blank views were skipped by an ink threshold |
| Baluze 165 (btv1b90015166) | 3-507 | none |
| Lorraine 377 (btv1b90008143) | 6-42 and 333-732 | none |

Not opened: Clairambault 324 views 324-342, Baluze 165 views 510-525, Lorraine 377 views 43-330, Baluze 167, and the unviewed images of Mélanges de Colbert 26/27, Dupuy 446,
452, 462, 466, 486, 573, Espagnol 143, Baluze 163, 188, 331, 332, Colbert 31 and Lorraine 378.

## Which assigned volumes were already paged whole

- Whole, according to the notes: fr. 15567 and 15568 (`research/sweep_2026-12-20_vienna_paris_deep`).
- No statement of whole paging found, and not paged here: fr. 3983 (btv1b9059406b), 3984 (btv1b9060633d), 3985 (btv1b90606498), 3986 (btv1b9060631k),
  3993 (btv1b9059229n), 5190 (btv1b9059471x), 15564 (btv1b9064027v), Espagnol 318 (btv1b52503046q), Clairambault 325 (btv1b90006916), and italien 1584 (btv1b100373864),
  1585 (btv1b52525947w), 1586 (btv1b10037387k), 1587 (btv1b10033686w), 1588 (btv1b100373881), 1589 (btv1b10037389g), 1590 (btv1b10037390v), 1591 (btv1b100373919),
  1592 (btv1b10037392r), 1593 (btv1b100373936), 1594 (btv1b10037394n). In the italien volumes only the items Mazzatinti marks "In cifre" were checked before.
- fr. 16026 is not digitised; the link in the catalogue (btv1b10033949q) is Colbert 427.
- italien 1583 is not on Gallica. The Arsenal entries carry no ark. italien 1595: no ark found in the notes.

## Next

1. Open Avenel, Lettres de Richelieu, vol. I, for March 1617. If the passage is not deciphered there, the Richelieu letter can go to vetting.
2. View fr. 3985 no. 53 (f. 89), Nevers to "Mr de Gievre", 21 Aug 1593. Tomokiyo calls its cipher portions undeciphered and `known.py` has no entry. Not viewed here.
3. If the host is reopened: fr. 3985, 3984, 3986, 3983, 3993, then italien 1584-1594, then the rest of fr. 20651.

## Correction to report

Catalogue 1308 (italien 1583) links to btv1b10033686w, which is italien 1587 (`targets/it1583/NOTES.md`). Not edited here.
