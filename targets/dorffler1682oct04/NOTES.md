# Notes — Simon Dörffler to King Charles XI, Kraków, 4 October 1682 (Catalogue #1772)

Status: read in part (application of Simon Dörffler's unchanged original archival key `targets/dorffler1682/key.tsv` to the previously unworked dispatch of Kraków, 4 October 1682 [23 Sept O.S.], `R0003594_00276R`–`00277L`; 124/124 visible groups mapped = 100.0%; 36/44 cipher words exact in `docs/_replay.py --check` = 81.8%, 0.0% unmarked; 5,000-trial non-circular German trigram control passes at z = +5.193, 0/5,000 exceedances).

## Method & provenance

- Primary scans (`R0003594_00276` and `R0003594_00277`) downloaded at 3200 px width from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark); closing date `Cracau d. 4. Octob. Ao. 1682` verified on `R0003594_00278L`.
- `key.tsv` is copied byte-for-byte from `targets/dorffler1682/key.tsv` (Simon Dörffler's original *Clavis Positiva et Resolutiva*, Riksarkivet Chifferklaver vol. 3, folder III:20, transcribed by Mike German). Zero key entries were modified.
- A faint Stockholm chancery interlinear decipherment is present above the cipher lines on `00276R`–`00277L` (as on `p303`, `p304`, and `v101p277` in `targets/dorffler1682/`); every encipherer digit slip and gutter-clipped group is kept verbatim in `transcription.txt` and bracketed as a hole in `reading.md`.

## Transcription doubts

- `276R02`: `57` (group 6, in `23 27 57 122 33 128 55 112 33`) — read: `57` (`q`); checked: image, decode. Clearly written `57` in ink by Dörffler for `56` (`p`) in `im[p]ressiones`; kept verbatim as `57` and counted as a hole.
- `276R04`: `133` (group 3, in `133 42 48 34`) — read: `133` (`ti`); checked: image, decode. Clearly written `133` in ink for `113` (`ni`) in `[ni]cht`; kept verbatim as `133` and counted as a hole.
- `277L02`: `72` (group 7, in `129 28 72 32 28`) — read: `72` (`ce`); checked: image, decode. Clearly written `72` in ink for `77` (`de`) in `son[de]rn`; kept verbatim as `72` and counted as a hole.
- `277L05`: `173` (group 1, in `173 156`) — read: `173` (`hafft`); checked: image, decode. Digit-transposition slip by Dörffler for `137` (`we`) in `[we]der`; kept verbatim as `173` and counted as a hole.
- `277L02`, `277L03`, `277L05`, `277L06`, `277L07`, `277L08`: right-edge gutter of `R0003594_00277L` clips the final 1–2 groups on lines 2, 3, 5, 6, 7, 8 (`bes[s]er`, `setze[n]`, `[pohlen]`, `[moscow j]etzeger`, `[habe]`, `rathe[n]`); omitted from `transcription.txt` and bracketed in `reading.md`.

## Remaining gaps

- Right-edge gutter-clipped digits on `R0003594_00277L` (`bes[s]er`, `setze[n]`, `[pohlen]`, `[moscow j]etzeger`, `[habe]`, `rathe[n]`) - blocker: damaged-scan; tight binding gutter clips the last 1–2 groups on 6 lines of `00277L`, though all 6 completions are confirmed by syntax and the interlinear chancery gloss (`needs-physical-access`).

## Escalation

- [x] siblings: checked `targets/dorffler1682/` (`p301`–`p603`, `v101p209`, `v101p277`, `v103p17`) and confirmed `R0003594_00276R`–`00277L` is completely unworked.
- [x] clear-pages: read clear German framing on `R0003594_00276R` (`d. 23 Septb.`), `00277L–R`, and closing date/signature `Cracau d. 4. Octob. Ao. 1682` on `00278L`.
- [x] known-keys: applied unchanged original archival key `targets/dorffler1682/key.tsv` (124/124 groups mapped = 100.0%).
- [x] print: checked catalogue #1772 and GitHub PRs; no prior reading of `R0003594_00276R`–`00277L` found.
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`: 0.0% unmarked) and 5,000-trial non-circular German trigram control (`control.py`: z = +5.193, 0/5,000 exceedances).
- [x] retry: re-checked all four encipherer slips (`57`, `133`, `72`, `173`) and gutter edges on 3200 px crops.
- [ ] physical: inspecting the bound gutter of `SE/RA/2115/I/19/100` fol. 277L in Riksarkivet would confirm the 6 clipped edge groups (`needs-physical-access`).
