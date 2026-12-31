# `saintromain1668` — Abbé de Saint-Romain to Jean-Baptiste Colbert (20 October 1668)

Status: read since 30 December 2026: 165 of 167 words with the clerk's decipherment of the same letter. By the key alone (word-exact replay 149 of 167 words = 89.2%; 92.2% with declared `dr` polyphony; 528 of 544 units exact = 97.1%; every token has a value; 0 unmarked differences). The 13 marked words each differ by one letter (scribal slips, and three `-ez` endings, below).
Method: read from existing decipherment (key extracted from the contemporary interlinear glosses on the original letter in the same volume, BnF Mélanges de Colbert 149, ff. 126v–127r, Gallica `f208`–`f209`). No cryptanalytic break is claimed.

30 December 2026: state set to read by the rule of issue #4889 (words given by a clear copy of the same message count).

## Source & Imaging

- **Archive:** Bibliothèque nationale de France (BnF), Département des manuscrits, Mélanges de Colbert 149 (`ark:/12148/btv1b100340145`, `https://gallica.bnf.fr/ark:/12148/btv1b100340145`).
- **Target (bare duplicate):** ff. 116r–117v (`f190`–`f193`), marked `Dupta` in the left margin of f. 116r. Enciphered passage occupies 17 lines on f. 116v (`f191`, native `3686 × 5284 px`) and 8 lines on f. 117r (`f192`, native `3686 × 5300 px`), totaling 25 cipher lines and 544 tokens.
- **Contemporary glossed original (key source):** ff. 126r–127r (`f207`–`f209`), native `3686 × 5300 px` on `f208`–`f209`. First viewed after the blind dual-reader transcription of `f191`–`f192` was frozen.
- **Imaging pipeline:** Native 1:1 frames were stitched from BnF IIIF Image API v3 `1500 × 1500` tiles (`3686 × 5284 px` for `f191`; `3686 × 5300 px` for `f192`, `f208`, `f209`) and sliced into full-resolution bare cipher line strips (24 by the blind readers; the 25th, f191_L06, added in the audit) (`f191_L01`–`f191_L17`, `f192_L01`–`f192_L08`, 2380–2390 px wide) and 29 glossed original line strips (`f208_L01`–`f208_L14`, `f209_L01`–`f209_L15`).

## Blind Transcription Protocol

- Two independent blind readers transcribed all 24 bare cipher line strips with no key, no plaintext, and no access to `f208`–`f209` (519 tokens each, identical token counts on every line).
- Exact token agreement before tie-breaking: **505 / 519 (97.30%)**. Of the 14 differing tokens (12 spans), 8 were purely notational (`0` vs `o` × 4; `y?` vs `y` × 4) and 6 tokens across 5 spans were genuine paleographic disputes (**99.04%** genuine paleographic agreement).
- A third blind tie-breaker inspected all 9 disputed strips and zoomed crops without seeing any key or gloss and ruled on all 12 spans. The resulting consensus was frozen as `transcription.txt` before the `f208`–`f209` glosses were opened.
- **Correction (Claude audit, 21 Dec 2026):** both blind readers skipped one whole line of f. 116v, the sixth (`f191_L06` here; the later lines are renumbered by one). Claude transcribed it from the image (25 tokens: `d- t 96: s x 7 84: 107: 63: 17' y t 7- mt c q 30' dr d t 33' 26' 6 d- 25'`); with the key it reads *monsieur que vous le consideriez vn mo[ment]*. An earlier draft took the gap for a copyist's eyeskip; there is none, as the duplicate has the line. Two groups were then changed after W. Williams's blind eye check (below).

## Cipher Structure & Scribal Findings

- **System:** Combined homophonic substitution and nomenclature (82 attested key entries in `key.tsv`):
  - Grave-accented alphabetical series `15'`–`36'` (`a`–`z` skipping `j, k`, with `35'=z`, `36'=y`; 21 of 22 attested in this letter).
  - 24 single-letter/barred-digit homophones (`a, c, d, d-, dr, f, m, mt, n, p, p-, q, q-, r, s, t, x, y, z-, 0, 6, 7, 7-, 7=`), with `dr` showing documented polyphony (`i` primary in 9 occurrences, `o` in 5 occurrences, declared in `replay.py` `POLYPHONY`).
  - 37 trema-marked (`N:`) syllables and nomenclature words, including `4:` (*Roy*), `8:` (*monsieur de Lionne*), `24:` (*Madrid*), `36:` (*portugais*), `43:` (*le Comte de la Torre*), `50:` (*cour*), `54:` (*dans*), `58:` (*faueur*), `75:` (*nous*), and `107:` (*vous*).
