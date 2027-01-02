# garachanine1876: Milutin Garašanin's four secret diplomatic letters from Grocka to Athens (April–May 1876, Academy of Athens 180517, 180532, 180548, 180569)

Status: read in part (full 24-symbol `LEXICOGRAPHIE STRATÉGIQUE` key phrase recovered from ciphertext alone across three cyclic shifts; 533 of 582 cipher words = 91.6% decoded verbatim with `i`/`j` folded; 49 holes from 1 ink blot, 3 off-table symbols, and 45 manuscript writer slips where no surviving key sheet or contemporary decipherment confirms the mended letter externally).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Provenance and image rights

- **Archive:** Academy of Athens, Research Centre for the Study of Modern Greek History (KEINE), Rizos Rangavis Family Archive (`Αρχείο Οικογένειας Ρίζου Ραγκαβή`, `2. 27 ΑΡ/Αλ1`), Folder 32-02 (`Φάκ. 32: Έγγραφα 1874–1880`):
  - **Item `180517`** (`0051–0055`, 5 pp.): Letter No. 1, dated Grocka (`Tlqrha` = `Grozca`), 9/21 April 1876 (`https://digitallibrary.academyofathens.gr/archive/item/180517`). Uses `key_s16.tsv`.
  - **Item `180532`** (`0058–0065`, 8 pp.): Letter No. 2, dated Grocka (`Grozca`), 16/28 April 1876, carrying the shift indicator `2r : a` below the place name (`https://digitallibrary.academyofathens.gr/archive/item/180532`). Uses `key_s9.tsv`.
  - **Item `180548`** (`0072–0074`, 3 pp.): Letter No. 3, dated Grocka, 27 April / 9 May 1876 (`https://digitallibrary.academyofathens.gr/archive/item/180548`). Uses `key_s16.tsv`.
  - **Item `180569`** (`0080–0082`, 3 pp.): Letter No. 4, dated Grocka (`I2qe3cro` = `Grozca`), 6/18 May 1876, signed `Gabriel` (`https://digitallibrary.academyofathens.gr/archive/item/180569`). Uses `key_s19.tsv`.
- **Image rights:** Public open-access PDFs downloaded from `digitallibrary.academyofathens.gr` for research; no images or PDFs are committed in this folder.

## How the cipher works

All four letters use the same word-divided 24-symbol monoalphabetic substitution on 24-letter French (`a b c d e f g h i j l m n o p q r s t u v x y z`, omitting `k` and `w`), interspersed with clear French prose. The 24 cipher symbols are the 24 letters of the French key phrase **`LEXICOGRAPHIE STRATÉGIQUE`** in order:

```text
l  e  x  i  c  o  g  r  a  p  h  i2  e2  s  t  r2  a2  t2  e3  g2  i3  q  u  e4
```

Occurrence digits `2`, `3`, `4` distinguish repeated letters (`e` four times, `i` three times, `r, a, t, g` twice each). In Letters No. 1 and No. 2 the digits are written as small subscripts; in Letters No. 3 and No. 4 they are written inline at letter height. Only the starting cyclic shift changes between letters, with one key file per setting:

- **`key_s16.tsv` — Shift 16 (`a → a`, `l → r`), used for Letter No. 1 (`180517`) and Letter No. 3 (`180548`):**
  ```text
  Plain:  a  b  c  d  e  f  g  h  i  j  l  m  n  o  p  q  r  s  t  u  v  x  y  z
  Cipher: a  p  h  i2 e2 s  t  r2 a2 t2 e3 g2 i3 q  u  e4 l  e  x  i  c  o  g  r
  ```
- **`key_s9.tsv` — Shift 9 (`a → r₂`, `l → j`), used for Letter No. 2 (`180532`), announced by `2r : a` on p. 1:**
  ```text
  Plain:  a  b  c  d  e  f  g  h  i  j  l  m  n  o  p  q  r  s  t  u  v  x  y  z
  Cipher: r2 a2 t2 e3 g2 i3 q  u  e4 l  e  x  i  c  o  g  r  a  p  h  i2 e2 s  t
  ```
