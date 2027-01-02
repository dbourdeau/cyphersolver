# lanterne1902affine: 4.13.23. in Le Supplément (La Lanterne), 27 December 1902

Status: **read**
Key state: recovered

Not in the catalogue. Previously logged as an unread OCR row (`original_id = 10460`) in `research/audit_2026-12-13_french_shifts/review.tsv`. *Le Supplément* (illustrated supplement to *La Lanterne*, Paris), *Petite Correspondance*, 27 December 1902, p. 4, BnF. No archival scan is redistributed here.

- 27 December 1902, p. 4, [bpt6k75083286](https://gallica.bnf.fr/ark:/12148/bpt6k75083286/f4.item): 17 of 20 cipher words exact (85.0%), 97 of 100 ciphertext letters exact (97.0%), 3 marked single-letter compositor slips (`qcprnedh` -> `vien[d]ras`, `cdch` -> `[m]ais`, `gdkhp` -> `ba[i]se`), 0 unmarked diffs, read

17 of 20 cipher words read verbatim from the recovered key (85.0%; 97 of 100 letters = 97.0%), 0 unread holes, 0 unmarked diffs. Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, in GitHub issues/PRs, or on the web. Previously logged as an unread row (`10460`) in `research/audit_2026-12-13_french_shifts/review.tsv` because the 26-letter Caesar audit missed the 25-letter multiplicative affine cipher.

## The key

25-letter French-alphabet affine cipher `C = A[(3*P + 3) mod 25]` (omitting `w`; `key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: d g j m p s v z c f i l o r u y b e h k n q t a x
```

## Why the key is right

- **Exact mathematical rule:** Every occurring ciphertext letter follows `C = A[(3*P + 3) mod 25]` over the 25-letter French alphabet without `w`, decoding 97 of 100 ciphertext letters (17 of 20 cipher words) verbatim into connected French with three isolated single-letter compositor slips.
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-2.6399`, random = `-8.0354 ± 0.6915`, `z = +7.80`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-2.4280`, random = `-9.3329 ± 0.6331`, `z = +10.91`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts solved by SA on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-2.4280`, synthetic SA mean = `-5.5618 ± 0.2700` (max `-4.9952`), `z = +11.60`, `0/25` beats.

## Related notices

The alphabet is that of [`no142lanterne1901`](../no142lanterne1901/NOTES.md) (every third letter, from C) started one letter later, from D. Three notices in that key stand in the same column between 29 November and 11 December 1902. *Zi* stands here (*vu ma zi*) and in the notice of 11 December (*douces caresse zi bien aime*). The writers may be the same pair; this is a guess and no proof.

## Transcription doubts

- `qcprnedh`, `cdch`, `gdkhp` - read: as printed; checked: image (by the contributor's agent, 4x), decode; each has one wrong letter in the print (*viendras*, *mais*, *baise*). The review did not open the scan.

## Remaining gaps

- `qcprnedh` (`vienuras` for `viendras`), `cdch` (`iais` for `mais`), `gdkhp` (`batse` for `baise`) - blocker: illegible; one wrong letter each in the print (`n` for `m`, `c` for `o`, `k` for `c`); the notice was printed once, so nothing can prove the correction.
- *champ juillet* and *crains crampon* come out of the key exactly, but what they mean is not clear.

## Escalation

- [x] siblings: all `review.tsv` rows were scanned with `3*P + 3 mod 25`; no other notice used this key.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all `targets/*/key.json` files (0 overlaps >= 10/25).
- [x] print: checked `targets/`, `catalogue.json`, `research/`, GitHub issues/PRs, and web search.
- [x] key-rebuild: complete 25-letter affine bijection `C = A[(3*P + 3) mod 25]`.
- [x] retry: every letter verified visually at 4x zoom on the native BnF Gallica IIIF scan (`bpt6k75083286/f4`).

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: 4x BnF scan verification, ciphertext-only key recovery, reading, translation, replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6086.
