# `baldovino1555` — Baldovino del Monte to Duke Cosimo I de' Medici (Rome, 14 March 1555)

- **Unsolved Catalogue:** **No. 2345** (Class A)
- **Archive & shelfmark:** Archivio di Stato di Firenze (ASF), *Mediceo del Principato*, filza 443, cc. 678r–679v (DeepZoom viewer IDs `602630`–`602633`, `mdp_carteggio_universale/443/1362_C_678_R.ptif` through `1365_C_679_V.ptif`, 2000×2829 px). No archival images are committed in this repository.
- **Correspondents & date:** Baldovino del Monte (brother of Pope Julius III, writing nine days before Julius III's death on 23 March 1555) → Duke Cosimo I de' Medici, Rome, 14 March 1555.
- **Status:** **READ** — **134 / 138 cipher words (`97.1%`) pure period-witnessed `W`** (Block 1: `58 / 60 = 96.7%`; Block 2 Postscript: `76 / 78 = 97.4%`), plus `1` gutter-affected `AC` word (`cercato`), `1` preserved manuscript scribal slip (`do` for `da`), and `2` explicit unwitnessed nomenclator holes (`42` undotted, `72` undotted). Independently validated on two pre-registered, RFC 3161 (DigiCert) timestamped `tools/holdout` runs (`RESULT_v1.json` and `RESULT_v2.json`, both `VALIDATED`, `tools/holdout/check.py baldovino1555` → `result: valid`).
- **Solver & credit:** Viktor Kvant (ORCID `0009-0005-3886-6007`) / Tydverk.

---

## Historical Summary of the Decrypted Content

In the clear opening (`cc. 678r–678v`), Baldovino reports a visit by the French ambassadors to Signor Ascanio della Corgna (seeking audience with the dying Pope Julius III) regarding French plans to relieve or revictual besieged Siena using 3,000 picked infantry arriving at Bonifacio in Corsica, new Italian levies, Piero Strozzi's command at Montalcino, and Blaise de Monluc's expulsion of non-combatants to buy time for Marshal Brissac in Piedmont.

- **Cipher Block 1 (`c. 678v L20` + `c. 679r L01–L06`, 60 cipher words):** Ascanio della Corgna's private assessment — the French talk of relief preparations is mainly intended to stiffen Sienese obstinacy so that Siena holds out to the last hour and keeps Cosimo's / the Imperial force (`l'[42]`) pinned down in Tuscany, unable to reinforce Piedmont.
- **Cipher Block 2 — Secret Postscript (`c. 679r P01–P10`, 78 cipher words):** Intelligence from Montalcino reporting that `lo [72]` (contextually Piero Strozzi) now distrusts "mastro Ambrosio" after confiding in him about planned relief preparations for Siena — including **a secret plot (`un tratato`) in Piombino** — because immediately after Master Ambrosio returned from Florence, the garrison of Piombino was reinforced.

---

## Cipher System and Period Key Witnesses

Baldovino del Monte's cipher is a continuous run-on numeric substitution + two-layer nomenclator with a single-character null:

1. **Null (`b`):** A tall slanted italic `6`/`b`-loop inserted freely between codes (`b -> ""`).
2. **Two-digit alphabet + 1555 single-digit vowel homophones:**
   - Consonants & `a`: `01=c, 02/04=a, 03=d, 08=b, 25=l, 27=z, 29=p, 33=f, 35=m, 39=r, 43=g, 45=n, 49=s, 59=t`.
   - Vowels `e, i, u, o`: written as `13, 15, 17, 19` in December 1554 (`Mediceo 436`) and interchangeably as either `13, 15, 17, 19` or short single-digit `3, 5, 7, 9` in January–March 1555 (`Mediceo 443 c. 78` and `#2345`).
   - Single-digit syllable & undotted function words: `4=qua`, `37=et`, `47=con`, `98=per`.
3. **Two-layer nomenclator (undotted vs. dotted over first digit):**
   - **Undotted (proper nouns):** `14=papa`, `24=imperatore`, `34=re`, `48=santita`, `58=maesta`, `74=venetia`, `78=eccellentia`, `94=ferrara`.
   - **Over-dotted on first digit (common words / verbs / cities):** `12.=quello`, `14.=perche`, `18.=esser`, `22.=che`, `24.=non`, `32.=siena`, `34.=come`, `38.=hauer`, `42.=sanesi`, `54.=quando`, `58.=lettere`, `74.=tanto`, `94.=questo`.

All **49 entries** in [`key.tsv`](key.tsv) are 100% period-witnessed from two earlier Baldovino letters with contemporary filed decipherments:
- **ASF, Mediceo del Principato 436, cc. 849r–850r** (cipher, Rome 21 Dec 1554, viewer IDs `594973`–`594975`) + **c. 851r** (filed decipherment, `594977`).
- **ASF, Mediceo del Principato 443, cc. 78r–78v** (cipher, Rome 6 Jan 1555, viewer IDs `601430`–`601431`) + **c. 79r** (filed decipherment, `601432`).

**Zero entries were added from `#2345`.** The two undotted codes in `#2345` without period witnesses in `Mediceo 436` or `443 c. 78` — `42` (`B1 c679r_L04`) and `72` (`B2 c679r_P02`) — are deliberately excluded from `key.tsv` and counted as explicit holes.

---

## Pre-Registered Holdout Verification (`tools/holdout`, DigiCert RFC 3161)

Both measurements were frozen with `tools/holdout/freeze.py`, stamped via DigiCert RFC 3161 (`MANIFEST_v1.sha256.tsr`, `MANIFEST_v2.sha256.tsr`), committed before measurement, run once with `tools/holdout/measure.py` (200 seeded controls, `seed = 12345`), and verified with `python3 tools/holdout/check.py baldovino1555` (`2 result(s) checked. result: valid`).

| Run | Key source | Held-out passage | Metric | Groups | Score | Controls best / mean | $z$ | $\ge$ real | Bar | Verdict |
|---|---|---|---|---:|---:|---|---:|---:|---:|---|
| **H1** (`RESULT_v1.json`) | Mediceo 436 + 443 c. 78r | Mediceo 443 c. 78v (vs. c. 79r L12–25) | `char` | 871 | **0.7538** | 0.1971 / 0.1046 | **23.27** | 0 / 200 | 0.7000 | **VALIDATED** |
| **H2** (`RESULT_v2.json`) | Mediceo 436 + 443 c. 78r–v | Untouched blind bare `#2345` (`c. 678v–679r`, Reader A) | `lex` (`it.json.gz`, `min_word=4, min_groups=3`) | 750 | **0.6317** | 0.2563 / 0.0583 | **11.06** | 0 / 200 | 0.5063 | **VALIDATED** |

---

## Independent Blind Transcriptions, Relabels, and Replay Verification

- Two independent blind readers (`blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt`) transcribed all 17 cipher lines (1,116 glyphs) without key access, achieving **99.55% raw inter-rater agreement** (12/17 full lines identical; 5 single-character differences).
- All 8 visual digit/dot relabels relative to frozen Blind Pass 1 (`verification/holdout_v2_target2345.txt`) and all 16 zero-digit-change boundary re-segmentations (`5 9` = *io*, `3 39` = *er*, plus unwitnessed `7 ?` -> `72`) are documented individually in [`relabel_checks.md`](relabel_checks.md).
- Standalone verifier: run `python3 targets/baldovino1555/verify_replay.py` (zero external dependencies) to replay all **138 whole cipher words** (**759 tokens**, **0 mismatches**) against `key.tsv`.

### Word-level Accounting (`words_c678v_c679r.tsv`)
- **Total cipher words:** `138` (Block 1: `60`; Block 2 Postscript: `78`)
- **Pure period-witnessed (`W`):** **`134 / 138` (`97.1%`)** — Block 1: `58 / 60` (`96.7%`); Block 2: `76 / 78` (`97.4%`)
- **Gutter-affected (`AC`):** `1` (word 9, `c678v_L20` *cercato*, final `59 9` curving into the binding fold)
- **Manuscript scribal slip (`S_slip`):** `1` (word 62, `c679r_P01` `03 9 -> do` for *da*, preserved verbatim)
- **Explicit unwitnessed holes (`HOLE`):** `2` (word 45, `c679r_L04` undotted `42`; word 74, `c679r_P02` undotted `72`)

---

## Files

- [`key.tsv`](key.tsv) — 49 period-witnessed cipher entries with exact Mediceo 436 / 443 witnesses
- [`words_c678v_c679r.tsv`](words_c678v_c679r.tsv) — 138 whole-word replay table with provenance and status
- [`decryption.txt`](decryption.txt) — unedited key replay, marked reading, full diplomatic Italian dispatch (`cc. 678r–679v`), and English translation
- [`blind_pass1_reader_a.txt`](blind_pass1_reader_a.txt), [`blind_pass1_reader_b.txt`](blind_pass1_reader_b.txt) — independent blind Pass 1 raw transcriptions
- [`relabel_checks.md`](relabel_checks.md) — one-line visual checks for every relabelled token
- [`verify_replay.py`](verify_replay.py) — standalone zero-dependency replay and summary verifier
- [`verification/`](verification/) — frozen `tools/holdout` protocols, manifests, DigiCert RFC 3161 `.tsq`/`.tsr` timestamps, and `RESULT_v1.json` / `RESULT_v2.json`