- **`key_s19.tsv` — Shift 19 (`a → o`, `l → u`), used for Letter No. 4 (`180569`):**
  ```text
  Plain:  a  b  c  d  e  f  g  h  i  j  l  m  n  o  p  q  r  s  t  u  v  x  y  z
  Cipher: o  g  r  a  p  h  i2 e2 s  t  r2 a2 t2 e3 g2 i3 q  u  e4 l  e  x  i  c
  ```

On pages 1 and 2R of Letter No. 4 (`180569`), the writer systematically wrote crossed `t` (`= j`, adjacent to `s = i` in the key phrase) for plaintext `i` across 9 words (15 tokens), reverting to `s = i` on page 3 (`Ornstein`, `Oliv[ier]`); `i` and `j` are folded as one letter.

One worked line (Letter No. 2, `180532` p. 4, `key_s9.tsv`, referring to the 1866–1869 Cretan insurrection):

- `Er2` → `E=L, r2=a` → **La**
- `qhg2rrg2` → `q=g, h=u, g2=e, r=r, r=r, g2=e` → **guerre**
- `e3g2` → `e3=d, g2=e` → **de**
- `T2r2ie3e4g2` → `T2=C, r2=a, i=n, e3=d, e4=i, g2=e` → **Candie**

## What was happening

In March 1876, during the Great Eastern Crisis on the eve of the Serbo-Ottoman War (declared June 1876), the Serbian artillery officer and future Prime Minister **Milutin Garašanin** (1843–1898, son of Ilija Garašanin) returned from a secret mission to Athens to coordinate Serbian–Greek action against the Ottoman Empire. Writing from the family estate at Grocka near Belgrade under the pseudonyms **`Goroun`** (Serbian *gorun*, "oak") and **`Gabriel`**, he sent these four letters to his Athens contact; they survive in the papers of **Alexandros Rizos Rangavis** (Greek Minister in Berlin, 1874–1886):

- **Letter No. 1 (`180517`, 9/21 April 1876):** Reports his return to Belgrade on 30 March, his briefing to Prince Milan Obrenović and the Serbian government on the Athens committee and Greek leaders (Ornstein, Byzantios, Coroneos, Olivier, Madame Boulgaris), Serbian army mobilization and frontier supply movements, distrust of the Greek consul in Belgrade ("New-York"), and the insistence that Athens wait for Belgrade's signal.
- **Letter No. 2 (`180532`, 16/28 April 1876):** Alarmed by a telegram suggesting imminent Greek action, urges strict synchronization, recalls the precedent of the Cretan insurrection (*la guerre de Candie*, 1866–1869), reports artillery deployment, munitions, field ovens, war-loan negotiations, and a four-to-six-week readiness window, promises funds for uprisings in the Greek border provinces once Serbia is ready, and warns that the upcoming Berlin meeting of the Three Emperors' League could authorize an Austro-Hungarian military occupation of the insurgent provinces and Serbia.
- **Letter No. 3 (`180548`, 27 April / 9 May 1876):** Reports the Serbian change of ministry (the Ristić "action" cabinet), explains that he has broken off official cooperation with the new ministers out of personal distrust while continuing private correspondence, and gives his direct postal address in the left margin (*Garachanine, Grocka près Belgrade, Serbie*).
- **Letter No. 4 (`180569`, 6/18 May 1876, signed `Gabriel`):** Notes forwarding letters to "the colonel" and Nasco (in Pesth), apologizes for the arduous decipherment of earlier letters, reports that Serbian military preparations and field provisioning are nearly finished, notes that the Berlin Conference will weigh heavily on Belgrade's course, and confirms that his successor will soon take up contact with Athens ("Marseille").

## Prior work

