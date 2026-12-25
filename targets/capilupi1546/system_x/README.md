# capilupi1546: System X decipherment (images 03r and 09r, 25 Dec 2026)

Status: **read in part, open avenues** — **159 of 185 cipher words sure (85.9 % strict; 90.3 % sure + probable)** across `03r` (98/114 = 86.0 %) and `09r` (61/71 = 85.9 %).

First solved by joaocpst-code (issue #3786, 25 Dec 2026, 03:46 UTC); this folder holds the second solution, by Kosuke Hatai (PR #3904, 08:34 UTC the same day). The differences are in `../NOTES.md`.

## Why the 23 Dec 2026 attack stopped at M = 0.563

The joint blind transcription (`../system_x_2312/transcription_X.txt`, 1,400/1,408 agreement) is highly accurate. The 23 Dec 2026 attack failed (`M = 0.563`, bar `0.60`) because it modeled System X as a purely 1-2 digit monographic substitution with longest-match parsing, forcing the 78 overlined `4-` signs to be a single letter (`e`).

In reality, System X has three structural features:

1. **3-token syllabary / high-frequency word / nomenclator table (`X Y 4-`, 78×; `X Y 5-`, 3×)**: every `4-` (and `5-`) is a terminal marker combining with the two preceding non-null digits. Across both folios, consecutive `4-` tokens are always separated by at least 3 non-null digits, and vertical separators `|` isolate `X Y 4-` as standalone 3-token blocks 10 times without ever splitting one internally. Removing all `X Y 4-` and `X Y 5-` leaves a clean 18-letter monographic stream with zero homophones (only two terminal `6` stops left over).
2. **Regular 8-symbol syllabary grid**: skipping the null digits `2` and `3`, the `d`, `t`, and `s` rows progress sequentially across the vowels `a, e, i, o`:
   - `d`-row: `17 4-` = `da`, `18 4-` = `de`, `19 4-` = `di`, `10 4-` = `do`
   - `t`-row: `41 4-` = `ta`, `44 4-` = `te`, `45 4-` = `ti`, `46 4-` = `to`
   - `s`-row: `48 4-` = `se`, `49 4-` = `si`, `40 4-` = `so`
3. **Prefix collisions requiring Viterbi DP**: `7` (`a`) collides with `77` (`g`) and `78` (`b`), and `0` (`s`) collides with `05` (`t`) and `06` (`r`). Longest-match greedy parsing mis-splits `7 7 8` (`a+b` in *a Bernardino*, *habia*) as `gi`, `7 7 7` (`a+g` in *compagno*) as `ga`, and `7 8` (`a+i` in *ha impedito*) as `b`.

## Independent validation & evidence

Note on held-out protocol: `09r` was measured and burnt on 23 Dec 2026 (`../system_x_2312/MEASURE-09r.txt`), so `09r` is no longer an unseen held-out folio under the repository's freeze rules. The key's validity rests on four independent lines of evidence:

1. **Ciphertext-only recovery from `03r` alone (zero glosses, zero `09r`)**: separating `X Y 4-`/`X Y 5-` and running Beam-Viterbi simulated annealing on `03r` alone converges (4 of 12 restarts to the same global optimum `-793.39`) to all 18 base letters (`0=s, 1=e, 6=_, 7=a, 8=i, 9=o, 05=t, 06=r, 40=u, 41=n, 45=c, 46=d, 49=f, 55=p, 58=h, 64=l, 65=m, 77=g, 78=b`). Applying only those 18 letters to `09r` (treating all `X Y 4-` as breaks) already gives `M = 0.7049` (vs. 200 permuted controls max `0.3060`); adding the syllabary/word codes gives `M = 0.8048` (200 controls max `0.4204`, mean `0.2835`).
2. **Mathematical syllabary regularity**: the consecutive `d`-, `t`-, and `s`-row vowel progressions (`17/18/19/10`, `41/44/45/46`, `48/49/40`).
3. **Contemporary interlinear glosses**: checked against native-resolution Estense IIIF crops, 13 of 18 base letters (`0=s, 1=e, 7=a, 8=i, 9=o, 06=r, 40=u, 41=n, 45=c, 49=f, 58=h, 65=m, 78=b`) match the contemporary hand with zero contradictions (resolving `03r.13 8^b`, `03r.01/09r.10 1^e`, `09r.10 4^f`, etc.).
4. **Historical & prosopographical coherence**: both folios read as continuous 16th-century diplomatic Italian concerning **Bernardino della Croce** (1502–1568, later bishop of Casale and Como), the revenues of **Como** (*i fruti di Como*, `09r.02–03`), possession (*il poseso* / *la posesione*), and **Camillo Olivo** (*l'Oliuo*, `03r.24`).

## Files & reproduction

| File | Description |
|---|---|
| `key_X.tsv` | Complete key table (base letters, nulls, ligature `89=et`, syllabary/words, open codes, gloss evidence) |
| `key_X.json` | Structured JSON key used by `decode_X.py` |
| `decode_X.py` | Deterministic Viterbi decoder, verifier (`--verify`), and `measure_1555.py`-compatible coverage/control evaluator |
| `decryption_X.txt` | Unedited mechanical decryption of `../system_x_2312/transcription_X.txt` |
| `reading_X.md` | Full Italian reading with strict marks, word counts, and IIIF image-check notes |
| `translation_X.md` | Working English translation with matching marks and historical notes |
| `translation_X_ja.md` | Japanese translation and diplomatic commentary |

Reproduce and verify byte-for-byte from this directory:

```sh
python3 decode_X.py --verify
```

## Image checks on Estense IIIF native-resolution crops (25 Dec 2026)

Manifest: `https://edl-jarvis.cultura.gov.it/meta/iiif/9c9aab5c-5ed0-4533-a6a0-7b2022ec53c7/manifest` (`0080-03r` = canvas 5, pencil `80b`; `0080-09r` = canvas 17, pencil `80h`).

- **`03r.01` `a Bernardino`**: `7 2x^a 7 8^b # 1^e 0^r 6 ...` — native crop confirms `#` is only an ink blot between `7 8` (`b`) and `1` (`e`) with no missing letter. With ink blots `#` kept transparent to Viterbi context, `decode_X.py` directly outputs `abernardino`. Counted as sure.
- **`03r.13` `che [704-] si fuse`**: the small low mark transcribed as `1?` after `0 3 0 4-` is clearly a comma `,`, removing the stray `e` in `decryption_X.txt`.
- **`03r.16–17` `[Ma]`**: manuscript clearly shows `... 0 5 2 0 2 6 8 6 5` (end of line 16) followed by `4 8 2 4-` (`se`, line 17) — scribal omission of `7` (`a`). Counted as restored hole `[Ma]`.
- **`03r.20` `{poco}`**: `5 5 # 9 2 2 9 1 4-` (`p # o` + single-occurrence `91 4-` = `co`). Counted as probable hole.
- **`03r.27` `‹l›`**: page foot ends cleanly in `1 4 2 4 4- 4 1 4 6 9 6 4` (`intendo l`). Isolated trailing `l`, counted as 1 unresolved hole.
- **`09r.02` `{ha}`**: `5 8 [3/8] 4z 7` — native crop shows a cancelled/nulled `3` and struck-out `4z` between `5 8` (`h`) and `7` (`a`), giving `ha hauto`. Marked `{ha}` against the frozen transcription.
- **`09r.03` `i fruti di Como`**: the 12 struck-out digits sit after `como`, leaving `i fruti di Como` unbroken before `[714-] crederà`.
- **`09r.10` `[dia]`**: manuscript clearly reads `6 4 1^e 4^c 5 8^i 7` (`le cia`) with contemporary gloss `4^c` — a 1-digit scribal slip by the encipherer (`4 5` for `4 6`). Counted as restored hole `[dia]`.
- **`09r.12–13` `{poter}`, `{et}`, `{darla}`**: single-occurrence `69 4-` (`er`) and `51 4-` (`la`), and ligature `8 9` (`et`, colliding with `8+9=io`). All counted as probable holes under the strict rule.
- **Contemporary glosses**: native IIIF crops confirm 13 of 18 base letters (`0=s, 1=e, 7=a, 8=i, 9=o, 06=r, 40=u, 41=n, 45=c, 49=f, 58=h, 65=m, 78=b`) with zero contradictions (`1^c` → small italic `e`; `9^c` → open `o`; `8?^s?` → `h`; `4^t?` → `f`).

