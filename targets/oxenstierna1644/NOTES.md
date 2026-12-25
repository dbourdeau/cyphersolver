# oxenstierna1644: Axel Oxenstierna to his son Johan, Stockholm, 7/17 June 1644 (APW II C 1 no. 182; Gjörwell Vol. 1; catalogue 11833)

Status: decoded, not read (8 of 13 cipher words sure, 61.5%, up from 6 of 13 = 46.2% after locating three resolved sibling letters in Gjörwell Vol. 1, 1810–1815; three alphabetical nomenclator codes `1152`, `203`, `3540` remain open). The two cipher runs that the editors of the Acta Pacis Westphalicae left unread, noting that the Stockholm keys fail, belong to Axel Oxenstierna's private *"secret Cypher-book"* sent to Johan on 5 November 1643 (*"Eljest haf:r den med Cantzliedt Intz at göra"*), built on the letter table of `spens1626` and `rusdorff1625` lowered by 5, a period-4 Swedish vowel block (`å, ä, ö`), and two alphabetical nomenclator blocks (`132–215` and `484–3825`). The second run ends in plain Latin: *cuius ingenium mihi est notum*, "whose nature is known to me".

Initial target contributed by Brice Dudout (L'Europe chiffrée), 22 Dec 2026, with Claude Opus 5.6 agents (PR #3251), using Viktor Kvant's (`spens1626`) and George Lasry's (`rusdorff1625`) letter table. Updated 25 Dec 2026 by Viktor Kvant (Precatio, with Antigravity AI agent) using C. C. Gjörwell's edition (Vol. 1, 1810–1815, BSB Munich `bsb10408009`) and APW II C 1–4,2.

## Document

Riksarkivet, Stockholm, Oxenstiernska samlingen, A. Ox. Slg. B II, printed in Acta Pacis Westphalicae II C 1, no. 182, p. 251 (APW digital, https://apw.digitale-sammlungen.de/search/display.html?mode=comfort&id=bsb00056722_00283_dok0182). A Swedish letter with two runs of numbers, 10 and 39 groups. We worked from the print only.

## Key

Letters: 24 places repeated three times, 11-34, 35-58, 59-82. In `spens1626` the same order starts at 16. Place by place:

    11 a  12 g  13 n  14 t  15 b  16 h  17 o  18 u  19 c  20 i  21 p  22 -
    23 d  24 k? 25 q  26 x  27 e  28 l  29 r  30 -  31 f  32 m  33 s  34 -

22, 30 and 34 are empty in Kvant's table (w?, y?, z? in Lasry's). 84 and 85 fall just after the letters; in this Swedish text they may be ä and ö. `key.tsv` has every code with its basis.

## Test

`verification/PROTOCOL.md` was written and hashed before the run (hash kept on our machine only). Every key table of this repository with enough one or two digit letter values (469 tables, 5,606 table-and-shift pairs) was tried on both runs.

- The best margin over shuffled keys came at a shift of 5, for three tables that are copies of the same letter order: `rakoczi1632`, `spens1626` and `rakoczi1632b`. In the raw score, long word codes of other tables score higher; they give no sentence.
- `spens1626` at shift 5 scores 0.492; its next best shift gives 0.214.
- Control that keeps the period of 24 and shuffles only the letters: 0 of 20,000 reach the real score (best 0.378). On the last 25 groups alone: 0.964 of the letters fall in Latin words, against 0.568 at best.
- With 5,606 tries a chance hit was expected, and the protocol asked for words of one language in both runs. That is met only in part: the first run gives Swedish *draga*, the second Latin inside a Swedish sentence. The weight rests on the Latin clause: 25 letters in a row, no letter changed.

`screen.py` and `control.py` are the scripts as run, with local paths replaced by `./`.

## Gjörwell Vol. 1 (1810–1815) sibling letters & key expansion (25 Dec 2026, `verify_replay.py`)

Direct inspection of C. C. Gjörwell (ed.), *Bref ifrån Svea-Rikes Canceller Grefve Axel Oxenstierna til Grefve Johan Oxenstierna*, Vol. 1 (Stockholm, 1810–1815; digitized at BSB Munich `bsb10408009`, 280 scans covering 1642 to summer 1645) and full-text search of APW II C 1–4,2 (`bsb00056722`, `21`, `23`, `24`, `25`) resolved four open questions:

1. **Origin of the key — Axel Oxenstierna's private *"secret Cypher-book"*:** In Letter 51 (Stockholm, 5 November 1643, Gjörwell p. 101; APW II C 1 no. 58), Axel writes to Johan: *"På ded jag och om någre Secreta medh dig à part må kone ex occasione correspondera, sender jag dig en secret Cypher-book, dåraff jag hoos mig beholler et exemplar. Eljest haf:r den med Cantzliedt Intz at göra."* This directly explains why the Stockholm Royal Chancery keys in Riksarkivet failed the APW editors.
2. **Three resolved sibling letters in the exact same key (`transcription_gjorwell_siblings.txt`, 167 groups):**
   - **Letter 54 (Stockholm, 30 Dec 1643, pp. 107–108, 72 groups):** Printed with its contemporary resolution immediately following: *"Jagh råder att i det brytandet emellan oss och Danmark vi skole sökia att vara dee förste; [Och ded innan kort.] Feltmarskalk Horn och Lars Kagg gåå nu till gräntzen medh Armeen in i Skåne."*
   - **Letter 55 (Stockholm, 6 Jan 1644, p. 112, 40 groups):** Contemporary resolution immediately following: *"Feltmarskalken Gustaff Hoorn gåår till gräntzen; ähr armerat at göra Fienden infall, och nyttja hans Landh."*
   - **Letter 56 (Stockholm, 25 Feb 1644, p. 116, 55 groups):** Gjörwell prints only a short parenthetical summary (*"(Wij sökia till settia fothen uthi Sundedt In på denne sijda.)"*), whereas mechanical replay of the cipher reveals a fuller unresolved second clause: **`Wij sökia till settia foten i Schåne. Och [spi?] till om wii ikke kone få sundet in på denne sida.`**
3. **Key values independently confirmed by Letters 54–56 (`key.tsv`):**
   - **Letters:** `24, 48, 72 = k` (*skole*, *innan kort*, *Kagg*, *ikke*, *kone*), `22, 46 = w` (*wara*, *om wii*), `78 = y` (*nyttia*).
   - **Period-4 Swedish vowel block immediately after `11–82`:** `83, 87, 91 = å` (*på*, *få*, *Schåne*), `85 = ö` (*göra* in Letter 55, confirming *störst* in Letter 60), structurally supporting `84 = ä?` (*där*).
   - **Alphabetical small-word block (`132–215`):** `132 det < 142 denne < 164 Jag < 169 i` (attested twice: *in i Skåne* in L54, *settia foten i Schåne* in L56) `< 170 ähr < 175 medh < 182 nu < 190 och < 201 oss? < 211 wij < 215 till`.
   - **Alphabetical main nomenclator (`484–3825`):** `484 armerat < 485 Armeen < 816 brytandet < 1114 att?` (German alphabetical slot *daß*?) `< 1184 Danmark < 1614 Feltmarskalk < 1836 gåå < 2001 gräntzen < 2046 Gustaff Hoorn < 3604 Skåne < 3825 sökia`.
4. **Consequences for Letter 60 (7/17 June 1644, Gjörwell pp. 129–134):**
   - Gjörwell p. 130 prints the exact same numbers as APW II C 1 no. 182 (confirming APW's transcription) and corrects APW's clear-text typo *lempnat stark* to *lempnat stank efter sig*.
   - `24 = k` (*komma*) and `169 = i` (*draga [1152] d[ä]r **i***) are now independently proven, raising the strict count from **6/13 (46.2%)** to **8/13 (61.5%)** (`draga, i, komma, cuius, ingenium, mihi, est, notum`; *störst* has `85 = ö` confirmed in *göra* but is kept conservative as a hole due to duplicate `38 38 = tt`, and *där* keeps `84 = ä?` structural).
   - `1152` and `3540` are proven to be genuine 4-digit alphabetical nomenclator codes (not merged 2-digit pairs): `1152` falls between `1114` and `1184` (*Danmark*), `203` falls between `201` (*oss?*) and `211` (*wij*), and `3540` falls immediately before `3604` (*Skåne*) — alphabetical `Sa-` right before *cuius ingenium mihi est notum*, contextually pointing to Johan Adler Salvius (kept open without independent attestation).
5. **APW II C 1–4,2 & Gjörwell Vol. 2 check:** In APW II C 1 (Introduction, pp. XXXI–XXXII), Ernst Manfred Wermter confirms that the ciphered correspondence ran during the Swedish–Danish war (Dec 1643 – Aug 1645), that no. 182 is the **sole unresolved cipher passage** across APW II C 1–4, and that the contemporary Stockholm printed-blank codebooks in Riksarkivet (*Chifferklaver*, **Karton I: 21** [1643–1644], **I: 15** [May 1645], **II: 46** [1648]) used the same 3-table design (letters 1–110, small words, and a printed alphabetical German codebook numbered 369–4656). Gjörwell Vol. 1 ends in summer 1645 (p. 191, where Axel notes he lacks time to encipher during the Brömsebro negotiations); Gjörwell Vol. 2 (*Andra bandet*, R. Eckstein, Stockholm 1819, pp. 233–562) is not digitized online (physical copies at KB Stockholm, Uppsala UB, Gothenburg UB).

## Transcription doubts

All visual inspections of Gjörwell Vol. 1 (`bsb10408009`, pp. 101, 107–108, 112, 116, 130, 191) and APW II C 1 (pp. XXXI–XXXII, 251) in the 25 Dec 2026 update were performed by an AI vision session (Antigravity); no human palaeographer inspected the Stockholm manuscript (`A. Ox. Slg. B II`).

- `1152` and `3540` (Letter 60, APW p. 251 & Gjörwell p. 130) - read: `1152` and `3540`; checked: image (Gjörwell `bsb10408009_00214`), decode; both editions print four-digit groups identically, matching the 4-digit alphabetical nomenclator (`1114–3825`) attested in Letters 54–56 rather than merged 2-digit pairs.
- `38 38` (Letter 60, APW p. 251 & Gjörwell p. 130) - read: `38 38`; checked: image (Gjörwell `bsb10408009_00214`), decode; gives a double `t` after *störs* (compare double `t` in `35 38 62 = att` in Letter 54).
- `84`, `85` (Letter 60) - read: `84`, `85`; checked: image (Gjörwell `bsb10408009_00214`, `00196`, `00200`), decode; `85 = ö` confirmed by Letter 55 (`12 85 77 = gör[a]`), alongside `83, 87, 91 = å` in Letter 56.
- `31` in `[f]ellan` (Letter 54, Gjörwell p. 107), `24` in `La[r]s` (Letter 54, p. 108), `54` in `gör[a]` (Letter 55, p. 112), and `57 45 68` in `spi` (Letter 56, p. 116) - read: as printed in Gjörwell; checked: image (`bsb10408009_00191`, `00192`, `00196`, `00200`), decode; likely 1810 typesetting or manuscript slips (`31` for `32=m`, `24` for `29=r`, `54` for `35/59=a`).

## Prior work

Catalogue 11833 (vetted 21 Dec 2026: no solution found in DECODE, Cryptiana or Lasry's results). Searched again on 22 Dec 2026: issues and pull requests of this repository ("Johan Oxenstierna", "11833", "Acta Pacis") and `targets/`: nothing on this letter. On 25 Dec 2026, Gjörwell Vol. 1 (1810–1815, `bsb10408009`) and all five volumes of APW II C (`II C 1`–`4,2`) were searched in full: Gjörwell Vol. 1 prints Letter 60 identically to APW (still unresolved) alongside three resolved sibling letters (Letters 54–56).

`oxenstierna1635` (PR #3130), `oxenstierna1633` and `salvius1635` were tried first and give nothing.

## Remaining gaps

- `1152`, `203`, `3540` (Letter 60) and unresolved nomenclator codes in Letter 54 (`1747`, `310`, `111`, `95`, `1617`) - blocker: open-codes; `1152` sits between `1114` and `1184` (*Danmark*), `203` between `201` (*oss?*) and `211` (*wij*), and `3540` immediately before `3604` (*Skåne*, alphabetical `Sa-`, contextually Salvius).
- `84` (`ä?` in *där*, structurally between `83=å` and `85=ö`) - blocker: too-short (single occurrence).
- Original Stockholm manuscript (`A. Ox. Slg. B II`), Riksarkivet *Chifferklaver* Karton I: 21 (1643–1644) / I: 15 (May 1645) printed German 369–4656 codebooks, and Gjörwell Vol. 2 (Stockholm 1819, pp. 233–562, not digitized online) - blocker: needs-physical-access.

## Escalation

- [x] known-keys: all numeric key tables of this repository screened (22 Dec 2026); Wermter's APW II C 1 description of Riksarkivet *Chifferklaver* Karton I: 21 / I: 15 / II: 46 checked (25 Dec 2026).
- [x] siblings: all Axel–Johan Oxenstierna letters in Gjörwell Vol. 1 (1642–1645, `bsb10408009`) and APW II C 1–4,2 (1643–1649) searched; three sibling cipher letters (Letters 54–56, 167 groups) and the key-transmittal letter (Letter 51, 5 Nov 1643) located and transcribed.
- [x] print: Gjörwell Vol. 1 (1810–1815, pp. 1–192) opened and checked in full; Gjörwell Vol. 2 (1819) not available digitized online.
- [x] clear-pages: contemporary resolutions of Letters 54–56 in Gjörwell Vol. 1 used to confirm `k`, `w`, `y`, `å/ö`, `169 = i`, and 22 nomenclator entries.
