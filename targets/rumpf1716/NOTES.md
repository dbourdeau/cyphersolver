# H.W. Rumpf to Abel Tassin d'Alonne (1716-11-14 and 1712-03-16) — Investigation Notes

Catalogue entry `#11836`. Status: **not solved** (`not read`, `key: none`).

## Sources and verification

- **14 November 1716**: H.W. Rumpf (Stockholm) to Abel Tassin d'Alonne (The Hague), Nationaal Archief, 3.01.19 (Heinsius), inv. 1969; printed in *De briefwisseling van Anthonie Heinsius 1702–1720*, vol. 18, no. 142, pp. 94–95. Footnote 3: *"Het cijferschrift is door d'Alonne niet opgelost."*
- **16 March 1712**: H.W. Rumpf (Stockholm) to Abel Tassin d'Alonne (The Hague), Nationaal Archief, 3.01.19 (Heinsius), inv. 1725; printed in *Briefwisseling Anthonie Heinsius*, vol. 13, no. 219, pp. 155–156. Footnote 1: *"De brief is gericht aan d'Alonne, die tegen zijn gewoonte, de passages in het cijfer niet heeft opgelost."*
- Every printed cipher number was checked directly against enlarged crops of the Huygens ING page scans (`vol18_p104.jpg`, `vol13_p164.jpg`). Superscript footnote marker `70^3` in 1716 is `70` with footnote 3. Zero OCR discrepancies remained in the 208 (1716) + 27 (1712) = 235 code groups.

## Archival findings in Heinsius vols. 12, 13, and 18

A targeted survey of Rumpf's printed letters in Heinsius vol. 12 (`#10, #34, #93, #393, #848, #1025, #1042, #1053`), vol. 13 (`#219, #333, #425, #689, #690, #891, #1055, #1128`), and vol. 18 (`#142, #202, #233, #322, #347, #376, #397, #531, #545, #652, #743, #756`) yielded four relevant findings:

1. **Vol. 12, no. 1042 (30 Dec 1711, H.A. 1633)**: Rumpf confirms he already shares a cipher with d'Alonne (*"mons.r d'Allonne, avec qui j'ai un chifre"*).
2. **Vol. 13, no. 333 (9 Apr 1712, H.A. 1725)**: d'Alonne deciphered Rumpf's cipher and added the parenthetical doubt *"Prusse (ou Angleterre s'il n'y a pas faute dans le chiffre)"*, consistent with a numerical nomenclator or homophonic cipher containing close code groups.
3. **Vol. 13, no. 690 (16 Jun 1712, H.A. 1725)**: **Key finding — Rumpf enclosed a new French cipher sheet between the two target letters:** *"Je lui ai fait dresser un nouveau chiffre pour plus de commodité quand nous nous écrirons en françois. Je le joins ici..."* Footnote 3 notes: *"Geen bijlagen aangetroffen"* (no enclosure found in H.A. 1725). Thus the 14 November 1716 passage may use a different cipher table from the 16 March 1712 letter.
4. **Vol. 18, no. 233 (26 Jan 1717, H.A. 2002)**: Rumpf gives a near-parallel in clear to the opening of the 14 Nov 1716 cipher passage regarding the seized mail and Baron Müllern: *"nous n'avons encor rien appris, monsieur de Jakson et moi, de la part du baron de Mullern touchant l'enlèvement de nos dépêches... ce qui nous fait conclure que l'on a ouvert nos lettres et que ne sachant de quelle manniere excuser cette violence, on a résollu de ne rien répondre du tout."*

The two Swedish counts mentioned in 16 March 1712 (`#219`) asking to borrow money in Holland on the same security (*"celle que le c.te ... avoit pronée il y a quelques mois et dont j'eus l'honneur de vous entretenir"*) were not identified in the printed Heinsius vol. 12–13 letters. A pattern check against Swedish count surnames (with common French and Swedish given names and `de`/`dela` prefixes) found no consistent pair of lengths 15 and 12 under strict homophonic equality constraints.

