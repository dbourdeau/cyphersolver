# La Dépêche tunisienne, 25 September 1897 — "GAB." (`gabtunis1897`)

## Source
- **Publication:** *La Dépêche tunisienne* (Tunis), Saturday 25 September 1897, p. 4, rightmost column under *Petite correspondance* (immediately below the `P. S.` notice and above the `ASSAINISSEMENT` advertisement).
- **Digitized scan:** BnF Gallica [`ark:/12148/bpt6k579415n/f4.item`](https://gallica.bnf.fr/ark:/12148/bpt6k579415n/f4.item).
- **Prior art / novelty:** Absent from `targets/` and `catalogue.json`. Present as an unread shifted-gibberish row (`original_id=10471`, `score=2.57`, `sign=1`, `offset=6`) in `research/audit_2026-12-13_french_shifts/review.tsv`. Maximum key overlap against all existing `targets/*/key.json` maps is `3` (`lanterne1902affine`).

## Cipher System & Key
18-letter 1-to-1 monoalphabetic substitution derived from the affine map `P = (5*C + 4) mod 26` for `C in a..v` (equivalently `C = (-5*P + 20) mod 26`), with `y -> p` and `z -> u` (skipping `x` in the ciphertext alphabet). Clear-text header `{GAB.}`, numeral `{2}`, and conjunction `{et}` are unenciphered.

| CT | a | c | d | f | g | h | i | k | l | m | n | p | r | t | u | v | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PT | e | o | t | d | i | n | s | c | h | m | r | b | l | v | a | f | p | u |

## Transcription & Reading
Verified directly from the zoomed-in BnF Gallica scan (`f4.item.zoom`), joining the three line-break hyphens (`mcz-prgan`, `marugi-ian`, `Udcgd-czd`):

- **Ciphertext:** `{GAB.} Kl ugm nakg {2} raddn zhyaz makluhdai. Jgnaziigi mczprgan, muparra R. ufcn, mcg dczpr yui. Yngtafadcg, daiayyrga marugiian uzmcghi dckchvguhk. Udcgdczd. Mgrraumczn pug {et} kunn yuii.`
- **Raw decryption:** `{GAB.} Ch aim reci {2} lettr unpeu mechantes. Jireussis moublier, mabelle L. ador, moi toubl pas. Privedetoi, tesepplie melaisser aumoins toconfianc. Atoitout. Milleamour bai {et} carr pass.`
- **Normalized French reading:** *GAB. Ch[ère] aim[ée], reçu 2 lettr[es] un peu méchantes. Si réussis m'oublier, ma belle L. ador[ée], moi t'oubl[ier] pas. Privé de toi, te supplie me laisser au moins ta confianc[e]. À toi tout. Mille amour[s], bai[sers] et carr[esses] pass[ionnées].*
- **Printer/encipherer slips (4 single-letter anomalies):** `nakg` (`reci` for `recu`, `g` for `z`), `Jgnaziigi` (`Jireussis` for `Sireussis`, capital `J` for `I`), `daiayyrga` (`tesepplie` for `tesupplie`, `a` for `z`), `dckchvguhk` (`toconfianc` for `taconfianc`, `c` for `u`).

## Verification & Controls
- `python targets/gabtunis1897/check.py` — 100% agreement between `ciphertext.txt`, `key.json`, and `plaintext.txt`.
- `python targets/gabtunis1897/control.py` (frozen `fr-modern` tables):
  - **Ctrl 1 (2,000 random 1-to-1 keys):** `o4.ns obs = -341.11, z = +8.34 (0/2000)`; `o5.sp obs = -595.58, z = +9.22 (0/2000)`.
  - **Ctrl 2 (25 shuffled-ciphertext hill-climbs):** `obs = -341.11, null_mean = -573.19, z = +9.88 (0/25)`.

## Credit & License
Solved and verified by **João Costa** (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, using Antigravity. Data and notes licensed CC BY 4.0; verification scripts licensed MIT.
