> Maintainers' note, 25 Dec 2026 (PR #3796): filed here because it is the same key (one key, one entry). 34 of 47 cipher words (72.3%) are given whole by the key: the contributor's count of 44 leaves out three words that are lost in the binding (Pohlen, Moscow, habe), and they are holes here as on the other pages of this folder. The signs were not compared with the scan in the review.

# Notes — Simon Dörffler to King Charles XI, Kraków, 4 October 1682 [24 Sept O.S.] (Catalogue #1772)

Contributor's status line (counts replaced by the maintainers' note above): read in part (application of Simon Dörffler's unchanged original archival key `targets/dorffler1682/key.tsv` to `R0003594_00276R`–`00277L`, Kraków, 4 October 1682 N.S. [24 September O.S.]; 122/122 complete visible groups mapped = 100.0%; 34/44 cipher words exact in `docs/_replay.py --check` = 77.3%, 10 marked, 0 unmarked; 5,000-trial non-circular German trigram control using `lang/lexicons/de.json.gz` passes at z = +4.882, 0/5,000 exceedances, p = 0.0002).

## Method & provenance

- **Prior work credited (`dudout`):** Brice Dudout (`origin/main:research/dudout_dorffler1773/c05/`, 14 Nov 2026) previously transcribed (`T-C05.txt`) and decoded (`D-C05.txt`) image `277L` (66/72 groups agreed); image `276R` (52 groups) is newly transcribed here. All 6 blind-check corrections on `277L` from `@bdudout`'s review of PR #3796 have been incorporated.
- Primary scans (`R0003594_00276` and `R0003594_00277`) downloaded at 3200 px width from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark); closing date `Cracau d. 4. Octob. Ao. 1682` (N.S., corresponding to 24 September 1682 O.S.) verified on `R0003594_00278L`.
- `key.tsv` is copied byte-for-byte from `targets/dorffler1682/key.tsv` (Simon Dörffler's original *Clavis Positiva et Resolutiva*, Riksarkivet Chifferklaver vol. 3, folder III:20, transcribed by Mike German). Zero key entries were modified.
- A faint Stockholm chancery interlinear decipherment is present above the cipher lines on `00276R`–`00277L` (as on `p303`, `p304`, and `v101p277` in `targets/dorffler1682/`).

## Transcription doubts

- `276R02`: `57` (group 6, in `23 27 57 122 33 128 55 112 33`) — read: `57` (`q`); checked: image, decode. Written `57` in ink by Dörffler for `56` (`p`) in `im[p]ressiones`; kept verbatim and counted as a hole.
- `276R04`: `133` (group 3, in `133 42 48 34`) — read: `133` (`ti`); checked: image, decode. Written `133` in ink for `113` (`ni`) in `[ni]cht`; kept verbatim and counted as a hole.
- `277L02`: `72` (group 7, in `129 28 72 32 28`) — read: `72` (`ce`); checked: image, decode. Written `72` in ink for `77` (`de`) in `son[de]rn`; kept verbatim and counted as a hole. Line ends `67 [1~]` (clipped at gutter for `be[ss]er`).
- `277L03`: ends `127 34 [1~]` — only `1…` visible before gutter (blind-checked on 3696 px scan; fits `142 = ze` in `set[zen]`); bracketed as `[1~]` and counted as a hole.
- `277L05`: `173` (group 1, in `173 156`) — read: `173` (`hafft`), digit-transposition slip for `137` (`we`) in `[we]der`. Line ends `23 [2~]` — only `2…` visible before gutter (fits `28 = n` in `i[n]`); bracketed as `[2~]` and counted as a hole.
- `277L06`: group 3 is `27` (`m`, blind-checked on 3696 px scan; slip for `74 = co` in `[co]niunction`, matching the gloss `conjunction`). Group 7 confirmed `28` (`n`). Group before `156` (`44` in `transcription.txt`) has its first digit covered by a letter tail and its second digit looks like `8`, so `18` is likely; both `44` and `18` decode to `e` (`wieder`). Line ends `156 [32~]` (clipped at gutter, fitting `323 = moscow`, matching the gloss).
- `277L07`: group 3 confirmed `143` (`zi`, giving `[j]etziger` as in the gloss).
- `277L09`: group 2 confirmed `58` (`r`).

## Remaining gaps

- Right-edge gutter-clipped digits on `R0003594_00277L` (`be[ss]er`, `set[zen]`, `i[n]`, `[Pohlen]`, `[Moscow]`, `[j]etziger`, `[habe]`, `rathe[n]`) - blocker: damaged-scan; tight binding gutter clips the last 1–2 groups on 6 lines of `00277L`, though all completions are confirmed by syntax and the interlinear chancery gloss (`needs-physical-access`).

## Escalation

- [x] siblings: checked `targets/dorffler1682/` and `research/dudout_dorffler1773/c05/` (`277L` previously decoded by `dudout`; `276R` new).
- [x] clear-pages: read clear German framing on `R0003594_00276R`–`00277L` and closing date/signature `Cracau d. 4. Octob. Ao. 1682` on `00278L`.
- [x] known-keys: applied unchanged original archival key `targets/dorffler1682/key.tsv` (122/122 complete visible groups mapped = 100.0%).
- [x] print: checked catalogue #1772, `research/dudout_dorffler1773/c05/`, and GitHub PRs.
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`: 34/44 exact = 77.3%, 0.0% unmarked) and 5,000-trial non-circular German trigram control using `lang/lexicons/de.json.gz` (`control.py`: z = +4.882, 0/5,000 exceedances, p = 0.0002).
- [x] retry: incorporated all 6 `@bdudout` blind-check corrections on `277L` and re-ran replay and control.
- [ ] physical: inspecting the bound gutter of `SE/RA/2115/I/19/100` fol. 277L in Riksarkivet would confirm the clipped edge groups (`needs-physical-access`).