## Structural analysis

Reproducible via `python targets/rumpf1716/control_test.py`:

| Metric | 1716 (208 groups) | 1712 (27 groups) |
|---|---:|---:|
| Distinct values | 64 | 17 |
| Range | `1..77` | `11..60` |
| Missing in range | `7, 10, 12, 14, 21, 24, 30, 40, 41, 50, 56, 62, 71` | — |
| Index of coincidence | `0.01863` | — |
| Bands (`1..10` / `11..60` / `61..77`) | `14 / 142 / 52` | `0 / 27 / 0` |
| Consecutive repeats (`lag 1`) | `0` | `0` |

Key structural observations:

- **Strong non-random sequential structure in 1716**: Within-segment repeated bigram pairs = `30` vs `7.06 ± 2.72` on 500 shuffles (`z = +8.44`). Even after removing all tokens in `{44, 37, 47, 53, 76}`, flattened `d=1` repeat pairs remain `18` vs `6.44 ± 2.61` (`z = +4.43`). Flattened skip-`d` repeat pairs (`d=1..6`) are `[31, 14, 22, 12, 11, 11]` (vs shuffled `~6.95–7.49`; `d=1` `z = +8.96`, `d=3` `z = +5.60`).
- **Prominent repeated sequences in 1716**:
  - `44 37` ×4 (positions 26, 43, 115, 151), twice preceded by `74 46 _`: `65 74 46 53 44 37` (end of S1, before `de`) and `22 74 46 37 44 37` (start of S3, after `come l'on a fait`), and twice followed by `_ 16`: `44 37 48 16` and `44 37 69 16`.
  - `47 53` ×4 (positions 159, 168, 176, 186), including `76 47 53` ×2 (`49 76 47 53` at end of S5 and `65 76 47 53` immediately after `d'où il semble que` at start of S6).
  - `74` appears 12 times (5.8% of 1716), never doubled, and never in 1712.
- **Period-9 spike is an artifact of `44 37` and `47 53`**: On the flattened 1716 stream, period-9 mean column IC is `0.02573` (`z = +2.71` vs shuffled) because `44 37` falls at `mod 9 = (7,8)` three times and `47 53` falls at `mod 9 = (6,7)` three times. Once `{44, 37, 47, 53, 76}` are masked out, period-9 IC drops to `0.01970` vs shuffled `0.01998 ± 0.00312` (`z = -0.09`).
- **Comparison of 1712 and 1716**:
  - All 27 tokens of 1712 fall in `11..60` (zero in `1..10`, zero in `61..77`). Under 1716's band frequency (`142/208 = 0.6827`), `P(all 27 in 11..60) = 0.000033` (1 in 30,000), supporting either a different key (cf. no. 690, June 1712) or a restricted alphabet range for names.
  - The two bigrams shared between 1712 and 1716 (`(15, 42)` and `(47, 15)`) occur with `P = 0.2035` under random shuffling of 1716, so they do not prove key identity.
  - Within 1712 alone, the two count names share remarkable internal structure across 27 tokens:
    - `a`: `27 33 57 [25 47] [28 59 19] 60 11 40 [25 47] [15 52]` (15 groups)
    - `b`: `15 42    [25 47] 14 35      [28 59 19] 45    [15 52]` (12 groups)
    Nine of 15 groups in `a` and 8 of 12 in `b` come from just 7 values (`15, 19, 25, 28, 47, 52, 59`), including shared `25 47` (×3), trigram `28 59 19` (×2), and identical ending `15 52` (×2).

## Cryptanalytic tests and matched controls

Pure French order-4 no-space early-modern LM (`3,377,760` chars from verified French Project Gutenberg texts: Boileau, Baudelaire, Musset, Molière/La Fontaine/Racine, Voltaire, Chénier, Dumas; Rumpf clear text scores `-1.7567`, random letters `-8.7615`). All SA runs used matched restarts and steps on 6 shuffled controls preserving exact symbol frequencies and segment lengths.

