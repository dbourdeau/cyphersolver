# Bernardo O'Higgins to José de San Martín, 10 April 1823 (cat. 13093)

**Status:** read (43 of 43 cipher numbers decoded; 42 of 43 literal exact = 97.7%, 1 single-digit print slip `36` for `56` = `s` in `lo[s]`; 12 of 12 cipher words read, 0 unmarked).

## Source
- **Author & Recipient:** Bernardo O'Higgins (Valparaíso) to José de San Martín (Mendoza), 10 April 1823.
- **Printed edition:** *Documentos del Archivo de San Martín*, Vol. V (Buenos Aires: Imprenta de Coni Hermanos, 1910), pp. 521–522.
- **Digital scan:** Internet Archive `archivodesanmartin`, `Volumen 5`, leaf 529 = p. 522 (`https://archive.org/details/archivodesanmartin`).
- **Catalogue & prior work:** Cyphersolver catalogue `#13093`. No decipherment is printed in *Archivo de San Martín* Vol. V. On 23 December 2026 the project's `research/hunt_2026-12-23/print_runs/held.json` recorded 11 values (`a=16, d=22, e=24, i=32, l=38, m=42, o=48, p=50, r=54, s=56/36, t=58`) and the partial draft `"los consabidos reales … por mitad"` (not used here; `first_break: false`). PR `#4680` (`@bdudout`), opened 9 minutes after PR `#4657` (16:56 UTC vs 16:47 UTC on 28 Dec 2026), independently transcribed the same 43 numbers and reached the same `16 + 2 × rank` rule, `36` print slip in `lo[s]`, and full reading.

## Cipher System
A simple monoalphabetic even-numbered substitution in alphabetical order over the 26-letter Spanish alphabet (`a b c d e f g h i j k l ll m n ñ o p q r s t u v x y`, omitting `ch`, `w`, `z`), with `code = 16 + 2 * index`:
- `16=a, 18=b, 20=c, 22=d, 24=e, 26=f, 28=g, 30=h, 32=i, 34=j, 36=k, 38=l, 40=ll, 42=m, 44=n, 46=ñ, 48=o, 50=p, 52=q, 54=r, 56=s, 58=t, 60=u, 62=v, 64=x, 66=y`.

## Decoded Text (43 numbers across 3 passages)
- **P1:** `38. 48. 36.` -> `lok` = **lo[s]** (1910 print has `36` for handwritten `56` = `s`).
- **P2:** `54, 24. 16. 38. 24. 56` -> **reales** (6/6 exact).
- **P3:** `50. 48. 54. 42. 32. 58. 16. 22. 66. 38. 16. 48. 58. 54, 16. 38. 16. 58. 48. 42. 16. 54. 24... 50. 16. 54 16.. 42. 32. 62, 32, 16. 28. 24...` -> **por mitad y la otra la tomaré... para mi viage...** (34/34 exact!).

## Verification
- **Key replay (`docs/_replay.py`):** 12/12 cipher words read (11 exact = 91.7%, 1 marked `lo[s]`, 0 unmarked = 0.0%); 42/43 cipher tokens literal exact (97.7%).
- **Statistical null control (`control.py`):** 10,000 random permutations of the 15 observed code-to-letter values give strong Spanish bigram separation with 0/10,000 exceedances (p < 0.0001).
