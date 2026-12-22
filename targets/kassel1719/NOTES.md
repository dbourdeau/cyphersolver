# Landgrave Carl of Hesse-Kassel & Lord Stanhope to Queen Ulrika Eleonora — June 1719 (`K 238`, `A0073642`)

## Document and archival source

- **Archive:** Stockholm, Riksarkivet, *Kungliga arkiv, Skrivelser till Ulrika Eleonora d.y. i kvart*, `SE/RA/710003/02/007/d/2/K 238` (`A0073642`, *Hessen-Kassel, Karl, 1714–1720*), Public Domain Mark 1.0 (`https://lbiiif.riksarkivet.se/arkis!A0073642/manifest`, 198 images).
- **Bare June 1719 cipher dispatches decoded here (`transcription_june1719.txt`, 13 pages, 2,231 numeric cipher tokens, 210 distinct codes):**
  - **`L42` (`00101`; bare duplicate `00142h`):** British Secretary of State Lord Stanhope (Pyrmont, 25 June 1719) to Baron von Boyneburg, in French (132 cipher tokens; **132/132 = 100.0%** decoded; **42/43 = 97.67%** cipher words read in `reading_L42.md`).
  - **`L41` (`00097–00099`; duplicate `00143–00145`):** Swedish-British Peace Propositions enclosure (June 1719), in German (715 tokens; **706/715 = 98.74%** decoded).
  - **`L43` (`00122–00123`; duplicate `00127–00128`):** Landgrave Carl (Weissenstein, 29 June 1719) to Queen Ulrika Eleonora regarding Prince Fredrik of Hesse, in German (177 tokens; **172/177 = 97.18%** decoded).
  - **`L44` (`00116–00118`; duplicate `00129–00131`):** Landgrave Carl P.S. 1mum (Weissenstein, 29 June 1719), in German (482 tokens; **465/482 = 96.47%** decoded).
  - **`L46` (`00133–00136`; duplicate `00139–00142v`):** Landgrave Carl Chancery Dispatch (Weissenstein, 29 June 1719), in German (725 tokens; **719/725 = 99.17%** decoded).
- **Separate archival clear copies (NOT consulted during key recovery or decoding):** Inventory of `A0073642` shows contemporary clear copies survive in the same volume (`00102` for `L42`, `00110–00114` and `00124–00125` for `L43–L45`, `00137–00138` for `L46`, and likely `00146–00147` for `L41`). None of those clear copies was opened or consulted during key building or decoding; nevertheless, because separate contemporary clear copies survive in the same archive volume, `first_break` is set to `false` and `plaintext.location` is recorded as `["separate folio"]`.

## Two cipher systems in `K 238` (`A0073642`)

1. **June 1719 cipher (`key_june1719_dg.tsv` & `key_june1719.tsv`, used across `L41–L47`):** A strictly alphabetical German/French syllable + letter + nomenclator table (`1..636`, e.g., `10=a, 11=ab, 12=ac, 17=al, 19=an, 22=as, 24=au, 26=b, 27=ba, 30=be, 70=ch, 131=d, 132=da, 135=de, 137=di, 138=do, 141=du, 153=e, 159=ei, 164=er, 165=es, 232=g, 236=ge, 265=h, 266=ha, 269=he, 311=ho, 335=l, 336=la, 339=le, 341=li, 342=lo, 346=m, 347=ma, 350=me, 352=mi, 353=mo, 357=n, 358=na, 361=ne, 363=ni, 364=no, 368=o, 369=ob, 464=r, 466=ra, 468=re, 470=ri, 471=ro, 514=s, 515=sa, 518=se, 520=si, 521=so, 525=sp, 536=st, 537=sta, 540=ste, 547=t, 548=ta, 551=te, 553=ti, 557=tu, 569=u, 611=vo, 618=wa, 619=we, 620=wi, 621=wo, 629=y, 630=z, 632=zei, 633=zi, 634=zo, 635=zu`).
   - **Strictly `Dg`-only baseline (`key_june1719_dg.tsv`, 96 entries):** Built exclusively from the four glossed June 1719 pages (`00119`, `00151–00153`, `L45` & `L47`) with zero peeking at `L41–L44, L46`. Replayed blind across the 5 bare letters (`decryption_june1719_dg.txt`), it decodes **1,904 / 2,231 tokens (85.34%)**.
   - **Complete blind alphabetical key (`key_june1719.tsv`, 185 entries):** Adds 89 entries constrained by alphabetical monotonicity (`c_lo < c < c_hi`) and blind context across `L41–L46`, still with zero peeking at any clear copy. Replayed mechanically (`decryption_june1719.txt`), it decodes **2,194 / 2,231 tokens (98.34%)** (`L42` 100.0%, `L46` 99.17%, `L41` 98.74%, `L43` 97.18%, `L44` 96.47%).
