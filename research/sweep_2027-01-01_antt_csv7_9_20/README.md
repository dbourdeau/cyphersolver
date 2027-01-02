# Torre do Tombo, Colecção de São Vicente liv. 7, 9 and 20 sweep (2027-01-01)

Run by William L. L. Williams V (willwilliams111) with Claude Opus 5.5 (Anthropic), 1-2 Jan 2027. Follows
`research/sweep_2026-12-11_antt_csv1/` (liv. 1) and `research/sweep_2026-12-29_antt_csv5/` (thirteen volumes). The
collection's summaries never say whether a letter is in cipher, so the volumes are paged image by image.

**No cipher seen on any of the 466 images of liv. 9, the 569 images of liv. 7 or the 306 images of liv. 20.**
`candidates.json` is `[]`.

## The volumes

| Volume | DigitArq record | Dates | Images | What it holds |
|---|---|---|---|---|
| [PT/TT/CSV/9](https://digitarq.arquivos.pt/documentDetails/48dc7344311d4a169f678689f79ad209) | 48dc7344311d4a169f678689f79ad209 | 1551-1560 | 466 | "Várias cartas e provisões do rei D. João III e da rainha D. Catarina e várias homenagens": royal letters and provisions, donations and confirmations (many in Portuguese chancery form), homages, a printed-style fair copy of part of the Regimento dos Vedores da Fazenda |
| [PT/TT/CSV/7](https://digitarq.arquivos.pt/documentDetails/cfc6014bf7d543c29877bb00d4c5470e) | cfc6014bf7d543c29877bb00d4c5470e | 1533-1551 | 569 | The removal of royal remains to Belém (João III's orders to Pêro Carvalho, provedor das obras, numbered articles and drafts; lists of brocades and cloths with costs), the Braga archbishopric under the Infante D. Duarte (1542: letters to the chapter and officers, the Rota judgement, Latin instrument with notary's sign), letters to the king from Braga (signed "G. de Cnall."), Coimbra university letters of 1542, and a run of letters in a rapid personal cursive |
| [PT/TT/CSV/20](https://digitarq.arquivos.pt/documentDetails/821a9808e7f141e2aa473ef75c18e796) | 821a9808e7f141e2aa473ef75c18e796 | 1643-1688 | 306 | Court ceremony papers: journeys of Queen Luísa de Gusmão, baptism of Infante D. Pedro (1648), succession and regency, acclamation of Afonso VI, Catarina of Braganza to England, funerals (João IV, Afonso VI, Maria Francisca) |

Languages: Portuguese, some Latin (liv. 7 Rota instrument).

## Route and method

- **Search terms:** none. A paging sweep, not a catalogue search.
- **Finding the volumes:** DigitArq's own hierarchy tree for PT/TT/CSV, opened as a normal page in the contributor's
  Chrome. (The `/api/docs/path` route answers 401 without a sign-in; it was not used.)
- **Route:** DigitArq's open JSON API, as in the earlier sweeps: scan list
  `GET /api/rdigital/<record>?fromIndex=0&max=3000`, each scan `GET /api/rdigital/dissemination?fileId=<id>`.
  One request at a time, at least 3 s apart, honest User-Agent, stop at the first 403/429/503 (`fetch_antt.py`).
  No 403, 429 or 503. About 1,350 requests on 1 Jan and about 180 on 2 Jan (the rest of liv. 20). The contributor
  approved going past 300 a day; this is more than the about 300 per host and day asked for in #5537, and it is
  stated here so the maintainer can weigh it.
- `ink2.py` measures the ink share inside the page below the scanner's label bar; scans under 0.5% (blank versos,
  covers, show-through; spot-checked) were set aside, and every other scan was laid out nine to a sheet at about 620 px a page
  (`sheet3.py`, `mk.sh`) and looked at: 183 of the 306 scans of liv. 20 passed the ink filter. Pages in unusual hands
  were opened larger (liv. 9 images 79, 121, 243, 404; liv. 7 image 125).
- No images are committed.

## Result

No page in liv. 9, liv. 7 or liv. 20 carries cipher: no runs of figures or invented signs, no letter groups, no interlinear
decipherment, no key.

Checked and set aside:
- liv. 9 image 404 and liv. 7 images 125, 164-168, 188-201: a very rapid personal cursive with long-tailed letters (letters signed "Fr. Carlos"/"F. Carvalho"). It looks strange at sheet size, but opened large it is ordinary Portuguese, not cipher.
- liv. 9 image 121 and liv. 7 image 208: columns of sums (accounts).
- liv. 7 images 27, 56, 60: tally strokes in the margin.
- liv. 7 image 512: a notary's sign.
- liv. 20 images 130-131, 229-231: lists of town councils (câmaras) and chapters to be written to, each name ticked
  with a cross; images 138-139: revenue accounts in figures; image 278: show-through dots from the facing page.
- liv. 20 holds the 1661 marriage treaty of Catarina of Braganza and Charles II (images 133-136, Portuguese fair
  copy) and letters on her journey to England (images 151-157, 168-180): all in clear.

## What is left

- Still unpaged in the collection: liv. 2, 4, 6, 11, 14, 16, 21, 25 (25 = Brochado, see PR #5874), 26.