No earlier reading was found in the Academy of Athens digital repository, DECODE, or web literature. Historical literature on the mission includes **Kliment Džambazovski**, *"The Mission of Milutin Garašanin and Vasa Toskić in Athens on the eve of the 1876 Serbian-Turkish War"*, in *Greek-Serbian Cooperation 1830–1908: Collection of Reports from the Second Greek-Serbian Symposium, 1980* (Belgrade: Institute for Balkan Studies, Serbian Academy of Sciences and Arts, 1982), pp. 137–147. Web searches confirmed bibliographic citations to this chapter, but its full text is not accessible online, so we could not verify whether Džambazovski consulted, summarized, or printed any of these four letters.

## Verification

- **Sign-by-sign image audit (all four letters, all pages):** Every cipher word across all 19 PDF pages (22 page faces) of `180517`, `180532`, `180548`, and `180569` was re-checked sign-by-sign against zoomed half-page crops and high-magnification strips of every edge and doubtful word, transcribing verbatim what is in the ink even where the writer slipped. That full audit corrected earlier misreadings (including `atle2e2e` = *agrées* rather than *assez*, clear-text `sache`, `ue2exr2` = *Pesth*, `iqe` = *[n]os*, `qchi2g2rp` with superscript cipher `p`, `eg2e2g2t2hpe4ci` = *l'exécution*, `e4aceg2g2` = *isolée*, plural `i2e2e eqiuhqi3e` / `i2e2e le2ulqhr2e2e`) and uncovered every unreported digit and letter slip.
- **Strict measured counts (verbatim key output only, `i`/`j` folded):** Because no key sheet or contemporary decipherment survives, a cipher word counts as read only when the key gives it verbatim with nothing corrected, supplied, or deleted. Every ink blot, off-table symbol, and mended writer slip is bracketed in `reading_<doc>.md` and counted as a hole:
  - `180517` (`key_s16.tsv`): **205 / 222 (92.3%)** verbatim exact, **17 holes** (1 ink blot + 16 writer slips); state `read in part`.
  - `180532` (`key_s9.tsv`): **207 / 228 (90.8%)** verbatim exact, **21 holes** (1 off-table `g4` + 20 writer slips); state `read in part`.
  - `180548` (`key_s16.tsv`): **93 / 99 (93.9%)** verbatim exact, **6 holes** (6 writer slips); state `read in part`.
  - `180569` (`key_s19.tsv`): **28 / 33 (84.8%)** verbatim exact (`i`/`j` folded), **5 holes** (2 off-table `r3`, `o3` + 3 writer slips); state `read in part`.
  - **Combined:** **533 / 582 (91.6%)** verbatim exact across 3,367 cipher tokens, **49 holes**; target class `read in part` (key `recovered`).
  - Three non-standard French spellings enciphered verbatim (`agrées` for *agréées* in `180517`, `remmettre` and `parallysé` in `180532`) are printed as enciphered (consistent with the writer's clear-text orthography such as *innaccessible*, *apperçus*, *chosie*); counting those three as holes as well would give 204/222 (91.9%) on `180517` and 205/228 (89.9%) on `180532` (combined 527/582 = 90.5%), leaving every document's state unchanged.
- **Mechanical decode check (`python3 decode.py --check`):** Verifies all three key files are exact cyclic shifts (16, 9, 19) of `LEXICOGRAPHIE STRATÉGIQUE` and match all four `decryption_<doc>.txt` files byte-for-byte.
- **Matched control (`python3 control.py`):** Tests all 24 shifts of `LEXICOGRAPHIE STRATÉGIQUE` and 2,000 random 24-symbol keys against the repository's French lexicon (4+ letter words): `180517` hits 123/163 (75.5%) at Shift 16 vs best other shift 3 and random max 9; `180532` hits 131/169 (77.5%) at Shift 9 vs best other shift 6 and random max 12; `180548` hits 54/67 (80.6%) at Shift 16 vs best other shift 2 and random max 6; `180569` hits 17/28 (60.7%) at Shift 19 vs best other shift 1 and random max 2.
- **Key replay (`docs/_replay.py garachanine1876 --check`):** Passes with 0 unmarked differences across all 4 letters (48 marked words + 1 unread word = 49 holes).
- **Statistical validation (`docs/_validate.py garachanine1876 --write`):** Run against `fr-modern` over shift-prefixed tokens across all four letters (recorded in `profile.json`).

## Correction of 2 January 2027: one date and a few plain words

An AI reader who had not seen our text copied the plain French of the four letters again from the scans. The old-style date of Letter No. 3 is 27 April, not 24 April: the writer's 7 is the same as in *76*, a later pencil note on the page has *27/9*, and 27 April old style was 9 May new style. Plain words corrected: *executables* (not *executales*), *m'acquitte*, *stats quo* (as written), and *vous reclamez*, where *en* is struck out. The cipher signs and the count are the same. No person has compared the text with the scans.

## Remaining gaps

- `180517` p. 1 L21 (`e2e3e3e2?` → `elle[s]`, 1 of 222 cipher words) — blocker: illegible; a dark ink blot / paper loss obscures the final cipher symbol (`e` = `s`).
- `180517` (16 mended manuscript writer slips), `180532` (21: 1 off-table `g4` + 20 writer slips), `180548` (6 writer slips), and `180569` (5: 2 off-table `r3`, `o3` + 3 writer slips) = 48 words across the four letters — blocker: no-key-material; every sign is legible on the scans and transcribed verbatim, but no surviving key sheet, clear copy, or contemporary decipherment exists to confirm the intended letters externally, so every corrected word is counted as a hole.
- Prior-work check of Kliment Džambazovski's 1982 chapter (*Greek-Serbian Cooperation 1830–1908*, Belgrade, pp. 137–147) — blocker: needs-physical-access; full text is not available online to check whether any of these four letters was summarized or printed there.

## Transcription doubts

- `180517` p. 1 L21 (`e2e3e3e2?`) — read: `elle[s]`; checked: zoomed image, decode; ink blot covers final sign, counted as a hole.
- `180517` writer slips (16 words: p. 1 L9 `aaxre2i2e2e`, L12 `hre2se`, L14 `e2i3xle2g2a2ce2`, L17 `raixe2`; p. 2L L5 `r2e2e3e2a2e4ie2`, L12 `hre2ri3qie`, L19 `xqix`; p. 2R L14 `iqe`, `sloi3xa2e2le2e`; p. 3 L2 `tiqcx.`; p. 4 L14 `i2e`, L18 `e2ahxa2qi3`, L19 `sa2i2e2e3e`; p. 5 L3 `e3e2lpa2e2`, L9 `e2ice2le`, L12 `Qlexe2a2i3`) — read: `à At[h]è[n]es`, `c[h]efs`, `entremi[s]e`, `[h]aute`, `hélé[n]ique`, `c[h]ez nous`, `tou[s]`, `[n]os`, `fr[o]ntières`, `g[ou]vt.`, `d[e]`, `[l']action`, `fidèl[e]`, `[S]erbie`, `e[n]vers`, `Or[n]stein`; checked: zoomed image, decode; clear in ink, transcribed verbatim and counted as holes.
- `180532` writer slips and off-table sign (21 words: p. 2R L1 `ca2ee4qr2pe4cis`, L10 `org2t2e4oe2pg2r`, L14 `ag2ipe2`; p. 3 L4 `e2xxg2e3e4r2pg2xg2ip`, L20 `g2iig2xe2`; p. 4 L5 `e3g2ig2t2hpe4ci`, L16 `rg2crct2ug2a`, L19 `T2ug2a`, L21 `eg4`; p. 5L L3 `rg2or2rpe4`, L5 `r2t2e4i2e4pg2`, L9 `t2e4re4qg2ip`, L9–10 `prr2ir2he2`, L10 `ar2a`, L11 `e4g2xr2e4ig2a`, L17–18 `e3i2e4g2ie3rr2`, L19 `ae4xhepr2ig2g`; p. 5R L8–9 `t2cxoeg2pg2xg2`; p. 6 L12 `ot2t2hog2r`, L13 `e2iahrrg2t2pe4ci`; p. 7 L11 `t2cit2g2rpg2r`) — read: `obligation[s]`, `précip[i]ter`, `sent[i]`, `[i]mmédiatement`, `ennem[i]`, `d'e[x]écution`, `re[p]roches`, `Che[z]`, `l[e]`, `réparti[t]`, `ac[t]ivité`, `[d]irigent`, `tra[v]aux`, `[p]as`, `[s]emaines`, `d[e]viendra`, `simultané[e]`, `complèteme[nt]`, `[o]ccuper`, `[i]nsurrection`, `concerté[s]`; checked: zoomed image, decode; clear in ink, transcribed verbatim and counted as holes.
- `180548` writer slips (6 words: p. 2L L4 `lqule2`, `i3ahxa2qi3`, L13 `ii3e`, L18 `hqi3xle`; p. 2R L11 `hrqee2`, L20 `acqi3a`) — read: `ro[m]pre`, `[d']action`, `un[e]`, `contr[e]`, `c[h]ose`, `avon[s]`; checked: zoomed image, decode; clear in ink, transcribed verbatim and counted as holes.
- `180548` p. 3 L10 (`uqlxai3x`) — read: `portant`; checked: zoomed image, decode; `u q` sit on a faded fold crease with faint strokes visible.
- `180569` systematic `t` (`= j`) for `i` on pp. 1–2R (9 words: `r2tpt2`, `atqpre4`, `g2qpg2oqoe4te4hu`, `a2tr2te4otqpu` [×2], `qoete4otr2r2pa2pt2e4`, `Le4tr2tupqo`, `qpr2oe4te3t2`, `gpqr3tt2`) — read: `lien`, `direct`, `préparat[i]fs`, `militaires` (×2), `ravitaillement`, `Utilisera`, `relation`, `Ber[l]in`; checked: zoomed image, decode; unmistakable crossed `t` in ink, kept verbatim and folded under `i`/`j`.
- `180569` writer slips and off-table signs (5 words: p. 2L L4 `g2qpg2oqoe4te4hu`, p. 2R L8 `gpqr3tt2`, p. 3 L4–5 `re3t2pt2l`, L15 `Re3qe3t2ee3u`, L16 `E3r2sepqo3`) — read: `préparat[i]fs`, `Ber[l]in`, `con[t]enu`, `Coron[e]os`, `Oliv[ier] [..]`; checked: zoomed image, decode; clear in ink, transcribed verbatim and counted as holes.

## Escalation

- [x] siblings: all 15 items in Folder 32-02 and item `181290` checked; all four enciphered letters (`180517`, `180532`, `180548`, `180569`) are unified in this folder, and the remaining items are clear text only, nothing further.
- [x] clear-pages: checked all 19 PDF pages across the four items; no contemporary decipherment or clear copy attached.
- [x] known-keys: complete 24-symbol `LEXICOGRAPHIE STRATÉGIQUE` key phrase recovered from ciphertext alone and verified across all three shifts (16, 9, 19), corroborated by the `2r : a` indicator on `180532` p. 1.
- [x] print: searched Academy of Athens digital repository, DECODE, and web literature; no earlier reading found; identified K. Džambazovski's 1982 chapter (not accessible online, recorded as a remaining gap).
- [x] key-rebuild: all 24 symbols of the cipher alphabet recovered cleanly; remaining holes are manuscript writer slips, 3 off-table symbols, and 1 ink blot rather than missing key entries.
- [x] retry: every cipher word on all 22 page faces re-checked sign-by-sign against zoomed half-page crops and micro-zoom strips, correcting all earlier transcription errors and recounting every mended word as a hole.
