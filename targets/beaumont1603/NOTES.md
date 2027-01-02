# Christophe de Harlay, comte de Beaumont to Jacques Bongars, London, 8 February 1603

> **Correction of 2 January 2027.** One word of the plain French around the cipher, as first published here (PR #5341), was not what stands on the page, and a date was given as sure that is doubtful. See "Correction of 2 January 2027" below. The cipher count has not changed.

**Shelfmark:** Bibliothèque nationale de France, Département des Manuscrits, Français 7131, f. 256r–v (Gallica `ark:/12148/btv1b10509420g`, canvases 523–524).
**Key witness:** Original contemporary key sheet in the same volume, BnF Français 7131, f. 243r (canvas 499; Cryptiana "Bongars collection" no. 16).
**Address (f. 256v):** *"A Monsieur / Monsieur de Bongars / A Francfort"*.
**Status:** **Read in part** — **86 of 91 cipher words (94.5%, 5 holes)** on the strict count (86 of 90 valued words exact verbatim = 95.6%, 296 of 297 valued units exact = 99.7%, 0 unmarked diffs in `docs/_replay.py`). Five words count as holes because they contain a supplied or missing letter: four one-letter scribal omissions or slips (`[l]aisser`, `cest[e]`, `esco[n]duict`, `esp[e]rances`) and one struck-through ink erasure (`t[..]y`, `?BLOT`, ~2–3 signs on line 12). *(Secondary note: **90 of 91 words (98.9%) are understood** once the four one-letter scribal slips are supplied from context; only the single ink erasure `t[..]y` cannot be read.)*

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## How the cipher works

The key sheet on BnF Français 7131, f. 243r sets out a 22-letter homophonic alphabet (`A`–`Z`, omitting `J`, `K`, `V`, `W`) with three homophones per letter (Arabic figures, Latin and Greek letters, and simple graphic signs), followed by overlined two-digit codes for sovereigns and princes (`=14` *le Roy d'Espaigne*, `=22` *l'Archiduc*), multi-letter flourishes for diplomatic nouns (`eebn` *paix*), graphic symbols for high-frequency French words (`m_b` *de*, `pi3` *du*, `5_b` *la*, `4_b` *le*, `3_t` *se*, `w_h` *et*, `H_s` *en*, `ss` *est*, `la_x` *ce*, `la` *luy*, `oq` *que*, `oo` *qui*, `iii` *re*, `prp` *faire*, `go` *son*), and six nulls (*Nullis*, none used in this dispatch).

Two explicit control-sign rules are written in the bottom-right corner of f. 243r:

- **Doubler (`4_x`, crossed `4`):** *"Ceste carractaire [4_x] doublera son preceden"* — repeats the immediately preceding sign. Used on line 12 in `son beaufrere`: `go m_c phi t_b g_l iii 4_x` → `son` + `b` + `e` + `au` + `f` + `re` + `re` = **`son beaufrere`**.
- **Canceller (`pi_c`, Greek `π`):** *"Et celluy cy [π] l'annullera"* — deletes the immediately preceding sign. Used on line 16 when Beaumont accidentally wrote `la_x` (*ce*) instead of `la` (*luy*): `la_x pi_c la g_l 9 til 8_l` → `[ce CANCEL]` + `luy` + `f` + `o` + `n` + `t` = **`luy font`**.

### Worked example (lines 4–5, start of first cipher passage)

```
Cipher:  w_h  3_t  43  v2  9  dlt  inf  8  9  S_n  m_b  5_b  iii  qm  st  y_u  6  eta  c_g  4_b  v2
Key:     et   se   p   r   o  me   c    t  o  n    de   la   re   n   o   u    u  e    l    le   r
Reading: et se promect on de la renouueller
```

## What was happening

Christophe de Harlay, comte de Beaumont, served as Henry IV's ambassador in London from January 1602 until 1605, corresponding regularly with Jacques Bongars, Henry IV's resident diplomat in the Holy Roman Empire (stationed at Frankfurt and Strasbourg). On 8 February 1603 (New Style — eight weeks before Queen Elizabeth I's death on 24 March / 3 April 1603), the Anglo-Spanish War was entering its final winter.

In the enciphered core of this letter, Beaumont updates Bongars on two live intelligence questions:

1. **The 1603 English naval blockade of Spain:** Following Sir Richard Leveson and Sir William Monson's 1602 cruises off the Portuguese coast, London was fitting out a fresh squadron (commanded in spring 1603 by Leveson) intended to stay continuously off the Spanish coast from March to November by rotating ships. Beaumont observes that King Philip III (*le Roy d'Espaigne*, `=14`) could scarcely bear the disgrace of letting the English ravage his coast without sending out a matching fleet.
2. **Peace overtures from Brussels:** Archduke Albert of Austria (*l'Archiduc*, `=22`, sovereign of the Spanish Netherlands and brother-in-law of Philip III through his marriage to Infanta Isabella Clara Eugenia) was pressing Madrid for peace with England to relieve the costly siege of Ostend. Beaumont dismisses reports that Albert will persuade Philip III to settle with Elizabeth (*cest[e] princesse*), quoting the classical Latin proverb *"sicut Sabini somniant quod volunt"* ("just as the Sabines dream what they wish", from Festus / Erasmus's *Adagia*) — noting that the Archduke's straitened affairs breed groundless hopes. (In fact, Elizabeth's death eight weeks later opened the door to James VI and I's Treaty of London in August 1604.)

In the clear-text closing, Beaumont adds that English operations in Ireland are prospering and that the Queen is permitting her Lord Deputy, Charles Blount, Lord Mountjoy (*son Lieutenant General*), to negotiate terms with Hugh O'Neill, Earl of Tyrone, in his own name rather than hers — directly foreshadowing the Treaty of Mellifont (March 1603).

## Prior art

- **Contemporary key sheet:** BnF Français 7131, f. 243r preserves the original cipher table in contemporary ink.
- **Satoshi Tomokiyo (*Cryptiana*, `bongars.htm`):** Catalogued BnF fr. 7131, f. 243r as Bongars cipher no. 16, linked it to f. 256r under *"Unsolved Ciphertext"*, noted its doubler and canceller rules, and published a four-word Latin snippet from lines 14–15 (*"Sabini sumniant quod volunt"*).
- **Camille Desenclos and Marie-France Vial (2014):** Surveyed Bongars's diplomatic cipher archive in BnF Français 7125–7132.
- **Léon Anquez, *Henri IV et l'Allemagne* (1887):** Uses BnF Français 7131; searched during review and neither this letter nor `bongars1594` was found there.
- **No earlier full reading was found; we welcome corrections if an earlier reading is known.**

## Verification and blind second-reader check

- **Blind second reader (`work/readers.tsv`):** A second agent transcribed all 14 enciphered lines (298 tokens, L04–L17) blind on four 1-bit PNG strips (`<= 17 KB` each) with no access to `f. 243r`, `key.tsv`, or any reading. Token counts matched 1-to-1 on every single line (298/298). Unambiguous single-shape blind agreement was **245/298 (82.2%)**, rising to **276/298 (92.6%)** within the blind reader's explicit multi-shape candidate lists (most remaining differences were systematic visual aliases such as `p_desc` for tall-looped `S_n` and `y` for the tail-only cursive variant of `v2`). Five blind catches were adopted into the settled transcription:
  1. Consistent distinction of slashed `3_t` (*se*) from plain `3` (*s*) across L04–L15, resolving L11 `=22 3_t 21 v2 th` as `l'Archiduc se pro[mect]` without any elision;
  2. Cursive `v2` tail between `b` and `iii` in L10 (`parreille`);
  3. Missing `l` in L09 (`de la [l]aisser`, scribal haplography);
  4. Scribal `x_b` where `til` (*n*) was intended in L13 (`esco[n]duict`);
  5. Figure-8 loop `8_l` (*t*) immediately before `?BLOT` on L12.
- **Mechanical replay (`docs/_replay.py beaumont1603 --check`):** **86/90 valued words exact verbatim (95.6%)**, **4 marked one-letter scribal slips** (`[l]aisser`, `cest[e]`, `esco[n]duict`, `esp[e]rances`), **1 open code** (`?BLOT`), **0 unmarked differences**; on units, **296/297 valued units exact (99.7%)**.
- **Statistical validation:**
  - `control.py` (`fr-1600-letters`, order 4, N = 2,000 length-preserving permutations): real `-1.9865` vs null mean `-3.9971` (sd `0.1822`, max `-3.3919`, **z = +11.03**, `0/2000` exceed).
  - `docs/_validate.py beaumont1603` (`fr-1600-letters`, 294 static tokens, 74 types, 0.0 polyphony): real `-1.995` vs random keys `-4.035` (**z = +11.4**, p = 0.005) and shuffled refit `-2.516` (**z = +15.9**, p = 0.1429), **verdict: `pass`**.

## Transcription doubts

- **L09 (`de la [l]aisser`):** Immediately after `5_b` (*la*), the ink shows `4` (*a*) `10` (*i*) `3` (*s*) `3_t` (*se*) `v2` (*r*) with no separate `l` sign (scribal haplography after *la*) — read: `[l]aisser`; checked: image, decode, transcription.
- **L10 (`parreille`):** Cursive `v2`-tail (*r*) between `b` (*a*) and `iii` (*re*), flagged by the blind second reader and verified on the enlarged 1-bit crop — read: `parreille`; checked: image, decode, transcription.
- **L13 (`cest[e]`):** The clerk wrote `inf ss` (*c-est*, omitting final *e* before *princesse*) — read: `cest[e]`; checked: image, decode, transcription.
- **L13 (`esco[n]duict`):** Between `st` (*o*) and `pi3` (*du*), the ink shows `x_b` (*s*) where `til` (*n*) was intended — read: `esco[n]duict`; checked: image, decode, transcription.
- **L16 (`esp[e]rances`):** The clerk wrote `phi 3 21 4k b til la_x 18` (*esprances*, omitting the second *e*) — read: `esp[e]rances`; checked: image, decode, transcription.

- **Clear date of the letter from Strasbourg (f. 256r line 2):** `[v^er / 6^er] de Janvier`: one figure, a dot and two raised letters. The figure has the same shape as the looped *V* of *Vous* in this line, and could also be a *6*. The raised letters look like *er*, which fits neither *5e* nor *6e*; *er* would fit *premier*, but the figure is not a 1. The day stays open, the 5th or the 6th.

## Correction of 2 January 2027

**What was wrong.** The plain French around the cipher, as published here on 31 December 2026 (PR #5341), had not been compared with the page; our check at the time covered the cipher signs. This is the letter of the group with the fewest mistakes, but the same fault: *"la flotte Comme Je vous ay escript"* was written where the page has *"la flotte dont Je vous ay escript"*. The mistake was ours.

**How it was corrected.** A reader who had not seen our text copied the page from enlarged images, and each difference was settled on the image. This is an independent AI check; no person has compared the readings with the scans.

**How much.** Of about 160 clear words, 5 places differ: 3 in spelling only, 1 wrong word (*Comme* for *dont*), and 1 date given as sure that is doubtful (*6e* of January; the figure may be a v, and the raised letters look like *er*). There is no phrase that is not on the page.

**What it touched.** Nothing in the cipher: no value, no word division, no count (86 of 91).

## Remaining gaps

- Line 12 ink erasure (`?BLOT`, ~2–3 signs inside `son beaufrere en t[..]y et la a la paix`) - blocker: needs-physical-access; a heavy horizontal ink strikethrough in the original manuscript obliterates roughly two to three cipher signs between `8_l` (*t*) and `apx` (*y*), requiring multispectral imaging, physical inspection of BnF Français 7131, f. 256r, or a retained minute of Beaumont's dispatch.
- Four one-letter scribal omissions or slips (`[l]aisser` on L09, `cest[e]` and `esco[n]duict` on L13, `esp[e]rances` on L16) - blocker: needs-physical-access; each word is missing or mis-enciphered by one letter in the sole surviving witness on f. 256r and therefore counts as a hole on the strict count (86/91 = 94.5%, though 90/91 words are understood), and only a second contemporary copy or minute would supply the uncorrected clear text.

## Escalation

- [x] siblings: checked neighbouring folios and key sheets in BnF Français 7131 (including f. 243r key sheet no. 16 and Bongars letters in the same volume)
- [x] clear-pages: checked f. 256r and f. 256v (address leaf) for a contemporary decipherment; the only trace is three small letters, *p*[*a*] *r o*, above the signs `43 v2 9` at the start of the cipher (f. 256r line 4), which are the key's own values *p r o* in *promect*; nobody had gone further on this leaf
- [x] known-keys: applied the original contemporary key sheet BnF Français 7131, f. 243r (Cryptiana no. 16), which accounts for every sign on f. 256r
- [x] print: checked Satoshi Tomokiyo (*Cryptiana*, `bongars.htm`), Desenclos & Vial (2014), and Léon Anquez, *Henri IV et l'Allemagne* (1887); no full printed decipherment found
- [x] key-rebuild: all 76 non-blotted sign types are directly attested on f. 243r; remaining holes are scribal slips and one obliterated ink blot, not missing key entries
- [x] retry: every doubtful sign and scribal slip was re-checked against enlarged 1-bit crops and a 100% blind second-reader transcription (`work/readers.tsv`)
