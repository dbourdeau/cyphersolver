# Arabic pages visual (31 Dec 2026)

Builds the data for the interactive page `docs/arabic-pages/` ("What is hidden in 7,127 Arabic manuscripts?"), made from
the page-by-page scan of the BnF Arabe collection (23 to 31 December 2026).

- `prep.py` packs the 1,459,534 grey pictures into `light.webp`, `marks.png`, `volumes.json` and the sheets in `t/`.
- `images.py` makes the large pages and practice strips in `img/`.
- `mkfinds.py` writes `finds.json`, the 39 places shown as lights (`docs/arabic-pages/finds.js`).
- `day-version/` is the first, ivory-coloured version of the page's code. It uses the same data files.

The downloaded pictures and the model output stay outside the repository.
