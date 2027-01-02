# gabtunis1897

Ciphertext-only solution (`first_break: true`) of the 25 September 1897 *"GAB."* enciphered *Petite correspondance* notice in *La Dépêche tunisienne* (p. 4, BnF Gallica [`ark:/12148/bpt6k579415n/f4.item`](https://gallica.bnf.fr/ark:/12148/bpt6k579415n/f4.item)).

- **Cipher:** 18-letter affine-derived monoalphabetic substitution (`P = (5*C + 4) mod 26` for `a..v`, with `y->p, z->u`).
- **Verification:** `python targets/gabtunis1897/check.py` and `python targets/gabtunis1897/control.py` (`o4.ns z = +8.34`, `o5.sp z = +9.22`, `0/2000`; Ctrl 2 `z = +9.88`, `0/25`).
- **Author:** João Costa (`joaocpst-code`, Independent Researcher), assisted by Antigravity.
- **License:** CC BY 4.0 (data/docs), MIT (scripts).
