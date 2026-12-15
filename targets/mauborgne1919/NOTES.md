# mauborgne1919 - Joseph O. Mauborgne to George Fabyan, 29 March 1919 (catalogue 4165)

Status: no write-up. Attempted, open (transcribed; single 5-unit AT&T/Vernam printing-telegraph stream ciphertext, no key tape or depth overlap located).

## Archival Context (`FOLDER 545` & `FOLDER 546`)
- **Witness:** NSA William F. Friedman Collection of Official Papers, Patent and Equipment Records, `FOLDER 545`, `REF ID: A4148928` (`41783269082231.pdf`, 2 pp., 100,385 bytes, SHA-256 `090a8090587935ff230d3211a5546dee43f1cd5c2ceba61bbdd7834abd8416bb`).
- **Page 1:** Signed letter dated 29 March 1919 from Lt. Col. Joseph O. Mauborgne (Office, Chief Signal Officer of the Army) to Col. George Fabyan (Riverbank Laboratories, Chicago), recalling an earlier erroneous test message and enclosing a corrected, verified challenge ciphertext.
- **Page 2:** 20 lines of 5-character teleprinter groups (867 symbols total: 173 five-character groups plus closing `DE`), captioned `This message furnished Colonel Fabyan for solution, 29th, March 1919.`
- **Sibling Sweep:** All 71 PDFs in `FOLDER 545` (191 pages) and 11 PDFs in `FOLDER 546` were screened visually/OCR, alongside Steven M. Bellovin's Columbia Tech Report (`CUCS-005-11`) and Gilbert S. Vernam's U.S. Patent `1,310,719` (filed 13 Sept 1918, granted 22 July 1919). `41783249082229.pdf` (`A4148927`) is Mauborgne's companion letter referring to this enclosure; `41783299082235.pdf` (`A4148929`) discusses Fabyan's solution of AT&T's separate June 1918 Message No. 3; `41783179082223.pdf` (`A4148924`) and `41783349082240.pdf` (`A4148932`) preserve AT&T's June 1918 Message No. 2 (`DAPPP ... 2T40G NLR` -> `BRIGADIER GENERAL BROWN ...`); `41783459082251.pdf` (`A4148934`) holds Gherardi's 7 June 1918 test messages; `FOLDER_546/41783659082271.pdf` describes Capt. H. A. Fowler's separate four-unit mechanical prototype. No sibling holds a contemporary plaintext, key tape, or Riverbank worksheet for `A4148928`.

## AT&T 5-Unit Baudot Alphabet (`SIGN-MAP.tsv`)
From `FOLDER 545/41781159082021.pdf` (Vernam 1926 AIEE, Fig. 8) and U.S. Patent `1,310,719`, the AT&T printing telegraph uses a 32-symbol 5-unit Baudot code: 26 letters `A-Z` plus 6 non-printing telegraph control functions (Blank `00000`, Space `00100`, CR `00010`, LF `01000`, Figures `11011`, Letters `11111`), printed on test sheets as digits `2, 3, 4, 5, 6, 7`. All 32 symbols occur in `A4148928` (`cipher_symbols.txt`: 867 symbols, 32 distinct).