*(Note: an initial pass accidentally included three shifted Gutenberg IDs from `lang/sources.json` — `30926` Portuguese, `36297` English, `12977` English. All main SA tests below were re-run on the verified 100% pure French corpus.)*

| Model | Real score (o4/char) | Matched control mean ± sd | `z` | Outcome |
|---|---:|---:|---:|---|
| Monotonic alphabetical-block `1..77` fwd (like `rumpf1675`) | `-3.4660` | `-3.3647 ± 0.1422` | `-0.71` | ruled out |
| Monotonic alphabetical-block `1..77` rev | `-3.2662` | — | — | ruled out |
| Unconstrained homophonic `1..77` (24×12k) | `-1.9155` | `-1.9784 ± 0.0349` | `+1.80` | inside controls |
| Regularized homophonic `1..77` (KL prior, max 6/letter, 24×12k) | `-2.2039` | `-2.2858 ± 0.0388` | `+2.11` | inside controls |
| `61..77` dropped as nulls (`1..60` homophonic)* | `-2.0573` | `-2.0905 ± 0.0394` | `+0.84` | inside controls |
| `1..60` letters + `61..77` digraphs/nulls (matched 8×6k)* | `-1.9786` | `-2.0099 ± 0.0344` | `+0.91` | inside controls |
| Banded mod-24 shifted alphabets (1–4 bands)* | `-6.30` to `-4.98` | — | — | ruled out |
| Interleaved homophones `x mod k` (`k=18..35`) | IC test | — | max `+1.26` | ruled out |
| Contiguous blocks `(x+off)//b` (`b=2..4`) | IC test | — | max `+1.43` | ruled out |
| Periodic additive shift mod 77 (`p=2..12`) | IC test | — | max `+2.50` (`p=9`, masked `-0.14`) | ruled out |

*\*Run during initial pass with mixed corpus before pure-French rebuild; already clearly inside noise.*

### Synthetic power benchmark (pure French Dumas prose, same 6 segment lengths, 208 tokens)

True plaintext scored `-1.6815`. Under identical SA settings (`24×12k`, no context):
- `hom77 unif`: SA reached `-1.8221`, letter accuracy **`1.9%`**.
- `hom64 unif`: SA reached `-1.9597`, letter accuracy **`18.3%`**.
- `hom77 bias=0.6`: SA reached `-1.8997`, letter accuracy **`0.5%`**.

Both the real ciphertext (`-1.9155`) and synthetic real French homophonic ciphertexts sit in the same overfitting plateau: **208 tokens over 64 distinct numbers (`3.25 tokens/type`) is below the reliable recovery threshold for blind ciphertext-only homophonic annealing.**

## Next leads

1. **Locate the missing June 1712 key sheet**: Check Nationaal Archief 3.01.19 (Heinsius) adjacent inventories (d'Alonne's cipher papers, if filed separately) and 1.01.02 (States General diplomatic cipher series for Stockholm, 1712–1718). Note that Rumpf's father C.C. Rumpf's 1675 cipher (`targets/rumpf1675`) used alphabetical blocks `8..83` + nomenclator `>100`, which did *not* match `rumpf1716` (`z = -0.71`).
2. **Check the original manuscripts** of H.A. 1969 (1716) and H.A. 1725 (1712) for any marginalia, pencil trials by d'Alonne, or cipher dots/underlines omitted by the printed edition.
3. **Identify the two Swedish counts from late 1711 / early 1712**: Check the omitted postscripts and private letters of H.W. Rumpf to d'Alonne (H.A. 1633, 1725) and Swedish Riksarkivet / *Rådsprotokoll* for counts seeking a Dutch loan in late 1711 – March 1712.
4. **Additional ciphertexts**: Look for any unpublished cipher letters in H.A. 1969/2002 (1716–1717) or the Nationaal Archief States General secret files from Rumpf in Stockholm during 1712–1718 to raise the token count well above 208.
