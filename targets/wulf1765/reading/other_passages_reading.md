# Wulf's Additional Cipher Passages in R0003632 (`00018`, `00022`, `00024`)

Status: read in part

Word-level readings and English translations built from `reading/other_passages_3632_decode.txt` (decoded with frozen `verification/key_v1.tsv` after `MANIFEST_v1.sha256` was committed on 10 Dec 2026) and `reading/other_passages_transcription.txt`. The interlinear gloss lines on `00022` and `00024` are assigned to their exact cipher rows below. `[...]` marks words not given cleanly by the key or running into the page edge.

## 1. `R0003632_00018` left (1 row, 17 groups, unglossed)

- **Clear context before:** `⟨... med de därutti afterstående⟩`
- **Raw decode (R1):** `FRED S PRE SE N TE R NE A FÖR E R Ä N EN LIIMÅNAD S`
- **Swedish reading:** `fredspresenterne [af?] för än en [?] månads`
- **Clear context after:** `⟨presenterne, nu mer än en månad ...⟩`
- **English translation:** `⟨... with the remaining⟩ peace presents [?] more than a [?] month's ⟨presents, now more than a month ...⟩`
- **Count:** 5 of 7 cipher words read (2 holes: `A` = `172` punctuation/word break, `LIIMÅNAD` = miscut training entry for `147`).

## 2. `R0003632_00022` left (2 rows, 29 groups + catchword `168`; 1 interlinear gloss line)

- **Clear context before:** `⟨... för Swenska fredens utmärkta låtit; icke förmodat; åtminstone⟩`
- **Gloss assignment:** The gloss line written between R1 and R2 (`till dess den utla[gd] swada sändt presenter med hwad mera`) covers **both R1 and R2**; the mechanical decode (`DE R ES TE RA N DE`) confirms that the faint gloss words read *resterande* rather than *utla[gd] swada*.
- **Raw decode (R1):** `TILL DE S DE R ES TE RA N DE E D ·` (final digit `8` ungrouped; 37 digits on row 1)
- **Raw decode (R2 + catchword `168 = S`):** `S PRE SE N TE · NE OC H VA D · SOM SA Ä LE DE S`
- **Swedish reading:** `till dess de resterande [fr]edspresente[r]ne och hvad [mera?] som således`
- **English translation:** `⟨... at least⟩ until the remaining peace presents and whatever [more?] thus ...`
- **Count:** 9 of 11 cipher words read (2 partial holes: `[fr]edspresente[r]ne` split across row break with unvalued `674`/`334`; `[mera?]` unvalued `263`).

## 3. `R0003632_00022` right (3 rows, 39 groups; 1 gloss line above R1)

- **Gloss assignment:** The gloss line above R1 (`som dertill förr wäl ankommit, så —`) sits over **R1**; R2–R3 carry no gloss.
- **Raw decode (R1–R3):**
  - R1: `S OC FÖR DE PA ÅN FRI FO T TA Ä L TE 6 S VA ÅN`
  - R2: `N SK S · ÅN MA Ä N EN BE TA · S SK L A · HU`
  - R3: `N NI T A`
- **Swedish reading:** `[som dertill förr wäl ankommit, så] [?] [?] [?] [?] [?] hunnit` (only the glossed opening and final word `hunnit` before clear text `⟨innehåll i djupaste underdån ödmiukhet ...⟩` are certain; R1–R2 suffer from unvalued codes and possible 1-digit phase drift).
- **English translation:** `[which had earlier duly arrived thereto, so] [?] have had time ⟨contents in deepest humble obedience ...⟩`
- **Count:** 1 cipher word read mechanically (`hunnit`), plus 6 gloss words above R1; remainder left as holes (`~12` unread words across R1–R2).

## 4. `R0003632_00024` right (4 rows, 68 groups; 3 interlinear gloss lines)

- **Clear context before:** `⟨... men synnerligast nu,⟩`
- **Gloss assignment:** Each gloss line sits **below** its cipher row (continuing smoothly across row wraps):
  - **G1** (`när med freds presenternas completterande och det`) -> **R1 + start of R2** (`H EN A ÅN R MED FRED S PRE SE N TE R NE / S KOM · TE RA N DE OC DET`).
  - **G2** (`mera äfwen så långt på tiden utkommit. Hwarr`) -> **rest of R2 + start of R3** (`E RA Ä F VEN S Å L Å / N G T P Å SE DEN UT K OM MI T A HI N ·`).
  - **G3** (`dat dito ansträngde wäsende [struck] fram förr, att Kejsaren`) -> **end of R3 + R4** (`D Å · / DET NY SS N Ä M DE V Ä TI M FÖR Ä N KEJSARE N HI ·`).
- **Swedish reading:** `[n]är med fredspresenternes [komplet]terande och det [m]era äfven så långt på [ti]den utkommit [?] det nyssnäm[n]de [väsende?] förr än Kejsaren hi[t]`
- **Clear context after:** `⟨kommer, samt den sidstbegiärda crediten ...⟩`
- **English translation:** `⟨... but most especially now,⟩ when the completion of the peace presents and the rest has also stretched out so far in time [?] the aforementioned [business?] before the Emperor arrives here ⟨together with the last-requested credit ...⟩`
- **Count:** 18 of 24 cipher words read mechanically by `key_v1.tsv` (6 partial/unvalued holes: `[n]är`, `[komplet]terande`, `[m]era`, `[ti]den`, `[?]`, `[väsende?]`, plus edge-cropped `hi[t]`; all confirmed by the contemporary interlinear glosses G1–G3).

## Summary across R0003632 additional passages (`00018`, `00022`, `00024`)

- Total across the four short passages: **33 of ~54 cipher words** read mechanically by `key_v1.tsv` (**61.1%**), with all gloss lines on `00022` and `00024` now aligned to their exact rows (every gloss line on `00024 right` lies below its cipher row).
