# pallat1329: Alchemical recipe Ad album in reversed vowel-substituted words, Vatican Library, Pal. lat. 1329, f. 19v

Status: read in part (6 of 9 cipher words straight from the single-letter key verbatim, 66.7%, with 3 holes on a single witness — exceeding the <= 2-hole limit of the short-text floor; 7 of 9, 77.8%, counting the standard medieval horizontal nasal bar over `q=` for `-u[m]`).

**Count: 6 of 9 cipher words (66.7%) verbatim from the single-letter key (47 of 66 cipher signs in exact words; 64 of 66 signs mapped across 13 distinct tokens, plus 2 unclear signs `?` in Line 4).** Counting the standard medieval Latin nasal bar on `q=` (`arsenicu[m]`) as written gives 7 of 9 words (77.8%). The three strict holes are: (1) `19v-04b` (`? f ? n f q~` -> `uen?e?` for `[uenere]` after *cum* before *transit* on Line 4), where the right end `n f q~` (`uen-`) matches *ueneris* and *uenerem*, while the left half shows a looped `f` flanked by two hookless `q`-like descenders colliding with Line 3's descenders rather than clean `f r f`; (2) `19v-05` (`s t l p^ s` -> `salts` for `sal[i]s`), where the scribe wrote `t` lacking the diagonal stroke of `x` (`i`) — or slipped into German *salts* (*Salz*) before Latin genitive *armuniati*; and (3) `19v-07` (`q= c x n f s r p^` -> `arsenicu` for `arsenicu[m]`), using a medieval horizontal nasal bar over `q=` for `-um`. Because 3 holes exceed the short-text floor (`<= 2` holes), the state is **`read in part`**. `python3 decode.py --check` reproduces every count and file.

[Reading](reading.md) · [English](translation.md) · [Key](key.tsv) · [Word by word](words.tsv) · [Transcription](transcription.txt) · [Key output](decryption.txt)

## The document

