# R5450 (ASMi Carteggio Sforzesco cart. 1597, no. 150, DECODE I30484) — Decipherment & Reading

- **Catalogue / Archival ref**: Catalogue `#2400` (ASMi Carteggio Sforzesco, cart. 1597, no. 150; DECODE `R5450` / `I30484`).
- **Status**: Ciphertext-only recovery (`×3.0 Codebreaker` eligible), zero contextual splits.
- **Tools used**: Python deterministic replay & verification scripts, custom C simulated-annealing homophonic solver trained on a 15th-century Italian chancery 4-gram model, and AI assistance (Antigravity / Gemini) for blind glyph transcription and historical/linguistic checks, with every doubtful sign settled directly against enlarged DECODE page crops (no overlay).
- **Image terms**: Worked from authorized DECODE high-resolution PDF scans (`IMG_R5450_I30484_P.pdf`); in compliance with DECODE terms, no images, renders, or crops are committed to git.

## Verification Summary
- **Deterministic replay**: `python3 decode.py` reproduces 14/14 cipher rows (111 raw slots) from `r5450_transcription.txt` × `key.tsv` → `decryption.txt`, verified 100% token-for-token by `audit_counts.py`.
- **Blind 5x shuffle control (`n=5`, `V=35`, `N=500`)**: `REAL = -1012.49` vs `SHUF mean = -1682.56 (sd = 9.43)` → **`z = +71.03`** (`DIFF = +670.07`).
- **Strict official cipher-word count** (`segmentation.txt`, clear header *"Post scripta"* and clear tail excluded from denominator):
  - **Standard strict count**: **104 / 110 cipher words SURE (94.5%)**, 6 HOLES (`{fr.}`, `{od.}`×2, `{mf.}`, `L09: messeroglo`, `L10: bia`).
  - **Strictest count** (also downgrading the single scribal omission `L02: sriue` = *s[c]rive* to `HOLE`): **103 / 110 (93.6%)**.
  - **Reference count excluding period-delimited abbreviation `{fr.}`** (`L05`, *Fioren[tini]*): **104 / 109 (95.4%)** (strictest: **103 / 109 = 94.5%**).

---

## Historical Context & Summary
A Milanese diplomatic postscript signed *"Idem Jo: andreas"* (Giovanni Andrea Cagnola, Sforza envoy) reporting intelligence shown to him by **Cavalchino** (Guidoboni) from letters written on the 24th of the previous month by **Marino** (Marino Tomacelli, King Ferrante of Naples's ambassador in Florence) to the King, naming leading Florentine statesmen **Antonio Ridolfi**, **Tommaso Soderini**, **Giannozzo Pitti**, and **Lorenzo di Piero de' Medici** (*Lorenzo il Magnifico*, c. 1469–1471). It warns that the Florentine circle is strongly inclined toward King Ferrante's wishes if the Duke of Milan refuses the proposed *inteligentia*, and that Lorenzo shares the same disposition, expecting his faction to hold the whole city of Florence in its grip (*tuta quella cità in pugno*).

---

## Normalized Italian Text (Cipher Body + Clear Frame)
> *[Clear header]* **Post scripta.**  
> **Cavalchino me ha monstrata alcune letre s[c]rive Marino al Re da Firenza de vintiquatro del passato, e messere Antonio Redolfo, messer Tomaso Soderino e messer Ianoz[z]a Picti, per le quale se cava questa conclusione: che [...] sona molto dispos[i]ti ala volunta de questo Re e che habiano onnia suo pensiera drizato verso [...], se el nostra seinore non volesse condessendere ala inteligentia con quella [...], e che mandaruno là mandato a messer [...], seconda lo richede [...], pensando che lo seinore de [...] pare il simile; e scrive ch'esso Marino che Lorenzo de Piero he de simile dispositione e animo; largamente scrive che parte harà tuta quella cità in pugno.**  
> *[Clear tail]* **ho voluto darne aviso de tute queste cose azio gli posati sporgere q(ua)n(to) di ponero ma certo gli bisogna havere grande resguardo. dat ut in l(ite)ris. Idem Jo: andreas.**

## English Translation (with identical holes)
> *[Clear header]* **Postscript.**  
> **Cavalchino has shown me certain letters that Marino writes to the King from Florence dated the twenty-fourth of last month, and [concerning] Messer Antonio Ridolfi, Messer Tommaso Soderini, and Messer Giannozzo Pitti, from which this conclusion is drawn: that [...] are very well disposed to the will of this King and have all their thoughts directed toward [...], should our Lord not wish to agree to the understanding (*inteligentia*) with that [...], and that they will send an envoy there to Messer [...], as [...] requests, thinking that the Lord of [...] feels the same; and the same Marino writes that Lorenzo di Piero [de' Medici] is of similar disposition and mind; he writes at length that [his] party will have that entire city in its grasp.**  
> *[Clear tail]* **I wished to notify you of all these things so that you may provide whatever remedy is possible, for certainly great caution is needed. Dated as in the letter. The same, Giovanni Andrea.**

---

## Transcription doubts
- `qL` vs `q` (`L02 vintiquatro`, `L08 ligentia`, `L09 messeroglo`, `L13 largamente`, `L14 pugno`) - read: `qL` = `i` (20x), `q` = `g` (4x); checked: image, decode; `qL` has a pronounced right-extending L-hook at the bottom of the descender (confirmed directly on `L02` where `qL` sits before `qb` in `vintiquatro`, and adjacent to `q` in `L14 in pugno`), whereas `q` has a straight vertical stem with no hook.
- `pb` vs `pz` (`L02 firenza`, `L04 ianoza`, `L07 drizato`, `L11 lorenzo`) - read: `pb` = `n` (10x), `pz` = `z` (4x); checked: image, decode; `pb` has a horizontal crossbar across the lower stem of `p`, whereas `pz` has a distinct upper-right crossbar and diagonal slash.
- `b_s` vs `i` (`L06 habiano`, `L07 se`, `L10 bia`) - read: `b_s` = `b` (2x), `i` = `s` (1x); checked: image, decode; `b_s` is a diagonal slash with a clear left-side dot, distinct from plain vertical `i` in `L07 se`.
- `r` vs `fo` (`L05 sona`) - read: `r` = `n` (`3 y r A` → `sona` = *sono*); checked: image, decode; enlarged crop of `L05` confirms plain v-shaped `r` without the crossbar of `fo`.

## Remaining gaps
- `L05 {fr.}` (1 word): period-delimited nomenclator/abbreviation (context: *Fioren[tini]*); blocker: external nomenclator sheet not in hand.
- `L07 {od.}`, `L10 {od.}` (2 words): period-delimited nomenclator (context: King/Duke); blocker: external nomenclator sheet not in hand.
- `L09 {mf.}` (1 word): period-delimited nomenclator (context: *Maestà* / *Signoria*); blocker: external nomenclator sheet not in hand.
- `L09 messeroglo` (1 word): uncut right margin reads `fo t Hu t op y q 7 y` (`messer oglo`?); blocker: surname after `messer` unconfirmed in contemporary correspondence.
- `L10 bia` (1 word): reads `b_s qL 2p` (`bia`); blocker: place/title name after `lo seinore de` unconfirmed.