2. **May 1719 cipher (`key_may1719.tsv`, used across `L36–L38`, 6–22 May 1719):** A completely separate 6-homophone alphabetical letter matrix (`10–15=a`, `16–21=b`, `22–27=c`, `28–33=d`, `34–40=e`, `41–46=f`, `47–52=g`, `53–57=h`, `58–63=i`, `64–67=k`, `68–73=l`, `74–80=m`, `81–86=n`, `87–92=o`, `93–98=p`, `99–104=q`, `105–110=r`, `111–116=s`, `117–122=t`, `123–128=u`, `129–134=v`, `135–139=w`, `140–146=y`, `147–152=z`) plus 25 nomenclator codes (`205–635`, e.g., `205=Ihro Kayserl. Majestät`, `368=Pommern`, `575=Holstein`, `576=Bremen`, `577=Verden`, `635=Printz Eugene`), recovered from the 7 glossed May pages (`00082–00083`, `00104–00108`).
3. **October 1719 book cipher (`L50`, 1 Oct 1719, `00165`):** Pure book references (`p. 68–458`), not yet attempted.

## Replay and verification

- `python3 targets/kassel1719/verify_replay.py` verifies both `decryption_june1719_dg.txt` (`1,904/2,231 = 85.34%`) and `decryption_june1719.txt` (`2,194/2,231 = 98.34%`) byte-for-byte.
- **Visual inspection disclosure:** All 47 cipher pages of `K 238` (`A0073642`) were transcribed by two independent AI vision readers (`A` and `B`, raw agreement 98–100% on `L41–L42, L46`, 91.5–97.3% on damaged `L44`) and adjudicated by a third AI judge (`D`); no human palaeographic verification yet. `reading_review` is omitted for maintainer grading.

## Transcription doubts

All visual readings were performed by AI vision sessions (two readers + third-judge adjudication; no human eye-check yet):

- `00101` (`L42` Stanhope, 132/132 = 100.0% A/B agreement) - read: `auave` (`24 10 573`) at line 4 (`de votre lettre de [hier/au-] avec`); checked: transcription (two AI readers), decode; `24=au` may stand for French *d'aujourd'hui* or a scribal slip for *d'hier*.
- `00117–00118` (`L44`, lower A/B agreement 91.5% on `00117` due to ink show-through/faint digits) - read: uncertain digits flagged with `?` or `??` (`?50`, `1??`, `6??`, `3?7`, `??`, `5?3`, `??5`, `4?1`, `6?9`, `?73`) in `transcription_june1719.txt`; checked: transcription, decode; kept honestly as bracketed holes `[?]` in `reading_june1719_de.md`.
- `00122–00123` (`L43`) - read: `?21`, `?51`, `6?9`, `??` flagged in `transcription_june1719.txt`; checked: transcription, decode; kept as `[?]` in `reading_june1719_de.md`.
- `00136` (`L46`) - read: `#??`, `#464`, `#137?` (book-cipher / marginal-marked tokens) in `transcription_june1719.txt`; checked: transcription, decode; kept honestly as `[?]` in `reading_june1719_de.md`.

## Remaining gaps

- 37 unvalued or `?`-damaged numeric cipher tokens across `L41, L43, L44, L46` (out of 2,231 tokens; plus 44 bracketed uncertain/illegible words in `reading_june1719_de.md`, 538/582 = 92.44% read) - blocker: open-codes; most occur on ink-damaged pages `00117–00118` (`L44`) or are singleton proper-name/political codes (`376`, `394`, `305`, `365` in `L41`, `523`, `563` in `L43`) not attested in the four glossed pages `119, 151–153`.
- Contemporary separate clear copies (`00102` for `L42`, `00110–00114` & `00124–00125` for `L43–L45`, `00137–00138` for `L46`, `00146–00147` for `L41`) not yet transcribed or collated against the blind decodes - blocker: workable; left unread intentionally during this blind decode so the alphabetical key recovery remains uncontaminated.
- October 1719 pure book cipher (`L50`, image `00165`, `p. 68–458`) - blocker: no-key-material; printed reference book not yet identified.

## Open avenues

- Collating the separate archival clear copies (`00102`, `00110–00114`, `00124–00125`, `00137–00138`, `00146–00147`) against `decryption_june1719.txt` will independently verify every blind-deduced alphabetical code in `key_june1719.tsv` and resolve the remaining singleton political codes (`376`, `394`, `305`, `365`, `202`, etc.) and damaged spans on `00117–00118`, bringing `L41–L46` to ~99–100%.
- Transcribing and translating the May 1719 glossed/bare twin letters (`L36–L38`, `00082–00091`, `00104–00108`) with `key_may1719.tsv`.

## Escalation

- [x] siblings: full 198-image inventory of `K 238` (`A0073642`) completed; identified all 3 cipher systems (May 1719, June 1719, Oct 1719) and paired all duplicates/triplicates.
- [x] clear-pages: located the 4 glossed June 1719 pages (`00119`, `00151–00153`) and 7 glossed May 1719 pages (`00082–00083`, `00104–00108`) used for key recovery; separate clear copies (`00102`, `00110–00114`, `00124–00125`, `00137–00138`, `00146–00147`) noted but deliberately not peeked at during blind decoding.
- [ ] archival-key: no key sheet survives in `K 238`; Marburg Hesse-Kassel archives (`HStAM`) not yet checked for the 1719 key tables.
- [ ] human-palaeography: no human eye-check yet of the AI-adjudicated transcriptions.