## 5-Bit Baudot Cryptanalytic Battery (`baudot_diagnostics.py`)
| Test | Result | Interpretation |
|---|---|---|
| 32-symbol uniformity | $\chi^2_{31} = 88.903$, $p = 1.70e-07$, $H_1 = 4.9283$ bits | Slight hand-punched key-tape bias (`O` x58, `b1` 44.98%), flat overall |
| 32x32 digram & 4-gram check | $\chi^2_{961} = 1000.79$ ($z=+0.908\sigma$, $p=0.1813$), `0/864` 4-gram repeats | Confirms i.i.d. symbol stream |
| Z_2^5 EM key deconvolution | English-XOR-English $r=-0.1408$ (ruled out); EM drops $\chi^2$ to `12.15` | Explains `O` x58 via `SPACE (00100) XOR M (00111) = O (00011)` |
| Shannon equivocation / unicity | $H(K) = 3.6109$ bits/sym ($> 3.50$ threshold), $I(P;C) = 1.341$ bits/sym | Leaves $\sim 2^{96.2}$ valid 867-char English plaintexts; infinite unicity |
| Index of Coincidence | $\text{IC}_{32} = 0.03334$ (uniform 0.03125, English ~0.0689) | Rules out monoalphabetic substitution and pure transposition |
| Walsh-Hadamard (all 720 stunt perms) | fixed max $|z| = 3.498$; all-720 max $|z| = 4.041$ (`10000`) | No 4-unit subspace bias under any stunt-to-digit mapping |
| Berlekamp-Massey over GF(2) | Interleaved $L = 2168/4335$ (0.5001) | Matches random 0.5000; rules out LFSR / linear generators |
| Lag-$L$ XOR-zero autocorrelation | 847 lags; max $z = +3.526$ at $L=567$ (Bonf $p=0.1789$) | No closed key-tape loop repeat within 867 symbols |
| Periodic Vigenere/XOR (`1..60`) | max mean col $\text{IC}_{32} = 0.0381$ (period 58) | No periodic polyalphabetic structure |
| Autokey (`1..20`) | max XOR-diff $\text{IC}_{32} = 0.0318$ (lag 7) | No autokey structure |
| Positional-wildcard depth (all 7 `A4148934` msgs) | 9,525 total offsets; max $z = +4.581$ on 143-char tail (exact Binomial FWER $p = 1.00$, Sidak $p = 0.805$) | No shared key-tape depth with `FOLDER 545` siblings |

## Transcription doubts
- L01 G01 pos 3 (PPITP) - read: I; checked: image, decode, transcription; faint vertical stroke on 12x audit plate (decode n/a: single stream ciphertext).
- L02 G02 pos 3 (TPI35) - read: I; checked: image, decode, transcription; broken vertical stroke on 12x audit plate (decode n/a: single stream ciphertext).
- L03 G03 pos 5 (MWVII) - read: I; checked: image, decode, transcription; faint vertical stroke on 12x audit plate (decode n/a: single stream ciphertext).
- L06 G08 pos 4 (I7OL4) - read: L; checked: image, decode, transcription; faint bottom foot on 12x audit plate (decode n/a: single stream ciphertext).

## Remaining gaps
- All 867 cipher symbols of A4148928 - blocker: no-key-material; information-theoretic single-stream Vernam barrier with no matching key tape or depth overlap in FOLDER 545/546.
- AT&T Archives files 41-10-03-01 and 433-06-01-02 and George C. Marshall Foundation Friedman papers items 669 and 669.2-669.5 - blocker: needs-physical-access; paper archives not digitized online.

## Escalation
- [x] siblings: screened all 71 PDFs in NSA Friedman Collection FOLDER 545 and 11 PDFs in FOLDER 546 (including A4148924, A4148926, A4148927, A4148929, A4148932, A4148934, Vernam 1926, and Fowler 4-unit memo).
- [x] clear-pages: checked page 1 cover letter and all clear pages of FOLDER 545 siblings; surviving plaintexts belong to June 1918 Message No. 2, not A4148928.
- [x] known-keys: checked Vernam 5-unit Baudot code (Patent 1,310,719 and Fig. 8) and ran all-offsets XOR depth against FOLDER 545 companion ciphertexts; no shared key tape.
- [x] print: checked Bellovin (CUCS-005-11 and Mysterious Checks), Friedman (FOLDER 433), DECODE, Cryptiana, and Lasry; no published decipherment of A4148928.
- [n/a] key-rebuild: single unrepeated 5-unit Vernam stream with no depth overlap has no recoverable key structure from ciphertext alone.
- [n/a] retry: no key tape or second message in depth is available to retry against A4148928.
