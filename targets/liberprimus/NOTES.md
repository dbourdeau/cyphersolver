# Cicada 3301, *Liber Primus* (January to April 2014)

**Status: attempted, open** (Top 25 no. 4; 2,977 of 15,933 runes on 17 runic pages deciphered by the Cicada 3301 community in 2014 and verified round-trip here; the 56-page middle block `LP2 pp. 0-55` holding 12,956 runes and 256 base-60 byte tokens remains open).

## 1. Corpus provenance and page-count reconciliation

Cicada 3301 released *Liber Primus* across two Tor drops in 2014 as 75 high-resolution (`2400 x 3600`) page images:

1. **First drop (`LP1`, January to March 2014, sequential scans `00.jpg` to `16.jpg`, 17 images)**: 2 Latin title leaves with 0 runes (`00.jpg` *"Liber Primus"*, `02.jpg` *"Chapter I / Intus"*) and 15 rune-bearing pages carrying **2,797** runes (`1,001` in direct Gematria Primus across 6 pages; `1,796` enciphered across 9 pages).
2. **Second drop (`LP2`, April 2014 onion7 `ky2khlqdf7qdznac.onion`, numbered `0.jpg` to `57.jpg`, sequential scans `17.jpg` to `74.jpg`, 58 images)**: 57 rune-bearing pages carrying **13,136** runes plus 1 table-only leaf with 0 runes (`LP2 50.jpg` / sequential `67.jpg`, holding 104 two-character base-60 tokens). Only the final two leaves (`LP2 56.jpg` and `57.jpg` / sequential `73.jpg` and `74.jpg`, `85 + 95 = 180` runes) have a known reading.

Published accounts quote incompatible page totals ("75 vs 74 vs 73 pages", "19 vs 17 vs 10 deciphered pages", "56 vs 55 vs 54 open pages") because four different denominators circulate without labels:

