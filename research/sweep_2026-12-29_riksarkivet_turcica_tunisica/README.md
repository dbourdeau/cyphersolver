# Riksarkivet sweep (2026-12-29)

Run by William L. L. Williams V (willwilliams111) with Claude Opus 5.5 (Anthropic), 29 Dec 2026. The next volumes on
the `python tools/build_coverage.py --next` list after the 28 Dec sweep
(`research/sweep_2026-12-28_riksarkivet_varjehanda/`), paged in full.

**No new lead** (`candidates.json` is `[]`). Three coverage records are added to `sweep_coverage.json`: one green
volume whose cipher is already in `targets/cantersten1648/`, and two red volumes.

## Routes

Same as on 28 Dec: IIIF collection `https://lbiiif.riksarkivet.se/collection/arkiv/<NAD id>`, manifest
`https://lbiiif.riksarkivet.se/arkis!<R-number>/manifest`, images
`.../v3/arkis!<R-number>_<nnnnn>/full/!1400,1400/0/default.jpg`. `fetch.py` and `contact_sheet.py` re-run the
paging. Images were kept outside the repository and are not included.

- No 403, 429 or 503 from lbiiif.riksarkivet.se. Images took 8-16 seconds each.
- Requests: 7 collections, 5 manifests, 264 images and 1 enlarged region, about 280 in all, one at a time, under the
  300-a-day budget.
- `sok.riksarkivet.se` showed a "Jag är inte en robot" check in the browser on this day; it was left alone and not
  used.

## Search terms

None: the volumes were paged image by image, not searched.

## Volumes

| Volume | Title | Image series | Images | Seen | Result |
|---|---|---|---|---|---|
| SE/RA/2115/I/5/18 | Diplomatica Polonica, Lars Cantersten, Koncept, 1648 | R0003212 | 27 | 1-27 | cipher on image 10 only; already used by `targets/cantersten1648` (green) |
| SE/RA/2119/2119.1/I/9/30 | Turcica, von Höpkens berättelse om Turkiet, 1742 | R0003655 | 40 | 1-40 | no cipher (red) |
| SE/RA/2119/2119.7/4 | Tunisica, Tunisiska bejers brev till Kungl. Maj:t, 1731-1808 | R0003593 | 197 | 1-197 | no cipher (red) |
| SE/RA/2119/2119.1/I/6/11 | Turcica, Thomas Funck, Koncept, 1711-1713 | none | 0 | - | IIIF collection empty, not paged |
| SE/RA/2119/2119.1/I/6/12 | Turcica, Thomas Funck, Koncept, 1711-1713 | none | 0 | - | IIIF collection empty, not paged |

Method: every image at 1400 px on the long side, looked at in contact sheets of eight (about 900 px a spread); the
one page with figures looked at again at about 1600 px.

## What was seen

- **Cantersten, Koncept 1648.** Drafts of his reports. Number groups appear only on image 10 (right page), e.g.
  `121.86.107.95.10.45.35.64` and `128.111.49.77.10.18.99.36.72.17.32.70.266.143`. These are the drafts that
  `targets/cantersten1648/NOTES.md` already uses (images R0003212_00009 to 00013), so no lead.
- **von Höpken, 1742.** A fair copy of Carl Fredrik von Höpken's Swedish report on Turkey, signed "C. Fr. Höpken";
  clear throughout.
- **Tunisica, 1731-1808.** Letters of the beys of Tunis to the Swedish kings in Ottoman Turkish and Arabic, with
  tughras and seals, each followed by Swedish, French, Italian or English translations (Or. kat. 280-290, translations
  by Aurivillius and others); the bundle "Strödda handlingar 1731" (Jean von Utfall and Joseph Hudson on the Tunis
  treaty, 1731-1732); Commerce-Collegium protocols on the consul Georg Logie, 1735-1739; the Swedish ratification of
  the 1736 peace and trade treaty (articles I-XXIV); papers on the Tunis presents, 1739-1764 (Molinari, Khalil
  Efendi, consul Axel Ferner); and Italian consular papers of Carlo Tulin and Frumerie, 1799-1808. All clear.

## Wachschlager 1698 (images 1-311, 315, 317 and 321 seen; 312-447 still to do)

[SE/RA/2115/I/22/108](https://lbiiif.riksarkivet.se/arkis!R0003742/manifest), Diplomatica Polonica, "Residenten
Georg Wachschlagers bref ufur Warsaw 1698": the Swedish resident's reports to Karl XII from Warsaw, January-August
1698, with their enclosures. Same IIIF route as above (!1400 px), one request at a time; 12 requests dropped by our
own proxy and were fetched again; no 403, 429 or 503; about 315 requests. Every image was looked at on sheets of eight.

What it holds: the fight between the Cardinal Primate Radziejowski and August II after the 1697 election; the
Rokosz and the Łowicz treaty of 5 May 1698 (French copy, images 225-238); the Sapieha-Ogiński war in Lithuania; the
Pacification Sejm diary (images 182-204); Brandenburg's Baron Hoverbeck as mediator; the Danish and Swedish alliance
talks; copies in Latin, French and Italian (papal briefs of Innocent XII, Lord Paget's report from Adrianople,
Mavrocordato's letters). No cipher on images 1-300: the reports are in clear German throughout, and the enclosures are
clear copies.

Images 301-326 were asked for later the same UTC day (30 Dec, from 13:47Z), at the contributor's request, which took
the day's total for this host to about 375 requests, over the ~300 we budget per host and day. From image 312 the
server slowed to about 40 seconds an image and most requests timed out (no 403, 429 or 503), so we stopped at 15:02Z.
Images 301-311, 315, 317 and 321 came through and were looked at: reports and enclosures of August and September 1698
(the Lemberg camp, the Danish alliance, a French news letter, the start of a "Diarium" of Lemberg), all in clear. The
coverage record is marked "part"; images 312-447 (except 315, 317, 321) are left for another day.

## What is left

- Wachschlager (SE/RA/2115/I/22/108): images 312-447, except 315, 317 and 321.
- Riksarkivet `--next`, larger volumes not reached today: SE/RA/2115/II/3/248 (Johan Kock, 1650-1653, R0003217, 399 images), and the Ulrika Eleonora series K 228-256
  (SE/RA/710003/02/007/d/2).
- The two Funck volumes (I/6/11 and I/6/12) have no images on IIIF; they need the reading room or a later scan.