Vatican City, Biblioteca Apostolica Vaticana, [Pal. lat. 1329](https://digi.vatlib.it/view/MSS_Pal.lat.1329), f. 19v (Silesia, c. 1430; medical and alchemical miscellany). On an otherwise blank verso between Wynandus de Stega (ff. 10r–19r) and the *Soliloquium philosophiae* (ff. 20r–21r), a 15th-century hand wrote a ten-line Latin alchemical recipe headed *Ad album* ("For whitening [copper]"), enciphering the nine key reagent and metal words while leaving the surrounding recipe instructions in plain Latin. Later in the same codex (ff. 41r–41v), a different entry records three unrelated secret alphabets (including Duke Rudolf IV's *Alphabetum Kaldeorum* with plain Latin letters written above); those alphabets are not used on f. 19v. No images are copied into this repository (images are copyright of the Biblioteca Apostolica Vaticana and were consulted via DigiVatLib).

## What was happening

In late medieval alchemy, whitening copper (*Venus*) to resemble silver (*album*) by heating it with sublimated white arsenic (*arsenicum sublimatum*, arsenic trioxide) and sal ammoniac (*sal ammoniacum* / *salis armuniati*, ammonium chloride) was a well-known metallurgical recipe producing silvery white copper-arsenic alloy (*white copper*). The scribe conceals only the operative substance names — *album* ("white"), *arsenicum sublimatum*, *Veneris* / *Venerem* ("copper"), and *salis armuniati* ("sal ammoniac") — while leaving weights, times (*per ij horas uel tres*), and procedures in plain Latin.

## How the cipher works

Every enciphered word is written **backwards (right-to-left)** (including across line breaks marked with a double hyphen `=`, where the opening letters of the plain word sit at the start of the next line), with plain consonants (`b, c, l, m, n, r, s, t`) left unchanged and the four attested vowels replaced by special signs (`o` does not occur in the nine enciphered words):

| Plain vowel | Cipher sign | Appearance on f. 19v | Occurrences |
|---|---|---|---|
| `a` | `p^` | `p` with a high superscript arch/caret `^` | 7 |
| `e` | `f` | tall descending stem with a closed right-hand loop (distinct from plain `f` and unlooped long `s`) | 9 |
| `i` | `x` | medieval Gothic crossed `x` | 6 |
| `u` / `v` | `q~` | `q` with a superscript curved s-hook | 8 |
| `u[m]` | `q=` | `q` with a horizontal medieval nasal bar (in L7 `arsenicu[m]`) | 1 |

One worked word (f. 19v, Lines 5–6, `x t p^ x n q~ = m r p^`, reading right-to-left as `armuniati`):

| Written (L→R) | `x` | `t` | `p^` | `x` | `n` | `q~` | `m` | `r` | `p^` |
|---|---|---|---|---|---|---|---|---|---|
| Reversed (R→L) | `p^` | `r` | `m` | `q~` | `n` | `x` | `p^` | `t` | `x` |
| Plain | `a` | `r` | `m` | `u` | `n` | `i` | `a` | `t` | `i` |

## Prior work

Ludwig Schuba, *Die medizinischen Handschriften der Codices Palatini Latini in der Vatikanischen Bibliothek* (Wiesbaden, 1981), pp. 438–444, prints the decoded three-word incipit `>Ad (album)< Recipe (arsenicum sublimatum) unam libram ad quatuor partes uel ad quinque ...` without describing the cipher rule or reading the remaining six enciphered words (`ueneris`, `[uenere]`, `sal[i]s`, `armuniati`, `arsenicu[m]`, `uenerem`). No earlier full reading or key publication was found.

## Checks

- **Second blind AI pass and review re-copy of Lines 3–6:** A second AI pass transcribed and decoded f. 19v from cropped scans alone, without seeing Schuba (1981) or our notes, recovering the exact reversed-word rule and vowel substitutions (`p^=a`, `f=e`, `x=i`, `q~=u`, `q==u[m]`) and catching `s t l p^ s` (`salts` for `sal[i]s`). Following review, Lines 3–6 were re-copied at 2.6× magnification across multiple thresholds: this recovered the missed 9th cipher word after *cum* on Line 4 (`19v-04b`, `? f ? n f q~` -> `uen?e?`, likely `[uenere]` before *transit*, matching the `n f q~` ending of *ueneris* and *uenerem*) and corrected the clear Latin of Lines 3–6 (*immergendo in forno fusus*, *et sic immerge ut prius scriptum est*).
- **Mechanical replay:** `python3 decode.py --check` confirms 6/9 exact words (66.7%), 3 bracketed holes (`[uenere]`, `sal[i]s`, `arsenicu[m]`), and 66 cipher signs (64 mapped, 2 `?`); `python3 docs/_replay.py pallat1329 --check` confirms 0 unmarked differences.
- **Statistical validation:** Because the recipe has only 66 cipher signs (47 in the 6 exact words), `docs/_validate.py` reports `too short` (fewer than 80 letters, parallel to `pallat1166`). Standalone permutation control (`python3 control.py`, 5,000 random permutations over the 6 exact words) is included alongside.

## Transcription doubts

- 19v-02 and 19v-03 (arsenicum, sublimatum) - read: single reversed words despite narrow internal spaces (m q~ c x / n f s r p^ and m q~ t / p^ m x l b q~ s); checked: image (1.5x zoom), decode, second blind AI transcription
- 19v-04b (`? f ? n f q~` after *cum* before *transit*, Line 4) - read: `[uenere]` (right half `n f q~` cleanly yields `uen-`, matching `ueneris` and `uenerem`; left half shows a looped `f` flanked by two hookless `q`-like descenders colliding with Line 3 descenders rather than clean `f r f`; counted strictly as hole); checked: image (2.6x multi-threshold zoom), decode
- 19v-05 (s t l p^ s) - read: salts for sal[i]s (sign 2 is visibly t lacking the diagonal stroke of Gothic x = i, followed by a raised interpunct dot; counted as hole); checked: image (2.5x zoom), decode, second blind AI transcription
- 19v-06 (x t p^ x n q~ = m r p^) - read: armuniati (on L6 start, arch ^ over p sits beneath the descender of fiat, followed by virgule / and Tironian et, `et sic immerge ut prius scriptum est`); checked: image (2.5x zoom), decode, second blind AI transcription
- 19v-07 (q= c x n f s r p^) - read: arsenicu[m] (horizontal medieval nasal bar over q abbreviating -um; counted strictly as hole); checked: image (2.5x zoom), decode, second blind AI transcription

In the clear Latin: line 3 end (`fusus`) and line 4 after virgule (`postea hoc cum tinctura`) - read: clear Latin (`fusus` or `fusis`; `postea hoc` or `postea sic`, followed by a crossed-out word after `fiat` on Line 5); checked: image (2.6x zoom)

## Remaining gaps

- `19v-04b` `[uenere]` (`? f ? n f q~` -> `uen?e?`) - blocker: illegible; right half `n f q~` matches *ueneris*/*uenerem*, while the left three signs collide with Line 3's descenders and show two hookless `q`-like descenders flanking a looped `f` rather than clean `f r f`.
- `19v-05` `sal[i]s` (`s t l p^ s` -> `salts`) - blocker: needs-physical-access; single-sign scribal omission of the diagonal stroke of `x` (`i`), or Silesian/German spelling interference (*salts*) on the only witness.
- `19v-07` `arsenicu[m]` (`q= c x n f s r p^` -> `arsenicu`) - blocker: needs-physical-access; standard medieval horizontal nasal bar over `q=` abbreviating final `-m` rather than writing a separate cipher sign `m`.

## Escalation

- [x] siblings: inspected the rest of the recipe on f. 19v and checked the unrelated cipher alphabet leaves ff. 41r–41v in the same codex; no second passage in this reversed-word cipher occurs there.
- [x] clear-pages: no clear copy or interlinear gloss accompanies f. 19v.
- [n/a] known-keys: the four-vowel substitution plus word reversal is recovered directly from the nine words.
- [x] print: checked Schuba (1981), pp. 438–444, which prints only the three-word decoded incipit; no fuller printed edition of this recipe was found.
- [x] key-rebuild: all four occurring vowels (`a, e, i, u`) recur 6–9 times each across 6–8 words; vowel `o` does not occur and is not invented.
- [x] retry: Lines 3–6 (`immergendo in forno fusus`, `cum [uenere] transit`, `sal[i]s armuniati`, `et sic immerge ut prius scriptum est`) were re-copied at 2.6× magnification across multiple thresholds after review.

## Credit

- **Ludwig Schuba (*Die medizinischen Handschriften der Codices Palatini Latini in der Vatikanischen Bibliothek*, Wiesbaden, 1981, pp. 438–444):** printed the three-word decoded incipit (`Ad album. Recipe arsenicum sublimatum`).
- **Andrew Beling (ajbeling), with AI agents (29–30 December 2026):** full transcription from DigiVatLib scans, recovery of the reversed-word vowel-substitution rule, decipherment of the six unread body words (`ueneris`, `[uenere]`, `sal[i]s`, `armuniati`, `arsenicu[m]`, `uenerem`), mechanical replay, reading, and English translation. No person has checked the images or the reading.