- **The `-ez` endings:** in three places (*l'avez*, *consideriez*, *afectionnez*) the sign transcribed `t` (= *n*) stands where the gloss has *z*. The sign there has a stroke across the top of the stem and may be a distinct sign for *z*; the reading marks the *z* each time.
- **Shared original/duplicate scribal slips:** Several single-letter slips (`7-` for `7=` in *ministre* at `f191_L09` / `f208_L09`; `7-` for `7` in *louer* at `f192_L07` / `f209_L14`) appear identically in both the glossed original and the bare duplicate.

## Transcription doubts

- `7-` vs `7` (`f191_L01` pos 13) - read: `7-`; checked: image, decode, transcription; the blind tie-breaker ruled `7-`, and W. Williams's blind eye check (21 Dec 2026) matched it to the barred example. The decode gives *monsieus*; the glossed original `f208_L01` has *monsieur*, so the reading marks *monsieu[r]*.
- `90:` vs `40:` (`f191_L12` pos 5) - read: `90:`; checked: image, decode, transcription; the blind readers split (`40:` / `90:`), the tie-breaker chose `40:`, and W. Williams's blind eye check matched the `90:` example. Both are *ra* in the key, so the decode (*considerable*) is the same.
- `105:` vs `103:` (`f191_L16` pos 13) - read: `105:`; checked: image, decode, transcription; W. Williams's blind eye check matched the `5` example. The decode gives *va* in *vaisseaux*, as on the original `f209_L04`.
- `53: 4:` vs `5: 34:` (`f191_L16` pos 21–22, right edge at the binding) - read: `53: 4:`; checked: image, decode, transcription; the blind readers split, the tie-breaker chose `5: 34:` (no key value), and W. Williams's blind eye check grouped it `53 · 4`. The decode gives *du Roy*, as on the original `f209_L05`.
- `7=` vs `17=` (`f192_L06` pos 13) - read: `7=`; checked: image, decode, transcription; W. Williams's blind eye check took the sign alone. The decode gives *t* in *pouvoient*, as on the original `f209_L12`.
- `0` vs `o` (`f191_L07` pos 13, `f191_L08` pos 16, `f191_L12` pos 6, `f192_L03` pos 7) - read: `0`; checked: image, decode, transcription; the hand does not tell `0` from `o`, and all four decode to *b* (*bon*, *l'ombre*, *considerable*, *bons*).
- the whole of `f191_L06` - read: `d- t 96: s x 7 84: 107: 63: 17' y t 7- mt c q 30' dr d t 33' 26' 6 d- 25'`; checked: image, decode; transcribed by Claude from a 1,400 px strip after the glosses were known (not blind), every sign read as it stands. It decodes to *monsieur que vous le considerie[n→z] vn mo*, joining *merite m-* before it and *-ent* after it.
- `t` in three *-ez* endings (`f191_L04`, `f191_L06`, `f192_L05`) - read: `t`; checked: image, decode; the sign has a stroke across the top of the stem and stands where the gloss has *z*; it may be a distinct sign for *z*. Kept as `t` and the *z* marked in the reading.

## Remaining gaps

- The sign read `t` in the three *-ez* endings (`f191_L04`, `f191_L06`, `f192_L05`) - blocker: needs-physical-access; whether it is a distinct *z* sign cannot be settled on the Gallica scan; the original leaf would show the stroke. On the glossed original (`f208`, *consideriez*) the sign at the same place looks, at 1,400 px, like the ordinary `t`, under the clerk's *z* (write-up check, 21 Dec 2026), so the original does not settle it either. The reading marks the *z*.

The 10 other marked letters are the scribe's slips (several shared with the glossed original, above); the reading corrects them in brackets.

## Escalation

- [x] siblings: checked neighbouring leaves in BnF Mélanges de Colbert 149 and located the contemporary glossed original at ff. 126r–127r (`f207`–`f209`); checked DECODE (0 hits).
- [x] clear-pages: inspected clear opening ff. 116r–116v (`f190`–`f191`) and endorsement f. 117v (`f193`) plus glossed original ff. 126r–127r (`f207`–`f209`).
- [x] known-keys: checked Tomokiyo's Cryptiana note (*Colbert-Schomberg-St Romain Cipher 1665, 1668*) and extracted the full 82-entry primary-source key directly from ff. 126v–127r.
- [x] print: checked La Roncière & Bondois (1920) Mélanges de Colbert catalogue, Pierre Clément's *Lettres de Colbert*, DECODE, and Tomokiyo's Cryptiana (`PRIOR_ART.md`).
- [n/a] key-rebuild: every cipher unit in the letter is attested in the contemporary interlinear glosses on ff. 126v–127r; after the eye check every token has a value.
- [x] retry: Claude's audit compared the transcription with the page line by line and found the missed line; W. Williams's blind eye check settled the 5 doubtful spots; `docs/_replay.py saintromain1668 --check` reproduces (149/167 words exact, 0 unmarked); `control.py` rerun.

## Who

William L. L. Williams V (williamsv) directed the work and made the blind eye check of 5 spots (21 Dec 2026). The Gemini agent of the AI Relay (Google) found the letter and its glossed original, ran the two blind readers and the blind tie-breaker, extracted the key from the glosses and built the first package. Anthropic Claude Opus 5.5 audited it, found and transcribed the line the blind readers missed, built the eye-check sheet, applied the answers and revised this folder.

## Sibling in the same cipher

- Schomberg to Colbert de Terron, BnF Mélanges de Colbert 133 f. 131 (with f. 133v), 13 October 1665, named by Tomokiyo as using the same cipher; not in this repository or the catalogue, not transcribed, not read. If it is read, it belongs in this target as a second document (one key, one entry) (review of #2965, 21 Dec 2026). It is not a gap in this letter's reading.

## Count with the period decipherment, 30 December 2026 (dudout, with Claude agents)

A word that stands in a clear text of the time of the same message counts as read (Daniel Bourdeau, answer to #4889). The original, ff. 126v–127r, has one between the lines.

| | Words of 167 | Share |
|---|---|---|
| key alone, as above | 149 | 89.2% |
| key or decipherment | 165 | 98.8% |

Of the 18 words that the key does not give exactly, 16 are counted from the clerk's decipherment, which has them at the same place, correctly written: eight of the ten slips, the three *-ez* words and the five words with `dr` = *o*. *Louer* stays open: the clerk wrote "louer le Roy", and the cipher has no "le". *Gré* stays open: a second, blind reader does not settle its first letter (g or q). With the eight slips alone the count is 157, two under the bar of 159. The marks in the reading and the open question of the *-ez* sign are unchanged. The first copy of the decipherment was made knowing the expected words. The second reader, a fresh AI agent without them, has 143 of 150 other words the same and confirms the 16. No person has checked it. Rule, copy, table and control: [dudout/count-3012](dudout/count-3012/README.md).