- **75** total 2014 image files (`17` in `LP1` + `58` in `LP2`).
- **73** leaves in the `rtkd/iddqd` master transcription (`rtkd_master.txt`, commit `8ae822e689ed376daceea983412c29c5247d31a7`, SHA-256 `df7eaaa0...`), which omits the two 0-rune Latin title leaves `00.jpg` and `02.jpg` and ends with a trailing `%` page delimiter (so a naive `split('%')` yields 74 strings, the last containing only `\n§\n`).
- **72** rune-bearing leaves (`73` minus `LP2 50.jpg` / scan `67.jpg`, which holds 0 runes).
- **19** readable leaves (`2` Latin clear covers + `7` direct Gematria Primus runic pages = `1,096` runes + `10` cipher-enciphered runic pages = `1,881` runes), giving **17** deciphered runic leaves (`2,977` runes, `18.68%` of `15,933`).
- **56** open physical leaves (`LP2 0.jpg` to `55.jpg` / scans `17.jpg` to `72.jpg`), of which **55** carry runes (**12,956** runes); the figure "54" comes from reading 0-indexed rune-only segment indices `0..54` (`55` segments) as a 1-indexed count (`Dukotah/cicada3301` `PAGE-NUMBERING.md`, issues #12 and #14).

## 2. Gematria Primus and exact verification of the 17 deciphered runic pages

Every rune belongs to the 29-symbol Anglo-Saxon Futhorc table released by Cicada 3301 (*Gematria Primus*, indices `0..28`, prime values `2..109`):

```
0:ᚠ=F(2)   1:ᚢ=U(3)   2:ᚦ=TH(5)  3:ᚩ=O(7)   4:ᚱ=R(11)  5:ᚳ=C/K(13) 6:ᚷ=G(17)  7:ᚹ=W(19)
8:ᚻ=H(23)  9:ᚾ=N(29) 10:ᛁ=I(31) 11:ᛄ=J(37) 12:ᛇ=EO(41) 13:ᛈ=P(43)  14:ᛉ=X(47) 15:ᛋ=S(53)
16:ᛏ=T(59) 17:ᛒ=B(61) 18:ᛖ=E(67) 19:ᛗ=M(71) 20:ᛚ=L(73)  21:ᛝ=ING(79) 22:ᛟ=OE(83) 23:ᛞ=D(89)
24:ᚪ=A(97) 25:ᚫ=AE(101) 26:ᚣ=Y(103) 27:ᛡ=IA/IO(107) 28:ᛠ=EA(109)
```

`verify_lp.py` decrypts and re-encrypts all **2,977 / 2,977** runes across the 17 deciphered runic pages with **0** mismatches:

- `01.jpg` (`184` runes): *"A WARNING"*, monoalphabetic Atbash `p = (28 - c) mod 29`.
- `03.jpg-04.jpg` (`251 + 264 = 515` runes): *"WELCOME"* and *"WIDSOM [sic]"*, mod-29 Vigenere subtraction with 8-rune key `DIVINITY` (`[23, 10, 1, 10, 9, 10, 16, 26]`) and **11** literal `ᚠ` (`F`, index `0`) passthroughs (`[48, 74, 84, 132, 159, 160, 250]` on `03.jpg`; spread indices `[421, 443, 465, 514]` on `04.jpg`). Every plaintext `F` passes through unenciphered as `ᚠ` without advancing the key pointer, including consecutive `ᚠᚠ` at `[159, 160]` in `SUFFERING YOUR` (`ᛋ-ᚢ-ᚠ-ᚠ-ᛖ-ᚱ-ᛝ`).
- `05.jpg` (`157` runes + `5 x 5` decimal square): *"SOME WISDOM"*, direct Gematria Primus (`p = c`).
- `06.jpg-09.jpg` (`209 + 210 + 218 + 141 = 778` runes): *"A KOAN"* and *"AN INSTRUCTION"*, Atbash + Caesar shift `+3`, `p = ((28 - c) + 3) mod 29`.
- `10.jpg-13.jpg` (`187 + 207 + 192 + 169 = 755` runes): *"THE LOSS OF DIVINITY"*, *"SOME WISDOM"*, *"AN INSTRUCTION"*, direct Gematria Primus.
- `14.jpg-15.jpg` (`226 + 93 = 319` runes): *"A KOAN (circumference)"*, mod-29 Vigenere subtraction with 13-rune key `FIRFUMFERENFE` (`[0, 10, 4, 0, 1, 19, 0, 18, 4, 18, 9, 0, 18]`) and **2** literal `ᚠ` passthroughs at `[49, 58]` on `14.jpg`.
- `16.jpg` (`89` runes + `5 x 5` decimal square): *"AN INSTRUCTION"*, direct Gematria Primus.
- `73.jpg` (`LP2 56.jpg`, `85` runes + clear 128-hex-character 512-bit digest `36367763...2a8b4`): *"AN END"*, running prime-totient subtraction `p = (c - (prime_k - 1)) mod 29` with **1** literal `ᚠ` passthrough at index `56` (`OF`).
- `74.jpg` (`LP2 57.jpg`, `95` runes): *"PARABLE"*, direct Gematria Primus.

## 3. Statistical audit and matched controls on open `LP2 pp. 0-55` (`12,956` runes)

Across the 55 rune-bearing pages of open `LP2` (`texts/lp2_unsolved_runes.txt`, `12,956` runes, index-stream SHA-256 `02331206...`):

1. **Flat unigrams and coincidences**: All 29 runes appear between `399` (`ᛇ`) and `492` (`ᛟ`) times (`ᚠ = 458`, `3.535%`); uniform `chi^2 = 26.36` (`28` df, `p = 0.553`), `IC = 0.034478` (`29 * IC = 0.9999` vs `1.7806` on the `2,977`-rune deciphered GP plaintext), Shannon entropy `H1 = 4.8565` bits (`log2 29 = 4.8580`).
2. **Lag-1 doublet deficit and flat nonzero first differences**: Adjacent equal rune pairs `c[i] == c[i+1]` occur **86** times in `12,955` bigrams (`0.6638%`) against the uniform `1/29` expectation of `446.72` (`ratio = 0.1925`, `80.75%` deficit, binomial `z = -17.37`). Equalities at lags `2..10` sit flat at uniform expectation (`441, 439, 459, 479, 455, 451, 438, 463, 442`), and the `12,869` nonzero mod-29 first differences `(c[i+1] - c[i]) mod 29` are uniform across `1..28` (`chi^2 = 41.38` on `27` df, `CV = 0.0567`). As verified by the five `N = 12,956` synthetic controls in `verify_lp.py` (following `Dukotah/cicada3301` Campaigns IV-V and Rounds 45-49), an additive natural-English running key raises doublets to `566`, while ciphertext autokey suppresses doublets (`212`) at the cost of exposing full plaintext unigram bias in first differences (`chi^2 = 9,859.18`). Both families are excluded.
3. **`T7` inter-doublet gap correlation**: The 85 inter-site gaps between the 86 doublets (range `6..712`, mean `150.79` runes) show positive lag-1 autocorrelation (`Pearson r = +0.3800`, 5,000-trial uniform permutation `p = 0.0004`; `Spearman rho = +0.2681`).
4. **Absence of natural prose word-length order**: Preserving `/` line wraps and `%` page wraps, open `LP2` contains `2,896` hyphen/stop-delimited rune words (mean `4.474` runes; within-word doublets `63 / 10,060 = 0.626%`, cross-word `23 / 2,895 = 0.794%`). Adjacent 8-class (`1..7, 8+`) word-length mutual information on open `LP2` is `0.00864` nats (`2,000`-shuffle `z = +0.04`, `p = 0.463`), whereas the `739` printed words of the 17 deciphered *Liber Primus* pages (`694` in `LP1` + `45` in `LP2 pp. 56-57`) give `0.05469` nats (`z = +2.86`, `p = 0.0105`). Word separators in open `LP2` do not reflect unscrambled English word lengths.

## 4. Non-runic structures on `LP2 p15` and `LP2 pp. 49-51`

- **`LP2 15.jpg` (scan `32.jpg`) `4 x 4` Fibonacci-prime spiral**: Embedded below 159 runes is the decimal matrix `[[3258, 3222, 3152, 3038], [3278, 3299, 3298, 2838], [3288, 3294, 3296, 2472], [4516, 1206, 708, 1820]]`, with `3299` printed in red at `(1, 1)`. All 16 cells satisfy `|3301 - prime(F + 1)|` (`prime(1) = 2`) for the first 16 distinct Fibonacci numbers `F in {0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987}` walking outward in a clockwise square spiral from `(1, 1)`, with `prime(F + 1) > 3301` at `F = 610` (`1206`) and `F = 987` (`4516`) (njloof, `Dukotah/cicada3301#14`, verified in `verify_lp.py`).
- **`LP2 49.jpg-51.jpg` (scans `66.jpg-68.jpg`) `256`-byte base-60 table**: Across `p49` (`10 x 8 = 80` tokens below 66 runes), `p50` (`13 x 8 = 104` tokens, 0 runes), and `p51` (`9 x 8 = 72` tokens above 92 runes) sit **256** two-character base-60 tokens over `0-9A-Za-x` (`byte = 60 * d0 + d1`; lowercase `'f'` never appears). With image-verified cells `45 = 1l`, `50 = 0l`, and `246 = 3I` (`texts/lp2_grid256.txt`, SHA-256 `3b9b07d9a26e6d55c432d94d2661fdff3c2b348daed06821f2bdb23184a4b290`), the 256-byte (2,048-bit) payload contains 161 distinct byte values (`H1 = 7.170` bits/byte), ends in `0x50` (even, composite), and produced zero English decodes across `337,944` mod-29 key configurations tested in `Dukotah/cicada3301` Campaign VII.

## 5. Sources and credits

- Primary 2014 page scans and transcriptions: Cicada 3301 (`LP1` and onion7 `LP2`), `rtkd/iddqd` (`liber-primus__transcription--master.txt`, commit `8ae822e689ed376daceea983412c29c5247d31a7`), `relikd`, `scream314`, `krisyotam`, and the Uncovering Cicada wiki.
- Open statistical testbed and campaign synthesis: Dukotah, *cicada3301* (`https://github.com/Dukotah/cicada3301`, MIT License, 2026), with community corrections by `RETSAM3301` (issue #12) and `njloof` (issue #14, `p15` spiral closed form and `68.jpg` cell 246 pixel check).
- Reproducible verification and target package: `verify_lp.py`, `rtkd_master.txt`, and `texts/` in this folder.
